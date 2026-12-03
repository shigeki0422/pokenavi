"""バトル状態の特徴量化（学習価値関数の入力）。

設計原則: 「特徴量 ⊇ プレイヤーが認知できる公開/推定情報」。
side1 視点で P(side1勝利) を予測する用のベクトルを返す。

v6: わざ・特性表現を拡張、画面/おいかぜ/しんぴのまもり、実効速度の完全化。
- 個体: 生存/HP/タイプ/状態異常/全6実数値/持ち物8/特性16カテゴリ/メガ/攻撃タイプ網羅18/能力フラグ10
- 期待ダメージ行列（相手画面で半減補正）、すばやさ上回り3×3（スカーフ/おいかぜ/天候/TR反転を反映）
- 開示情報、天候/フィールド/TR/重力/設置 ＋ 画面(R/LS/AV)/おいかぜ/しんぴのまもり
"""
import os
from typing import List

from .data import get_type_effectiveness
from .damage import calc_damage
from .items import get_speed_item_multiplier
from .ability_categories import (CATEGORIES as _ABIL_CATS, ABILITY_CAT_BITS as _ABIL_CAT_BITS,
                                 SPECIES_PRIOR_CATS as _SPECIES_PRIOR_CATS)

_N_ABIL_CATS = len(_ABIL_CATS)
_ZERO_ABIL_CATS = [0.0] * _N_ABIL_CATS

def _ability_cats(p, opp_belief=False):
    """特性の効果カテゴリベクトル（与えられた状態の実特性）。
    不完全情報は呼び出し側の決定化（相手の隠れ情報をbeliefからサンプル）で担保するため、
    ここでは状態どおりに符号化する。決定化済み状態なら相手特性=サンプル値（真値ではない）。"""
    return [float(b) for b in _ABIL_CAT_BITS.get(p.ability, _ZERO_ABIL_CATS)]

TYPES = ["ノーマル", "ほのお", "みず", "でんき", "くさ", "こおり", "かくとう", "どく",
         "じめん", "ひこう", "エスパー", "むし", "いわ", "ゴースト", "ドラゴン",
         "あく", "はがね", "フェアリー"]
_TI = {t: i for i, t in enumerate(TYPES)}
_WEATHER = {None: 0, "rain": 1, "sun": 2, "sunny": 2, "sandstorm": 3, "hail": 4, "snow": 4}
_STATUS = {"paralysis": 0, "sleep": 1, "freeze": 2, "burn": 3, "poison": 4, "badpoison": 4}
_STAGES = ["stage_attack", "stage_defense", "stage_sp_attack", "stage_sp_defense", "stage_speed",
           "stage_accuracy", "stage_evasion"]   # v7: 命中・回避ランク追加

# 持ち物効果カテゴリ
_ITEM_FLAGS = [
    {"きあいのタスキ"}, {"たべのこし"}, {"オボンのみ"}, {"ラムのみ", "カゴのみ"},
    {"シュカのみ", "ハバンのみ", "ソクノのみ", "ヨロギのみ"},
    {"しんぴのしずく", "じしゃく", "とけないこおり", "りゅうのキバ", "やわらかいすな",
     "するどいくちばし", "くろいメガネ", "まがったスプーン", "ようせいのハネ", "メタルコート", "のろいのおふだ"},
    {"こだわりスカーフ"}, {"ひかりのこな"},
]
# 特徴量v2（FEAT_V2=1）: M-6 TOP50 の非メガ持ち物使用率のうち 29%(1,022%pt) が上の8カテゴリで
# 1bitも立たず、ネットからは「無持ち物」と同じに見えていた。実測で寄与の大きい順に10カテゴリ追加する。
# 既定OFF＝905次元のまま（本番ネット az_net_np.json との互換を保つ）。ONで 905→965。
_ITEM_FLAGS_V2 = [
    {"いのちのたま"},                                                    # 反動火力 266%pt
    {"ひかりのねんど"},                                                  # 画面延長 205
    {"ゴツゴツメット"},                                                  # 接触ダメージ返し 199
    {"ふうせん"},                                                        # じめん無効 85
    {"しめったいわ", "あついいわ", "さらさらいわ", "つめたいいわ"},        # 天候延長 57
    {"サイコシード", "グラスシード", "エレキシード", "ミストシード"},      # フィールド登場強化 70
    {"ノーマルジュエル", "たつじんのおび"},                               # 初撃/抜群強化 42
    {"しろいハーブ"},                                                    # 能力低下リセット 22
    {"レッドカード", "だっしゅつボタン"},                                 # 強制交代 10
    {"ピントレンズ", "するどいツメ"},                                     # 急所率上昇
]
# 既存カテゴリの取りこぼし（次元は増えない。v2でのみ合流させる）
_TYPE_BOOST_V2 = {"きせきのタネ", "グランドコート"}                       # →カテゴリ5(タイプ強化)
_HALF_BERRY_V2 = {"ヨプのみ", "リンドのみ", "カシブのみ", "リリバのみ",
                  "イトケのみ", "オッカのみ", "ビアーのみ", "バンジのみ",
                  "ウタンのみ", "タンガのみ", "ナモのみ", "ホズのみ",
                  "ロゼルのみ", "シャンプのみ", "ヤチェのみ", "ヨプのみ"}   # →カテゴリ4(半減きのみ)
