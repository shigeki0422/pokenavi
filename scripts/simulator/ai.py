"""
AI行動決定モジュール
usage_rate重み付き確率選択 + ダメージ期待値計算の2軸
"""
import copy
import math
import os
import random
from typing import List, Optional
from .battle import Action, BattleSide, BattleField, crit_chance, forced_recharge_action
from .pokemon import BattlePokemon
from .data import get_type_effectiveness, DataLoader
from .damage import calc_damage, estimate_only
from .items import get_speed_item_multiplier, is_choice_item

HAZARD_MOVES = {"ステルスロック", "まきびし", "スパイク", "どくびし"}
_AVG_HP = 170  # 設置技価値計算用 平均HP概算


def _hazard_value(move_name: str, my_side: BattleSide, opp_side: BattleSide,
                  field: BattleField) -> float:
    """
    設置技の残りゲーム価値を返す。
    相手の残りポケモン数・すでに設置済みかどうかで増減する。
    相手が1匹しかいない場合は0（交代が発生しないので無価値）。
    """
    opp_remaining = sum(1 for p in opp_side.party if p.is_alive)
    if opp_remaining <= 1:
        return 0.0

    # 全員が少なくとも1回は入場すると仮定（すでに場に出ているポケモンも交代後に再入場しうる）
    # ターン数が早いほど多くのポケモンに効果が発生するため、opp_remaining全体を使う
    entries_remaining = opp_remaining
    opp_idx = getattr(opp_side, 'field_idx', 1)

    if move_name == "ステルスロック":
        if getattr(opp_side, '_stealth_rock_pending', False) or field.stealth_rock[opp_idx]:
            return 0.0
        return entries_remaining * _AVG_HP * 0.125

    if move_name in ("まきびし", "スパイク"):
        layers = field.spikes[opp_idx]
        if layers >= 3:
            return 0.0
        dmg_by_layer = [0.125, 1 / 6, 0.25]
        next_dmg = dmg_by_layer[min(layers, 2)]
        return entries_remaining * _AVG_HP * next_dmg

    if move_name == "どくびし":
        layers = field.toxic_spikes[opp_idx]
        if layers >= 2:
            return 0.0
        return entries_remaining * _AVG_HP * 0.09

    return 0.0


# 見積もりの姿変化・連続技補正。既定ON。実対戦A/Bで比較するため env で切れるようにする。
_BLADE_ON = os.environ.get("AI_BLADE_FORME", "1") == "1"
_MULTI_HIT_ON = os.environ.get("AI_MULTI_HIT", "1") == "1"


def _hit_plan(move, attacker, mode: str = "exp"):
    """連続技の [(何発目, 重み)]。正本は battle._calc_hits（2/3/2-5乱数/ネズミざん/スキルリンク）。
    mode: "exp"=期待回数 / "min"=必ず当たる回数（確定KO判定） / "max"=最大回数（被弾の最悪値）。
    トリプルアクセルは発ごとに威力が上がる（20/40/60）ので発ごとに計算する。
    AI_MULTI_HIT=0 で従来どおり1発として見る（A/B用）。"""
    if not _MULTI_HIT_ON:
        return ((0, 1.0),)
    from .battle import MULTI_HIT_2, MULTI_HIT_3, MULTI_HIT_RANDOM_25
    n = move.name_jp
    skill_link = getattr(attacker, "ability", "") == "スキルリンク"
    if n in MULTI_HIT_2:
        return ((0, 2.0),)
    if n in MULTI_HIT_3:
        return ((0, 1.0), (1, 1.0), (2, 1.0))
    if n in MULTI_HIT_RANDOM_25:
        # random.choices([2,3,4,5], weights=[3,3,1,1]) の期待値 = 3.0
        return ((0, 5.0 if skill_link else {"exp": 3.0, "min": 2.0, "max": 5.0}[mode]),)
    if n == "ネズミざん":
        # 1回目は確定、以降 0.9 で継続（上限10）。E = (1-0.9^10)/0.1
        return ((0, 10.0 if skill_link else {"exp": 6.513, "min": 1.0, "max": 10.0}[mode]),)
    return ((0, 1.0),)


def _expected_hits(move, attacker) -> float:
    """連続技の期待ヒット数（威力換算。トリプルアクセルは 20/40/60 で 1発目の6倍）。"""
    if move.name_jp == "トリプルアクセル" and _MULTI_HIT_ON:
        return 6.0
    return sum(w for _, w in _hit_plan(move, attacker, "exp"))


def _move_damage(attacker, defender, move, field, roll: float, mode: str,
                 crit_mix: bool = False) -> float:
    """1回の技使用の合計ダメージ見積もり（姿変化・連続技・へんげんじざい込み、命中率は含めない）。
    発ごとの威力は attacker._multi_hit_index で決まる（前回の技の値が残っているので必ず設定して戻す）。"""
    with _pre_move_forms_ctx(attacker, move):
        saved = getattr(attacker, "_multi_hit_index", 0)
        pc = crit_chance(attacker, move, defender) if crit_mix else 0.0
        total = 0.0
        try:
            for hi, w in _hit_plan(move, attacker, mode):
                attacker._multi_hit_index = hi   # type: ignore
                d = calc_damage(attacker, defender, move, field, critical=False, random_roll=roll)
                if pc > 0:
                    dc = calc_damage(attacker, defender, move, field, critical=True, random_roll=roll)
                    d = d * (1 - pc) + dc * pc
                total += d * w
        finally:
            attacker._multi_hit_index = saved    # type: ignore
        # へんげんじざい/リベロ: 技使用時にその技タイプへ変化するため全攻撃技がタイプ一致。
        # 技を撃つ前の見積もりでは非一致技にSTAB(1.5)を補正（撃った後は一致扱いで二重計上しない）。
        if attacker.ability in ("へんげんじざい", "リベロ") and move.type \
                and move.type not in (attacker.type1, attacker.type2):
            total *= 1.5
        return total


def _pre_move_forms_ctx(attacker, move):
    """技を撃つ直前の姿変化（バトルスイッチ）を一時適用して元に戻すコンテキスト。

    対戦本体は battle.apply_pre_move_forms で必ず通るのに、見積もり側は calc_damage を
    直に呼ぶため取りこぼしていた。ギルガルド（M-6 採用率100%）はシールド(攻50)のまま
    計算され、実際のブレード(攻150)に対して 1.8〜2.0倍の過小評価になっていた。
    へんげんじざいは既存の×1.5補正で扱うのでここでは触らない。
    """
    import contextlib

    @contextlib.contextmanager
    def _noop():
        yield

    if not _BLADE_ON or move.category == "status" \
            or getattr(attacker, "ability", "") != "バトルスイッチ" \
            or getattr(attacker, "_in_blade_forme", False):
        return _noop()

    @contextlib.contextmanager
    def _blade():
        from .battle import _aegislash_to_blade
        saved = (attacker.attack, attacker.defense, attacker.sp_attack, attacker.sp_defense)
        _aegislash_to_blade(attacker, [])
        try:
            yield
        finally:
            (attacker.attack, attacker.defense,
             attacker.sp_attack, attacker.sp_defense) = saved
            for k in ("_shield_atk", "_shield_def", "_shield_spatk", "_shield_spdef"):
                if hasattr(attacker, k):
                    delattr(attacker, k)
            attacker._in_blade_forme = False   # type: ignore

    return _blade()


