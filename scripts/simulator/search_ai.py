"""行動方策（Phase 2: 決定化ロールアウト探索）。

毎ターン、開示情報＋belief（非開示情報の推定）から相手構成をK通りサンプリング（決定化）し、
各候補行動について短いロールアウトで勝率を見積もり、勝率最大（＝負ける確率最小）の行動を選ぶ。

- 相手の非開示情報（EV/性格・持ち物・特性・未開示技）は belief からサンプリングして具体化。
  観測可能な状態（現在HP割合・ランク変化・状態異常・場・メガ）はクローン元から保持する。
- 自分側は既知なのでそのまま。ロールアウトの行動は高速な rollout_ai（既定 HeuristicAI）。
- K個の決定化世界を全候補で共通利用（common random numbers）して候補間の分散を抑える。

探索の質に関する既知の保留ケース（d2の限界に起因する違和感のある手）は
`deferred_ai_cases.md` に記録。深化(d3)/相手モデル/価値ネット再学習の合否判定に使う。
"""
import copy
import math
import os
import random
from typing import List, Optional

from .battle import Action, Battle, BattleSide, BattleField, is_trapped, forced_recharge_action
from .damage import effective_weather
from .features import dmg_memo_begin as _dmg_memo_begin, dmg_memo_end as _dmg_memo_end
from .data import DataLoader, NATURE_MODS, get_type_effectiveness
from .pokemon import calc_hp, calc_stat, build_from_template
from .belief import OpponentBelief, _default_belief_season
from .ai import (HeuristicAI, _forced_charging_action, _filter_valid_by_lock,
                 _filter_by_pp, _get_struggle, should_mega_evolve,
                 _hazard_value, HAZARD_MOVES)


_SCALAR_T = (int, float, bool, str, bytes)


def _fast_clone_field(field):
    """BattleField を手書きクローン（generic _reconstruct/_deepcopy_dict を回避）。
    属性はスカラ＋不変要素のlist(stealth_rock/spikes/toxic_spikes/sticky_web)のみ＝
    スカラは直代入・listは浅いコピーで独立化する。"""
    nf = BattleField.__new__(BattleField)
    nd = nf.__dict__
    for k, v in field.__dict__.items():
        nd[k] = list(v) if type(v) is list else v
    return nf


def _fast_clone_side(side, memo):
    """BattleSide を手書きクローン。スカラ/文字列/Noneは直代入、
    それ以外(party/source6/fainted/opp_view等)は共有memo付きdeepcopyで元と完全同一の
    参照共有(active・source6=party 等)を保つ。BattleSide自身の generic reconstruct を省く。"""
    ns = BattleSide.__new__(BattleSide)
    memo[id(side)] = ns
    nd = ns.__dict__
    for k, v in side.__dict__.items():
        if v is None or type(v) in _SCALAR_T:
            nd[k] = v
        else:
            nd[k] = copy.deepcopy(v, memo)
    return ns


def _fast_clone_state(s1, s2, field):
    """(s1, s2, field) を単一の共有memoでクローン（元の deepcopy((s1,s2,field)) と同一意味）。"""
    memo = {}
    cs1 = _fast_clone_side(s1, memo)
    cs2 = _fast_clone_side(s2, memo)
    return cs1, cs2, _fast_clone_field(field)


class _ForcedFirst:
    """ロールアウト初手だけ指定行動、以降は fallback に委譲。"""
    def __init__(self, action: Action, fallback):
        self.action = action
        self.fallback = fallback
        self.used = False

    def __call__(self, my_side, opp_side, field):
        if not self.used:
            self.used = True
            return self.action
        return self.fallback(my_side, opp_side, field)


def _type_immune_move(me, act, opp, field) -> bool:
    """行動 act の攻撃技が相手 opp にタイプで無効か（対戦本体 execute_move のタイプ無効判定と同じ）。
    メガ進化と同時の技はメガ後の特性（スカイスキン等）で実効タイプを決める。
    相手の特性による無効（ふゆう・もらいび等）は非公開情報なので見ない。"""
    from .battle import _effective_move_type
    from .abilities import scrappy_override
    mv = act.move
    if act.type != "move" or mv is None or mv.category == "status" \
            or act.move_idx is None or act.move_idx < 0:
        return False
    ab0 = me.ability
    md = me.mega_data
    if getattr(act, "do_mega", False) and md is not None and not me.mega_evolved and md.ability:
        me.ability = md.ability
    try:
        t = _effective_move_type(me, mv, field)
        return (get_type_effectiveness(t, opp.type1, opp.type2) == 0
                and not scrappy_override(me, t, opp))
    finally:
        me.ability = ab0


def _prune_immune_moves(cands, my_side, opp_side, field):
    """根の候補から、相手の場のポケモンにタイプで無効な攻撃技を外す。
    他に技の候補が無いとき（こだわり固定・残りが無効技だけ）は外さない＝居座り/交代は探索に任せる。"""
    opp = opp_side.active
    me = my_side.active
    if opp is None or not opp.is_alive or me is None:
        return cands
    imm = [_type_immune_move(me, a, opp, field) for a in cands]
    if not any(imm):
        return cands
    if not any(a.type == "move" and not im for a, im in zip(cands, imm)):
        return cands
    return [a for a, im in zip(cands, imm) if not im]


# 監査40（2026-10-04）の AI 修正（必ず失敗・効果の無い手を根から外す／確定KOの命中・タイプ条件／ねむりカウンタの決定化）。
# 既定ON。実対戦A/Bのため env AI_FIX40=0 で旧挙動（Rust は AI_FIX40_2 で側2だけ切替）。
_FIX40_ON = os.environ.get("AI_FIX40", "1") != "0"
# 監査200 C（持ち物が無いと判明した相手への ポルターガイスト・連続の みちづれ を候補から外す）。env AI_FIX200=0 で旧挙動（Rust は AI_FIX200_2 で側2だけ）
_FIX200_ON = os.environ.get("AI_FIX200", "1") != "0"
# 相手側に設置済み（上限まで）の ステルスロック・まきびし3層・どくびし2層・ねばねばネット を候補から外す。env AI_FIXHZ=0 で旧挙動（Rust は AI_FIXHZ_2 で側2だけ）
_FIXHZ_ON = os.environ.get("AI_FIXHZ", "1") != "0"

_FUTILE_BOOST = {
    "つるぎのまい": ("stage_attack",), "わるだくみ": ("stage_sp_attack",), "りゅうのまい": ("stage_attack", "stage_speed"),
    "ギアチェンジ": ("stage_attack", "stage_speed"), "めいそう": ("stage_sp_attack", "stage_sp_defense"),
    "ちょうのまい": ("stage_sp_attack", "stage_sp_defense", "stage_speed"),
    "はいすいのじん": ("stage_attack", "stage_defense", "stage_sp_attack", "stage_sp_defense", "stage_speed"),
    "コスモパワー": ("stage_defense", "stage_sp_defense"), "てっぺき": ("stage_defense",),
    "ビルドアップ": ("stage_attack", "stage_defense"), "こうそくいどう": ("stage_speed",), "ロックカット": ("stage_speed",),
    "ドわすれ": ("stage_sp_defense",), "コットンガード": ("stage_defense",),
    "とぐろをまく": ("stage_attack", "stage_defense", "stage_accuracy"), "ちいさくなる": ("stage_evasion",),
    "とける": ("stage_defense",), "たてこもる": ("stage_defense",), "かげぶんしん": ("stage_evasion",),
    "せいちょう": ("stage_attack", "stage_sp_attack"),
}
_FUTILE_HEAL = frozenset({"じこさいせい", "はねやすめ", "なまける", "タマゴうみ", "ミルクのみ", "つきのひかり", "あさのひざし",
                          "こうごうせい", "すなあつめ", "かいふくしれい", "ねむる"})
_FUTILE_STATUS = {"でんじは": "paralysis", "しびれごな": "paralysis", "へびにらみ": "paralysis", "おにび": "burn",
                  "どくどく": "poison", "どくのこな": "poison", "ねむりごな": "sleep", "さいみんじゅつ": "sleep",
                  "うたう": "sleep", "キノコのほうし": "sleep", "あくび": "sleep"}
_POWDER = frozenset({"しびれごな", "ねむりごな", "どくのこな", "キノコのほうし"})
from .damage import SOUND_MOVES as _SOUND


