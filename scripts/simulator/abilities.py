"""
特性効果の定義
各タイミング別に関数を提供:
  entry_ability(poke, opponent, field)        場に出た時
  on_physical_hit(attacker, defender, move)   物理技で被弾時
  on_ko(attacker, field)                      相手を倒した時
  end_of_turn_ability(poke, field)            ターン終了時
  on_switch_out(poke)                         交代で引っ込む時
  on_stat_drop(poke, stat)                    能力が下げられた時
"""
import math
import random
from typing import Optional, TYPE_CHECKING
from .damage import is_contact_move, effective_weather
from .pokemon import subj_line

if TYPE_CHECKING:
    from .pokemon import BattlePokemon
    from .battle import BattleField


# ── てんきや/ぎたい：天候・フィールドでタイプが変わる ──────────────────────────


# さまようたましい で入れ替えられない特性（第9世代の実機の不可リスト）。どちらかがこれなら入れ替えは起きない。
WANDERING_SPIRIT_FAIL = frozenset(("ばけのかわ", "バトルスイッチ", "アイスフェイス", "きずなへんげ", "ぜったいねむり", "うのミサイル", "はらぺこスイッチ", "イリュージョン", "マルチタイプ", "かがくへんかガス", "スワームチェンジ", "ARシステム", "ぎょぐん", "リミットシールド", "ダルマモード", "マイティチェンジ", "ふしぎなまもり", "じんばいったい", "しれいとう"))

def _apply_forme_type(poke: "BattlePokemon", field: "BattleField", logs: list) -> None:
    ab = poke.ability
    new_t = None
    if ab == "てんきや":
        new_t = {"sunny": "ほのお", "rain": "みず", "hail": "こおり"}.get(effective_weather(field, poke), poke.base_type1)
    elif ab == "ぎたい":
        if getattr(field, "electric_terrain", False):  new_t = "でんき"
        elif getattr(field, "grassy_terrain", False):  new_t = "くさ"
        elif getattr(field, "psychic_terrain", False): new_t = "エスパー"
        elif getattr(field, "misty_terrain", False):   new_t = "フェアリー"
        else: new_t = poke.base_type1
    if new_t is not None and (poke.type1 != new_t or poke.type2 is not None):
        poke.type1 = new_t
        poke.type2 = None
        logs.append(f"{poke.name} の {ab}！ {new_t} タイプになった！")


# ── 場に出た時 ──────────────────────────────────────────────────────────────