def expected_damage(attacker: BattlePokemon, defender: BattlePokemon,
                    move, field: BattleField) -> float:
    """ダメージ期待値（命中率・急所・姿変化・連続技を考慮）"""
    if move is None or move.category == "status" or move.power is None:
        return 0.0
    acc = (move.accuracy or 100) / 100
    eff = get_type_effectiveness(move.type, defender.type1, defender.type2)
    if eff == 0:
        return 0.0
    return _move_damage(attacker, defender, move, field, 0.5, "exp", crit_mix=True) * acc


def _best_expected_damage(poke: BattlePokemon, opp: BattlePokemon,
                          field: BattleField) -> float:
    return max(
        (expected_damage(poke, opp, mv, field) for mv in poke.moves if mv),
        default=0.0,
    )


def _is_likely_threatened(me: BattlePokemon, opp: BattlePokemon,
                           known_move_names: List[str]) -> bool:
    """現在のポケモンが相手から弱点を突かれそうか判定"""
    for mv in opp.moves:
        if mv and mv.name_jp in known_move_names:
            if get_type_effectiveness(mv.type, me.type1, me.type2) >= 2.0:
                return True
    for t in [opp.type1, opp.type2]:
        if t and get_type_effectiveness(t, me.type1, me.type2) >= 2.0:
            return True
    return False


def _matchup_score(p: BattlePokemon, opp: BattlePokemon) -> int:
    """ポケモン対相手の相性スコア（攻撃+防御の合計）"""
    has_se = any(
        get_type_effectiveness(mv.type, opp.type1, opp.type2) >= 2.0
        for mv in p.moves if mv and mv.category != "status" and mv.power
    )
    opp_stab_max = max(
        (get_type_effectiveness(t, p.type1, p.type2) for t in [opp.type1, opp.type2] if t),
        default=1.0
    )
    score = 0
    if has_se:
        score += 2
    if opp_stab_max <= 0.5:
        score += 2
    elif opp_stab_max <= 1.0:
        score += 1
    return score


def _best_switch_target(my_side: BattleSide, opp_side: BattleSide,
                        field: BattleField) -> Optional[int]:
    """脅威下で相性改善できる控えがいれば交代先インデックスを返す"""
    me = my_side.active
    opp = opp_side.active

    if me.locked_move or me.bound_count > 0 or getattr(me, '_switched_this_turn', False):
        return None

    benched = [(i, p) for i, p in enumerate(my_side.party)
               if p.is_alive and i != my_side.active_idx]
    if not benched:
        return None

    known_moves = my_side.opp_view.known_moves_of(opp.name)
    if not _is_likely_threatened(me, opp, known_moves):
        return None

    current_score = _matchup_score(me, opp)
    best_idx, best_score, best_hp_ratio = None, current_score, 0.0
    for i, p in benched:
        s = _matchup_score(p, opp)
        hp_ratio = p.hp / (p.max_hp or 1)
        if s > best_score or (s == best_score and s > current_score and hp_ratio > best_hp_ratio):
            best_score, best_idx, best_hp_ratio = s, i, hp_ratio

    return best_idx


def _effective_speed(poke: BattlePokemon, field: BattleField) -> int:
    """行動順の推定。倍率は battle.py:_speed_order（実際に行動順を決める側）に揃える。
    以前は すなかき/ゆきかき が抜け、代わりに すながくれ（本来は回避率特性で速度に無関係）へ
    ×1.5 を掛けていた。環境には ハカドッグ/ルガルガン(すなかき)・ツンベアー(ゆきかき)・
    アローラライチュウ(サーフテール) が実在するため、推定と実挙動がずれていた。"""
    spd = math.floor(poke.get_effective_speed() * get_speed_item_multiplier(poke.item))
    if field.weather == "rain" and poke.ability == "すいすい":
        spd *= 2
    if field.weather == "sunny" and poke.ability == "ようりょくそ":
        spd *= 2
    if field.weather == "sandstorm" and poke.ability == "すなかき":
        spd *= 2
    if field.weather == "hail" and poke.ability == "ゆきかき":
        spd *= 2
    if getattr(field, "electric_terrain", False) and poke.ability == "サーフテール":
        spd *= 2
    return spd


_MOVE_PRIOR_CERTAIN = 50.0   # 使用率がこれ以上の技は「種族から読める」＝人間も想定する


def _opp_max_priority(opp, my_side) -> int:
    """相手の最大優先度。my_side を渡すと、真値ではなく
    「開示済みの技 ＋ 使用率が高く人間も想定する技」だけから推定する（リーク防止）。"""
    if my_side is None:
        return max((mv.priority for mv in opp.moves if mv), default=0)
    view = getattr(my_side, "opp_view", None)
    known = set(view.known_moves_of(opp.name)) if view is not None else set()
    belief = getattr(my_side, "belief", None)
    if belief is not None:
        try:
            pb = belief.ensure(opp.name)
        except Exception:
            pb = None
        if pb is not None:
            known |= {m for m, r in getattr(pb, "move_prior", {}).items()
                      if r >= _MOVE_PRIOR_CERTAIN}
    return max((mv.priority for mv in opp.moves if mv and mv.name_jp in known), default=0)


def _goes_first(me: BattlePokemon, opp: BattlePokemon,
                my_move_priority: int, field: BattleField, my_side=None,
                opp_max: Optional[int] = None) -> bool:
    """自分が指定優先度の技を使った時に先制できるか推定。
    opp_max（開示情報＋使用率事前から推定した相手の最大優先度）を渡すとそれを使う＝本番経路の
    リーク防止。省略時は my_side から求め、my_side も無ければ真値（従来＝HeuristicAI用）。"""
    opp_max_priority = opp_max if opp_max is not None else _opp_max_priority(opp, my_side)
    if my_move_priority != opp_max_priority:
        return my_move_priority > opp_max_priority
    my_spd = _effective_speed(me, field)
    opp_spd = _effective_speed(opp, field)
    return (my_spd >= opp_spd) if not field.trick_room else (my_spd <= opp_spd)


def _can_ko(attacker: BattlePokemon, defender: BattlePokemon,
            move, field: BattleField) -> bool:
    """この技で相手をKOできるか（期待値50%ロールで判定）"""
    if move is None or not move.power or move.category == "status":
        return False
    eff = get_type_effectiveness(move.type, defender.type1, defender.type2)
    if eff == 0:
        return False
    return _move_damage(attacker, defender, move, field, 0.5, "exp") >= defender.hp


def _opp_priority_threatens(me: BattlePokemon, opp: BattlePokemon,
                              field: BattleField) -> bool:
    """相手の先制技でKOされる可能性があるか（全技を参照=メタ知識）"""
    for mv in opp.moves:
        if mv and mv.priority > 0 and mv.power:
            dmg = _move_damage(opp, me, mv, field, 1.0, "max")
            if dmg >= me.hp:
                return True
    return False