def _futile_move(me, my_side, opp_side, mv, field) -> bool:
    """必ず失敗する手・成功しても効果の無い手か（公開情報だけで判定する）。"""
    n = mv.name_jp
    opp = opp_side.active
    if mv.category == "status" and (me.taunt_count > 0 or (me.item == "とつげきチョッキ" and me.ability != "ぶきよう")):
        return True
    if me.throat_chop_count > 0 and n in _SOUND:
        return True
    if n in ("ねこだまし", "であいがしら") and me.turns_out > 0:
        return True
    if n in ("ほえる", "ふきとばし") and not any(p.is_alive and i != opp_side.active_idx for i, p in enumerate(opp_side.party)):
        return True
    if n == "でんこうそうげき" and "でんき" not in (me.type1, me.type2):
        return True
    if n == "もえつきる" and "ほのお" not in (me.type1, me.type2):
        return True
    if n == "アイアンローラー" and not (field.grassy_terrain or field.electric_terrain
                                      or field.psychic_terrain or field.misty_terrain):
        return True
    if n == "ゲップ" and not getattr(me, "ate_berry", False):
        return True
    if n in ("いびき", "ねごと") and me.status != "sleep":
        return True
    if n == "デカハンマー" and getattr(me, "_deka_last", False):
        return True
    if _FIX200_ON and n == "みちづれ" and getattr(me, "_destiny_bond_last_turn", False):
        return True
    if n == "とっておき":
        others = {m.name_jp for m in me.moves if m and m.name_jp != "とっておき"}
        if not others or not others.issubset(me.used_moves):
            return True
    if n in _FUTILE_HEAL and me.hp >= me.max_hp:
        return True
    if n in _FUTILE_BOOST:
        cap = -6 if me.ability == "あまのじゃく" else 6
        if all(getattr(me, st, 0) == cap for st in _FUTILE_BOOST[n]):
            return True
    if n == "リフレクター" and my_side.reflect or n == "ひかりのかべ" and my_side.light_screen:
        return True
    if n == "オーロラベール" and (my_side.aurora_veil or effective_weather(field, me) != "hail"):
        return True
    if n == "おいかぜ" and my_side.tailwind:
        return True
    if n == "みがわり" and (getattr(me, "_substitute_hp", 0) > 0 or me.hp <= me.max_hp // 4):
        return True
    if _FIXHZ_ON and _hazard_full(n, opp_side, field):
        return True
    if opp is None or not opp.is_alive:
        return False
    ot = (opp.type1, opp.type2)
    if n in _FUTILE_STATUS:
        st = _FUTILE_STATUS[n]
        if opp.status is not None or getattr(opp_side, "safeguard", 0) > 0:
            return True
        if n == "あくび" and opp.yawn_count:
            return True
        if n in _POWDER and "くさ" in ot:
            return True
        if st == "paralysis" and ("でんき" in ot or (n == "でんじは" and "じめん" in ot)):
            return True
        if st == "burn" and "ほのお" in ot:
            return True
        if st == "poison" and me.ability != "ふしょく" and ("どく" in ot or "はがね" in ot):
            return True
    if n == "ちょうはつ" and opp.taunt_count > 0:
        return True
    if n == "アンコール" and (opp.encore_count > 0 or not opp.last_used_move):
        return True
    if n == "やどりぎのタネ" and (opp.seeded or "くさ" in ot):
        return True
    if _FIX200_ON and n == "ポルターガイスト":
        kn = my_side.opp_view.get(opp.name)
        if kn is not None and kn.item_lost:
            return True
    return False


def _hazard_full(n, opp_side, field) -> bool:
    i = opp_side.field_idx
    return (n == "ステルスロック" and bool(field.stealth_rock[i]) or n == "まきびし" and field.spikes[i] >= 3
            or n == "どくびし" and field.toxic_spikes[i] >= 2 or n == "ねばねばネット" and bool(field.sticky_web[i]))


def _prune_futile_moves(cands, my_side, opp_side, field):
    """根の候補から、必ず失敗する手・効果の無い手（_futile_move）と、開示済みの ふうせん・特性で無効な攻撃技を外す。
    技の候補が残らないときは外さない（_prune_immune_moves と同じ）。"""
    me = my_side.active
    if me is None or not me.is_alive:
        return cands
    kn = my_side.opp_view.get(opp_side.active.name) if opp_side.active is not None else None
    bad = []
    for a in cands:
        if a.type != "move" or a.move is None or a.move_idx is None or a.move_idx < 0:
            bad.append(False)
            continue
        f = _futile_move(me, my_side, opp_side, a.move, field)
        if not f and kn is not None and a.move.category != "status" and opp_side.active.is_alive:
            f = _known_immune(me, a, opp_side.active, kn, field)
        bad.append(f)
    if not any(bad) or not any(a.type == "move" and not b for a, b in zip(cands, bad)):
        return cands
    return [a for a, b in zip(cands, bad) if not b]


def _known_immune(me, act, opp, kn, field) -> bool:
    from .battle import _effective_move_type
    from .abilities import check_move_immunity, should_ignore_ability, scrappy_override
    ab0 = me.ability
    md = me.mega_data
    if getattr(act, "do_mega", False) and md is not None and not me.mega_evolved and md.ability:
        me.ability = md.ability
    try:
        t = _effective_move_type(me, act.move, field)
        if (t == "じめん" and kn.known_item == "ふうせん" and not kn.item_lost
                and not getattr(opp, "grounded", False)):
            return True
        if kn.known_ability and not should_ignore_ability(me):
            o_ab = opp.ability
            opp.ability = kn.known_ability
            try:
                return check_move_immunity(opp, t, act.move.name_jp) and not scrappy_override(me, t, opp)
            finally:
                opp.ability = o_ab
        return False
    finally:
        me.ability = ab0


def _resample_sleep(poke, rng) -> None:
    """相手のねむりカウンタを、見えている情報（眠ってから行動しようとした回数・ねむる か）と整合する値から引き直す。
    眠った時のカウンタは2〜4の一様（ねむるは3）。行動のたびに1（はやおきは2）減り、0以下で起きる。"""
    acts = getattr(poke, "_sleep_acts", 0)
    dec = 2 if poke.ability == "はやおき" else 1
    opts = [3] if getattr(poke, "_sleep_rest", False) else [2, 3, 4]
    feas = [c for c in opts if c - dec * acts > 0]
    if not feas:
        return
    c0 = feas[0] if len(feas) == 1 else rng.choice(feas)
    poke.sleep_count = c0 - dec * acts



def _explain_top(stats, chosen, k=4):
    """読みの表に出す候補: 訪問の多い順に k 手。選んだ手がその外なら末尾に足す"""
    top = sorted(stats, key=lambda x: -x[1])[:k]
    if all(a is not chosen for a, _, _ in top):
        top += [x for x in stats if x[0] is chosen][:1]
    return top


def _terminal_v(winner, my_is_s1) -> float:
    """終局の価値。winner=0 で終局＝最後の1体どうしが同時に倒れた引き分け"""
    if winner == 0:
        return 0.5
    return 1.0 if ((winner == 1) == my_is_s1) else 0.0


def _dsg_margin(dsg: int, margin: float) -> float:
    """下方ガードで上書きする差（版1は 0.30）。search.rs dsg_margin と同じ"""
    return 0.30 if dsg == 1 else margin


def _dsg_allow(dsg: int, lowq: bool, back: bool) -> bool:
    """差が足りたうえで上書きしてよいか（lowq=探索の Q が選んだ手より 0.10 超低い交代、back=直前に引っ込めた味方へ戻す交代）。search.rs dsg_allow と同じ"""
    return not ((lowq and dsg in (2, 4)) or (back and dsg in (3, 4)))

class SearchAI:
    def __init__(self, loader: DataLoader, rollouts: int = 16, depth: int = 50,
                 season: Optional[str] = None, rollout_ai=None, seed: int = 0, value_fn=None,
                 roll_pessimism=None, policy_fn=None, policy_weight=0.15,
                 adversarial: bool = False, opp_k: int = 6,
                 tree_search: bool = False, tree_depth: int = 1, tree_k: int = 3,
                 tree_det: int = None, tree_extend_k: int = 0):
        self.loader = loader
        self.K = rollouts
        self.depth = depth
        self.season = season or _default_belief_season()
        # adversarial=True: 現手番を「同時手番ゼロ和ゲーム」として解く。
        #   自分の候補×相手の候補のペイオフ行列をロールアウトで作り、相手は最善応手(ナッシュ)を取る前提。
        #   ＝「相手は固定方策」を仮定する従来1手に対し、相手の択(読み合い)を評価に入れる。
        self.adversarial = adversarial
        self.opp_k = opp_k   # 相手候補手の上限（計算量抑制。priorで上位に絞る）
        # tree_search=True: 深さ限定 expectiminimax。各手番(自分手×相手手)を解決し、
        #   結果状態を価値ネットで直接採点（ロールアウトを排す）。priorで上位tree_kに枝刈り、
        #   各手番をゼロ和で解く(=maximin)。tree_depth=展開する手番(ターン)数。
        self.tree_search = tree_search
        self.tree_depth = tree_depth
        self.tree_k = tree_k
        self.se_bonus = 0.15               # 枝刈り順位での抜群技ボーナス(2倍=+0.15/4倍=+0.30)
        self.mega_tiebreak_eps = 0.05      # 同一技の素/メガが拮抗時にメガを採る閾値
        self.dominance_eps = 0.05          # 均衡値がこの差以内の手は最悪応手で優劣判定（リスク回避）
        self._last_worst = {}              # 直近の手ごと最悪応手値
        self.tree_det = tree_det if tree_det is not None else max(1, rollouts)   # 決定化数
        self.tree_roll = 0.85              # 解決時の固定ダメージロール(分散低減)
        # tree_extend_k>0: 選択的深化。tree_depthで全候補を評価後、上位tree_extend_k手だけを
        #   tree_depth+1 で精査（d3相当を高速化）。0で無効。
        self.tree_extend_k = tree_extend_k
        # ロールアウト相手は呼び出し側が指定（netを持つ箇所は NetGreedyAI(net) を渡す＝
        # 読みの相手も賢い前提＝AlphaZero的）。未指定時のみ HeuristicAI にフォールバック。
        self.rollout_ai = rollout_ai or HeuristicAI()
        self._fallback = HeuristicAI()
        self._rng = random.Random(seed)
        self._tpl_cache: dict = {}
        # 学習価値関数 value_fn(side1, side2, field)→P(side1勝利)。
        # 設定すると打ち切り葉を学習価値で評価し、短い深さで長期戦略を見積もる（AlphaZero的）。
        self.value_fn = value_fn
        # ロールアウト中の固定ダメージロール(0最低〜1最高)。高め=「不利な乱数を仮定」する
        # リスク回避探索（パラノイド）。技名ハードコードでない一般原理。Noneで通常乱数。
        self.roll_pessimism = roll_pessimism
        # 学習方策prior policy_fn(side1,side2,field)→{行動index: prior}。
        # スコアに policy_weight*prior を加算し、人間の手筋（模倣方策）へソフトに寄せる（PUCT的）。
        self.policy_fn = policy_fn
        self.policy_weight = policy_weight
        # mcts=True: 全幅expectiminimaxの代わりに IS-MCTS + Decoupled PUCT(DUCT) で探索。
        #   コストが固定幅 k^(2d-1) でなくシミュ本数 mcts_sims に線形化し、深さは有望ラインに沿って
        #   選択的に伸びる。葉は価値ネット、priorは方策ネット（＝本物のPUCT/AlphaZero）。
        #   同時手番は両者独立PUCT、確率(相手隠れ情報)はシミュ毎の決定化で平均(IS-MCTS)。
        self.mcts = False
        self.mcts_sims = 400
        self.c_puct = 1.5
        self.mcts_fpu = 0.5          # 未訪問手の初期Q(first-play urgency)
        self.mcts_p_floor = 1e-3     # prior未定義手の最小prior
        self.mcts_max_depth = 60     # 1シミュの最大実ターン降下数
        # 各ノードの手の選び方。"duct"=独立PUCT(純粋戦略に収束)、
        #   "regret"=regret-matching / "exp3"=Exp3（いずれも混合ナッシュ均衡に収束＝同時手番に正しい）。
        self.mcts_select = "duct"
        self.rm_prior_mix = 0.25     # regret-matching: 方策priorとの混合率(ネット知識のウォームスタート)
        self.exp3_eta = 0.05         # Exp3: 学習率
        self.exp3_gamma = 0.1        # Exp3: 一様探索率(最小確率 gamma/K を保証)
        # net_eval(s1,s2,f)->(policy_dict, value): encode_state+ネットforwardを1回で方策と価値の両方を返す統合関数。
        #   設定すると葉展開での value_fn/policy_fn の重複encode+forwardを排除（同一side順はメモ化）。
        #   未設定(None)なら従来どおり value_fn/policy_fn を個別に呼ぶ（既存挙動・デフォルト）。
        self.net_eval = None
        # fast_clone=True: MCTSの状態複製で belief を deepcopy しない（共有/分離）。
        #   beliefは根での相手構成サンプリングに使うのみでシミュ降下中は参照されないため安全（ビット一致）。
        self.fast_clone = False
        # 実験用: 相手の隠れ情報を全て見える状態にする（決定化しない）
        self.oracle = os.environ.get("ORACLE", "0") == "1"
        # 計測用: 型の一部だけを真値にする（伸び代の内訳を測る）。
        # item / ability / moves / spread(性格+努力値) / bench(控えの再サンプルを止める)
        self.oracle_reveal = {x for x in os.environ.get("ORACLE_REVEAL", "").split(",") if x}
        # collapse_mega=True: メガ可能時は常にメガ前提（メガ無し技を列挙しない＝分岐半減・無駄探索削減）
        self.collapse_mega = os.environ.get("MCTS_COLLAPSE_MEGA", "1") == "1"
        # qselect=True: 最終手を「訪問数」でなく「十分訪問された手の中でQ最大」で選ぶ（@少simでも正しいQを拾う）
        self.qselect = os.environ.get("MCTS_QSELECT", "1") == "1"
        self.qselect_frac = float(os.environ.get("MCTS_QSELECT_FRAC", "0.1"))  # maxNのこの割合以上を信頼対象
        self.qselect_min = int(os.environ.get("MCTS_QSELECT_MIN", "10"))      # 最低訪問数（Qの信頼性確保）
        # 下方ガード：相手型をK個サンプルし各型で相手最善応手の価値を求め、その「最悪型」値で評価。
        # MCTSの手より最悪型値が大きく勝る控え交代があれば、そこへ上書き（破滅的downsideの回避）。
        # 相手の場のポケモンにタイプで無効な攻撃技を根の候補から外す（他に技の候補が残るときだけ）。
        # 無効技は勝敗がほぼ決まった局面の同値タイで方策priorに引かれて選ばれていた（実測 0.7%/手番、
        # 強制プレイアウトで外しても勝率差 +0.1pt±0.3＝強さは変わらず、見た目の悪手だけ消える）
        self.prune_immune = os.environ.get("AI_PRUNE_IMMUNE", "1") == "1"
        self.fix40 = _FIX40_ON
        self.downside_guard = os.environ.get("MCTS_DOWNSIDE_GUARD", "1") == "1"
        self.downside_k = int(os.environ.get("MCTS_DOWNSIDE_K", "8"))          # サンプルする相手型数
        self.downside_margin = float(os.environ.get("MCTS_DOWNSIDE_MARGIN", "0.20"))  # この差以上で交代へ上書き
        # 下方ガードの版（env AI_DSG。search.rs SearchAI.dsg と同じ）: 0=差 margin 以上なら必ず交代（2026-10-19 以前）
        # 1=margin 0.30 / 2=探索の Q が選んだ手より 0.10 超低い交代へは上書きしない / 3=直前に引っ込めた味方へ戻す上書きをしない / 4=2+3（既定。mc_fix_1019 の A/B）
        self.dsg = int(os.environ.get("AI_DSG", "4"))
        self.sw_hist = []
        # 次ターン価値ブレンド：ルート手の評価を「末端Q(深い読み)」と「次ターンの状態価値(1手先)」の混合に。
        # root_Q = (1-λ)·末端 + λ·次ターン。直後に明らかに損な手（無償死・反動相打ち）を避ける基礎力を付与。λ=0で従来。
        self.nextturn_lambda = float(os.environ.get("MCTS_NEXTTURN_LAMBDA", "0"))
        self._track_depth = False      # Trueで各シミュの到達深さを _depth_hist に記録（計測用）
        self._depth_hist = []
        # 計測用：相手の実際の選択手を教える（行動オラクル）。分岐が 5x5→5x1 になり読める深さが倍になる。
        self.opp_act_hint = None       # _action_index 値。None で無効
        self.act_oracle_depth = 0      # 1=深さ0のみ / 99=全深さ（上限測定）
        # 計測用：根より下で候補を prior 上位K手に刈り込む。分岐 5x5→KxK で深さが伸びる。
        self.cand_topk = int(os.environ.get("CAND_TOPK", "0"))
        # 解説用：各手番の意思決定内訳を last_decision に記録（再生の「なぜこの手か」表示用）。既定OFF。
        self.explain = os.environ.get("MCTS_EXPLAIN", "0") == "1"
        self.last_decision = None

    # ── 公開API（AIコールバック） ──────────────────────────────────
    def __call__(self, my_side: BattleSide, opp_side: BattleSide, field: BattleField) -> Action:
        cur = my_side.active_idx
        a = self._choose(my_side, opp_side, field)
        self.sw_hist.append((cur, a.switch_to) if a.type == "switch" and a.switch_to is not None and a.switch_to >= 0 else None)
        return a

    def _choose(self, my_side: BattleSide, opp_side: BattleSide, field: BattleField) -> Action:
        me = my_side.active
        if not me.is_alive:
            return Action(type="pass")
        forced = _forced_charging_action(me)
        if forced:
            return forced

        cands = self._candidate_actions(my_side, opp_side, field)
        if self.prune_immune:
            cands = _prune_immune_moves(cands, my_side, opp_side, field)
        if self.fix40:
            cands = _prune_futile_moves(cands, my_side, opp_side, field)
        if len(cands) <= 1:
            return cands[0] if cands else self._fallback(my_side, opp_side, field)
        if self.mcts:
            return self._mcts_choose(my_side, opp_side, field, cands)
        if self.tree_search:
            scored = self.score_actions_tree(my_side, opp_side, field)
        elif self.adversarial:
            scored = self.score_actions_adversarial(my_side, opp_side, field)
        else:
            scored = self.score_actions(my_side, opp_side, field)
        best_a, best_v = max(scored, key=lambda x: x[1])
        # ②ドミナンス除去（リスク回避）：均衡値が最良からEPS内の手の中で、最悪応手値が最大の手を選ぶ。
        # ＝同等の上振れなら下振れの小さい手を採る。上振れが明確に大きい手（正当な読み）は残る
        # （EPSを超える差は対象外）。worst が無い手は均衡値で代替。
        worst = getattr(self, "_last_worst", None) or {}
        if self.tree_search and worst:
            near = [(a, v) for a, v in scored if v >= best_v - self.dominance_eps]
            if len(near) > 1:
                best_a, best_v = max(near, key=lambda av: worst.get(self._action_index(av[0]), av[1]))
        # メガ優越のタイブレーク：最良が「素の技」で同一技の「メガ版」が拮抗(EPS内)ならメガ版を採る。
        if (best_a.type == "move" and best_a.move_idx is not None and best_a.move_idx >= 0
                and not getattr(best_a, "do_mega", False)):
            for a, v in scored:
                if (a.type == "move" and a.move_idx == best_a.move_idx
                        and getattr(a, "do_mega", False) and v >= best_v - self.mega_tiebreak_eps):
                    return a
        return best_a

    def score_actions(self, my_side, opp_side, field):
        """各候補行動の推定勝率を返す [(Action, score), ...]（説明・可視化用）。"""
        belief = my_side.belief if my_side.belief is not None else OpponentBelief(self.loader, self.season)
        belief.observe_disclosure(my_side.opp_view)
        cands = self._candidate_actions(my_side, opp_side, field)
        if not cands:
            return []
        my_is_s1 = (my_side.field_idx == 0)
        configs = [self._sample_opp_config(opp_side, belief) for _ in range(self.K)]
        priors = {}
        if self.policy_fn is not None:
            try:
                priors = self.policy_fn(my_side, opp_side, field) or {}
            except Exception:
                priors = {}
        scored = []
        for act in cands:
            total = sum(self._evaluate(my_side, opp_side, field, act, cfg, my_is_s1)
                        for cfg in configs)
            score = total / len(configs)
            if priors:
                score += self.policy_weight * priors.get(self._action_index(act), 0.0)
            scored.append((act, score))
        return scored

    def score_actions_adversarial(self, my_side, opp_side, field):
        """現手番を同時手番ゼロ和ゲームとして解く。各自分手の「相手最善応手に対する価値」を返す。

        各決定化(相手構成サンプル)ごとに:
          ペイオフ行列 M[i][j] = 自分手i・相手手j を同時に打って depth ターン進めた評価
          → solve_zero_sum で相手の混合最善戦略 y を解き、各自分手の vs-y 価値を accumulate。
        K個の決定化で平均して返す（隠れ情報の不確実性を平均）。
        """
        from .selection import solve_zero_sum
        belief = my_side.belief if my_side.belief is not None else OpponentBelief(self.loader, self.season)
        belief.observe_disclosure(my_side.opp_view)
        my_cands = self._candidate_actions(my_side, opp_side, field)
        if len(my_cands) <= 1:
            return [(my_cands[0], 1.0)] if my_cands else []
        my_is_s1 = (my_side.field_idx == 0)
        priors = {}
        if self.policy_fn is not None:
            try:
                priors = self.policy_fn(my_side, opp_side, field) or {}
            except Exception:
                priors = {}
        agg = [0.0] * len(my_cands); nconf = 0
        hidden = ((os.environ.get("HIDDEN_SELECTION") != "0") and not self.oracle
                  and "bench" not in self.oracle_reveal)
        for _ in range(self.K):
            s1, s2 = (my_side, opp_side) if my_is_s1 else (opp_side, my_side)
            bs1, bs2, bfield = copy.deepcopy((s1, s2, field))
            dopp = bs2 if my_is_s1 else bs1; dme = bs1 if my_is_s1 else bs2
            if hidden:
                self._resample_hidden_bench(dopp, my_side.opp_view)
            cfg = self._sample_opp_config(dopp, belief)
            for poke, c in zip(dopp.party, cfg):
                if c is not None:
                    self._determinize(poke, c)
            opp_cands = self._candidate_actions(dopp, dme, bfield)
            if not opp_cands:
                continue
            opp_cands = self._limit_opp(opp_cands, dopp, dme, bfield)
            M = [[self._eval_joint(bs1, bs2, bfield, my_cands[i], opp_cands[j], my_is_s1)
                  for j in range(len(opp_cands))] for i in range(len(my_cands))]
            _x, y, _v = solve_zero_sum(M, iters=1500)
            for i in range(len(my_cands)):
                agg[i] += sum(M[i][j] * y[j] for j in range(len(opp_cands)))
            nconf += 1
        if nconf == 0:
            return self.score_actions(my_side, opp_side, field)
        out = []
        for i, act in enumerate(my_cands):
            sc = agg[i] / nconf
            if priors:
                sc += self.policy_weight * priors.get(self._action_index(act), 0.0)
            out.append((act, sc))
        return out

    def _limit_opp(self, opp_cands, dopp, dme, field):
        """相手候補手を opp_k 件に制限（計算量抑制）。policy_fn があれば上位、無ければ先頭。"""
        if len(opp_cands) <= self.opp_k:
            return opp_cands
        if self.policy_fn is not None:
            try:
                pr = self.policy_fn(dopp, dme, field) or {}
                opp_cands = sorted(opp_cands, key=lambda a: -pr.get(self._action_index(a), 0.0))
            except Exception:
                pass
        return opp_cands[:self.opp_k]

    def _eval_joint(self, bs1, bs2, bfield, my_act, opp_act, my_is_s1):
        """自分手・相手手を同時に強制し depth ターン進めて評価（決定化済み状態から）。"""
        cs1, cs2, cfield = copy.deepcopy((bs1, bs2, bfield))
        if my_is_s1:
            a1 = _ForcedFirst(my_act, self.rollout_ai); a2 = _ForcedFirst(opp_act, self.rollout_ai)
        else:
            a1 = _ForcedFirst(opp_act, self.rollout_ai); a2 = _ForcedFirst(my_act, self.rollout_ai)
        b = Battle(cs1, cs2, cfield)
        winner = b.resume(a1, a2, max_turns=self.depth)
        return self._score(b, winner, my_is_s1)

    # ── 深さ限定 expectiminimax（葉＝価値ネット直接採点） ──────────────
    def score_actions_tree(self, my_side, opp_side, field):
        """各自分手の「相手最善応手に対する、深さtree_depthの木の価値」を返す。

        tree_extend_k>0 なら選択的深化：まず tree_depth で全候補を評価し、上位 tree_extend_k 手だけを
        tree_depth+1 で精査（深い読みが要る“最善手の見極め”だけ深くする＝d3相当を高速化）。
        """
        belief = my_side.belief if my_side.belief is not None else OpponentBelief(self.loader, self.season)
        belief.observe_disclosure(my_side.opp_view)
        my_cands = self._candidate_actions(my_side, opp_side, field)
        if len(my_cands) <= 1:
            return [(my_cands[0], 1.0)] if my_cands else []
        res = self._tree_scores_pass(my_side, opp_side, field, belief, None, self.tree_depth)
        if res is None:
            self._last_worst = {}
            return self.score_actions(my_side, opp_side, field)
        scores, worst = res
        self._last_worst = worst   # 手ごとの最悪応手値（②ドミナンス除去で参照）
        if self.tree_extend_k and len(my_cands) > self.tree_extend_k:
            top = sorted(my_cands, key=lambda a: -scores.get(self._action_index(a), -1.0))[:self.tree_extend_k]
            restrict = {self._action_index(a) for a in top}
            deep = self._tree_scores_pass(my_side, opp_side, field, belief, restrict, self.tree_depth + 1)
            if deep:   # 深化した上位手のみを候補に（浅い手より弱いことが確定済み）
                dscores, dworst = deep
                self._last_worst = dworst
                return [(a, dscores[self._action_index(a)]) for a in top if self._action_index(a) in dscores]
        return [(a, scores[self._action_index(a)]) for a in my_cands if self._action_index(a) in scores]

    def _tree_scores_pass(self, my_side, opp_side, field, belief, restrict, depth):
        """tree_det 個の決定化で木を解き、{行動index: 平均価値} を返す。
        restrict=None で自分の全候補、集合指定でその行動indexのみを行（自分手）に使う。"""
        from .selection import solve_zero_sum
        my_is_s1 = (my_side.field_idx == 0)
        agg = {}; wst = {}; cnt = 0
        hidden = ((os.environ.get("HIDDEN_SELECTION") != "0") and not self.oracle
                  and "bench" not in self.oracle_reveal)
        for _ in range(self.tree_det):
            s1, s2 = (my_side, opp_side) if my_is_s1 else (opp_side, my_side)
            bs1, bs2, bfield = copy.deepcopy((s1, s2, field))
            dopp = bs2 if my_is_s1 else bs1; dme = bs1 if my_is_s1 else bs2
            if hidden:
                self._resample_hidden_bench(dopp, my_side.opp_view)
            cfg = self._sample_opp_config(dopp, belief)
            for poke, c in zip(dopp.party, cfg):
                if c is not None:
                    self._determinize(poke, c)
            opp_cands = self._topk_actions(dopp, dme, bfield, self.tree_k)
            all_mine = self._candidate_actions(dme, dopp, bfield)
            mine = [a for a in all_mine if self._action_index(a) in restrict] if restrict is not None else all_mine
            if not opp_cands or not mine:
                continue
            M = [[self._tree_value(bs1, bs2, bfield, a_my, a_op, my_is_s1, depth - 1)
                  for a_op in opp_cands] for a_my in mine]
            _x, y, _v = solve_zero_sum(M, iters=1500)
            y = self._opp_blend(y, opp_cands, dopp, dme, bfield)
            for i, a in enumerate(mine):
                ix = self._action_index(a)
                agg[ix] = agg.get(ix, 0.0) + sum(M[i][j] * y[j] for j in range(len(opp_cands)))
                wst[ix] = wst.get(ix, 0.0) + (min(M[i]) if M[i] else 0.0)   # この手の最悪応手値
            cnt += 1
        if cnt == 0:
            return None
        return ({ix: v / cnt for ix, v in agg.items()},
                {ix: w / cnt for ix, w in wst.items()})

    def _opp_blend(self, y, opp_cands, side, opp, field):
        """相手の混合戦略 y（maximin均衡）を、相手の方策prior（≒人間的に自然な手）とブレンド。
        opp_mix=1.0 で純maximin（従来）、<1.0 で「低確率の相手交代の過大評価」を是正。
        y_blend = b*y + (1-b)*prior。"""
        b = getattr(self, "opp_mix", 1.0)
        if b >= 1.0 or self.policy_fn is None or not opp_cands:
            return y
        try:
            pr = self.policy_fn(side, opp, field) or {}
        except Exception:
            return y
        p = [max(0.0, pr.get(self._action_index(a), 0.0)) for a in opp_cands]
        s = sum(p)
        if s <= 0:
            return y
        p = [pi / s for pi in p]
        return [b * y[j] + (1.0 - b) * p[j] for j in range(len(opp_cands))]

    def _topk_actions(self, side, opp, field, k):
        """side の候補手を上位 k 件に枝刈り。
        ベースは方策prior（≒採用率）。さらに相手対面に抜群を取れる攻撃技は加点して順位を上げ、
        サブウェポン（アイススピナー等）の見落としを防ぐ。低採用率の技まで過剰には警戒しない
        （加点は抜群技のみ・採用率の重みはbeliefサンプリングと方策priorが担保）。"""
        cands = self._candidate_actions(side, opp, field)
        if len(cands) <= k:
            return cands
        pr = {}
        if self.policy_fn is not None:
            try:
                pr = self.policy_fn(side, opp, field) or {}
            except Exception:
                pr = {}
        tgt = opp.active
        tgt_alive = tgt is not None and getattr(tgt, "is_alive", False)

        def _score(a):
            s = pr.get(self._action_index(a), 0.0)
            mv = getattr(a, "move", None)
            if tgt_alive and mv and mv.power and mv.category != "status":
                eff = get_type_effectiveness(mv.type, tgt.type1, tgt.type2)
                if eff >= 4.0:
                    s += self.se_bonus * 2
                elif eff >= 2.0:
                    s += self.se_bonus
            return s
        return sorted(cands, key=lambda a: -_score(a))[:k]

    def _tree_value(self, bs1, bs2, bfield, my_act, opp_act, my_is_s1, depth):
        """自分手・相手手を1ターン解決し、子状態を深さdepthで再帰評価（葉＝価値ネット）。"""
        from .selection import solve_zero_sum
        from . import damage as _dmg
        cs1, cs2, cfield = copy.deepcopy((bs1, bs2, bfield))
        if my_is_s1:
            a1 = _ForcedFirst(my_act, self.rollout_ai); a2 = _ForcedFirst(opp_act, self.rollout_ai)
        else:
            a1 = _ForcedFirst(opp_act, self.rollout_ai); a2 = _ForcedFirst(my_act, self.rollout_ai)
        b = Battle(cs1, cs2, cfield)
        _prev = _dmg._ROLL_OVERRIDE; _dmg._ROLL_OVERRIDE = self.tree_roll
        try:
            winner = b.resume(a1, a2, max_turns=1)   # 1ターンだけ解決
        finally:
            _dmg._ROLL_OVERRIDE = _prev
        if winner != 0 or not b.side1.has_alive():
            return self._score(b, winner, my_is_s1)
        if depth <= 0:
            return self._leaf_value(b, my_is_s1)
        # さらに1ターン展開（同時手番ゼロ和）
        me_sub = b.side1 if my_is_s1 else b.side2
        op_sub = b.side2 if my_is_s1 else b.side1
        my_next = self._topk_actions(me_sub, op_sub, b.field, self.tree_k)
        op_next = self._topk_actions(op_sub, me_sub, b.field, self.tree_k)
        if not my_next or not op_next:
            return self._leaf_value(b, my_is_s1)
        M = [[self._tree_value(b.side1, b.side2, b.field, am, ao, my_is_s1, depth - 1)
              for ao in op_next] for am in my_next]
        _x, yv, val = solve_zero_sum(M, iters=1000)
        yb = self._opp_blend(yv, op_next, op_sub, me_sub, b.field)
        if yb is not yv:   # ブレンド時は「ブレンド相手への最善応手」を局面価値とする
            val = max(sum(M[i][j] * yb[j] for j in range(len(op_next))) for i in range(len(my_next)))
        return val

    # ── IS-MCTS + Decoupled PUCT（深さの指数爆発を回避する選択的探索） ──────
    def _mcts_choose(self, my_side, opp_side, field, cands) -> Action:
        """mcts_sims 回のシミュレーションで根の手を選ぶ。最多訪問手を採用（AlphaZero流）。"""
        root, root_my, _ = self._build_mcts_root(my_side, opp_side, field, cands)
        self._last_worst = {}
        if not root_my:
            return Action(type="pass")
        if len(root_my) == 1:
            return root_my[0]
        meN = root["N"][0]; meW = root["W"][0]
        stats = []
        for a in root_my:
            ix = self._action_index(a); n = meN.get(ix, 0)
            q = (meW.get(ix, 0.0) / n) if n else -1.0
            stats.append((a, n, q))
        reason = "qselect" if self.qselect else "visit"
        if self.qselect:
            # 十分訪問された手の中でQ最大（少simでも“正しいQ”を拾う）
            maxN = max(n for _, n, _ in stats) or 1
            thr = max(self.qselect_min, int(self.qselect_frac * maxN))
            elig = [(a, n, q) for a, n, q in stats if n >= thr] or stats
            chosen = max(elig, key=lambda x: x[2])[0]
        else:
            # 従来：最多訪問（同一技の素/メガ拮抗時はメガ版へ）
            best_a, best_n, _ = max(stats, key=lambda x: x[1])
            chosen = best_a
            if (best_a.type == "move" and best_a.move_idx is not None and best_a.move_idx >= 0
                    and not getattr(best_a, "do_mega", False)):
                for a, n, q in stats:
                    if (a.type == "move" and a.move_idx == best_a.move_idx
                            and getattr(a, "do_mega", False) and n >= best_n * 0.9):
                        chosen = a; break
        pre = chosen
        if self.downside_guard:
            chosen = self._apply_downside_guard(my_side, opp_side, field, root_my, chosen, stats)
        if self.explain:
            tot = sum(n for _, n, _ in stats) or 1
            rootV = sum(meW.get(self._action_index(a), 0.0) for a, _, _ in stats) / tot
            top = _explain_top(stats, pre)
            self.last_decision = {
                "value": round(rootV, 3),
                "chosen": self._action_label(pre, my_side),
                "reason": reason,
                "cands": [{"a": self._action_label(a, my_side), "v": round(n / tot, 3),
                           "q": (round(q, 3) if q >= 0 else None)} for a, n, q in top],
            }
            # 下方ガードで交代へ差し替えた手番は、読み（探索の手）と実行した手を分けて残す（観戦画面の注記）
            if chosen is not pre:
                self.last_decision["exec"] = self._action_label(chosen, my_side)
                self.last_decision["reason"] = "downside_guard"
        return chosen

    def _action_label(self, a, side) -> str:
        """行動を人間可読ラベルへ（解説表示用）。"""
        if a.type == "switch":
            tgt = side.party[a.switch_to].name if 0 <= a.switch_to < len(side.party) else "?"
            return f"{tgt}に交代"
        if a.type == "move" and a.move_idx is not None and a.move_idx >= 0:
            mv = side.active.moves[a.move_idx] if a.move_idx < len(side.active.moves) else None
            nm = mv.name_jp if mv else "?"
            return ("メガ+" if getattr(a, "do_mega", False) else "") + nm
        return "様子見"

    def _downside_value(self, my_side, opp_side, field, a) -> float:
        """行動a の「最悪型」価値：相手型をK個サンプルし、各型で相手最善応手(自分価値最小)を取り、
        その最小値（最も不利な型）を返す。サンプリングに頼らず破滅的downsideを検出する。"""
        my_is_s1 = (my_side.field_idx == 0)
        belief = my_side.belief if my_side.belief is not None else OpponentBelief(self.loader, self.season)
        belief.observe_disclosure(my_side.opp_view)
        hidden = ((os.environ.get("HIDDEN_SELECTION") != "0") and not self.oracle
                  and "bench" not in self.oracle_reveal)
        worst = 1.0
        for _k in range(self.downside_k):
            s1, s2 = (my_side, opp_side) if my_is_s1 else (opp_side, my_side)
            b1, b2, bf = self._clone_state(s1, s2, field)
            dopp = b2 if my_is_s1 else b1
            dme = b1 if my_is_s1 else b2
            if hidden:
                self._resample_hidden_bench(dopp, my_side.opp_view)
            for poke, c in zip(dopp.party, self._sample_opp_config(dopp, belief)):
                if c is not None:
                    self._determinize(poke, c)
            opp_cands = [oc for oc in self._candidate_actions(dopp, dme, bf) if oc.type == "move"] \
                or self._candidate_actions(dopp, dme, bf)
            v_type = 1.0
            for oa in opp_cands:
                c1, c2, cf = self._clone_state(b1, b2, bf)
                winner = self._advance_turn(c1, c2, cf, a, oa, my_is_s1)
                v = _terminal_v(winner, my_is_s1) if (winner != 0 or not c1.has_alive()) \
                    else self._mcts_leaf_value(c1, c2, cf, my_is_s1)
                v_type = min(v_type, v)
            worst = min(worst, v_type)
        return worst

    def _apply_downside_guard(self, my_side, opp_side, field, root_my, chosen, stats=()) -> Action:
        """chosen と各控え交代の「最悪型」価値を比べ、交代が margin 以上勝るなら最良の交代へ上書き。
        stats=[(手, 訪問数, Q)]（版2・4で探索の Q を見る。search.rs apply_downside_guard と同じ）"""
        switches = [a for a in root_my if a.type == "switch"]
        if not switches:
            return chosen
        cand = ([chosen] if chosen not in switches else []) + switches
        ds = {id(a): self._downside_value(my_side, opp_side, field, a) for a in cand}
        best_sw = max(switches, key=lambda a: ds[id(a)])
        base = ds.get(id(chosen))
        if base is None:
            base = self._downside_value(my_side, opp_side, field, chosen)
        if ds[id(best_sw)] - base >= _dsg_margin(self.dsg, self.downside_margin):
            qc = next((q for a, _, q in stats if a is chosen), -1.0)
            qs = next((q for a, n, q in stats if a.type == "switch" and a.switch_to == best_sw.switch_to and n > 0), None)
            lowq = qs is not None and qc - qs > 0.10
            last = self.sw_hist[-1] if self.sw_hist else None
            back = last is not None and last[1] == my_side.active_idx and last[0] == best_sw.switch_to
            return best_sw if _dsg_allow(self.dsg, lowq, back) else chosen
        return chosen

    def choose_faint_switch(self, fainted_side, opp_side, field):
        """瀕死後の繰り出し先を価値ベースで選ぶ（＝交代のみ候補の通常選択）。
        各控えを『繰り出し→相手最善応手』で価値ネット評価し最良を返す。控え1匹なら自明・0なら None。
        Battle がこのAIを持つ実戦の繰り出しでのみ使用（シミュ内は高速ヒューリスティック）。"""
        benched = [i for i, p in enumerate(fainted_side.party)
                   if p.is_alive and i != fainted_side.active_idx]
        if not benched:
            return None
        if len(benched) == 1:
            return benched[0]
        best_idx, best_v = benched[0], -1.0
        for idx in benched:
            v = self._downside_value(fainted_side, opp_side, field, Action(type="switch", switch_to=idx))
            if v > best_v:
                best_v, best_idx = v, idx
        return best_idx

    def _clone_state(self, s1, s2, field):
        """MCTSシミュ用の独立コピー。fast_clone時は belief を deepcopy せず分離（シミュ中不使用）。"""
        if not self.fast_clone:
            return copy.deepcopy((s1, s2, field))
        b1, b2 = getattr(s1, "belief", None), getattr(s2, "belief", None)
        s1.belief = None; s2.belief = None
        try:
            cs1, cs2, cf = _fast_clone_state(s1, s2, field)
        finally:
            s1.belief = b1; s2.belief = b2
        return cs1, cs2, cf

    def _build_mcts_root(self, my_side, opp_side, field, cands):
        """mcts_sims回シミュして根ノードを構築し (root, root_my, my_is_s1) を返す。"""
        belief = my_side.belief if my_side.belief is not None else OpponentBelief(self.loader, self.season)
        belief.observe_disclosure(my_side.opp_view)
        my_is_s1 = (my_side.field_idx == 0)
        root_my = cands if cands is not None else self._candidate_actions(my_side, opp_side, field)
        root = self._new_node()
        if len(root_my) <= 1:
            return root, root_my, my_is_s1
        hidden = ((os.environ.get("HIDDEN_SELECTION") != "0") and not self.oracle
                  and "bench" not in self.oracle_reveal)
        for t in range(self.mcts_sims):
            s1, s2 = (my_side, opp_side) if my_is_s1 else (opp_side, my_side)
            cs1, cs2, cfield = self._clone_state(s1, s2, field)
            dopp = cs2 if my_is_s1 else cs1
            if hidden:
                self._resample_hidden_bench(dopp, my_side.opp_view)
            cfg = self._sample_opp_config(dopp, belief)
            for poke, c in zip(dopp.party, cfg):
                if c is not None:
                    self._determinize(poke, c)
            self._mcts_simulate(root, cs1, cs2, cfield, my_is_s1)
        return root, root_my, my_is_s1

    def score_actions_mcts(self, my_side, opp_side, field, cands=None):
        """根の各自分手の (Action, 訪問数+Q) を返す。可視化/選択共用。"""
        root, root_my, _ = self._build_mcts_root(my_side, opp_side, field, cands)
        if len(root_my) <= 1:
            return [(root_my[0], 1.0)] if root_my else []
        meN = root["N"][0]; meW = root["W"][0]
        out = []
        for a in root_my:
            ix = self._action_index(a)
            n = meN.get(ix, 0)
            q = (meW.get(ix, 0.0) / n) if n else 0.0
            out.append((a, n + q))   # 訪問数が主、Qで微小タイブレーク
        return out

    def mcts_policy(self, my_side, opp_side, field, temperature=1.0):
        """学習用：根の訪問分布πを {action_index: 確率} で返す。戻り (best_action, pi)。
        新MCTS(同時手番DUCT/regret)を教師信号に使うためのフック。"""
        cands = self._candidate_actions(my_side, opp_side, field)
        if not cands:
            return None, {}
        if len(cands) == 1:
            return cands[0], {self._action_index(cands[0]): 1.0}
        root, root_my, _ = self._build_mcts_root(my_side, opp_side, field, cands)
        meN = root["N"][0]
        counts = [(self._action_index(a), meN.get(self._action_index(a), 0)) for a in root_my]
        tot = sum(n for _, n in counts)
        if tot <= 0:
            return root_my[0], {ix: 1.0 / len(counts) for ix, _ in counts}
        if temperature and temperature > 0 and temperature != 1.0:
            w = [(ix, (n / tot) ** (1.0 / temperature)) for ix, n in counts]
            z = sum(x for _, x in w) or 1.0
            pi = {ix: x / z for ix, x in w}
        else:
            pi = {ix: n / tot for ix, n in counts}
        best = max(root_my, key=lambda a: meN.get(self._action_index(a), 0))
        return best, pi

    @staticmethod
    def _new_node():
        # R=累積後悔(regret-matching用), S=累積推定報酬(Exp3用)。side毎に[me,opp]。
        return {"N": [{}, {}], "W": [{}, {}], "P": [{}, {}],
                "R": [{}, {}], "S": [{}, {}],
                "children": {}, "total": 0, "expanded": False}

    def _policy_dict(self, side, opp, field):
        if self.policy_fn is None:
            return {}
        try:
            return self.policy_fn(side, opp, field) or {}
        except Exception:
            return {}

    def _expand_node(self, node, cs1, cs2, cfield, my_is_s1):
        me_s = cs1 if my_is_s1 else cs2
        op_s = cs2 if my_is_s1 else cs1
        node["P"][0] = self._policy_dict(me_s, op_s, cfield)
        node["P"][1] = self._policy_dict(op_s, me_s, cfield)
        node["expanded"] = True

    def _select(self, node, side, cands, depth=None):
        """side(0=自分,1=相手)の手を選び (idx, action, 選択確率) を返す。
        mcts_select で選択則を切替: duct=独立PUCT / regret=regret-matching / exp3=Exp3。"""
        mode = self.mcts_select
        if mode == "duct":
            ix, a = self._duct_select(node, side, cands)
            return ix, a, 1.0
        P = node["P"][side]; N = node["N"][side]; W = node["W"][side]
        # 各候補の (idx, action, Q, prior)
        items = []
        for a in cands:
            ix = self._action_index(a)
            n = N.get(ix, 0)
            q = (W.get(ix, 0.0) / n) if n else self.mcts_fpu
            p = max(P.get(ix, self.mcts_p_floor), self.mcts_p_floor)
            items.append((ix, a, q, p))
        if self.cand_topk and depth and len(items) > self.cand_topk:
            keep = sorted(items, key=lambda t: (-t[3], t[0]))[:self.cand_topk]
            visited = [t for t in items if N.get(t[0], 0) > 0 and t not in keep]
            items = keep + visited
        psum = sum(p for _, _, _, p in items) or 1.0
        if mode == "regret":
            R = node["R"][side]
            pos = {ix: max(0.0, R.get(ix, 0.0)) for ix, _, _, _ in items}
            Z = sum(pos.values())
            if Z > 0:
                sig = {ix: pos[ix] / Z for ix, _, _, _ in items}
            else:
                sig = {ix: 1.0 / len(items) for ix, _, _, _ in items}
            lam = self.rm_prior_mix
            sig = {ix: (1 - lam) * sig[ix] + lam * (p / psum) for ix, _, _, p in items}
            V = sum(sig[ix] * q for ix, _, q, _ in items)   # 現戦略の期待値
            for ix, _, q, _ in items:                        # 後悔を累積: r(a)=Q(a)-V
                R[ix] = R.get(ix, 0.0) + (q - V)
        else:  # exp3
            S = node["S"][side]; eta = self.exp3_eta
            logits = {}
            for ix, _, _, p in items:
                if ix not in S:                              # priorでウォームスタート(eta*S=log p)
                    S[ix] = (1.0 / eta) * math.log(max(p / psum, self.mcts_p_floor))
                logits[ix] = eta * S[ix]
            m = max(logits.values())
            ex = {ix: math.exp(logits[ix] - m) for ix in logits}
            Z = sum(ex.values()); g = self.exp3_gamma; K = len(items)
            sig = {ix: (1 - g) * ex[ix] / Z + g / K for ix in ex}
        ix, a = self._sample(items, sig)
        return ix, a, sig[ix]

    def _sample(self, items, sig):
        r = self._rng.random(); acc = 0.0
        for ix, a, _, _ in items:
            acc += sig[ix]
            if r <= acc:
                return ix, a
        ix, a, _, _ = items[-1]
        return ix, a

    def _duct_select(self, node, side, cands):
        """side(0=自分,1=相手)の手を独立PUCTで選ぶ。Q + c_puct*P*sqrt(ΣN)/(1+N)。"""
        P = node["P"][side]; N = node["N"][side]; W = node["W"][side]
        sq = math.sqrt(max(1, node["total"]))
        best = None; bix = None; bs = -1e18
        for a in cands:
            ix = self._action_index(a)
            n = N.get(ix, 0)
            q = (W.get(ix, 0.0) / n) if n else self.mcts_fpu
            p = P.get(ix, self.mcts_p_floor)
            s = q + self.c_puct * p * sq / (1 + n)
            if s > bs:
                bs = s; best = a; bix = ix
        return bix, best

    def _mcts_leaf_value(self, cs1, cs2, cfield, my_is_s1):
        if self.net_eval is not None:
            _, v1 = self.net_eval(cs1, cs2, cfield)
            return v1 if my_is_s1 else (1.0 - v1)
        if self.value_fn is not None:
            v1 = self.value_fn(cs1, cs2, cfield)
            return v1 if my_is_s1 else (1.0 - v1)
        a = sum(p.hp for p in cs1.party) / max(1, sum(p.max_hp for p in cs1.party))
        d = sum(p.hp for p in cs2.party) / max(1, sum(p.max_hp for p in cs2.party))
        v1 = max(0.0, min(1.0, 0.5 + 0.5 * (a - d)))
        return v1 if my_is_s1 else (1.0 - v1)

    def _advance_turn(self, cs1, cs2, cfield, a_me, a_op, my_is_s1):
        """決定化済み状態を1ターン分その場で進める（固定ロール）。戻り: winner(0=継続)。"""
        from . import damage as _dmg
        if my_is_s1:
            a1 = _ForcedFirst(a_me, self.rollout_ai); a2 = _ForcedFirst(a_op, self.rollout_ai)
        else:
            a1 = _ForcedFirst(a_op, self.rollout_ai); a2 = _ForcedFirst(a_me, self.rollout_ai)
        b = Battle(cs1, cs2, cfield)
        _prev = _dmg._ROLL_OVERRIDE; _dmg._ROLL_OVERRIDE = self.tree_roll
        try:
            return b.resume(a1, a2, max_turns=1)
        finally:
            _dmg._ROLL_OVERRIDE = _prev

    def _expand_with_value(self, node, cs1, cs2, cfield, my_is_s1):
        """net_eval使用時: 1状態のencode+ネットforwardをメモ化し、両者prior設定＋葉価値を返す。
        value_fn/policy_fnを個別に呼ぶ従来路の重複encode（3回→2回）を排除。結果はビット一致。"""
        memo = {}
        def ev(A, B):
            k = (id(A), id(B))
            r = memo.get(k)
            if r is None:
                r = self.net_eval(A, B, cfield)   # (policy_dict, value=P(A勝))
                memo[k] = r
            return r
        me_s = cs1 if my_is_s1 else cs2
        op_s = cs2 if my_is_s1 else cs1
        # この葉展開の3回encode間だけ calc_damage/_real_speed を共有（cfield固定・ポケモン不変）。
        # 展開ごとにクリアし、木のノード間でid再利用されても跨いだヒットが起きないようにする。
        _dmg_memo_begin()
        try:
            pol_me, _ = ev(me_s, op_s)
            pol_op, _ = ev(op_s, me_s)
            node["P"][0] = pol_me or {}
            node["P"][1] = pol_op or {}
            node["expanded"] = True
            _, v1 = ev(cs1, cs2)   # side1視点の価値（どちらの視点でも上の2呼びのいずれかとメモ共有）
        finally:
            _dmg_memo_end()
        return v1 if my_is_s1 else (1.0 - v1)

    def _mcts_simulate(self, root, cs1, cs2, cfield, my_is_s1):
        if not root["expanded"]:
            if self.net_eval is not None:
                self._expand_with_value(root, cs1, cs2, cfield, my_is_s1)
            else:
                self._expand_node(root, cs1, cs2, cfield, my_is_s1)
        node = root
        path = []   # [(node, idx_me, idx_op)]
        depth = 0
        v = None
        first_v = None   # 深さ1（=次ターン後）の状態価値（自分視点P(勝)）
        while True:
            me_s = cs1 if my_is_s1 else cs2
            op_s = cs2 if my_is_s1 else cs1
            my_cands = self._candidate_actions(me_s, op_s, cfield)
            opp_cands = self._opp_candidates(op_s, me_s, cfield, depth)
            if not my_cands or not opp_cands:
                v = self._mcts_leaf_value(cs1, cs2, cfield, my_is_s1); break
            idx_me, a_me, sg_me = self._select(node, 0, my_cands, depth)
            idx_op, a_op, sg_op = self._select(node, 1, opp_cands, depth)
            path.append((node, idx_me, idx_op, sg_me, sg_op))
            winner = self._advance_turn(cs1, cs2, cfield, a_me, a_op, my_is_s1)
            depth += 1
            if winner != 0 or not cs1.has_alive():
                v = _terminal_v(winner, my_is_s1)
                if depth == 1: first_v = v
                break
            key = (idx_me, idx_op)
            child = node["children"].get(key)
            if child is None:
                child = self._new_node()
                node["children"][key] = child
                if self.net_eval is not None:
                    v = self._expand_with_value(child, cs1, cs2, cfield, my_is_s1)
                else:
                    self._expand_node(child, cs1, cs2, cfield, my_is_s1)
                    v = self._mcts_leaf_value(cs1, cs2, cfield, my_is_s1)
                child["v"] = v
                if depth == 1: first_v = v
                break
            node = child
            if depth == 1: first_v = child.get("v", None)
            if depth >= self.mcts_max_depth:
                v = self._mcts_leaf_value(cs1, cs2, cfield, my_is_s1); break
        if self._track_depth:
            self._depth_hist.append(depth)
        # 次ターン価値ブレンド：ルートの自分手の評価のみ「末端Qと次ターン価値の混合」にする（相手側・深い節は従来）。
        # 直後に大きく価値を落とす手（無償死・反動相打ち等）はλ分だけ減点され、基礎的な違和感を回避する。
        lam = self.nextturn_lambda
        fv = first_v if first_v is not None else v
        v_root = (1.0 - lam) * v + lam * fv if lam > 0 else v
        exp3 = (self.mcts_select == "exp3")
        for k, (nd, im, io, sm, so) in enumerate(path):
            nd["total"] += 1
            nd["N"][0][im] = nd["N"][0].get(im, 0) + 1
            nd["W"][0][im] = nd["W"][0].get(im, 0.0) + (v_root if k == 0 else v)
            nd["N"][1][io] = nd["N"][1].get(io, 0) + 1
            nd["W"][1][io] = nd["W"][1].get(io, 0.0) + (1.0 - v)
            if exp3:   # 重要度重み付き推定報酬を累積: S(a)+=報酬/選択確率
                nd["S"][0][im] = nd["S"][0].get(im, 0.0) + v / max(sm, 1e-9)
                nd["S"][1][io] = nd["S"][1].get(io, 0.0) + (1.0 - v) / max(so, 1e-9)

    def _leaf_value(self, b, my_is_s1):
        """葉の状態を価値ネットで採点（無ければHP割合）。my視点のP(勝利)。"""
        if self.value_fn is not None:
            v1 = self.value_fn(b.side1, b.side2, b.field)
            return v1 if my_is_s1 else (1.0 - v1)
        return self._score(b, 0, my_is_s1)

    @staticmethod
    def _action_index(act) -> int:
        """legal_actions_indexed と整合: move=idx[+4でメガ] / switch=8+slot / struggle=11。"""
        if act.type == "switch":
            return 8 + act.switch_to
        if act.move_idx is not None and act.move_idx >= 0:
            return act.move_idx + (4 if getattr(act, "do_mega", False) else 0)
        return 11

    # ── 候補行動 ─────────────────────────────────────────────────
    def _opp_candidates(self, op_s, me_s, field, depth):
        c = self._candidate_actions(op_s, me_s, field)
        h = self.opp_act_hint
        if h is not None and depth < self.act_oracle_depth:
            f = [a for a in c if self._action_index(a) == h]
            if f:
                return f
        return c

    def _candidate_actions(self, my_side, opp_side, field) -> List[Action]:
        me = my_side.active
        # 反動ターン・あばれの固定中はその技だけ（交代・メガシンカも選べない。A01）
        fr = forced_recharge_action(me)
        if fr is not None:
            return [fr]
        # メガ可能なら「メガする/しない」を独立した選択肢として探索（勝率で比較）
        # collapse_mega=True: メガ石持ちは常にメガ前提（メガ無し重複を列挙しない＝分岐半減）
        can_mega = (me.mega_data is not None and not me.mega_evolved and not my_side.mega_used)
        mega_flags = (([True] if getattr(self, "collapse_mega", False) else [True, False])
                      if can_mega else [False])
        valid = [(i, mv) for i, mv in enumerate(me.moves) if mv is not None]
        valid = _filter_valid_by_lock(valid, me)
        pp_valid = _filter_by_pp(valid, me)
        # 価値0の設置技（既に設置済み/相手残り1体）は無駄行動なので候補から除外
        move_cands = [(i, mv) for i, mv in pp_valid
                      if not (mv.category == "status" and mv.name_jp in HAZARD_MOVES
                              and _hazard_value(mv.name_jp, my_side, opp_side, field) <= 0)]
        if not move_cands:
            move_cands = pp_valid  # 全て除外されたら元に戻す（手が無くなるのを防ぐ）
        out: List[Action] = []
        if not pp_valid:
            for dm in mega_flags:
                out.append(Action(type="move", move=_get_struggle(), move_idx=-1, do_mega=dm))
        else:
            for i, mv in move_cands:
                for dm in mega_flags:
                    out.append(Action(type="move", move=mv, move_idx=i, do_mega=dm))
        if not is_trapped(me, opp_side.active):
            for i, p in enumerate(my_side.party):
                if i != my_side.active_idx and p.is_alive:
                    out.append(Action(type="switch", switch_to=i))
        return out

    # ── 相手構成のサンプリングと適用（決定化） ────────────────────
    def _tpl(self, name):
        if name not in self._tpl_cache:
            self._tpl_cache[name] = self.loader.get_pokemon_template(name, self.season)
        return self._tpl_cache[name]

    # 使用率行のあるシーズンを新しい順に探す（種テンプレは season 引数で技/持ち物/特性を引く）。
    _MOVE_SEASONS = ("M-9", "M-8", "M-7", "M-6", "M-5", "M-4", "M-3", "M-2")

    def _tpl_playable(self, name):
        """技を持つテンプレート。self.season に使用率行が無い種で技0本の個体が
        できるのを防ぐ（M-6の200種のうち53種はM-2に行が無く、控えの再サンプルが
        技0本・特性''・持ち物None の「無害な相手」を木に入れていた）。"""
        key = ("playable", name)
        if key not in self._tpl_cache:
            t = self._tpl(name)
            if t is None or getattr(t, "top_moves", None):
                self._tpl_cache[key] = t
            else:
                alt = None
                for s in self._MOVE_SEASONS:
                    if s == self.season:
                        continue
                    c = self.loader.get_pokemon_template(name, s)
                    if c is not None and getattr(c, "top_moves", None):
                        alt = c
                        break
                self._tpl_cache[key] = alt or t
        return self._tpl_cache[key]

    def _resample_hidden_bench(self, dopp, opp_view) -> None:
        """隠れ選出：相手のまだ場に出ていない控えスロットの『種族』を見せ合い6体から
        サンプリングして差し替える（IS-MCTSを選出不確実性まで拡張）。
        seen済み(=場に出て確認済み)の種族はそのまま固定。activeは常にseen扱い。"""
        if len(getattr(dopp, "source6", dopp.party)) <= len(dopp.party):
            return                                         # 6体ソース未指定＝隠す控えなし(従来＝選出公開)
        seen = set()
        if opp_view is not None:
            seen = {n for n, k in opp_view.pokemon.items() if getattr(k, "seen", False)}
        seen.add(dopp.active.name)
        pool = [p.name for p in dopp.source6 if p.name not in seen]
        self._rng.shuffle(pool)
        pi = 0
        for i, p in enumerate(dopp.party):
            if i == dopp.active_idx:
                continue
            if p.name in seen or not p.is_alive:
                continue                                   # 確認済み or 倒れている→確定
            if pi >= len(pool):
                continue
            name = pool[pi]; pi += 1
            tpl = self._tpl_playable(name)
            if tpl is None:
                continue
            nb = build_from_template(tpl, self.loader, randomize=True)
            if not any(nb.moves or []):
                continue                                   # 技0本の個体は木に入れない
            dopp.party[i] = nb                             # 未登場控え＝無傷・満タンで差し替え

    def _sample_opp_config(self, opp_side, belief) -> List[Optional[dict]]:
        # ORACLE=1: 決定化をやめ、相手の真の型をそのまま探索に使う（完全情報AI）。
        # 「隠れ情報が全て見えたらどれだけ勝てるか」を測るための実験用スイッチ。
        # 隠れ情報推論の伸び代と、局面理解そのものの不足を切り分ける。
        if self.oracle:
            return [None] * len(opp_side.party)
        cfg = []
        for p in opp_side.party:
            pb = belief.ensure(p.name)
            if pb is None:
                cfg.append(None)
                continue
            b = pb.sample_build(self._rng) if getattr(belief, "joint", False) else None
            if b is not None:
                # 型まるごと。既知技は型に含まれている（矛盾する型は候補から外れている）
                cfg.append({
                    "ev": dict(zip("HABCDS", b["ev"])) if isinstance(b["ev"], list) else b["ev"],
                    "nature": b["nature"],
                    "item": b["item"] if pb.known_item is None else pb.known_item,
                    "ability": pb.known_ability or b.get("ability") or pb.sample_ability(self._rng),
                    "moves": list(b["moves"]),
                })
                continue
            ev, nat = pb.sample_spread(self._rng)
            cfg.append({
                "ev": ev, "nature": nat,
                "item": pb.sample_item(self._rng),
                "ability": pb.sample_ability(self._rng),
                "moves": pb.sample_moves(self._rng),
            })
        # 持ち物が消費・はたき落としで無くなったことは公開情報（opp_view.item_lost）。
        # 持ち物を戻すと、タスキを使い切った相手を探索の中で再びタスキ持ちとして読んでいた
        for c, p in zip(cfg, opp_side.party):
            if c is not None and getattr(belief.ensure(p.name), "item_lost", False):
                c["item"] = None
        if self.oracle_reveal:
            self._reveal(cfg, opp_side)
        return cfg

    def _reveal(self, cfg, opp_side) -> None:
        """oracle_reveal に挙げた要素だけ真値で上書きする（部分的な完全情報）。"""
        rv = self.oracle_reveal
        for c, p in zip(cfg, opp_side.party):
            if c is None:
                continue
            if "item" in rv:
                c["item"] = p.item
            if "ability" in rv:
                c["ability"] = p.ability
            if "moves" in rv:
                c["moves"] = [m.name_jp for m in p.moves if m is not None]
            if "spread" in rv:
                c["ev"], c["nature"] = p.evs, p.nature

    def _determinize(self, poke, c: dict) -> None:
        tpl = self._tpl(poke.name)
        if tpl is None:
            return
        # メガ/へんしん中は観測される形態のステータスを保持（再サンプルしない）
        if not poke.mega_evolved and not getattr(poke, "_transformed", False):
            ev, nat = c["ev"], c["nature"]
            up, dn = NATURE_MODS.get(nat, (None, None))
            def nm(k):
                return 1.1 if up == k else (0.9 if dn == k else 1.0)
            frac = (poke.hp / poke.max_hp) if poke.max_hp else 1.0
            poke.max_hp = calc_hp(tpl.base_hp, ev.get("H", 0))
            poke.attack = calc_stat(tpl.base_attack, ev.get("A", 0), 31, nm("attack"))
            poke.defense = calc_stat(tpl.base_defense, ev.get("B", 0), 31, nm("defense"))
            poke.sp_attack = calc_stat(tpl.base_sp_attack, ev.get("C", 0), 31, nm("sp_attack"))
            poke.sp_defense = calc_stat(tpl.base_sp_defense, ev.get("D", 0), 31, nm("sp_defense"))
            poke.speed = calc_stat(tpl.base_speed, ev.get("S", 0), 31, nm("speed"))
            poke.nature, poke.evs = nat, ev
            poke.hp = max(1, round(frac * poke.max_hp)) if poke.is_alive else 0
        if c.get("item") is not None:
            poke.item = c["item"]
        if c.get("ability"):
            poke.ability = c["ability"]
        if getattr(self, "fix40", False) and poke.status == "sleep":
            _resample_sleep(poke, self._rng)
        mvs = [self.loader.get_move(m) for m in c.get("moves", [])]
        mvs = [m for m in mvs if m is not None]
        if mvs:
            poke.moves = mvs
            poke.pp = [(m.pp or 5) for m in mvs]
            names = {m.name_jp for m in mvs}
            for attr in ("last_used_move", "choice_locked_move", "locked_move",
                         "disabled_move", "charging_move"):
                if getattr(poke, attr, None) is not None and getattr(poke, attr) not in names:
                    setattr(poke, attr, None)

    # ── ロールアウト評価 ──────────────────────────────────────────
    def _evaluate(self, my_side, opp_side, field, action, cfg, my_is_s1) -> float:
        s1, s2 = (my_side, opp_side) if my_is_s1 else (opp_side, my_side)
        cs1, cs2, cfield = copy.deepcopy((s1, s2, field))
        copp = cs2 if my_is_s1 else cs1
        for poke, c in zip(copp.party, cfg):
            if c is not None:
                self._determinize(poke, c)
        b = Battle(cs1, cs2, cfield)
        my_ai = _ForcedFirst(action, self.rollout_ai)
        if self.roll_pessimism is not None:
            from . import damage as _dmg
            _prev = _dmg._ROLL_OVERRIDE
            _dmg._ROLL_OVERRIDE = self.roll_pessimism
            try:
                if my_is_s1:
                    winner = b.resume(my_ai, self.rollout_ai, max_turns=self.depth)
                else:
                    winner = b.resume(self.rollout_ai, my_ai, max_turns=self.depth)
            finally:
                _dmg._ROLL_OVERRIDE = _prev
        elif my_is_s1:
            winner = b.resume(my_ai, self.rollout_ai, max_turns=self.depth)
        else:
            winner = b.resume(self.rollout_ai, my_ai, max_turns=self.depth)
        return self._score(b, winner, my_is_s1)

    def _score(self, b, winner, my_is_s1) -> float:
        if winner == 0 and not b.side1.has_alive():
            return 0.5
        if winner == 1:
            return 1.0 if my_is_s1 else 0.0
        if winner == 2:
            return 0.0 if my_is_s1 else 1.0
        # 打ち切り → 学習価値関数があればそれで葉を評価（長期的価値）
        if self.value_fn is not None:
            v1 = self.value_fn(b.side1, b.side2, b.field)  # P(side1勝利)
            return v1 if my_is_s1 else (1.0 - v1)
        # 価値関数が無ければ 残HP割合の差 ＋ 設置技の残存価値（ゲーム終了までのリターン）
        my_s = b.side1 if my_is_s1 else b.side2
        op_s = b.side2 if my_is_s1 else b.side1
        a = sum(p.hp for p in my_s.party) / max(1, sum(p.max_hp for p in my_s.party))
        d = sum(p.hp for p in op_s.party) / max(1, sum(p.max_hp for p in op_s.party))
        haz = self._hazard_credit(b.field, op_s) - self._hazard_credit(b.field, my_s)
        return max(0.0, min(1.0, 0.5 + 0.5 * (a - d) + haz))

    @staticmethod
    def _hazard_credit(field, side) -> float:
        """そのサイドに設置された設置技の残存価値（今後の交代で効く）。控えが居る時のみ。"""
        if sum(1 for p in side.party if p.is_alive) <= 1:
            return 0.0
        idx = side.field_idx
        v = 0.0
        if field.stealth_rock[idx]:
            v += 0.03
        v += 0.02 * field.spikes[idx]
        v += 0.02 * field.toxic_spikes[idx]
        return v


def make_nested_search(loader: DataLoader, season: str = "M-2",
                       outer=(12, 40), inner=(2, 8), seed: int = 0) -> "SearchAI":
    """再帰探索（2段ネスト）の SearchAI を構築する。

    外側 SearchAI のロールアウト方策に、予算を絞った内側 SearchAI を用いる
    （内側のロールアウトは HeuristicAI ＝ 再帰は2段で打ち止め）。ロールアウト中の
    両者がより賢く打つ前提で評価するため精度が上がりうるが、計算量は大幅増（opt-in）。
    outer/inner = (rollouts, depth)。
    """
    inner_ai = SearchAI(loader, rollouts=inner[0], depth=inner[1], season=season,
                        rollout_ai=HeuristicAI(), seed=seed + 1)
    return SearchAI(loader, rollouts=outer[0], depth=outer[1], season=season,
                    rollout_ai=inner_ai, seed=seed)