# v2 を既定ON（905→965次元）。本番ネットも965次元へ差し替え済み。
# FEAT_V2=0 で旧905次元に戻せる（Rust 側 features.rs の N_ITEM_FLAGS も 8 に戻すこと）。
FEAT_V2 = os.environ.get("FEAT_V2", "1") == "1"
if FEAT_V2:
    _ITEM_FLAGS = [f | _TYPE_BOOST_V2 if "しんぴのしずく" in f else
                   f | _HALF_BERRY_V2 if "シュカのみ" in f else f
                   for f in _ITEM_FLAGS]
    _ITEM_FLAGS = _ITEM_FLAGS + _ITEM_FLAGS_V2
# 特性効果カテゴリ（16）: 情報系/条件発動/タイプ干渉/攻撃リスク
_ABIL_FLAGS = [
    {"いかく"},                                                   # いかく
    {"あめふらし", "すなおこし", "ゆきふらし"},                    # 天候設置
    {"さいせいりょく"},                                            # 再生
    {"がんじょう", "ばけのかわ", "マルチスケイル", "マジックガード"},  # 耐え/削り耐性
    {"すなかき", "ようりょくそ", "すいすい", "ゆきかき"},            # 天候加速
    {"いたずらごころ"},                                            # 優先度+1(変化)
    {"マジックミラー", "ミラーアーマー", "おうごんのからだ"},        # 相手変化技を無効/反射
    {"イリュージョン"},                                            # 身元偽装
    {"ふゆう"},                                                    # 地面無効
    {"もらいび"},                                                  # 炎吸収
    {"かんそうはだ", "すいほう"},                                  # 水関連
    {"さめはだ", "ほのおのからだ", "どくしゅ", "どくげしょう", "のろわれボディ"},  # 攻撃/接触にリスク
    {"てんねん"},                                                  # 能力ランク無視
    {"かたやぶり", "きもったま"},                                  # 特性/無効貫通
    {"じゅうなん", "ふみん", "しぜんかいふく", "シンクロ", "リーフガード"},  # 状態異常耐性/治癒
    {"へんげんじざい", "バトルスイッチ", "マイティチェンジ"},      # フォルム/タイプ変化
]

# わざ分類（能力フラグ用・代表例）
_M_SETUP = {"つるぎのまい", "りゅうのまい", "ちょうのまい", "めいそう", "わるだくみ", "からをやぶる",
            "てっぺき", "ビルドアップ", "とぐろをまく", "こうそくいどう", "ロックカット", "アシッドボム",
            "はらだいこ", "めざましビンタ", "つめとぎ", "コットンガード", "とける",
            "コスモパワー", "せいちょう"}   # v3: 積み技の取りこぼし（次元は増えない）
_M_RECOVER = {"はねやすめ", "じこさいせい", "なまける", "つきのひかり", "あさのひざし", "こうごうせい",
              "タマゴうみ", "ねむる", "じこあんじ", "ミルクのみ", "なかまづくり", "いのちがけ"}
_M_HAZARD = {"ステルスロック", "まきびし", "どくびし", "ねばねばネット"}
_M_PHAZE = {"ドラゴンテール", "ともえなげ", "ほえる", "ふきとばし"}
_M_PIVOT = {"とんぼがえり", "ボルトチェンジ", "クイックターン"}
_M_PROTECT = {"まもる", "みきり", "キングシールド", "トーチカ", "ニードルガード", "スレッドトラップ", "がまん"}
_M_TWOTURN = {"ソーラービーム", "ソーラーブレード", "とびはねる", "あなをほる", "ダイビング", "そらをとぶ",
              "ロケットずつき", "はかいこうせん", "ギガインパクト", "メテオビーム", "ジオコントロール"}
_M_TRAP = {"バインド", "まきつく", "しめつける", "かなしばり", "くろいまなざし", "ほのおのうず",
           "うずしお", "すなじごく", "マグマストーム", "サンダープリズン", "とおせんぼう", "ありじごく"}
_M_STATUS = {"でんじは", "おにび", "どくどく", "どくのこな", "しびれごな", "ねむりごな", "キノコのほうし",
             "さいみんじゅつ", "へびにらみ", "あくび", "ちょうおんぱ", "どくガス", "やどりぎのタネ", "あまえる"}

# ── 特徴量v3: 変化技クラスの追加（FEAT_V3、既定ON） ──
# 実測: M-6 上位50種の変化技使用率のうち 32%(4,217%pt) が既存クラスのどれにも入らず、
# ネットからは「持っていない」のと同じに見えていた（アンコール707 / ちょうはつ426 /
# 壁3種600 / みちづれ298 / みがわり289 %pt ほか）。ユーザー評価軸の
# 「変化技をうまく使えず単に殴るだけ」に直結する情報が入力に無い状態だった。
_M3_LOCK = {"ちょうはつ", "アンコール", "いちゃもん", "ふういん"}          # 行動制限 1,133%pt
_M3_SCREEN = {"リフレクター", "ひかりのかべ", "オーロラベール"}            # 壁 600
_M3_SUBST = {"みがわり"}                                                  # 289
_M3_ITEMTRICK = {"トリック", "すりかえ", "どろぼう"}                      # 持ち物干渉 242
_M3_EXIT = {"みちづれ", "おきみやげ", "すてゼリフ", "さいきのいのり",
            "いやしのねがい", "ほろびのうた", "バトンタッチ"}              # 退場支援 785
_M3_DELAY = {"ねがいごと", "いたみわけ"}                                  # 遅延回復・分配 457
_M3_RESET = {"くろいきり", "みずびたし", "ハロウィン", "もりののろい", "のろい"}  # リセット/タイプ改変 423
_M3_FIELD = {"トリックルーム", "ミストフィールド", "エレキフィールド",
             "グラスフィールド", "サイコフィールド"}                       # 場操作