def _priority_ko_action(me: BattlePokemon, opp: BattlePokemon,
                        valid, field: BattleField, do_mega: bool) -> Optional[Action]:
    """先制技でKOできるなら最善のActionを返す"""
    candidates = [
        (i, mv) for i, mv in valid
        if mv.priority > 0 and mv.power
        and _goes_first(me, opp, mv.priority, field)
        and _can_ko(me, opp, mv, field)
    ]
    if not candidates:
        return None
    best_i, best_mv = max(candidates, key=lambda x: expected_damage(me, opp, x[1], field))
    return Action(type="move", move=best_mv, move_idx=best_i, do_mega=do_mega)


# 「耐える系」を読むときの事前分布しきい値。見せ合いで種族は公開されるので、
# 特性が使用率90%以上なら人間も事実上確定として扱う（ミミッキュ=ばけのかわ100%など）。
# 逆に、きあいのタスキの採用率が10%未満なら人間も確定KOを狙いに行く。
_ABIL_CERTAIN = 90.0
_SASH_IGNORABLE = 10.0
_SURVIVE_ABILITIES = ("マルチスケイル", "ファントムガード", "がんじょう")


def _opp_prior(my_side, name):
    """自分の信念から相手種の (特性事前, 持ち物事前) を返す。信念が無ければ (None, None)。"""
    belief = getattr(my_side, "belief", None)
    if belief is None:
        return None, None
    try:
        pb = belief.ensure(name)
    except Exception:
        return None, None
    if pb is None:
        return None, None
    return getattr(pb, "ability_prior", None), getattr(pb, "item_prior", None)


def _survives_unknown(my_side, opp) -> bool:
    """相手が満タンのとき『この一撃を耐える可能性を否定できない』か。
    真値(opp.ability/opp.item)は読まない＝未開示情報のリークを作らない。
    実機で見えるのは (1)開示済みの特性/持ち物 (2)見せ合いで分かる種族からの事前分布 の2つだけ。"""
    view = getattr(my_side, "opp_view", None)
    if view is None:
        # 観測が無い経路（単体テスト・素のBattleSide）は従来どおり真値で判定する
        return (opp.ability in _SURVIVE_ABILITIES or opp.item == "きあいのタスキ")
    k = view.get(opp.name)
    k_ab = getattr(k, "known_ability", None) if k is not None else None
    k_it = getattr(k, "known_item", None) if k is not None else None
    ab_prior, it_prior = _opp_prior(my_side, opp.name)
    # 特性: 開示済みならそれ。未開示でも事前分布が支配的なら確定扱い。
    if k_ab is None and ab_prior:
        top = max(ab_prior.items(), key=lambda kv: kv[1])
        if top[1] >= _ABIL_CERTAIN:
            k_ab = top[0]
    if k_ab in _SURVIVE_ABILITIES:
        return True
    if k_ab is None and ab_prior and any(ab_prior.get(a, 0.0) > 0 for a in _SURVIVE_ABILITIES):
        return True                       # 耐える特性の可能性が残る
    # 持ち物: 開示済みならそれ。未開示ならタスキ採用率で判断。
    if k_it == "きあいのタスキ":
        return True
    if k_it is None:
        if it_prior is None:
            return True                   # 事前分布が無い＝何も分からない→保守的
        if it_prior.get("きあいのタスキ", 0.0) >= _SASH_IGNORABLE:
            return True
    return False


def _disguise_intact(my_side, opp) -> bool:
    """ばけのかわが未破壊か。破れたかどうかは実機で見える情報で、種族からも特性が読める
    （ミミッキュ=ばけのかわ100%）ので事前分布で確定扱いにしてよい。
    信念が無い経路は従来どおり真値にフォールバックする。"""
    if getattr(opp, "_disguise_broken", False):
        return False
    ab_prior, _ = _opp_prior(my_side, opp.name)
    if ab_prior:
        return ab_prior.get("ばけのかわ", 0.0) >= _ABIL_CERTAIN
    return getattr(my_side, "opp_view", None) is None and opp.ability == "ばけのかわ"


# 成功条件のある攻撃技。確定KOの前提（この技を撃てば当たる）が成り立たない局面では候補にしない。
# 相手の行動しだいで失敗する技（ふいうち・はやてがえし）と、威力が後で入る技（みらいよち）は常に除く。
_KO_COND_ON = os.environ.get("AI_KO_COND", "1") != "0"
_KO_NEVER_CERTAIN = ("ふいうち", "はやてがえし", "みらいよち")


_FIX40_ON = os.environ.get("AI_FIX40", "1") != "0"

# 確定KO安全弁の版（env AI_KOV。A/B 用）: 2=絞った版（既定）、1=2026-10-18 以前、0=上書きしない
_KOV = int(os.environ.get("AI_KOV", "2"))
_THAW_MOVES = ("もえつきる", "ねっとう", "ねっさのだいち", "せいなるほのお", "かえんボール")
_TWO_TURN = ("ソーラービーム", "ソーラーブレード", "あなをほる", "そらをとぶ", "ダイビング", "エレクトロビーム",
             "ゴッドバード", "とびはねる", "メテオビーム", "ゴーストダイブ")
_SCREEN_BREAKERS = ("かわらわり", "レイジングブル", "サイコファング")
_MEGA_MAYBE = 10.0


def _charges_this_turn(me, mv, field) -> bool:
    """溜め技がこのターンは溜めるだけになるか（battle.py の溜め技と同じ条件: 晴れのソーラー・雨のエレクトロビームだけ即時）"""
    from .damage import effective_weather as _ew
    if mv.name_jp not in _TWO_TURN:
        return False
    w = _ew(field, me)
    if mv.name_jp in ("ソーラービーム", "ソーラーブレード") and w == "sunny":
        return False
    return not (mv.name_jp == "エレクトロビーム" and w == "rain")


def _screen_est(me, opp_side, mv) -> float:
    """相手の壁（リフレクター・ひかりのかべ・オーロラベール）の倍率（battle.py _screen_mult の急所なし）"""
    if me.ability == "すりぬけ" or mv.name_jp in _SCREEN_BREAKERS:
        return 1.0
    if mv.category == "physical" and (opp_side.reflect or opp_side.aurora_veil):
        return 0.5
    if mv.category == "special" and (opp_side.light_screen or opp_side.aurora_veil):
        return 0.5
    return 1.0