def entry_ability(poke: "BattlePokemon", opponent: "BattlePokemon",
                  field: "BattleField", mega: bool = False) -> list[str]:
    """mega=True はメガシンカで特性が変わった時の呼び出し（とくじょう は場に出た時だけ。REQUIREMENTS M-D）"""
    logs = []
    ab = poke.ability

    # 天候系
    WEATHER_MAP = {
        "すなおこし": "sandstorm", "ひでり": "sunny",
        "あめふらし": "rain",      "ゆきふらし": "hail",
    }
    WEATHER_ROCK = {"sandstorm": "さらさらいわ", "sunny": "あついいわ", "rain": "しめったいわ", "hail": "つめたいいわ"}
    if ab in WEATHER_MAP and field.weather != WEATHER_MAP[ab]:
        field.weather = WEATHER_MAP[ab]
        field.weather_count = 8 if poke.item == WEATHER_ROCK[WEATHER_MAP[ab]] else 5
        logs.append(f"{poke.name} の {ab}！")

    # メイカー系：登場時にフィールドを展開
    TERRAIN_MAKERS = {
        "エレキメイカー": ("electric_terrain", "足元に電気が流れた"),
        "グラスメイカー": ("grassy_terrain", "足元に草が生い茂った"),
        "サイコメイカー": ("psychic_terrain", "足元が不思議な感じになった"),
    }
    if ab in TERRAIN_MAKERS and not getattr(field, TERRAIN_MAKERS[ab][0], False):
        from .items import terrain_turns, try_terrain_seed, set_terrain
        _attr, _msg = TERRAIN_MAKERS[ab]
        set_terrain(field, _attr, terrain_turns(poke.item))
        logs.append(f"{poke.name} の {ab}！ {_msg}！")
        for _sp in (poke, opponent):
            try_terrain_seed(_sp, field, logs)   # 設置時は両者のシードが発動する

    # 相手が倒れていて場が空のとき（倒れた個体の交代はターン終了時）は、相手に向く登場時の特性は何もしない（Showdown の adjacentFoes。rule_audit_1020 C01）
    _foe = bool(getattr(opponent, "is_alive", False))
    # いかく
    if ab == "いかく" and _foe:
        _intim_atk0 = opponent.stage_attack
        _intim_applied = False
        if opponent.ability == "ばんけん":
            opponent.stage_attack = min(6, opponent.stage_attack + 1)
            logs.append(f"{poke.name} の いかく！ しかし {opponent.name} の ばんけん で攻撃が上がった！")
        elif opponent.ability == "びびり":
            opponent.stage_speed = min(6, opponent.stage_speed + 1)
            logs.append(f"{poke.name} の いかく！ {opponent.name} の びびり で素早さが上がった！")
        elif opponent.ability == "ミラーアーマー":
            logs.append(f"{poke.name} の いかく！ {opponent.name} の ミラーアーマー で跳ね返した！")
            reflect_stat_drop(poke, "stage_attack", -1, logs)
        elif opponent.ability in ("クリアボディ", "しろいけむり", "かがくへんかガス", "かいりきバサミ",
                                "マイペース", "どんかん", "きもったま", "せいしんりょく"):
            logs.append(f"{poke.name} の いかく は {opponent.name} に効かなかった！")
        elif opponent.ability == "あまのじゃく":
            # 対象自身への能力変化なので逆転（攻撃が上がる）
            opponent.stage_attack = min(6, opponent.stage_attack + 1)
            logs.append(f"{poke.name} の いかく！ しかし {opponent.name} の あまのじゃく で攻撃が上がった！")
        else:
            _intim_applied = True
            _before = opponent.stage_attack
            opponent.stage_attack = max(-6, opponent.stage_attack - 1)
            logs.append(f"{poke.name} の いかく！ {opponent.name} の攻撃が下がった！")
            # まけんき・かちき: いかくで下げられても発動する（実際に下がったときだけ。abilities.rs と同じ）
            if opponent.stage_attack < _before:
                on_stat_lowered(opponent, logs)
        # ビビリだま: いかくを受けたら素早さ+1（特性で防いでも発動。攻撃が既に-6で下がらない時・素早さ+6の時は発動しない。Showdown Adrenaline Orb）
        if opponent.item == "ビビリだま" and opponent.ability != "ぶきよう" and opponent.stage_speed < 6 \
                and not (_intim_applied and _intim_atk0 <= -6):
            opponent.stage_speed = min(6, opponent.stage_speed + 1)
            opponent.item = None
            logs.append(f"{opponent.name} の ビビリだま！ 素早さが上がった！")
            from .items import on_item_consumed
            on_item_consumed(opponent, logs)

    # ダウンロード（ランク補正込みの防御 < 特防 なら攻撃+1、それ以外＝同値も含めて特攻+1。Showdown Download）
    if ab == "ダウンロード" and _foe:
        if opponent.get_effective_stat("defense") < opponent.get_effective_stat("sp_defense"):
            poke.stage_attack = min(6, poke.stage_attack + 1)
            logs.append(f"{poke.name} の ダウンロード：攻撃が上がった！")
        else:
            poke.stage_sp_attack = min(6, poke.stage_sp_attack + 1)
            logs.append(f"{poke.name} の ダウンロード：特攻が上がった！")

    # とくじょう（メガシャリタツ）: 場に出るたびに特攻+1。メガシンカで特性が変わった時には発動しない
    if ab == "とくじょう" and not mega:
        poke.stage_sp_attack = min(6, poke.stage_sp_attack + 1)
        logs.append(f"{poke.name} の とくじょう！ 特攻が上がった！")

    # スロースタート: 場に出てから5ターンの間 攻撃・素早さが半分（ターン終了時に残りを減らす）
    if ab == "スロースタート" and not mega:
        poke._slow_start = 5  # type: ignore
        logs.append(f"{poke.name} は 調子が 上がらない！")

    # てんきや/ぎたい（登場時に天候・フィールドでタイプ変化）
    if ab in ("てんきや", "ぎたい"):
        _apply_forme_type(poke, field, logs)

    # トレース（登場時に相手の特性をコピー）
    if ab == "トレース" and _foe:
        _UNCOPYABLE = {"トレース", "かわりもの", "イリュージョン", "ばけのかわ", "かがくへんかガス"}
        if opponent.ability and opponent.ability not in _UNCOPYABLE:
            poke.ability = opponent.ability  # type: ignore
            logs.append(f"{poke.name} は トレース！ {opponent.name} の {opponent.ability} になった！")

    # かんろなミツ（登場時に相手の回避率-1。1戦闘1回）
    if ab == "かんろなミツ" and _foe and not getattr(poke, "_honey_used", False):
        poke._honey_used = True  # type: ignore
        if opponent.ability not in ("クリアボディ", "しろいけむり", "かいりきバサミ"):
            opponent.stage_evasion = max(-6, opponent.stage_evasion - 1)
            logs.append(f"{poke.name} の かんろなミツ！ {opponent.name} の回避率が下がった！")

    # かわりもの（登場時に目の前の相手に変身。HP以外コピー、PP5、ランクもコピー）
    if ab == "かわりもの" and _foe and not getattr(poke, "_transformed", False):
        poke._transform_backup = {  # type: ignore
            "attack": poke.attack, "defense": poke.defense, "sp_attack": poke.sp_attack,
            "sp_defense": poke.sp_defense, "speed": poke.speed, "ability": poke.ability,
            "moves": list(poke.moves), "pp": list(poke.pp),
        }
        poke.attack, poke.defense = opponent.attack, opponent.defense
        poke.sp_attack, poke.sp_defense = opponent.sp_attack, opponent.sp_defense
        poke.speed = opponent.speed
        poke.ability = opponent.ability
        poke.type1, poke.type2 = opponent.type1, opponent.type2
        poke.moves = list(opponent.moves)
        poke.pp = [min(5, m.pp if m else 5) for m in opponent.moves]
        for _s in ("stage_attack", "stage_defense", "stage_sp_attack", "stage_sp_defense",
                   "stage_speed", "stage_accuracy", "stage_evasion"):
            setattr(poke, _s, getattr(opponent, _s, 0))
        poke._transformed = True  # type: ignore
        logs.append(f"{poke.name} は かわりもの！ {opponent.name} に変身した！")

    return logs