# ── 量的特徴（最大威力技の性質）──
# タイプ別の最大威力しか入力に無いため、ネットからは オーバーヒート(130) が
# かえんほうしゃ(90) より常に良く見える（C2段下降・命中90が見えない）。
_M3_RECOIL = {"すてみタックル", "フレアドライブ", "ボルテッカー", "ウェーブタックル",
              "ブレイブバード", "ウッドハンマー", "もろはのずつき", "ワイルドボルト",
              "はめつのひかり", "てっていこうせん"}                        # battle._apply_recoil と同一
_M3_SELFDROP = {"オーバーヒート", "リーフストーム", "りゅうせいぐん", "しんくうは",
                "インファイト", "はかいこうせん", "ギガインパクト", "ばかぢから",
                "ブレイズキック", "きあいだま", "サイコブースト", "だいばくはつ"}
_M3_HITS = {"トリプルアクセル": 3.0, "タネマシンガン": 3.0, "ロックブラスト": 3.0,
            "つららばり": 3.0, "ミサイルばり": 3.0, "スケイルショット": 3.0,
            "ボーンラッシュ": 3.0, "とげキャノン": 3.0, "アームハンマー": 1.0,
            "ダブルアタック": 2.0, "にどげり": 2.0, "ダブルウイング": 2.0,
            "ゴッドバード": 1.0, "ネズミざん": 6.513}
FEAT_V3 = os.environ.get("FEAT_V3", "1") == "1"
_N_M3 = 12 if FEAT_V3 else 0     # 技クラス8 + 量的4


def switch_wins_1v1_split(first_in, rest_in, out_f, hp_frac, faster) -> bool:
    """着地の1発(first_in)と以降の被ダメ(rest_in)を分けた1v1撃ち合いモデル。
    交代先がメガ進化する場合：着地はメガ前(first_in)、次ターン以降はメガ後(rest_in)で被弾する想定。"""
    import math as _m
    if out_f <= 1e-6:
        return False
    ko = _m.ceil(1.0 / min(out_f, 1.0))      # 相手を倒すのに要する攻撃回数（与≥1.0で1発）
    extra = (ko - 1) if faster else ko        # 着地以降に受ける被弾回数
    return hp_frac > first_in + rest_in * extra


def switch_wins_1v1(in_f, out_f, hp_frac, faster) -> bool:
    """交代先が相手との1v1に勝てるか＝真の有利交代（着地1発＋速度の撃ち合い）。
    例: 被0.87/与0.74/HP1.0/速い → 倒すのに2発・その間に2発被弾(1.74>1.0)で先に落ちる→False。"""
    if in_f <= 1e-6 and out_f > 1e-6:
        return True
    return switch_wins_1v1_split(in_f, in_f, out_f, hp_frac, faster)


def _move_frac(att, deff, mv, field, def_side=None) -> float:
    """指定技1つの deff への期待与ダメ割合（連続技合計・画面半減反映）。変化技/Noneは0。"""
    if att is None or deff is None or not att.is_alive or not deff.is_alive:
        return 0.0
    if mv is None or not getattr(mv, "power", None) or mv.category == "status":
        return 0.0
    from .battle import MULTI_HIT_2, MULTI_HIT_3, MULTI_HIT_RANDOM_25
    try:
        n = mv.name_jp
        if n in MULTI_HIT_3:
            sv = getattr(att, "_multi_hit_index", 0); d = 0.0
            for hi in range(3):
                att._multi_hit_index = hi; d += calc_damage(att, deff, mv, field, random_roll=0.925)
            att._multi_hit_index = sv
        else:
            d = calc_damage(att, deff, mv, field, random_roll=0.925)
            if n in MULTI_HIT_2:
                d *= 2
            elif n in MULTI_HIT_RANDOM_25:
                d *= 5 if getattr(att, "ability", "") == "スキルリンク" else 3
        if def_side is not None:
            if mv.category == "physical" and (def_side.reflect or def_side.aurora_veil):
                d *= 0.5
            elif mv.category == "special" and (def_side.light_screen or def_side.aurora_veil):
                d *= 0.5
        return min(1.5, d / max(1, deff.max_hp))
    except Exception:
        return 0.0


def _best_move_vs(att, deff, field):
    """att の deff への最大与ダメ技（MoveData）。無ければNone。"""
    best = None; bv = -1.0
    for mv in (getattr(att, "moves", None) or []):
        if mv and getattr(mv, "power", None) and mv.category != "status":
            fv = _move_frac(att, deff, mv, field)
            if fv > bv:
                bv = fv; best = mv
    return best


def _switch_block(my_o, my_active, opp_active, field, my_side, opp_side) -> List[float]:
    """自分の控え2体について交代読みの特徴を返す（各4次元）：
      [読み技被ダメ(相手の対自分アクティブ最大打点技を控えに当てた割合),
       その技が来る前提で交代優位(1v1勝ち), 最悪(控えへの最大打点)前提で交代優位, 控えが相手より速い]。
    相手の攻撃を読んで交代する判断（例: 相手ガブのげきりんはアシレーヌに0）を学習可能にする。"""
    out: List[float] = []
    mstar = _best_move_vs(opp_active, my_active, field) if (opp_active and my_active) else None
    ospd = _real_speed(opp_active, opp_side, field) if opp_active else -1.0
    for b in my_o[1:3]:   # 控え2体
        if b is None or not b.is_alive or opp_active is None:
            out += [0.0, 0.0, 0.0, 0.0]; continue
        anti_in = _move_frac(opp_active, b, mstar, field, my_side)              # 読み技の被ダメ
        max_in = _expected_frac(opp_active, b, field, my_side, multi_hit=True)   # 控えへの最大被ダメ
        out_f = _expected_frac(b, opp_active, field, opp_side, multi_hit=True)   # 控えの与ダメ
        bspd = _real_speed(b, my_side, field)
        faster = (bspd >= ospd) if ospd >= 0 else True
        hp = b.hp / max(1, b.max_hp)
        # 読み交代の1v1：着地(1ターン目)は読み技anti_in、2ターン目以降は控えへの最大打点max_inで撃ち合う
        wins_read = switch_wins_1v1_split(anti_in, max_in, out_f, hp, faster)
        # 最悪：初手から最大打点で撃たれる前提
        wins_worst = switch_wins_1v1(max_in, out_f, hp, faster)
        out += [anti_in,
                1.0 if wins_read else 0.0,
                1.0 if wins_worst else 0.0,
                1.0 if faster else 0.0]
    return out