def _opp_mega_forms(my_side, opp_side, opp) -> list:
    """相手がこのターンにメガ進化しうるなら、メガ後の姿（写し）の一覧。
    持ち物は開示済みならそれ、未開示なら使用率事前分布で10%以上のメガ石（真値は読まない）。"""
    from .data import normalize_mega_stone
    if opp.mega_evolved or getattr(opp_side, "mega_used", False):
        return []
    view = getattr(my_side, "opp_view", None)
    belief = getattr(my_side, "belief", None)
    if view is None or belief is None:
        mds = [(opp.item, opp.mega_data)] if opp.mega_data is not None else []
    else:
        k = view.get(opp.name)
        k_it = getattr(k, "known_item", None) if k is not None else None
        _, it_prior = _opp_prior(my_side, opp.name)
        stones = [k_it] if k_it else sorted(n for n, r in (it_prior or {}).items() if r >= _MEGA_MAYBE)
        if not stones:
            return []
        tpl = belief.loader.get_pokemon_template(opp.name, belief.season)
        if tpl is None:
            return []
        mds = [(st, tpl.mega_data.get(normalize_mega_stone(st)) or tpl.mega_data.get(st)) for st in stones]
        mds = [(st, md) for st, md in mds if md is not None]
    out = []
    for st, md in mds:
        c = copy.copy(opp)
        c.mega_data = md
        c.item = st
        c.do_mega_evolve()
        out.append(c)
    return out


def _ko_hit_prob(me, opp, mv, field) -> float:
    """確定KOの安全弁で使う命中率（公開情報: 技の命中・命中/回避ランク・天候・ノーガード・こうかくレンズ 等）。"""
    from .damage import ACC_EVA_STAGE, effective_weather as _ew
    from .items import get_evasion_item_mult, get_accuracy_evasion_item
    if mv.accuracy is None or getattr(me, "lock_on", False) or getattr(opp, "_defenseless", False):
        return 1.0
    if "ノーガード" in (me.ability, opp.ability):
        return 1.0
    n = mv.name_jp
    w = _ew(field, me)
    if n in ("かみなり", "ぼうふう") and w == "rain" or n == "ふぶき" and w == "hail":
        return 1.0
    from .damage import OHKO_MOVES
    if n in OHKO_MOVES:
        return 0.20 if n == "ぜったいれいど" and "こおり" not in (me.type1, me.type2) else 0.30
    eva = 0 if me.ability in ("するどいめ", "はっこう") else opp.stage_evasion
    p = mv.accuracy * ACC_EVA_STAGE[max(-6, min(6, me.stage_accuracy - eva))] / 100
    if n in ("かみなり", "ぼうふう") and w == "sunny":
        p = 0.5
    if me.ability == "ふくがん":
        p *= 1.3
    if me.ability == "はりきり" and mv.category == "physical":
        p *= 0.8
    p *= get_evasion_item_mult(opp.item) * get_accuracy_evasion_item(me.item)
    return min(1.0, p)


def _ko_move_fails(me, opp, mv, field) -> bool:
    n = mv.name_jp
    if n in ("ねこだまし", "であいがしら") and me.turns_out > 0:
        return True
    if _FIX40_ON and (n == "でんこうそうげき" and "でんき" not in (me.type1, me.type2)
                      or n == "もえつきる" and "ほのお" not in (me.type1, me.type2)):
        return True
    if n in _KO_NEVER_CERTAIN:
        return True
    if n == "ポルターガイスト" and opp.item is None:
        return True
    if n == "とっておき":
        others = {m.name_jp for m in me.moves if m and m.name_jp != "とっておき"}
        if not others or not others.issubset(me.used_moves):
            return True
    if n == "アイアンローラー" and not (field.grassy_terrain or field.electric_terrain
                                      or field.psychic_terrain or field.misty_terrain):
        return True
    if getattr(field, "psychic_terrain", False) and mv.priority > 0:
        grounded = not ("ひこう" in (opp.type1, opp.type2) or opp.ability == "ふゆう"
                        or getattr(opp, "magnet_rise", False) or opp.item == "ふうせん") \
            or getattr(opp, "grounded", False)
        if grounded:
            return True
    return False


def certain_ko_override(act, my_side: BattleSide, opp_side: BattleSide, field: BattleField):
    """確定KO安全弁：先制（または優先度）で最低ロールでもOHKOできる攻撃技があれば、それを最優先。
    任意AI(MCTS/ネット)の出力 act を受け、確実に倒せる手を逃している場合のみ上書きする。
    積み・変化技で自滅する誤選択や、弱い攻撃技を選ぶミス(例トリックフラワー<はたきおとす)を防ぐ。"""
    me = my_side.active; opp = opp_side.active
    if _KOV == 0 or me is None or opp is None or not me.is_alive or not opp.is_alive:
        return act
    if _forced_charging_action(me):                 # 溜め中などは介入しない
        return act
    narrow = _KOV >= 2
    if narrow and me.status == "sleep":             # 眠っていて技が出ない（ねごと を上書きしない）
        return act
    # 耐える系の判定は「相手の真値」ではなく opp_view（開示済み情報）で行う。
    # 真値を読むと、未開示のタスキ/マルチスケイル/がんじょう/ばけのかわを常に知っている
    # ことになり、人間が「タスキかもしれない」と迷う場面で迷わない＝情報リークになる。
    # 未開示なら「耐えられるかもしれない」側に倒す＝満タン相手には介入しない（保守的）。
    full = opp.hp == opp.max_hp
    if full and _survives_unknown(my_side, opp):
        return act                                  # 耐える系の可能性を否定できない→介入しない
    # ばけのかわは満タンかどうかに関係なく1発目のダメージを無効化する（battle.py:992）ので、
    # 未破壊のうちは「この技で確定KO」が成立しない。破壊済みかは実機で見えている。
    if _disguise_intact(my_side, opp):
        return act
    valid = [(i, mv) for i, mv in enumerate(me.moves) if mv is not None]
    valid = _filter_by_pp(_filter_valid_by_lock(valid, me), me)
    # 相手の最大優先度はループ前に1回だけ求める（Rust 実装と呼び出し回数を揃える）
    _opp_pri = _opp_max_priority(opp, my_side)
    forms = [opp] + (_opp_mega_forms(my_side, opp_side, opp) if narrow else [])
    best = None; bestd = -1; bestp = -1.0; probs = {}
    for i, mv in valid:
        if not mv.power or mv.category == "status":
            continue
        if get_type_effectiveness(mv.type, opp.type1, opp.type2) == 0:
            continue
        if _KO_COND_ON and _ko_move_fails(me, opp, mv, field):
            continue
        if narrow and (me.status == "freeze" and mv.name_jp not in _THAW_MOVES or _charges_this_turn(me, mv, field)):
            continue
        if not all(_goes_first(me, f, mv.priority, field, opp_max=_opp_pri) for f in forms):
            continue
        # random_roll は正規化値で roll = 0.85 + x*0.15。最低ロールは 0.0（0.85 を渡すと実効0.9775＝
        # ほぼ最高値になり、確定でないKOを確定と誤認する。実測: 介入の15.3%が該当）。
        # 姿変化（バトルスイッチ）と連続技の「必ず当たる回数」込み。単発の calc_damage 直呼びだと
        # ギルガルドはシールド(攻50)のまま・連続技は1発ぶんになり、確定KOを見逃していた
        ko = True; d = None
        for f in forms:
            with estimate_only(me, f):                                       # 見積もりで半減きのみ等を消費しない
                df = _move_damage(me, f, mv, field, 0.0, "min")              # 最低ロールでKO=確定
            if narrow:
                sm = _screen_est(me, opp_side, mv)
                if sm < 1.0:
                    df = math.floor(df * sm)
            ko = ko and df >= f.hp
            d = df if d is None else min(d, df)
        if ko:
            p = _ko_hit_prob(me, opp, mv, field) if _FIX40_ON else 1.0
            probs[id(mv)] = p
            if (p, d) > (bestp, bestd):
                bestp = p; bestd = d; best = (i, mv)
    if best is None:
        return act
    if act and getattr(act, "type", None) == "move" and act.move is best[1]:
        return act                                  # 既に同じ手を選んでいる
    if narrow and act and getattr(act, "type", None) == "move" and probs.get(id(act.move), -1.0) >= bestp:
        return act                                  # 探索の手も確定KOなら探索の手（交代先への打点も見ている）
    # 命中が確実でない技で上書きするのは、選んだ手が命中率の低い確定KO技だったときだけ
    # （10まんボルトで倒せるのに でんじほう に替えない／探索が選んだ別の手を不確実な一撃で上書きしない）
    if _FIX40_ON and bestp < 1.0:
        ap = probs.get(id(act.move)) if (act and getattr(act, "type", None) == "move" and act.move is not None) else None
        if ap is None or ap >= bestp:
            return act
    return Action(type="move", move=best[1], move_idx=best[0],
                  do_mega=bool(act and getattr(act, "do_mega", False)))