_SYNC_JP = {"poison": "どく", "badpoison": "もうどく", "paralysis": "まひ", "burn": "やけど"}


def synchronize(holder: "BattlePokemon", source: "BattlePokemon", status: str, logs: list, field=None) -> None:
    if holder.ability != "シンクロ" or source is None or source is holder or status not in _SYNC_JP:
        return
    if source.is_alive and source.apply_status(status, field=field):
        logs.append(subj_line(holder, f"{holder.name} の シンクロ！ {source.name} も {_SYNC_JP[status]} になった！"))
        from .items import try_cure_berry
        try_cure_berry(source, logs)


# ── 技で被弾した後 ──────────────────────────────────────────────────────────

def _cure_now(p, logs) -> None:
    """接触の特性で状態異常になったら ラムのみ 等はすぐ発動する（Showdown の Lum onAfterSetStatus。C42）"""
    from .items import try_cure_berry
    try_cure_berry(p, logs)


def on_after_hit(attacker: "BattlePokemon", defender: "BattlePokemon",
                 move, logs: list, field=None, hp_before=None) -> None:
    """物理・特殊を問わず被弾後の特性効果。持ち主（防御側）が倒れても、接触で攻撃側に起きる反応
    （せいでんき・ほうし・ほのおのからだ・どくのトゲ・ぬめぬめ 等）は起きる（Showdown の DamagingHit。C23）。
    hp_before: この一撃の前のHP（ぎゃくじょう の判定）"""
    ab = defender.ability
    alive = defender.is_alive

    # くだけるよろい
    if alive and ab == "くだけるよろい" and move.category == "physical":
        defender.stage_defense = max(-6, defender.stage_defense - 1)
        defender.stage_speed   = min(6, defender.stage_speed + 2)
        logs.append(f"{defender.name} の くだけるよろい！ 防御↓ 素早さ↑↑")

    # せいでんき (接触技 → 30%麻痺)
    if ab == "せいでんき" and is_contact_move(move) and attacker.ability != "えんかく":
        if random.random() < 0.30:
            ok = attacker.apply_status("paralysis", field=field)
            if ok:
                logs.append(f"{defender.name} の せいでんき！ {attacker.name} が まひ した！")
                synchronize(attacker, defender, "paralysis", logs, field)
                _cure_now(attacker, logs)

    # ほうし (接触技 → ねむり11%・まひ10%・どく9%。くさタイプ・ぼうじん・ぼうじんゴーグル持ちには発動しない)
    if ab == "ほうし" and is_contact_move(move) and attacker.ability not in ("えんかく", "ぼうじん") \
            and "くさ" not in (attacker.type1, attacker.type2) and attacker.item != "ぼうじんゴーグル":
        _r = random.random()
        st = "sleep" if _r < 0.11 else "paralysis" if _r < 0.21 else "poison" if _r < 0.30 else None
        if st is not None:
            from .pokemon import terrain_blocks_sleep
            ok = not (st == "sleep" and terrain_blocks_sleep(attacker, field)) and attacker.apply_status(st, field=field)
            if ok:
                if st == "sleep":
                    attacker.sleep_count = random.randint(2, 4)
                    attacker._sleep_acts = 0  # type: ignore
                    attacker._sleep_rest = False  # type: ignore
                _jp = {"poison": "どく", "paralysis": "まひ", "sleep": "ねむり"}[st]
                logs.append(subj_line(defender, f"{defender.name} の ほうし！ {attacker.name} は {_jp} になった！"))
                synchronize(attacker, defender, st, logs, field)
                _cure_now(attacker, logs)

    # のろわれボディ → battle.py の _execute_move 内で処理

    # でんきにかえる（被弾 → 次のでんき技の威力2倍、何度でも再充電可）
    if alive and ab == "でんきにかえる":
        defender._electromorphosis_charged = True  # type: ignore
        logs.append(f"{defender.name} の でんきにかえる！ でんき技がチャージされた！")

    # ふうりょく（風技を受けると じゅうでん 状態になる）
    WIND_MOVES = {
        "こごえるかぜ", "ぼうふう", "ふぶき", "ねっぷう", "ふきとばし",
        "おいかぜ", "すなあらし", "はなふぶき", "エアカッター",
    }
    if alive and ab == "ふうりょく" and move.name_jp in WIND_MOVES:
        defender.charged = True
        logs.append(f"{defender.name} の ふうりょく！ じゅうでん状態になった！")

    # ぎゃくじょう（攻撃でHPが半分以下になった時: 攻撃・特攻・素早さ+1、防御・特防-1。Showdown Anger Shell）
    if alive and ab == "ぎゃくじょう" and hp_before is not None \
            and defender.hp <= defender.max_hp // 2 and hp_before > defender.max_hp // 2:
        for _st, _d in (("stage_attack", 1), ("stage_sp_attack", 1), ("stage_speed", 1),
                        ("stage_defense", -1), ("stage_sp_defense", -1)):
            setattr(defender, _st, max(-6, min(6, getattr(defender, _st) + _d)))
        logs.append(f"{defender.name} の ぎゃくじょう！ 攻撃・特攻・素早さが上がり、防御・特防が下がった！")

    # ねばりかわ / ながいしっぽ（接触技 → 攻撃側の素早さ-1。技の後の反応なので かたやぶり では消えない）
    if ab in ("ねばりかわ", "ながいしっぽ") and is_contact_move(move) and attacker.ability != "えんかく":
        attacker.stage_speed = max(-6, attacker.stage_speed - 1)
        logs.append(f"{defender.name} の {ab}！ {attacker.name} の素早さが下がった！")

    # じきゅうりょく（被弾 → 防御+1）
    if alive and ab == "じきゅうりょく":
        defender.stage_defense = min(6, defender.stage_defense + 1)
        logs.append(f"{defender.name} の じきゅうりょく！ 防御が上がった！")

    # えんかく: 攻撃側の技は接触扱いにならない
    _contact = is_contact_move(move) and attacker.ability != "えんかく"

    # せいぎのこころ（あく技を受けると攻撃+1）
    if alive and ab == "せいぎのこころ" and move.type == "あく":
        defender.stage_attack = min(6, defender.stage_attack + 1)
        logs.append(f"{defender.name} の せいぎのこころ！ 攻撃が上がった！")

    # びびり（あく・ゴースト・むし技のダメージで素早さ+1。いかくは entry_ability 側）
    if alive and ab == "びびり" and move.type in ("あく", "ゴースト", "むし"):
        defender.stage_speed = min(6, defender.stage_speed + 1)
        logs.append(f"{defender.name} の びびり！ 素早さが上がった！")

    # ねつこうかん（ほのお技を受けると攻撃+1。やけど免疫は pokemon.apply_status 側）
    if alive and ab == "ねつこうかん" and move.type == "ほのお":
        defender.stage_attack = min(6, defender.stage_attack + 1)
        logs.append(f"{defender.name} の ねつこうかん！ 攻撃が上がった！")

    # みずがため（みず技のダメージを受けると防御+2）
    if alive and ab == "みずがため" and move.type == "みず":
        defender.stage_defense = min(6, defender.stage_defense + 2)
        logs.append(f"{defender.name} の みずがため！ 防御がぐーんと上がった！")

    # へんしょく（受けた技のタイプに自分のタイプが変わる。既にそのタイプを持っていれば変わらない）
    if alive and ab == "へんしょく" and move.category != "status" and move.type \
            and move.type not in (defender.type1, defender.type2):
        defender.type1 = move.type
        defender.type2 = None
        logs.append(f"{defender.name} の へんしょく！ {move.type} タイプになった！")

    # 接触技を受けた時の防御側特性（技の後の反応なので かたやぶり系でも発動する）
    if _contact and attacker.is_alive:
        if ab == "ほのおのからだ" and random.random() < 0.30:
            if attacker.apply_status("burn", field=field):
                logs.append(subj_line(defender, f"{defender.name} の ほのおのからだ！ {attacker.name} は やけど した！"))
                synchronize(attacker, defender, "burn", logs, field)
                _cure_now(attacker, logs)
        if ab == "どくのトゲ" and random.random() < 0.30:
            if attacker.apply_status("poison", field=field):
                logs.append(subj_line(defender, f"{defender.name} の どくのトゲ！ {attacker.name} は どく になった！"))
                synchronize(attacker, defender, "poison", logs, field)
                _cure_now(attacker, logs)
        if ab == "ぬめぬめ":
            attacker.stage_speed = max(-6, attacker.stage_speed - 1)
            logs.append(subj_line(defender, f"{defender.name} の ぬめぬめ！ {attacker.name} の素早さが下がった！"))
        if alive and ab == "ミイラ" and attacker.ability not in ("ミイラ", "かがくへんかガス"):
            attacker.ability = "ミイラ"  # type: ignore
            logs.append(subj_line(defender, f"{defender.name} の ミイラ！ {attacker.name} の特性が ミイラ になった！"))
        elif alive and ab == "さまようたましい" and attacker.ability not in WANDERING_SPIRIT_FAIL \
                and defender.ability not in WANDERING_SPIRIT_FAIL:
            attacker.ability, defender.ability = defender.ability, attacker.ability  # type: ignore
            logs.append(subj_line(defender, f"{defender.name} の さまようたましい！ 特性を入れ替えた！"))

    # どくしゅ（攻撃側：接触技を当てると30%でどく）
    if attacker.ability == "どくしゅ" and _contact and defender.is_alive and random.random() < 0.30:
        if defender.apply_status("poison", field=field):
            logs.append(subj_line(attacker, f"{attacker.name} の どくしゅ！ {defender.name} は どく になった！"))
            synchronize(defender, attacker, "poison", logs, field)

    # あくしゅう（攻撃側：ダメージを与えた技で10%ひるみ）
    if attacker.ability == "あくしゅう" and defender.is_alive and move.category != "status" and random.random() < 0.10:
        defender.flinched = True
        logs.append(f"{attacker.name} の あくしゅう！ {defender.name} はひるんだ！")

    # おうじゃのしるし（アイテム：ダメージを与えた技で10%ひるみ）
    if attacker.item == "おうじゃのしるし" and defender.is_alive and move.category != "status" \
            and defender.ability not in ("せいしんりょく", "どんかん") and random.random() < 0.10:
        defender.flinched = True
        logs.append(f"{attacker.name} の おうじゃのしるし！ {defender.name} はひるんだ！")