# リーフ展開スコープの計算メモ（MCTSの1葉展開で encode_state を3回呼ぶ間、同一(att,deff,def_side)の
# calc_damage / _real_speed を共有してビット一致のまま重複計算を排除する）。
# None=無効（解析/テスト/学習の既定）。SearchAI が展開の直前に dmg_memo_begin()、直後に dmg_memo_end() で囲む。
# ポケモンオブジェクトはターン間で変異し MCTS木のノード間でid再利用されるため、展開ごとに必ずクリアする。
_DMG_MEMO = None


def dmg_memo_begin():
    """リーフ展開スコープのメモを有効化（新しい空dictにクリア）。"""
    global _DMG_MEMO
    _DMG_MEMO = {}


def dmg_memo_end():
    """メモを無効化（次の展開まで持ち越さない＝スタールヒット防止）。"""
    global _DMG_MEMO
    _DMG_MEMO = None


def _att_memo_safe(att, memo) -> bool:
    """att→任意deff の calc_damage に副作用（じゅうでん/エレクトロモーフ消費・きまぐレーザーの
    乱数消費）が無いか。消費フラグは変化するため毎回live判定、きまぐレーザー有無はattごとにキャッシュ。
    ※calc_damage の attacker 変異は charged/_electromorphosis_charged のみ（damage.py全走査で確認）。"""
    if getattr(att, "charged", False):   # でんき技で消費されうる（副作用あり）
        return False
    if getattr(att, "_electromorphosis_charged", False):   # エレクトロモーフ帯電も消費される
        return False
    uk = ("kmg", id(att))
    c = memo.get(uk)
    if c is None:
        c = not any(m is not None and m.name_jp == "きまぐレーザー" for m in att.moves)
        memo[uk] = c
    return c


def _expected_frac(att, deff, field, def_side=None, multi_hit=False) -> float:
    """att→deff の最大与ダメージをHP割合で。相手側 def_side の画面で半減を反映。
    multi_hit=True で連続技(トリプルアクセル/タネマシンガン等)を合計ヒット分で見積もる
    （encode_stateの特徴量は既定False＝学習時と同じ初撃のみ＝ネット不変。解析/表示はTrue）。"""
    if att is None or deff is None or not att.is_alive or not deff.is_alive:
        return 0.0
    # calc_damage は純粋関数ではない（じゅうでん消費/半減きのみ消費/きまぐレーザーの乱数）。
    # 副作用が起きうる組では memo せず毎回実行し、ビット一致のまま副作用列を保つ。
    # 消費されうるのは deff の半減きのみ(消費で item=None)＝「〜のみ」所持時のみ除外。
    memo = _DMG_MEMO
    use = (memo is not None and not multi_hit
           and not (deff.item is not None and deff.item.endswith("のみ"))
           and _att_memo_safe(att, memo))
    if use:
        mk = (id(att), id(deff), id(def_side))
        cached = memo.get(mk)
        if cached is not None:
            return cached
    _v = _expected_frac_calc(att, deff, field, def_side, multi_hit)
    if use:
        memo[mk] = _v
    return _v


def _expected_frac_calc(att, deff, field, def_side, multi_hit) -> float:
    if multi_hit:
        from .battle import MULTI_HIT_2, MULTI_HIT_3, MULTI_HIT_RANDOM_25
    best = 0.0
    for mv in att.moves:
        if mv and mv.power and mv.category != "status":
            try:
                d = calc_damage(att, deff, mv, field, random_roll=0.925)
                if multi_hit:
                    n = mv.name_jp
                    if n in MULTI_HIT_3:                       # トリプルアクセル: 威力20/40/60
                        saved = getattr(att, "_multi_hit_index", 0)
                        d = 0.0
                        for hi in range(3):
                            att._multi_hit_index = hi
                            d += calc_damage(att, deff, mv, field, random_roll=0.925)
                        att._multi_hit_index = saved
                    elif n in MULTI_HIT_2:
                        d *= 2
                    elif n in MULTI_HIT_RANDOM_25:
                        d *= 5 if getattr(att, "ability", "") == "スキルリンク" else 3
                if def_side is not None:
                    if mv.category == "physical" and (def_side.reflect or def_side.aurora_veil):
                        d *= 0.5
                    elif mv.category == "special" and (def_side.light_screen or def_side.aurora_veil):
                        d *= 0.5
                f = d / max(1, deff.max_hp)
            except Exception:
                f = 0.0
            if f > best:
                best = f
    return min(1.5, best)