# 崩し（壁対策）用の積み技
SETUP_MOVES = {
    "つるぎのまい", "りゅうのまい", "ちょうのまい", "めいそう", "わるだくみ",
    "からをやぶる", "てっぺき", "ビルドアップ", "ロックカット", "こうそくいどう", "ギアチェンジ",
    "せいちょう", "とぐろをまく", "コットンガード", "はらだいこ",
}


def _poison_immune(opp: BattlePokemon) -> bool:
    """どくどくが無効/逆効果か（はがね・どくタイプ、めんえき等、ポイズンヒール）。"""
    if "どく" in (opp.type1, opp.type2) or "はがね" in (opp.type1, opp.type2):
        return True
    return opp.ability in ("めんえき", "きよめのしお", "マジックガード", "ポイズンヒール")


def _wall_break_action(me: BattlePokemon, opp: BattlePokemon, valid,
                       field: BattleField, do_mega: bool) -> Optional[Action]:
    """相手を有効打で崩せない（壁）時の崩し手段。どくどく＞ちょうはつ＞安全な積み。"""
    bounces = (opp.ability == "マジックミラー")  # 変化技を跳ね返す
    # 1. どくどく：受けをじわじわ枯らす（最有力）
    for i, mv in valid:
        if (mv.name_jp == "どくどく" and opp.status is None
                and not _poison_immune(opp) and not bounces):
            return Action(type="move", move=mv, move_idx=i)
    # 2. ちょうはつ：回復/積み/設置などの変化技を封じる
    opp_has_utility = any(m and m.category == "status" for m in opp.moves)
    if opp_has_utility and not bounces:
        for i, mv in valid:
            if mv.name_jp == "ちょうはつ" and opp.taunt_count == 0:
                return Action(type="move", move=mv, move_idx=i)
    # 3. 積み：相手の打点が低く安全なら起点化
    opp_best = max((expected_damage(opp, me, m, field) for m in opp.moves if m and m.power),
                   default=0.0)
    my_stages = (me.stage_attack + me.stage_sp_attack + me.stage_speed
                 + me.stage_defense + me.stage_sp_defense)
    if opp_best < me.hp * 0.4 and my_stages < 6:
        for i, mv in valid:
            if mv.name_jp in SETUP_MOVES:
                return Action(type="move", move=mv, move_idx=i, do_mega=do_mega)
    return None


def should_mega_evolve(me: BattlePokemon, opp: BattlePokemon,
                       field: BattleField) -> bool:
    """メガ進化すべきかを判断する。

    メガ進化はターンを消費せず、種族値・特性・タイプが基本的に強化されるため、
    石を持っているなら原則として即メガが最善（熟練プレイヤーの定石）。
    例外的な「メガしない方が良い」局面は探索側(SearchAI)が独立に判断する。
    """
    if me.mega_data is None or me.mega_evolved:
        return False
    return True


def _forced_charging_action(me: BattlePokemon) -> Optional[Action]:
    """溜め中の場合、同じ技を強制継続するActionを返す。反動ターンは反動の技（交代も選べない）"""
    fr = forced_recharge_action(me)
    if fr is not None:
        return fr
    if not me.charging_move:
        return None
    for i, mv in enumerate(me.moves):
        if mv and mv.name_jp == me.charging_move:
            return Action(type="move", move=mv, move_idx=i, do_mega=False)
    me.charging_move = None
    return None


def _filter_valid_by_lock(valid: list, me: BattlePokemon) -> list:
    """こだわり縛り・アンコール・あばれ状態・のろわれボディ・ちょうはつ・いちゃもんによる技制限を適用"""
    if me.disabled_move:
        valid = [(i, mv) for i, mv in valid if mv.name_jp != me.disabled_move]
    # ちょうはつ中は変化技を選べない・いちゃもん中は直前の技を選べない（A05・A06。全部選べなければわるあがき）
    _restricted = False
    if me.taunt_count > 0 or (me.item == "とつげきチョッキ" and me.ability != "ぶきよう"):
        valid = [(i, mv) for i, mv in valid if mv.category != "status"]
        _restricted = True
    if me.torment and me.last_used_move:
        valid = [(i, mv) for i, mv in valid if mv.name_jp != me.last_used_move]
        _restricted = True
    # アンコールの技のPPが尽きていれば縛りは無い（A04）・こだわりアイテムを失ったら縛りは無い（A23）
    _enc = me.locked_move if (me.encore_count > 0 or me.lock_count > 0) else None
    if _enc and me.encore_count > 0 and not any(
            mv is not None and mv.name_jp == _enc and i < len(me.pp) and me.pp[i] > 0 for i, mv in enumerate(me.moves)):
        _enc = None
    lock = (
        (me.choice_locked_move if is_choice_item(me.item) else None)
        or _enc
    )
    if lock:
        # 縛られた技が使えない（かなしばり等）ときは、他の技は選べずわるあがきになる（実機仕様）。
        # 以前は他の技へ逃がしており、こだわり中に技を撃ち分けられていた
        locked = [(i, mv) for i, mv in valid if mv.name_jp == lock]
        if locked or any(mv is not None and mv.name_jp == lock for mv in me.moves):
            return locked
        return valid
    if _restricted:
        return valid
    return valid if valid else [(i, mv) for i, mv in enumerate(me.moves) if mv]


def _filter_by_pp(valid: list, me: BattlePokemon) -> list:
    """PP>0の技のみ返す。全PP切れならわるあがき用に空リストを返す"""
    pp_valid = [(i, mv) for i, mv in valid if i < len(me.pp) and me.pp[i] > 0]
    return pp_valid


_STRUGGLE_MOVE = None