# ── さめはだ/てつのとげ（防御側が倒れても発動）──────────────────────────────────

def _rough_skin_recoil(attacker: "BattlePokemon", defender: "BattlePokemon",
                       move, logs: list, field=None) -> None:
    ab = defender.ability
    _enkaku = attacker.ability == "えんかく"
    _mg = attacker.ability == "マジックガード"
    if ab in ("さめはだ", "てつのとげ") and is_contact_move(move) and not _enkaku and not _mg:
        recoil = max(1, attacker.max_hp // 8)
        attacker.take_damage(recoil)
        logs.append(f"{defender.name} の {ab}！ {attacker.name} に {recoil} のダメージ！")

    # ゴツゴツメット（アイテムなので かたやぶり では無効化されない。削りは1/6）
    if defender.item == "ゴツゴツメット" and is_contact_move(move) and not _enkaku and not _mg:
        recoil = max(1, attacker.max_hp // 6)
        attacker.take_damage(recoil)
        logs.append(f"{defender.name} の ゴツゴツメット！ {attacker.name} に {recoil} のダメージ！")

    # ゆうばく（接触技でひんしにされると相手に最大HP1/4ダメージ）
    if ab == "ゆうばく" and is_contact_move(move) and not _enkaku and not _mg and not defender.is_alive and attacker.is_alive:
        recoil = max(1, attacker.max_hp // 4)
        attacker.take_damage(recoil)
        logs.append(f"{defender.name} の ゆうばく！ {attacker.name} に {recoil} のダメージ！")

    # とびだすハバネロ（被弾 → 攻撃側をやけど）
    if ab == "とびだすハバネロ" and move.category != "status":
        ok = attacker.apply_status("burn", field=field)
        if ok:
            logs.append(f"{defender.name} の とびだすハバネロ！ {attacker.name} がやけどを負った！")
            synchronize(attacker, defender, "burn", logs, field)


def on_absorb(defender: "BattlePokemon", move_type: str, logs: list) -> None:
    """特性で技を無効にしたときの効果（ひらいしん・ちょすい 等）。技の最終タイプで判定"""
    ab = defender.ability
    if ab == "ひらいしん" and move_type == "でんき":
        defender.stage_sp_attack = min(6, defender.stage_sp_attack + 1)
        logs.append(f"{defender.name} の ひらいしん！ 特攻が上がった！")
    _ABSORB_HEAL = {"ちくでん": "でんき", "ちょすい": "みず", "かんそうはだ": "みず", "どしょく": "じめん"}
    if ab in _ABSORB_HEAL and move_type == _ABSORB_HEAL[ab]:
        if defender.hp < defender.max_hp:
            heal = max(1, defender.max_hp // 4)
            defender.hp = min(defender.max_hp, defender.hp + heal)
            logs.append(f"{defender.name} の {ab}！ HPが {heal} 回復した！")
    if ab == "もらいび" and move_type == "ほのお":
        if not getattr(defender, "_flash_fire_active", False):
            defender._flash_fire_active = True  # type: ignore
            logs.append(f"{defender.name} の もらいび が発動！")
    if ab == "よびみず" and move_type == "みず":
        defender.stage_sp_attack = min(6, defender.stage_sp_attack + 1)
        logs.append(f"{defender.name} の よびみず！ 特攻が上がった！")
    if ab == "でんきエンジン" and move_type == "でんき":
        defender.stage_speed = min(6, defender.stage_speed + 1)
        logs.append(f"{defender.name} の でんきエンジン！ 素早さが上がった！")
    if ab == "そうしょく" and move_type == "くさ":
        defender.stage_attack = min(6, defender.stage_attack + 1)
        logs.append(f"{defender.name} の そうしょく！ 攻撃が上がった！")


def on_defender_ko(attacker: "BattlePokemon", defender: "BattlePokemon",
                   damage: int, logs: list) -> None:
    """防御側が倒された時に発動する特性効果"""
    ab = defender.ability

    # とびだすなかみ（倒された時、受けたダメージ分を攻撃側に返す）
    if ab == "とびだすなかみ" and damage > 0 and attacker.is_alive:
        attacker.take_damage(damage)
        logs.append(f"{defender.name} の とびだすなかみ！ {attacker.name} に {damage} のダメージ！")


# ── 相手を倒した後 ──────────────────────────────────────────────────────────

def on_ko(attacker: "BattlePokemon", logs: list) -> None:
    ab = attacker.ability

    if ab == "じしんかじょう":
        attacker.stage_attack = min(6, attacker.stage_attack + 1)
        logs.append(f"{attacker.name} の じしんかじょう！ 攻撃が上がった！")

    if ab == "うなぎのぼり":
        # 最も高い能力（実数値基準）を1段階上げる
        _cand = {"stage_attack": attacker.attack, "stage_defense": attacker.defense,
                 "stage_sp_attack": attacker.sp_attack, "stage_sp_defense": attacker.sp_defense,
                 "stage_speed": attacker.speed}
        _best = max(_cand, key=lambda k: _cand[k])
        setattr(attacker, _best, min(6, getattr(attacker, _best) + 1))
        logs.append(f"{attacker.name} の うなぎのぼり！ 最も高い能力が上がった！")

    # きずなへんげ（チャンピオンズ版）: 攻撃で相手を倒すと攻撃・特攻・素早さ+1。1回の対戦で1度だけ（フォルムチェンジはしない）
    if ab == "きずなへんげ" and attacker.is_alive and not getattr(attacker, "_bond_used", False):
        attacker._bond_used = True  # type: ignore
        for _st in ("stage_attack", "stage_sp_attack", "stage_speed"):
            setattr(attacker, _st, min(6, getattr(attacker, _st) + 1))
        logs.append(f"{attacker.name} の きずなへんげ！ 攻撃・特攻・素早さが上がった！")



# ── ターン終了時 ────────────────────────────────────────────────────────────

def end_of_turn_ability(poke: "BattlePokemon", field: "BattleField", logs: list) -> None:
    """ターン終了時の特性をまとめて（天候→状態異常の回復→その他）。対戦の処理順は battle._end_of_turn_body が段ごとに呼ぶ"""
    eot_weather_ability(poke, field, logs)
    eot_cure_ability(poke, field, logs)
    eot_late_ability(poke, field, logs)


def eot_weather_ability(poke: "BattlePokemon", field: "BattleField", logs: list) -> None:
    """天候の段（Showdown の Weather。砂嵐のダメージと同じ段）"""
    ab = poke.ability
    w = effective_weather(field, poke)

    # アイスボディ（雪中HP1/16回復）・あめうけざら（雨中HP1/16回復）
    if (ab == "アイスボディ" and w == "hail") or (ab == "あめうけざら" and w == "rain"):
        heal = max(1, poke.max_hp // 16)
        old = poke.hp
        poke.hp = min(poke.max_hp, poke.hp + heal)
        if poke.hp > old:
            logs.append(f"{poke.name} の {ab} で HPが {poke.hp - old} 回復した！")

    # サンパワー（晴れ中1/8ダメ）
    if ab == "サンパワー" and w == "sunny":
        dmg = max(1, poke.max_hp // 8)
        poke.take_damage(dmg)
        logs.append(f"{poke.name} の サンパワー！ {dmg} のダメージ！")

    # かんそうはだ（晴れダメ・雨回復）
    if ab == "かんそうはだ":
        if w == "sunny":
            dmg = max(1, poke.max_hp // 8)
            poke.take_damage(dmg)
            logs.append(f"{poke.name} の かんそうはだ！ {dmg} のダメージ！")
        elif w == "rain":
            heal = max(1, poke.max_hp // 8)
            old = poke.hp
            poke.hp = min(poke.max_hp, poke.hp + heal)
            if poke.hp > old:
                logs.append(f"{poke.name} の かんそうはだ で HPが {poke.hp - old} 回復した！")


def eot_cure_ability(poke: "BattlePokemon", field: "BattleField", logs: list) -> None:
    """うるおいボディ・だっぴ（Showdown の残り処理 5 番。たべのこしの直前）"""
    ab = poke.ability
    # うるおいボディ（雨中ターン終わりに状態異常が治る）
    if ab == "うるおいボディ" and effective_weather(field, poke) == "rain" and poke.status is not None:
        poke.status = None
        poke.bad_poison_count = 0
        logs.append(f"{poke.name} の うるおいボディ！ 状態異常が治った")

    # だっぴ（ターン終わり30%で状態異常が治る）
    if ab == "だっぴ" and poke.status is not None and random.random() < 0.30:
        poke.status = None
        poke.bad_poison_count = 0
        logs.append(f"{poke.name} の だっぴ！ 状態異常が治った")


def eot_late_ability(poke: "BattlePokemon", field: "BattleField", logs: list) -> None:
    """かそく・ムラっけ・しゅうかく・はんすう 等（Showdown の残り処理 28〜29 番＝最後）"""
    ab = poke.ability

    # かそく
    if ab == "かそく" and not getattr(poke, "_switched_this_turn", False):
        poke.stage_speed = min(6, poke.stage_speed + 1)

    # スロースタート: 残りターンを減らす（0で解ける）
    if getattr(poke, "_slow_start", 0) > 0:
        poke._slow_start -= 1  # type: ignore
        if poke._slow_start == 0 and ab == "スロースタート":
            logs.append(f"{poke.name} は 調子を 取り戻した！")

    # てんきや/ぎたい（ターン終わりに天候・フィールドでタイプ再計算）
    if ab in ("てんきや", "ぎたい"):
        _apply_forme_type(poke, field, logs)

    # しゅうかく（ターン終わり、消費したきのみを50%／にほんばれ中は必ず復活）
    if ab == "しゅうかく" and poke.item is None and getattr(poke, "_last_berry", None):
        if effective_weather(field, poke) == "sunny" or random.random() < 0.50:
            poke.item = poke._last_berry  # type: ignore
            logs.append(f"{poke.name} の しゅうかく！ {poke.item} を作り出した！")

    # はんすう（きのみを食べた次のターン終わりに、もう一度その効果を受ける）
    if getattr(poke, "_ruminate_count", 0) > 0:
        poke._ruminate_count -= 1  # type: ignore
        if poke._ruminate_count == 0:
            _berry = getattr(poke, "_ruminate_berry", None)
            poke._ruminate_berry = None  # type: ignore
            _QB = {"カムラのみ": "speed", "サルのみ": "sp_attack", "リュガのみ": "defense", "タラプのみ": "sp_defense"}
            if _berry == "オボンのみ":
                _h = max(1, poke.max_hp // 4); poke.hp = min(poke.max_hp, poke.hp + _h)
                logs.append(f"{poke.name} の はんすう！ {_berry} の効果でHPが {_h} 回復した！")
            elif _berry in _QB:
                _st = _QB[_berry]; setattr(poke, f"stage_{_st}", min(6, getattr(poke, f"stage_{_st}", 0) + 1))
                logs.append(f"{poke.name} の はんすう！ {_berry} の効果が再発動した！")

    # ムラっけ: 攻撃・防御・特攻・特防・素早さ（命中・回避は対象外）のうち+6でないものを1つ+2、-6でない別の1つを-1
    if ab == "ムラっけ":
        STATS = ["stage_attack", "stage_defense", "stage_sp_attack", "stage_sp_defense", "stage_speed"]
        _ups = [s for s in STATS if getattr(poke, s) < 6]
        up_stat = random.choice(_ups) if _ups else None
        _downs = [s for s in STATS if getattr(poke, s) > -6 and s != up_stat]
        down_stat = random.choice(_downs) if _downs else None
        if up_stat:
            setattr(poke, up_stat, min(6, getattr(poke, up_stat) + 2))
        if down_stat:
            setattr(poke, down_stat, max(-6, getattr(poke, down_stat) - 1))
        _STAT_JP = {"stage_attack": "こうげき", "stage_defense": "ぼうぎょ", "stage_sp_attack": "とくこう",
                    "stage_sp_defense": "とくぼう", "stage_speed": "すばやさ"}
        logs.append(f"{poke.name} の ムラっけ！ {_STAT_JP.get(up_stat, '-')}↑↑ {_STAT_JP.get(down_stat, '-')}↓")

    # はらぺこスイッチ（ターン終わりにまんぷく/はらぺこを切り替え。Showdown 29 番）
    if ab == "はらぺこスイッチ":
        poke._hangry = not getattr(poke, "_hangry", False)  # type: ignore
        logs.append(f"{poke.name} の はらぺこスイッチ！ 模様が変わった！")


# ── 交代で引っ込む時 ────────────────────────────────────────────────────────

def on_switch_out(poke: "BattlePokemon", logs: list, field=None) -> None:
    ab = poke.ability

    if ab == "マイティチェンジ" and not poke.hero_forme:
        evs = poke.evs or {}
        up, dn = __import__('simulator.data', fromlist=['NATURE_MODS']).NATURE_MODS.get(poke.nature, (None, None))
        def nat(key):
            return 1.1 if up == key else (0.9 if dn == key else 1.0)
        from simulator.pokemon import calc_stat
        poke.attack     = calc_stat(160, evs.get('A', 0), 31, nat('attack'))
        poke.defense    = calc_stat(97,  evs.get('B', 0), 31, nat('defense'))
        poke.sp_attack  = calc_stat(106, evs.get('C', 0), 31, nat('sp_attack'))
        poke.sp_defense = calc_stat(87,  evs.get('D', 0), 31, nat('sp_defense'))
        poke.speed      = calc_stat(100, evs.get('S', 0), 31, nat('speed'))
        poke.hero_forme = True
        logs.append(f"{poke.name} は マイティフォルムに変化した！")

    if ab == "さいせいりょく":
        heal = poke.max_hp // 3
        poke.hp = min(poke.max_hp, poke.hp + heal)
        logs.append(f"{poke.name} の さいせいりょく！ {heal}回復")

    if ab == "しぜんかいふく" and poke.status is not None:
        poke.status = None
        poke.bad_poison_count = 0
        logs.append(f"{poke.name} の しぜんかいふく！ 状態異常が治った")


# ── 能力が下げられた時 ──────────────────────────────────────────────────────

def reflect_stat_drop(target: "BattlePokemon", stat: str, delta: int, logs: list) -> None:
    """ミラーアーマー で跳ね返された能力低下を受ける（受ける側の特性で防げる。跳ね返しは1回だけ）"""
    if target.ability in ("クリアボディ", "しろいけむり"):
        return
    if stat == "stage_attack" and target.ability == "かいりきバサミ":
        return
    if stat == "stage_defense" and target.ability == "はとむね":
        return
    if target.ability == "あまのじゃく":
        delta = -delta
    old = getattr(target, stat, 0)
    setattr(target, stat, max(-6, min(6, old + delta)))
    if getattr(target, stat, 0) < old:
        logs.append(f"{target.name} の 能力が下がった！")
        on_stat_lowered(target, logs)


def on_stat_lowered(poke: "BattlePokemon", logs: list) -> None:
    ab = poke.ability

    if ab == "かちき":
        poke.stage_sp_attack = min(6, poke.stage_sp_attack + 2)
        logs.append(f"{poke.name} の かちき！ 特攻が大きく上がった！")

    if ab == "まけんき":
        poke.stage_attack = min(6, poke.stage_attack + 2)
        logs.append(f"{poke.name} の まけんき！ 攻撃が大きく上がった！")


# ── ダメージ計算内の特殊処理 ───────────────────────────────────────────────

# 攻撃無効チェック（damage.py のcheck_immunityから呼ぶ）
IMMUNITY_ABILITIES = {
    "ふゆう":       {"type": "じめん"},
    "ちくでん":     {"type": "でんき"},
    "ちょすい":     {"type": "みず"},
    "もらいび":     {"type": "ほのお"},
    "ひらいしん":   {"type": "でんき"},
    "でんきエンジン": {"type": "でんき"},
    "こんがりボディ": {"type": "ほのお"},
    "かんそうはだ": {"type": "みず"},   # 回復として扱う
    "そうしょく":   {"type": "くさ"},
    "よびみず":     {"type": "みず"},
    "どしょく":     {"type": "じめん"},
    "ぼうだん":     {},  # 弾技全般
}


def check_move_immunity(defender: "BattlePokemon", move_type: str,
                        move_name: str) -> bool:
    """True: 技が無効（ダメージ0）"""
    ab = defender.ability

    # うちおとす接地中はじめん無効が解除される
    _grounded = getattr(defender, "grounded", False)

    # ふゆう：じめん無効（ただしかたやぶり等で無視される）
    if ab == "ふゆう" and move_type == "じめん" and not _grounded:
        return True

    # うなぎのぼり：地面にいない扱い → じめん技を無効化
    if ab == "うなぎのぼり" and move_type == "じめん" and not _grounded:
        return True

    # でんじふゆう：じめん技を無効化
    if getattr(defender, "magnet_rise", False) and move_type == "じめん" and not _grounded:
        return True

    if ab in ("ちくでん", "ひらいしん", "でんきエンジン") and move_type == "でんき":
        return True

    if ab in ("ちょすい", "よびみず") and move_type == "みず":
        return True

    if ab in ("もらいび",) and move_type == "ほのお":
        return True

    if ab == "こんがりボディ" and move_type == "ほのお":
        return True

    if ab == "かんそうはだ" and move_type == "みず":
        return True

    if ab == "そうしょく" and move_type == "くさ":
        return True

    if ab == "どしょく" and move_type == "じめん":
        return True

    if ab == "ふしぎなまもり":
        from .data import get_type_effectiveness
        eff = get_type_effectiveness(move_type, defender.type1, defender.type2)
        return eff <= 1.0

    from .damage import BALL_BOMB_MOVES, SOUND_MOVES
    if ab == "ぼうだん" and move_name in BALL_BOMB_MOVES:
        return True

    if ab == "ぼうおん" and move_name in SOUND_MOVES:
        return True

    return False


# ──かたやぶり系の特性無視 ────────────────────────────────────────────────────

MOLD_BREAKER_ABILITIES = {
    "かたやぶり", "ターボブレイズ", "テラボルテージ",
    "きんぞくおん",  # ガラルマッギョ等
}


# 単体バトル(1v1)・性別なしの本シミュレータでは効果が発生しない特性。
# 「効果が出ない」のが正しい挙動として明示的に no-op 扱いする（gameする目的ではなく仕様の明記）。
NO_SINGLE_BATTLE_EFFECT = {
    # ダブルバトル専用（味方への効果のため1v1では発動しない）
    "いやしのこころ", "おもてなし", "きみょうなくすり", "きょうせい",
    "テレパシー", "フラワーベール", "フレンドガード", "プラス", "マイナス",
    "レシーバー", "しれいとう", "きょうえん",
    # 性別未実装のため発動しない
    "とうそうしん", "メロメロボディ",
    # 野生からの逃走だけの特性（トレーナー同士の対戦の交代には効かない。監査200 #8）
    "にげあし",
}
# 注: おみとおし/きけんよち は情報開示として正式実装（Battle._info_abilities_on_entry）。


def should_ignore_ability(attacker: "BattlePokemon") -> bool:
    return attacker.ability in MOLD_BREAKER_ABILITIES


# ── 低HP時攻撃ブースト ──────────────────────────────────────────────────────

PINCH_ABILITIES = {
    "もうか":    ("ほのお",   1/3),
    "げきりゅう": ("みず",    1/3),
    "しんりょく": ("くさ",    1/3),
    "もうこ":    ("ほのお",   1/3),  # 猛火
    "むしのしらせ": ("むし",  1/3),
}


def get_pinch_multiplier(attacker: "BattlePokemon", move_type: str) -> float:
    ab = attacker.ability
    if ab in PINCH_ABILITIES:
        required_type, threshold = PINCH_ABILITIES[ab]
        if move_type == required_type and attacker.hp <= attacker.max_hp * threshold:
            return 1.5
    return 1.0


# ── きれあじ (Sharpness) ────────────────────────────────────────────────────

SLICING_MOVES = {
    # 切る技（実機 SV の一覧。ツメ・クロー系は含まない）
    "アクアカッター", "エアカッター", "エアスラッシュ", "いあいぎり", "がんせきアックス",
    "きょじゅうざん", "きりさく", "クロスポイズン", "サイコカッター", "サイコブレイド",
    "シェルブレード", "シザークロス", "しんぴのつるぎ", "せいなるつるぎ", "ソーラーブレード",
    "タキオンカッター", "つじぎり", "つばめがえし", "ドゲザン", "ネズミざん", "はっぱカッター",
    "ひけん・ちえなみ", "パワフルエッジ", "むねんのつるぎ", "リーフブレード", "れんぞくぎり",
}


def get_sharpness_multiplier(attacker: "BattlePokemon", move_name: str) -> float:
    if attacker.ability == "きれあじ" and move_name in SLICING_MOVES:
        return 1.5
    return 1.0


# ── スクラッピー（ノーマル・かくとうがゴーストに当たる）───────────────────

def scrappy_override(attacker: "BattlePokemon", move_type: str,
                     defender: "BattlePokemon") -> bool:
    """True: 無効を等倍に上書きする"""
    if attacker.ability == "きもったま":
        if move_type in ("ノーマル", "かくとう") and \
           "ゴースト" in (defender.type1, defender.type2):
            return True
    return False