def _move_features(p) -> List[float]:
    """攻撃タイプ網羅18 ＋ 能力フラグ10（p.moves から算出）。"""
    cover = [0.0] * len(TYPES)
    pri = setup = recover = hazard = phaze = pivot = protect = twoturn = trap = status = 0.0
    for mv in (p.moves or []):
        if not mv:
            continue
        nm = mv.name_jp
        if mv.power and mv.category != "status" and mv.type in _TI:
            v = min(1.5, mv.power / 120.0)
            if v > cover[_TI[mv.type]]:
                cover[_TI[mv.type]] = v
            if mv.priority and mv.priority > 0:
                pri = 1.0
        if nm in _M_SETUP: setup = 1.0
        if nm in _M_RECOVER: recover = 1.0
        if nm in _M_HAZARD: hazard = 1.0
        if nm in _M_PHAZE: phaze = 1.0
        if nm in _M_PIVOT: pivot = 1.0
        if nm in _M_PROTECT: protect = 1.0
        if nm in _M_TWOTURN: twoturn = 1.0
        if nm in _M_TRAP: trap = 1.0
        if nm in _M_STATUS: status = 1.0
    base = cover + [pri, setup, recover, status, hazard, phaze, pivot, protect, twoturn, trap]
    if not FEAT_V3:
        return base
    mv = [m for m in (p.moves or []) if m]
    names = {m.name_jp for m in mv}
    cls = [1.0 if (names & g) else 0.0 for g in
           (_M3_LOCK, _M3_SCREEN, _M3_SUBST, _M3_ITEMTRICK,
            _M3_EXIT, _M3_DELAY, _M3_RESET, _M3_FIELD)]
    # 量的: 最大威力の攻撃技1本の性質。タイプ別最大威力だけでは
    # 「命中90でC2段下がる130」と「命中100で下降なしの90」が区別できない。
    atk = [m for m in mv if m.power and m.category != "status"]
    if atk:
        best = max(atk, key=lambda m: (m.power or 0))
        acc = (best.accuracy if best.accuracy else 100) / 100.0
        recoil = 1.0 if best.name_jp in _M3_RECOIL else 0.0
        drop = 1.0 if best.name_jp in _M3_SELFDROP else 0.0
        hits = min(2.0, _M3_HITS.get(best.name_jp, 1.0) / 3.0)
    else:
        acc = recoil = drop = hits = 0.0
    return base + cls + [acc, recoil, drop, hits]


def _real_speed(p, side, field) -> float:
    """実効速度: 実数値+ランク+麻痺 に スカーフ/おいかぜ/天候加速 を反映。"""
    if p is None or not p.is_alive:
        return -1.0
    memo = _DMG_MEMO
    if memo is not None:
        sk = ("spd", id(p), id(side))
        c = memo.get(sk)
        if c is not None:
            return c
        v = _real_speed_calc(p, side, field)
        memo[sk] = v
        return v
    return _real_speed_calc(p, side, field)


def _real_speed_calc(p, side, field) -> float:
    spd = p.get_effective_speed()
    if p.ability != "ぶきよう":
        spd = spd * get_speed_item_multiplier(p.item)
    if getattr(side, "tailwind", False):
        spd *= 2
    w = field.weather
    if ((p.ability == "すなかき" and w == "sandstorm")
            or (p.ability == "ようりょくそ" and w == "sunny")
            or (p.ability == "すいすい" and w == "rain")
            or (p.ability == "ゆきかき" and w in ("hail", "snow"))):
        spd *= 2
    return spd


def _ordered_party(side):
    act = side.active
    bench = [p for i, p in enumerate(side.party) if i != side.active_idx]
    bench.sort(key=lambda p: (-(1 if p.is_alive else 0),
                              -((p.hp / p.max_hp) if p.max_hp else 0.0)))
    ordered = [act] + bench
    return ordered[:3] + [None] * (3 - len(ordered))


def _flags(name, groups) -> List[float]:
    return [1.0 if name in g else 0.0 for g in groups]


_VOL = 12   # v7: 戦略状態（猛毒蓄積/やどりぎ/あくび/ほろび/ちょうはつ/アンコール/かなしばり/いちゃもん/トラップ/溜め/まもる連投/こだわりロック）


def _volatile_block(p) -> List[float]:
    """戦略系の揮発状態（StallAI等が作り出す、v6が盲目だった状態）。"""
    if p is None:
        return [0.0] * _VOL
    return [
        min(1.0, getattr(p, "bad_poison_count", 0) / 15.0),
        1.0 if getattr(p, "seeded", False) else 0.0,
        1.0 if getattr(p, "yawn_count", 0) else 0.0,
        (1.0 - getattr(p, "perish_count", 0) / 3.0) if getattr(p, "perish_count", 0) else 0.0,
        1.0 if getattr(p, "taunt_count", 0) else 0.0,
        1.0 if getattr(p, "encore_count", 0) else 0.0,
        1.0 if getattr(p, "disabled_turns", 0) else 0.0,
        1.0 if getattr(p, "torment", False) else 0.0,
        1.0 if getattr(p, "trapped", False) else 0.0,
        1.0 if getattr(p, "charging_move", None) else 0.0,
        min(1.0, getattr(p, "protect_consecutive", 0) / 3.0),
        1.0 if getattr(p, "choice_locked_move", None) else 0.0,
    ]


_POKE = (2 + len(TYPES) + 5 + 6 + len(_ITEM_FLAGS) + _N_ABIL_CATS + 1
         + len(TYPES) + 10 + _N_M3 + _VOL)   # 特性は54効果カテゴリ / _N_M3 は v3の技特徴12
_PER_SIDE = 3 * _POKE + 7 + 2   # 7=能力ランク(A/B/C/D/S+命中+回避)
_MATRIX = 18   # 全対面期待ダメージ: 自分3×相手3 ＋ 相手3×自分3（交代の生存＋脅威判断用）
_SPEEDMAT = 9
# 交代読み特徴: 各側の控え2体×[読み技被ダメ, 読み技で交代優位, 最悪被ダメで交代優位, 速度上回り]＝4×2×2側=16
_SWITCH = 16
_DISCLOSE = 18
_FIELD = 5 + 1 + 4 + 1 + 2 + 1 + 8 + 2 + 10 + 4   # +4: wish/future-sight予約（両陣営）= 38