def _get_struggle():
    global _STRUGGLE_MOVE
    if _STRUGGLE_MOVE is None:
        from .data import MoveData
        # タイプなし（相性・タイプ一致・スキン系の対象外＝ゴーストにも当たる）・必中（第5世代以降の実機仕様）。
        # 以前はノーマル/命中100で、PP切れのポケモンがゴーストに「効かない」を繰り返し延々と居座っていた
        _STRUGGLE_MOVE = MoveData(
            name_jp="わるあがき", name_en="Struggle",
            type="", category="physical",
            power=50, accuracy=None, priority=0, pp=1, effect_id=None,
        )
    return _STRUGGLE_MOVE


class GreedyAI:
    """ばつぐん技優先、なければダメージ期待値最大の技を選ぶ。交代は考慮しない。"""

    def __call__(self, my_side: BattleSide, opp_side: BattleSide,
                 field: BattleField) -> Action:
        me = my_side.active
        opp = opp_side.active

        if not me.is_alive:
            return Action(type="pass")

        forced = _forced_charging_action(me)
        if forced:
            return forced

        do_mega = should_mega_evolve(me, opp, field) and not my_side.mega_used

        valid = [(i, mv) for i, mv in enumerate(me.moves) if mv is not None]
        if not valid:
            return Action(type="pass")

        valid = _filter_valid_by_lock(valid, me)
        pp_valid = _filter_by_pp(valid, me)
        if not pp_valid:
            return Action(type="move", move=_get_struggle(), move_idx=-1, do_mega=do_mega)
        valid = pp_valid

        supereff = [
            (i, mv) for i, mv in valid
            if mv.category != "status" and mv.power
            and get_type_effectiveness(mv.type, opp.type1, opp.type2) >= 2.0
        ]
        if supereff:
            best_i, best_mv = max(supereff, key=lambda x: expected_damage(me, opp, x[1], field))
            return Action(type="move", move=best_mv, move_idx=best_i, do_mega=do_mega)

        dmg_moves = [(i, mv) for i, mv in valid if mv.category != "status" and mv.power]
        if dmg_moves:
            best_i, best_mv = max(dmg_moves, key=lambda x: expected_damage(me, opp, x[1], field))
            return Action(type="move", move=best_mv, move_idx=best_i, do_mega=do_mega)

        return Action(type="move", move=valid[0][1], move_idx=valid[0][0], do_mega=do_mega)


class RandomAI:
    """使用率に比例した確率で技を選ぶ（実際のプレイヤー分布を近似）"""

    def __call__(self, my_side: BattleSide, opp_side: BattleSide,
                 field: BattleField) -> Action:
        me = my_side.active
        opp = opp_side.active
        if not me.is_alive:
            return Action(type="pass")

        forced = _forced_charging_action(me)
        if forced:
            return forced

        do_mega = should_mega_evolve(me, opp, field) and not my_side.mega_used

        valid = [(i, mv) for i, mv in enumerate(me.moves) if mv is not None]
        if not valid:
            return Action(type="pass")

        valid = _filter_valid_by_lock(valid, me)
        pp_valid = _filter_by_pp(valid, me)
        if not pp_valid:
            return Action(type="move", move=_get_struggle(), move_idx=-1, do_mega=do_mega)
        valid = pp_valid

        idx, move = random.choice(valid)
        return Action(type="move", move=move, move_idx=idx, do_mega=do_mega)