def _poke_block(p, side, opp_belief=False) -> List[float]:
    if p is None:
        return [0.0] * _POKE
    alive = 1.0 if p.is_alive else 0.0
    hpf = (p.hp / p.max_hp) if (p.is_alive and p.max_hp) else 0.0
    tvec = [0.0] * len(TYPES)
    for t in (p.type1, p.type2):
        if t in _TI:
            tvec[_TI[t]] = 1.0
    st = [0.0] * 5
    if p.status in _STATUS:
        st[_STATUS[p.status]] = 1.0
    stats = [p.max_hp / 250.0, p.attack / 300.0, p.defense / 300.0,
             p.sp_attack / 300.0, p.sp_defense / 300.0, p.speed / 300.0]
    items = _flags(p.item, _ITEM_FLAGS)
    # 特性は効果カテゴリで表現。相手側(opp_belief指定)は未知特性をマスク（不完全情報）。
    abils = _ability_cats(p, opp_belief)
    megav = 1.0 if ((p.mega_data is not None and not p.mega_evolved and not side.mega_used)
                    or getattr(p, "_sel_megav", False)) else 0.0
    return [alive, hpf] + tvec + st + stats + items + abils + [megav] + _move_features(p) + _volatile_block(p)


def _side_features(side, opp_belief=False) -> List[float]:
    block: List[float] = []
    for p in _ordered_party(side):
        block += _poke_block(p, side, opp_belief)
    act = side.active
    block += [max(-1.0, min(1.0, getattr(act, s, 0) / 6.0)) for s in _STAGES]
    alive = [p for p in side.party if p.is_alive]
    block.append(len(alive) / 3.0)
    block.append(sum(p.hp / p.max_hp for p in alive if p.max_hp) / 3.0)
    return block


def _disclosure(opp_view, ordered) -> List[float]:
    out: List[float] = []
    pdict = getattr(opp_view, "pokemon", {}) if opp_view is not None else {}
    for p in ordered:
        if p is None:
            out += [0.0, 0.0, 0.0]
            continue
        k = pdict.get(p.name)
        if k is None:
            out += [0.0, 0.0, 0.0]
        else:
            out += [min(1.0, len(getattr(k, "known_moves", []) or []) / 4.0),
                    1.0 if getattr(k, "known_item", None) else 0.0,
                    1.0 if getattr(k, "known_ability", None) else 0.0]
    return out


def encode_state(side1, side2, field) -> List[float]:
    a1, a2 = side1.active, side2.active
    o1, o2 = _ordered_party(side1), _ordered_party(side2)
    # P(side1勝利)をside1視点で予測: side1=自分(フル情報)、side2=相手(未知特性はside1のbeliefでマスク)
    f = _side_features(side1) + _side_features(side2, getattr(side1, "belief", None))

    # 全対面期待ダメージ行列（相手画面で半減）。控えも含む全体×全体＝交代の生存＋脅威を直接表現。
    for att in o1:                       # 自分の各体 → 相手の各体（与ダメ）
        for deff in o2:
            f.append(_expected_frac(att, deff, field, side2))
    for att in o2:                       # 相手の各体 → 自分の各体（被ダメ）
        for deff in o1:
            f.append(_expected_frac(att, deff, field, side1))

    # すばやさ上回り 3×3（実効速度・TR反転）
    tr = bool(field.trick_room)
    s1s = [_real_speed(p, side1, field) for p in o1]
    s2s = [_real_speed(p, side2, field) for p in o2]
    for i in range(3):
        for j in range(3):
            if s1s[i] < 0 or s2s[j] < 0:
                f.append(0.0)
            else:
                faster = (s1s[i] <= s2s[j]) if tr else (s1s[i] >= s2s[j])
                f.append(1.0 if faster else 0.0)

    # （交代読み特徴 _switch_block は実験したが勝率に効かず、本番905ネット互換のため未使用。
    #   関数は _manual_battle 等の解析用に残置。再採用時は feature_dim と本番ネット再学習が必要）

    # 開示情報
    f += _disclosure(getattr(side1, "opp_view", None), o2)
    f += _disclosure(getattr(side2, "opp_view", None), o1)

    # 天候＋残ターン
    w = [0.0] * 5
    w[_WEATHER.get(field.weather, 0)] = 1.0
    f += w
    f.append(min(1.0, getattr(field, "weather_count", 0) / 5.0))
    terr = [1.0 if getattr(field, a, False) else 0.0
            for a in ("misty_terrain", "electric_terrain", "psychic_terrain", "grassy_terrain")]
    f += terr
    tcount = max(getattr(field, a, 0) for a in ("misty_terrain_count", "electric_terrain_count",
                                                "psychic_terrain_count", "grassy_terrain_count"))
    f.append(min(1.0, tcount / 5.0))
    f.append(1.0 if field.trick_room else 0.0)
    f.append(min(1.0, getattr(field, "trick_room_count", 0) / 5.0))
    f.append(min(1.0, getattr(field, "gravity", 0) / 5.0))
    # ねがいごと / みらいよち の予約（両陣営）＝遅延回復・遅延攻撃の着弾
    for s in (side1, side2):
        f.append(min(1.0, getattr(s, "wish_count", 0) / 2.0))
        f.append(min(1.0, getattr(s, "future_sight_count", 0) / 3.0))
    for s in (side1, side2):
        idx = s.field_idx
        f.append(1.0 if field.stealth_rock[idx] else 0.0)
        f.append(field.spikes[idx] / 3.0)
        f.append(field.toxic_spikes[idx] / 2.0)
        f.append(1.0 if field.sticky_web[idx] else 0.0)
    # 画面・おいかぜ・しんぴのまもり（陣営別）
    for s in (side1, side2):
        f.append(1.0 if getattr(s, "reflect", False) else 0.0)
        f.append(1.0 if getattr(s, "light_screen", False) else 0.0)
        f.append(1.0 if getattr(s, "aurora_veil", False) else 0.0)
        f.append(1.0 if getattr(s, "tailwind", False) else 0.0)
        f.append(min(1.0, getattr(s, "safeguard", 0) / 5.0))
    f.append(1.0 if a1.get_effective_speed() >= a2.get_effective_speed() else 0.0)
    f.append(max(-1.0, min(1.0, (a1.get_effective_speed() - a2.get_effective_speed()) / 200.0)))
    return f