class HeuristicAI:
    """
    ばつぐん技優先 + タイプ相性ベースの交代判断。
    alpha は後方互換のため残すが使用しない。
    """

    def __init__(self, alpha: float = 0.7, enable_tactics: bool = True,
                 finish_priority: Optional[bool] = None, wall_break: Optional[bool] = None):
        self.alpha = alpha
        self.enable_tactics = enable_tactics  # 数ターン戦略(ねがいごと/バトン等)の総合フラグ
        # 詰め(先制仕留め)・崩し(wall認識)を個別制御。未指定は enable_tactics に従う
        self.finish_priority = enable_tactics if finish_priority is None else finish_priority
        self.wall_break = enable_tactics if wall_break is None else wall_break

    def __call__(self, my_side: BattleSide, opp_side: BattleSide,
                 field: BattleField) -> Action:
        me = my_side.active
        opp = opp_side.active
        if not me.is_alive:
            return Action(type="pass")

        forced = _forced_charging_action(me)
        if forced:
            return forced

        do_mega = should_mega_evolve(me, opp, field) and not my_side.mega_used

        valid = [(i, mv) for i, mv in enumerate(me.moves) if mv is not None]
        if not valid:
            return Action(type="pass")

        valid = _filter_valid_by_lock(valid, me)
        pp_valid = _filter_by_pp(valid, me)
        if not pp_valid:
            return Action(type="move", move=_get_struggle(), move_idx=-1, do_mega=do_mega)
        valid = pp_valid

        # 交代判断（相性が悪いなら交代。かげふみ等で交代不可なら不可）
        from .battle import is_trapped
        switch_idx = None if is_trapped(me, opp) else _best_switch_target(my_side, opp_side, field)
        if switch_idx is not None:
            return Action(type="switch", switch_to=switch_idx)

        # ── 数ターン戦略（居座る時のコンボ）: ねがいごと→まもる / バトン構築 ──
        if self.enable_tactics:
            mv_names = {mv.name_jp for _, mv in valid}
            can_ko_now = any(_can_ko(me, opp, mv, field)
                             for _, mv in valid if mv.power and mv.category != "status")
            opp_best = max((expected_damage(opp, me, m, field)
                            for m in opp.moves if m and m.power), default=0.0)
            # 直前にねがいごと発動済み → まもるで安全に回復を受ける（初回まもるは必ず成功）
            if (my_side.wish_count > 0 and "まもる" in mv_names
                    and me.protect_consecutive == 0 and not can_ko_now):
                for i, mv in valid:
                    if mv.name_jp == "まもる":
                        return Action(type="move", move=mv, move_idx=i)
            # HP減＋ねがいごと未発動かつ今KOされない → ねがいごと（疑似回復の起点）
            if (my_side.wish_count == 0 and me.hp < me.max_hp * 0.6 and "ねがいごと" in mv_names
                    and not can_ko_now and opp_best < me.hp):
                for i, mv in valid:
                    if mv.name_jp == "ねがいごと":
                        return Action(type="move", move=mv, move_idx=i)
            # バトン構築: 積み技/かそくで能力上昇、十分積んだ/危険なら エースへバトンタッチ
            if "バトンタッチ" in mv_names and not can_ko_now:
                bench = any(p.is_alive for j, p in enumerate(my_side.party) if j != my_side.active_idx)
                if bench:
                    boosts = max(0, me.stage_attack) + max(0, me.stage_sp_attack) + max(0, me.stage_speed)
                    setup_here = [(i, mv) for i, mv in valid if mv.name_jp in SETUP_MOVES]
                    if boosts >= 2 or opp_best >= me.hp * 0.5:
                        for i, mv in valid:
                            if mv.name_jp == "バトンタッチ":
                                return Action(type="move", move=mv, move_idx=i)
                    if opp_best < me.hp * 0.45 and boosts < 4 and setup_here:
                        i, mv = setup_here[0]
                        return Action(type="move", move=mv, move_idx=i, do_mega=do_mega)
                    if (opp_best < me.hp * 0.45 and me.ability == "かそく"
                            and me.stage_speed < 3 and me.protect_consecutive == 0
                            and "まもる" in mv_names):
                        for i, mv in valid:
                            if mv.name_jp == "まもる":
                                return Action(type="move", move=mv, move_idx=i)

        # ── 先制技 KO 判定 ────────────────────────────────────────────
        # 条件A: 後攻になる通常行動 → 相手にKOされる → 先制技でKOできる
        my_spd = _effective_speed(me, field)
        opp_spd = _effective_speed(opp, field)
        i_go_second = (my_spd < opp_spd) if not field.trick_room else (my_spd > opp_spd)
        opp_normal_ko = any(
            _can_ko(opp, me, mv, field)
            for mv in opp.moves if mv and mv.power and mv.category != "status"
        )
        if i_go_second and opp_normal_ko:
            act = _priority_ko_action(me, opp, valid, field, do_mega)
            if act:
                return act

        # 条件B: 相手の先制技でKOされそう → 自分の先制技で返す
        if _opp_priority_threatens(me, opp, field):
            act = _priority_ko_action(me, opp, valid, field, do_mega)
            if act:
                return act

        # 条件C（詰め）: 先制技で確実に仕留められるなら相手に行動させず倒す
        if self.finish_priority:
            act = _priority_ko_action(me, opp, valid, field, do_mega)
            if act:
                return act

        # ── 通常の技選択 ─────────────────────────────────────────────

        # 設置技の価値評価
        hazard_candidates = [
            (i, mv) for i, mv in valid
            if mv.category == "status" and mv.name_jp in HAZARD_MOVES
        ]
        dmg_moves = [(i, mv) for i, mv in valid if mv.category != "status" and mv.power]
        if hazard_candidates:
            # このターンに相手をKOできるかチェック
            can_ko_now = any(_can_ko(me, opp, mv, field) for _, mv in dmg_moves)
            # KOできない場合 → 価値がある設置技を最優先
            if not can_ko_now:
                best_hazard = max(
                    hazard_candidates,
                    key=lambda x: _hazard_value(x[1].name_jp, my_side, opp_side, field)
                )
                if _hazard_value(best_hazard[1].name_jp, my_side, opp_side, field) > 0:
                    return Action(type="move", move=best_hazard[1], move_idx=best_hazard[0], do_mega=False)
            else:
                # KOできる → 設置技の価値がダメ期待値より明確に高い場合のみ
                best_dmg = max(
                    (expected_damage(me, opp, mv, field) for _, mv in dmg_moves),
                    default=0.0
                )
                for i, mv in hazard_candidates:
                    if _hazard_value(mv.name_jp, my_side, opp_side, field) > best_dmg * 1.5:
                        return Action(type="move", move=mv, move_idx=i, do_mega=False)

        # ── 壁認識: 有効打で崩せない（3発でも落とせない）なら崩し手段へ ──
        best_dmg = max((expected_damage(me, opp, mv, field) for _, mv in dmg_moves), default=0.0)
        if self.wall_break and best_dmg * 3 < opp.hp:
            wact = _wall_break_action(me, opp, valid, field, do_mega)
            if wact:
                return wact

        # ばつぐん技（ダメージ技）があれば最優先
        supereff = [
            (i, mv) for i, mv in dmg_moves
            if get_type_effectiveness(mv.type, opp.type1, opp.type2) >= 2.0
        ]
        if supereff:
            best_i, best_mv = max(supereff, key=lambda x: expected_damage(me, opp, x[1], field))
            return Action(type="move", move=best_mv, move_idx=best_i, do_mega=do_mega)

        # ダメージ技から期待値最大を選択
        if dmg_moves:
            best_i, best_mv = max(dmg_moves, key=lambda x: expected_damage(me, opp, x[1], field))
            return Action(type="move", move=best_mv, move_idx=best_i, do_mega=do_mega)

        # 変化技のみの場合はそのまま使う
        return Action(type="move", move=valid[0][1], move_idx=valid[0][0], do_mega=do_mega)


# デフォルトAI
DEFAULT_AI = HeuristicAI(alpha=0.7)


def _temp_sample_indices(scores: List[float], n: int, temperature: float, rng) -> List[int]:
    """スコアを標準化し softmax(z/T) で n 個を非復元サンプリング（温度付き選出）。"""
    m = sum(scores) / len(scores)
    sd = (sum((s - m) ** 2 for s in scores) / len(scores)) ** 0.5 or 1.0
    z = [(s - m) / sd for s in scores]
    pool = list(range(len(scores))); chosen = []
    for _ in range(min(n, len(pool))):
        ws = [math.exp(z[i] / max(1e-6, temperature)) for i in pool]
        tot = sum(ws); r = rng.random() * tot
        for k, i in enumerate(pool):
            r -= ws[k]
            if r <= 0:
                chosen.append(pool.pop(k)); break
        else:
            chosen.append(pool.pop())
    return chosen


def _state_snapshot(pokes):
    """副作用の巻き戻し用に、各個体の属性辞書を浅くコピーして保存する。"""
    return [(p, dict(p.__dict__)) for p in pokes if p is not None]


def _state_restore(snap):
    """_state_snapshot の状態へ完全に戻す（途中で増えた属性も落とすため clear してから復元）。"""
    for p, d in snap:
        p.__dict__.clear()
        p.__dict__.update(d)


def select_party(party6: List[BattlePokemon], opp6: List[BattlePokemon],
                 loader: DataLoader, n: int = 3,
                 temperature: float = 0.0, rng=None) -> List[BattlePokemon]:
    """
    6匹から3匹選出するAI。
    - 各相手に対する最善技ダメージ期待値の合計でベーススコアを計算
    - 設置技持ちにはゲーム価値ボーナス（相手6匹×将来の交代数を想定）
    - タイプ重複ペナルティ
    - 選出後、リード（先頭）は設置技持ち or 多数相手に有利なポケモンを優先
    temperature>0 で選出をスコアの softmax から確率的にサンプル（多様性付与）。0で従来の決定的選出。

    ★呼び出し側のポケモンを壊さないこと。採点は expected_damage→calc_damage を通るため、
      半減きのみの消費（defender.item=None）・かるわざ（stage_speed+2）・溜め解除といった
      副作用が「渡された個体そのもの」に残る。呼び出し側が同じオブジェクトで対戦を始めると、
      きのみを失った状態で戦うことになる（実際に _o1_policy._mcts_vs_dist で、選出評価中に
      味方アシレーヌのソクノのみが消え、対戦開始時点で持ち物なしになっていた）。
      採点前の状態を保存し、返す直前に必ず巻き戻す。
    """
    return select_party_multi(party6, opp6, loader, n, [temperature], rng)[0]


def select_party_multi(party6: List[BattlePokemon], opp6: List[BattlePokemon],
                       loader: DataLoader, n: int = 3, temperatures=(0.0,), rng=None) -> List[List[BattlePokemon]]:
    """select_party を温度の列の順に続けて呼んだのと同じ結果（乱数の消費も同じ）を、採点1回で返す。
    採点（各個体のスコア）は温度に依らず、select_party は毎回呼び出し前の状態に巻き戻すので、1回の採点を使い回せる。
    学習選出の相手の仮定（温度0＋温度1×2）で使う。"""
    _snap = _state_snapshot(list(party6) + list(opp6))
    try:
        return _select_party_inner(party6, opp6, loader, n, list(temperatures), rng)
    finally:
        _state_restore(_snap)


def _select_party_inner(party6: List[BattlePokemon], opp6: List[BattlePokemon],
                        loader: DataLoader, n: int, temperatures, rng=None) -> List[List[BattlePokemon]]:
    if len(party6) <= n:
        return [_order_by_lead(list(party6), opp6, t, rng or random) for t in temperatures]

    dummy_field = BattleField()

    def _poke_score(poke: BattlePokemon, as_mega: bool = False) -> float:
        # 相手6体それぞれとの1v1優劣を合計する。
        # 各対面で「上から確一」「ダメージレースの優劣」「素早さ」を評価し、
        # サブウェポンの抜群（へんげんじざい等のSTABはexpected_damage側で補正）と
        # スカーフ等の素早さ（上から動けるか）を反映する。
        # as_mega=True かつメガ石持ちなら、メガ後の姿（種族値・特性・タイプ）で採点する。
        p = poke
        if as_mega and getattr(poke, "mega_data", None) is not None and not poke.mega_evolved:
            p = copy.deepcopy(poke); p.do_mega_evolve()
        my_hp = max(1.0, p.max_hp)
        my_spd = _effective_speed(p, dummy_field)
        val = 0.0
        for opp in opp6:
            opp_hp = max(1.0, opp.max_hp)
            my_best = _best_expected_damage(p, opp, dummy_field)
            opp_best = _best_expected_damage(opp, p, dummy_field)
            faster = my_spd >= _effective_speed(opp, dummy_field)
            my_ko = my_best >= opp_hp
            opp_ko = opp_best >= my_hp
            if my_ko and faster:
                mv = 2.0                       # 上から確一＝最良の対面
            elif my_ko and not opp_ko:
                mv = 1.3                       # 確一を持ち、相手の一撃は耐える
            elif opp_ko and not faster and not my_ko:
                mv = -1.5                       # 上から一撃で落とされる不利対面
            else:
                mr = min(my_best / opp_hp, 1.5)
                orr = min(opp_best / my_hp, 1.5)
                mv = (mr - orr) + (0.3 if faster else -0.3)  # ダメージレース＋先制の優劣
            val += mv
        # 設置技ボーナス（後続の起点作り価値）
        if any(mv and mv.name_jp in HAZARD_MOVES and mv.category == "status"
               for mv in p.moves):
            val += 2.0
        return val

    # メガは1試合1体のみ進化可。メガ石持ちのうち最も得な1体だけメガ後で評価し、
    # 2体目以降のメガ石持ちには減点を与える（メガできない＝素の姿で戦う前提のコスト）。
    # 2メガ選出は相手次第でどちらをメガするか選べる柔軟性が強いので、減点は控えめにする。
    # env MEGA_PENALTY で調整可（既定50。検証では下げても2メガ選出はほぼ増えず勝率も改善せず＝元値維持）。
    MEGA_PENALTY = float(os.environ.get("MEGA_PENALTY", "50"))
    _mega_caps = [mp for mp in party6
                  if getattr(mp, "mega_data", None) is not None and not mp.mega_evolved]
    _mbest = max(_mega_caps, key=lambda mp: _poke_score(mp, as_mega=True)) if _mega_caps else None

    def _eff_score(poke: BattlePokemon) -> float:
        is_cap = getattr(poke, "mega_data", None) is not None and not poke.mega_evolved
        if poke is _mbest:
            return _poke_score(poke, as_mega=True)                       # メガする1体＝メガ後評価
        if is_cap:
            return _poke_score(poke, as_mega=False) - MEGA_PENALTY       # 2体目以降のメガ石持ち
        return _poke_score(poke, as_mega=False)                          # 非メガ＝素評価

    scores = [_eff_score(p) for p in party6]
    return [_choose_by_scores(party6, opp6, scores, n, t, rng) for t in temperatures]


def _choose_by_scores(party6, opp6, scores, n, temperature, rng):
    if temperature and temperature > 0:   # 温度付きサンプリング選出
        idx = _temp_sample_indices(scores, n, temperature, rng or random)
        return _order_by_lead([party6[i] for i in idx], opp6, temperature, rng or random)

    indexed = sorted(enumerate(party6), key=lambda x: scores[x[0]], reverse=True)

    selected: List[BattlePokemon] = []
    seen_type_pairs: List[tuple] = []
    for _, poke in indexed:
        if len(selected) >= n:
            break
        tp = (poke.type1, poke.type2)
        if seen_type_pairs.count(tp) >= 2:
            continue
        selected.append(poke)
        seen_type_pairs.append(tp)

    for _, poke in indexed:
        if len(selected) >= n:
            break
        if poke not in selected:
            selected.append(poke)

    return _order_by_lead(selected[:n], opp6)


def _order_by_lead(party: List[BattlePokemon], opp6: List[BattlePokemon],
                   temperature: float = 0.0, rng=None) -> List[BattlePokemon]:
    """
    選出済みパーティの中からリード（先頭）を選んで並び替える。
    評価: 設置技（起点作り）＋相手の多数にばつぐんを出せるか。
    temperature>0 なら lead スコアの softmax から確率的にサンプル（リードを多様化）。
    """
    if not party or len(party) == 1:
        return party

    def _lead_score(poke: BattlePokemon) -> float:
        has_hazard = any(
            mv and mv.name_jp in HAZARD_MOVES and mv.category == "status"
            for mv in poke.moves
        )
        se_count = sum(
            1 for opp in opp6
            if any(
                get_type_effectiveness(mv.type, opp.type1, opp.type2) >= 2.0
                for mv in poke.moves
                if mv and mv.category != "status" and mv.power
            )
        )
        # 設置技は起点作りとして優位だが、温度で他のリードにもばらけるよう緩めの重み。
        return (2.0 if has_hazard else 0.0) + se_count

    scores = [_lead_score(p) for p in party]
    if temperature and temperature > 0:
        r = rng or random
        m = sum(scores) / len(scores)
        sd = (sum((s - m) ** 2 for s in scores) / len(scores)) ** 0.5 or 1.0
        ws = [math.exp(((s - m) / sd) / max(1e-6, temperature)) for s in scores]
        tot = sum(ws); pick = r.random() * tot; lead_i = len(ws) - 1
        acc = 0.0
        for i, w in enumerate(ws):
            acc += w
            if pick <= acc:
                lead_i = i
                break
    else:
        lead_i = max(range(len(party)), key=lambda i: scores[i])

    if lead_i != 0:
        party[0], party[lead_i] = party[lead_i], party[0]
    return party