def feature_dim() -> int:
    return 2 * _PER_SIDE + _MATRIX + _SPEEDMAT + _DISCLOSE + _FIELD


# ── 学習選出の入力 v2（モデルの "feat": SEL_FEAT_V2。Rust selector.rs と同じ）──────────────────────────
# メガ石持ちはメガ後の種族値・タイプ・特性で個体ブロック・与ダメ・素早さを作る（「メガ可」ビットは1のまま）。
# 末尾に一撃必殺技の期待値（命中率×相手HP割合）の 3x3（自分→相手）＋3x3（相手→自分）を足す。価値ネットの特徴量は変えない。
SEL_FEAT_V2 = "megaform_ohko1"
SEL_EXTRA_V2 = 18
_OHKO = ("じわれ", "ぜったいれいど", "つのドリル", "ハサミギロチン")
_MOLD = ("かたやぶり", "ターボブレイズ", "テラボルテージ")


def sel_mega_view(p):
    """メガ石持ち（未メガ）はメガ後の複製（_sel_megav＝メガ可ビット1）。それ以外はそのまま"""
    if p is None or getattr(p, "mega_data", None) is None or p.mega_evolved:
        return p
    import copy
    q = copy.copy(p)
    q.do_mega_evolve()
    q._sel_megav = True  # type: ignore
    return q


def ohko_ev(att, deff) -> float:
    """att の一撃必殺技で deff の HP を削る割合の期待値（命中率×HP割合の最大）。無効（タイプ・浮いている・がんじょう）は0"""
    if att is None or deff is None or not att.is_alive or not deff.is_alive or not deff.max_hp:
        return 0.0
    best = 0.0
    mold = att.ability in _MOLD
    dt = (deff.type1, deff.type2)
    for mv in att.moves or []:
        if mv is None or mv.name_jp not in _OHKO:
            continue
        n = mv.name_jp
        if n == "ぜったいれいど" and "こおり" in dt:
            continue
        if n in ("つのドリル", "ハサミギロチン") and "ゴースト" in dt:
            continue
        if n == "じわれ" and ("ひこう" in dt or deff.item == "ふうせん" or (deff.ability == "ふゆう" and not mold)):
            continue
        if deff.ability == "がんじょう" and not mold:
            continue
        if "ノーガード" in (att.ability, deff.ability):
            pr = 1.0
        elif n == "ぜったいれいど" and "こおり" not in (att.type1, att.type2):
            pr = 0.20
        else:
            pr = 0.30
        best = max(best, pr * deff.hp / deff.max_hp)
    return best


def sel_extra(order, osel) -> List[float]:
    """v2 の末尾18次元: 一撃必殺の期待値 自分[i]→相手[j]（i*3+j）、相手[j]→自分[i]（9+j*3+i）"""
    order = (list(order) + [None] * 3)[:3]
    osel = (list(osel) + [None] * 3)[:3]
    f = [ohko_ev(a, d) for a in order for d in osel]
    f += [ohko_ev(a, d) for a in osel for d in order]
    return f


# ── 学習選出の入力 v3（"feat": SEL_FEAT_V3。v2 の末尾にさらに場の相乗 62 次元。Rust selector.rs と同じ）──────────
# 各陣営の3体の中で場（フィールド・天候）を張る役がいれば、その場を仮定した与ダメ割合・素早さ上回りの「場なしとの差」を強さ s 倍で入れる
# （シードの発動＝能力ランク+1・持ち物の消失・かるわざ、天候の素早さ特性・サーフテールを反映）。陣営ごとに 27（自分→相手 9・相手→自分 9・
# 素早さ 9）×自分の場・相手の場、末尾に陣営ごと [フィールドの s, 天候の s, 先発が張る, 控えが張る]。
# s: 特性で張る役 先発1.0・控え0.7（synergy_1018 の実測で場の下で行動した割合 先発0.648/控え0.470）、技で張る役は1手かかるので 0.7 倍。
SEL_FEAT_V3 = "megaform_ohko1_field1"
SEL_EXTRA_FIELD = 62
_SEL_T_AB = {"サイコメイカー": "psychic_terrain", "エレキメイカー": "electric_terrain", "グラスメイカー": "grassy_terrain"}
_SEL_T_MV = {"サイコフィールド": "psychic_terrain", "エレキフィールド": "electric_terrain",
             "グラスフィールド": "grassy_terrain", "ミストフィールド": "misty_terrain"}
_SEL_W_AB = {"ひでり": "sunny", "あめふらし": "rain", "すなおこし": "sandstorm", "ゆきふらし": "hail"}
_SEL_W_MV = {"にほんばれ": "sunny", "あまごい": "rain", "すなあらし": "sandstorm", "ゆきげしき": "hail", "あられ": "hail",
             "すなはき": "sandstorm"}
_SEL_S = (1.0, 0.7, 0.7, 0.49)   # (特性・先発, 特性・控え, 技・先発, 技・控え)
_SEL_KMG = ("きまぐレーザー",)


def _sel_role(p, pos, ab_map, mv_map):
    """p が張る場とその強さ（特性が技より強い）。張らなければ (None, 0)"""
    if p is None:
        return None, 0.0
    if p.ability in ab_map:
        return ab_map[p.ability], _SEL_S[0 if pos == 0 else 1]
    if p.ability in mv_map:
        return mv_map[p.ability], _SEL_S[2 if pos == 0 else 3]
    for m in p.moves or []:
        if m is not None and m.name_jp in mv_map:
            return mv_map[m.name_jp], _SEL_S[2 if pos == 0 else 3]
    return None, 0.0


def sel_field_of(trio):
    """3体（先頭＝先発）が張る場: (フィールド属性名|None, その s, 位置, 天候|None, その s, 位置)。同じ強さは前の位置"""
    t = (None, 0.0, -1); w = (None, 0.0, -1)
    for i, p in enumerate(list(trio)[:3]):
        k, s = _sel_role(p, i, _SEL_T_AB, _SEL_T_MV)
        if k is not None and s > t[1]:
            t = (k, s, i)
        k, s = _sel_role(p, i, _SEL_W_AB, _SEL_W_MV)
        if k is not None and s > w[1]:
            w = (k, s, i)
    return t + w


def sel_field_obj(terrain, weather):
    from .battle import BattleField
    f = BattleField()
    if terrain:
        setattr(f, terrain, True); setattr(f, terrain + "_count", 5)
    if weather:
        f.weather = weather; f.weather_count = 5
    return f


def sel_field_view(p, field):
    """場の下の個体（複製）: 合うシードを発動（能力ランク+1・持ち物の消失・かるわざ）"""
    import copy
    from .items import try_terrain_seed
    q = copy.copy(p)
    try_terrain_seed(q, field, [])
    return q


def sel_frac(att, deff, field) -> float:
    """場 field での att→deff の最大与ダメ割合（_expected_frac_calc と同じ。乱数を引く技は除く・前後で個体を巻き戻す）"""
    if att is None or deff is None or not att.is_alive or not deff.is_alive:
        return 0.0
    from .ai import _state_snapshot, _state_restore
    snap = _state_snapshot([att, deff])
    try:
        best = 0.0
        for mv in att.moves:
            if mv and mv.power and mv.category != "status" and mv.name_jp not in _SEL_KMG:
                try:
                    f = calc_damage(att, deff, mv, field, random_roll=0.925) / max(1, deff.max_hp)
                except Exception:
                    f = 0.0
                if f > best:
                    best = f
        return min(1.5, best)
    finally:
        _state_restore(snap)


def sel_speed(p, field) -> float:
    """場 field での実効速度（_real_speed_calc ＋ エレキフィールドのサーフテール）。倒れていれば -1"""
    if p is None or not p.is_alive:
        return -1.0
    from .battle import BattleSide
    v = _real_speed_calc(p, BattleSide([]), field)
    if p.ability == "サーフテール" and field.electric_terrain:
        v *= 2
    return v


def _faster(a, b):
    return 0.0 if (a < 0 or b < 0) else (1.0 if a >= b else 0.0)


class SelFieldCache:
    """sel_field_block の部品（場ごとの複製・与ダメ割合・速度）を対面内で使い回す。値は直接計算と同じ"""

    def __init__(self):
        self.fields, self.views, self.frac, self.spd = {}, {}, {}, {}

    def field(self, key):
        if key not in self.fields:
            self.fields[key] = sel_field_obj(*key) if key is not None else sel_field_obj(None, None)
        return self.fields[key]

    def view(self, p, key):
        if key is None:
            return p
        k = (id(p), key)
        if k not in self.views:
            self.views[k] = (p, sel_field_view(p, self.field(key)))
        return self.views[k][1]

    def fr(self, a, d, key):
        k = (id(a), id(d), key)
        if k not in self.frac:
            self.frac[k] = (a, d, sel_frac(self.view(a, key), self.view(d, key), self.field(key)))
        return self.frac[k][2]

    def sp(self, p, key):
        k = (id(p), key)
        if k not in self.spd:
            self.spd[k] = (p, sel_speed(self.view(p, key), self.field(key)))
        return self.spd[k][1]


def sel_field_block(order, osel, cache=None) -> List[float]:
    """入力 v3 の末尾62次元（上の説明）。order/osel は sel_mega_view 済みの3体"""
    c = cache or SelFieldCache()
    order = (list(order) + [None] * 3)[:3]; osel = (list(osel) + [None] * 3)[:3]
    out: List[float] = []
    flags: List[float] = []
    for trio in (order, osel):
        tk, ts, tp, wk, ws, wp = sel_field_of(trio)
        flags += [ts, ws, 1.0 if 0 in (tp, wp) else 0.0, 1.0 if (tp > 0 or wp > 0) else 0.0]
        if tk is None and wk is None:
            out += [0.0] * 27
            continue
        s = max(ts, ws); key = (tk, wk)
        out += [s * (c.fr(a, d, key) - c.fr(a, d, None)) for a in order for d in osel]
        out += [s * (c.fr(a, d, key) - c.fr(a, d, None)) for a in osel for d in order]
        out += [s * (_faster(c.sp(a, key), c.sp(d, key)) - _faster(c.sp(a, None), c.sp(d, None))) for a in order for d in osel]
    return out + flags
