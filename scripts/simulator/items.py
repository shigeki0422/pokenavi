"""
持ち物効果の定義
"""
import math
import random
from typing import Optional, TYPE_CHECKING


def _sl(poke, text):
    from .pokemon import subj_line
    return subj_line(poke, text)

if TYPE_CHECKING:
    from .pokemon import BattlePokemon
    from .data import MoveData

# ── ダメージ計算内の補正 ────────────────────────────────────────────────────

# タイプ強化アイテム: {item_name: (type, multiplier)}
TYPE_BOOST_ITEMS: dict[str, tuple[str, float]] = {
    "もくたん":         ("ほのお",    1.2),
    "とけないこおり":   ("こおり",    1.2),
    "しんぴのしずく":   ("みず",      1.2),
    "じしゃく":         ("でんき",    1.2),
    "くろいメガネ":     ("あく",      1.2),
    "ようせいのハネ":   ("フェアリー",1.2),
    "どくバリ":         ("どく",      1.2),
    "やわらかいすな":   ("じめん",    1.2),
    "するどいくちばし": ("ひこう",    1.2),
    "シルクのスカーフ": ("ノーマル",  1.2),
    "りゅうのキバ":     ("ドラゴン",  1.2),
    "くろおび":         ("かくとう",  1.2),
    "まがったスプーン": ("エスパー",  1.2),
    "のろいのおふだ":   ("ゴースト",  1.2),
    "メタルコート":     ("はがね",    1.2),
    "かたいいし":       ("いわ",      1.2),
    "ぎんのこな":       ("むし",      1.2),
    "きせきのタネ":     ("くさ",      1.2),
    "ノーマルジュエル": ("ノーマル", 1.3),   # 消費は battle._execute_move 側
    "ピントレンズ":     None,  # 急所ランク+1（別処理）
    "するどいツメ":     None,  # 急所ランク+1
    "せんせいのツメ":   None,  # 先制確率
}

# でんきだま: ピカチュウ専用でんき技×2
PIKACHU_BOOST_ITEM = "でんきだま"


def get_type_boost(item: Optional[str], move_type: str, attacker_name: str) -> float:
    if item is None:
        return 1.0
    if item == PIKACHU_BOOST_ITEM and move_type == "でんき" and "ピカチュウ" in attacker_name:
        return 2.0
    entry = TYPE_BOOST_ITEMS.get(item)
    if entry is not None and len(entry) == 2 and entry[0] == move_type:
        return entry[1]
    return 1.0


# ながねぎ: カモネギ/ネギガナイト専用（他の種が持っても効果なし）
LEEK_SPECIES = ("カモネギ", "ネギガナイト")


# フィールド発動アイテム: 道具名 → (fieldの属性, 上げる能力ランクの属性)
TERRAIN_SEEDS = {
    "エレキシード": ("electric_terrain", "stage_defense"),
    "グラスシード": ("grassy_terrain", "stage_defense"),
    "ミストシード": ("misty_terrain", "stage_sp_defense"),
    "サイコシード": ("psychic_terrain", "stage_sp_defense"),
}

# グランドコート: 技・特性で張ったフィールドの継続を3ターン延長（5→8）
TERRAIN_EXTEND_ITEM = "グランドコート"
TERRAIN_TURNS = 5
TERRAIN_TURNS_EXTENDED = 8


def terrain_turns(setter_item: Optional[str]) -> int:
    """フィールドの継続ターン数。天候の _wturns（あついいわ等）と同じ考え方。"""
    return TERRAIN_TURNS_EXTENDED if setter_item == TERRAIN_EXTEND_ITEM else TERRAIN_TURNS


_TERRAINS = ("electric_terrain", "grassy_terrain", "psychic_terrain", "misty_terrain")


def set_terrain(field, attr: str, count: int) -> None:
    """フィールドを張る。フィールドは1つだけなので、他のフィールドは解除する（実機どおり）"""
    for a in _TERRAINS:
        if a != attr:
            setattr(field, a, False)
            setattr(field, a + "_count", 0)
    setattr(field, attr, True)
    setattr(field, attr + "_count", count)


def try_terrain_seed(poke, field, logs: list) -> bool:
    """該当フィールドが張られていればシードを発動して消費する。発動でTrue。
    フィールド設置時と、フィールド継続中の登場時の両方から呼ぶ。"""
    # opponent に空リスト等を渡すテスト/呼び出しがあるので、ポケモンでなければ何もしない
    if field is None or not getattr(poke, "is_alive", False):
        return False
    ent = TERRAIN_SEEDS.get(poke.item)
    if ent is None:
        return False
    fattr, sattr = ent
    if not getattr(field, fattr, False):
        return False
    if getattr(poke, sattr) >= 6:
        return False
    setattr(poke, sattr, min(6, getattr(poke, sattr) + 1))
    name = poke.item
    poke.item = None
    logs.append(_sl(poke, f"{poke.name} の {name}！ 能力が上がった！"))
    on_item_consumed(poke, logs)
    return True


def get_crit_stage_bonus(item: Optional[str], holder_name: Optional[str] = None) -> int:
    """急所ランク加算。種族限定のアイテムがあるので保持者名も受ける。"""
    if item in ("ピントレンズ", "するどいツメ"):
        return 1
    if item == "ラッキーパンチ":
        return 2
    if item == "ながねぎ" and holder_name in LEEK_SPECIES:
        return 2
    return 0


# ── スカーフ速度補正 ────────────────────────────────────────────────────────

def get_speed_item_multiplier(item: Optional[str]) -> float:
    if item == "こだわりスカーフ":
        return 1.5
    if item == "くろいてっきゅう":
        return 0.5
    return 1.0


# ── こだわり縛り（スカーフ・ハチマキ・メガネ） ──────────────────────────────

CHOICE_ITEMS = {"こだわりスカーフ", "こだわりハチマキ", "こだわりメガネ"}


def is_choice_item(item: Optional[str]) -> bool:
    return item in CHOICE_ITEMS


# ── がんじょう（HP満タン時耐え） ────────────────────────────────────────────

def apply_sturdy(poke: "BattlePokemon", damage: int, ability: str) -> int:
    """がんじょう / きあいのタスキ と同等の「1耐え」処理。返り値は実ダメ量"""
    if ability == "がんじょう" and poke.hp == poke.max_hp and damage >= poke.hp:
        return poke.hp - 1
    return damage


# ── 回復きのみ ──────────────────────────────────────────────────────────────

def apply_hp_berry(poke: "BattlePokemon", logs: list) -> None:
    """HP回復きのみをターン終了時に適用（オボンは battle.py で処理済み）"""
    if poke.item == "たべのこし":
        return  # battle.pyで処理

    # きのみ系 HP1/3以下で発動
    QUARTER_BERRIES = {
        "カムラのみ": "speed",
        "サルのみ":  "sp_attack", "リュガのみ": "defense",
        "タラプのみ": "sp_defense",
    }
    # くいしんぼう: HP1/2以下できのみを食べる
    _thr = poke.max_hp // (2 if poke.ability == "くいしんぼう" else 4)
    if poke.item in QUARTER_BERRIES and poke.hp <= _thr:
        stat = QUARTER_BERRIES[poke.item]
        # じゅくせい: きのみ効果2倍
        _amt = 2 if poke.ability == "じゅくせい" else 1
        setattr(poke, f"stage_{stat}", min(6, getattr(poke, f"stage_{stat}", 0) + _amt))
        logs.append(_sl(poke, f"{poke.name} の {poke.item} が発動！ {stat}が上がった！"))
        poke._last_berry = poke.item  # type: ignore  # しゅうかく/はんすう用
        if poke.ability == "はんすう" and not getattr(poke, "_ruminate_berry", None):
            poke._ruminate_berry = poke.item  # type: ignore
            poke._ruminate_count = 1  # type: ignore  # 次ターン終わりに再度食べる
        poke.item = None
        on_item_consumed(poke, logs)
        # ほおぶくろ: きのみを食べると最大HP1/3回復
        if poke.ability == "ほおぶくろ":
            _h = max(1, poke.max_hp // 3)
            poke.hp = min(poke.max_hp, poke.hp + _h)
            logs.append(_sl(poke, f"{poke.name} の ほおぶくろ！ HPが {_h} 回復した！"))


# ── ラムのみ / カゴのみ（状態異常治癒） ────────────────────────────────────

def try_cure_berry(poke: "BattlePokemon", logs: list) -> None:
    """状態異常治癒きのみを状態付与直後またはターン終了時に適用"""
    had = poke.item
    if poke.item == "ラムのみ" and (poke.status is not None or poke.confused):
        poke.status = None
        poke.bad_poison_count = 0
        poke.sleep_count = 0
        poke.confused = False
        poke.item = None
        logs.append(_sl(poke, f"{poke.name} の ラムのみ！ 状態異常が治った"))
    elif poke.item == "カゴのみ" and poke.status == "sleep":
        poke.status = None
        poke.sleep_count = 0
        poke.item = None
        logs.append(_sl(poke, f"{poke.name} の カゴのみ！ 目を覚ました"))
    elif poke.item == "モモンのみ" and poke.status in ("poison", "badpoison"):
        poke.status = None
        poke.bad_poison_count = 0
        poke.item = None
        logs.append(_sl(poke, f"{poke.name} の モモンのみ！ どくが治った"))
    elif poke.item == "チーゴのみ" and poke.status == "burn":
        poke.status = None
        poke.item = None
        logs.append(_sl(poke, f"{poke.name} の チーゴのみ！ やけどが治った"))
    elif poke.item == "クラボのみ" and poke.status == "paralysis":
        poke.status = None
        poke.item = None
        logs.append(_sl(poke, f"{poke.name} の クラボのみ！ まひが治った"))
    elif poke.item == "キーのみ" and poke.status == "freeze":
        poke.status = None
        poke.item = None
        logs.append(_sl(poke, f"{poke.name} の キーのみ！ こおりが治った"))
    elif poke.item == "ナナシのみ" and poke.confused:
        poke.confused = False
        poke.item = None
        logs.append(_sl(poke, f"{poke.name} の ナナシのみ！ こんらんが治った"))
    if had is not None and poke.item is None:
        on_item_consumed(poke, logs)


# ── しろいハーブ（能力低下を一度リセット） ──────────────────────────────────

def try_white_herb(poke: "BattlePokemon", logs: list) -> None:
    if poke.item != "しろいハーブ":
        return
    stats = ["stage_attack","stage_defense","stage_sp_attack",
             "stage_sp_defense","stage_speed","stage_accuracy","stage_evasion"]
    if poke.is_alive and any(getattr(poke, s, 0) < 0 for s in stats):
        for s in stats:
            if getattr(poke, s, 0) < 0:
                setattr(poke, s, 0)
        poke.item = None
        logs.append(_sl(poke, f"{poke.name} の しろいハーブ！ 能力低下がリセットされた"))
        on_item_consumed(poke, logs)


# ── メンタルハーブ（メロメロ・ちょうはつ等を一度だけ回復） ──────────────────

def try_mental_herb(poke: "BattlePokemon", logs: list) -> None:
    if poke.item != "メンタルハーブ":
        return
    afflicted = (poke.infatuation or poke.taunt_count > 0 or poke.encore_count > 0
                 or poke.heal_block_count > 0 or poke.disabled_turns > 0 or poke.torment)
    if not afflicted:
        return
    poke.infatuation = False
    poke.torment = False
    poke.taunt_count = 0
    poke.encore_count = 0
    poke.locked_move = None
    poke.heal_block_count = 0
    poke.disabled_move = None
    poke.disabled_turns = 0
    poke.item = None
    logs.append(_sl(poke, f"{poke.name} の メンタルハーブ！ 行動制限が解除された"))
    on_item_consumed(poke, logs)


# ── ヒメリのみ（PPが0になった技のPPを10回復） ──────────────────────────────

def try_leppa_berry(poke: "BattlePokemon", logs: list) -> None:
    if poke.item != "ヒメリのみ":
        return
    for i, mv in enumerate(poke.moves):
        if mv is not None and i < len(poke.pp) and poke.pp[i] == 0:
            poke.pp[i] = min(mv.pp, poke.pp[i] + 10)
            poke.item = None
            logs.append(_sl(poke, f"{poke.name} の ヒメリのみ！ {mv.name_jp} のPPが回復した"))
            on_item_consumed(poke, logs)
            return


# ── せんせいのツメ（20%先制） ────────────────────────────────────────────────

def has_quick_claw_trigger(item: Optional[str]) -> bool:
    if item == "せんせいのツメ":
        return random.random() < 0.20
    return False


# ── ひかりのこな（相手の命中率-10%） ──────────────────────────────────────────

def get_accuracy_evasion_item(item: Optional[str]) -> float:
    """命中率補正（攻撃側のアイテム影響）"""
    if item == "こうかくレンズ":
        return 1.1
    return 1.0


def get_evasion_item_mult(item: Optional[str]) -> float:
    """回避率補正（防御側のアイテム）"""
    if item == "ひかりのこな":
        return 0.90
    if item == "するどいツメ":
        return 1.0  # 急所ランクは別処理
    return 1.0


# ── カゴのみ (ねむり中に自動使用) ──────────────────────────────────────────

def check_sleep_berry(poke: "BattlePokemon", logs: list) -> None:
    if poke.item == "カゴのみ" and poke.status == "sleep":
        poke.status = None
        poke.sleep_count = 0
        poke.item = None
        logs.append(_sl(poke, f"{poke.name} の カゴのみ で目を覚ました！"))
        on_item_consumed(poke, logs)


# ── かるわざ（アイテムを消費した後 Speed×2） ──────────────────────────────

def on_item_consumed(poke: "BattlePokemon", logs: list) -> None:
    """アイテムが消費されたらかるわざを発動"""
    if poke.ability == "かるわざ" and poke.item is None:
        poke.stage_speed = min(6, poke.stage_speed + 2)
        logs.append(_sl(poke, f"{poke.name} の かるわざ！ 素早さが大幅に上がった！"))


# ── M-D 追加の持ち物 ──────────────────────────────────────────────────────

def assault_vest_blocks(poke: "BattlePokemon") -> bool:
    """とつげきチョッキ: 変化技を出せない（ぶきようは道具の効果なし）"""
    return poke.item == "とつげきチョッキ" and poke.ability != "ぶきよう"


_ORB_STATUS = {"かえんだま": "burn", "どくどくだま": "badpoison"}


def try_status_orb(poke: "BattlePokemon", field, logs: list) -> None:
    """かえんだま/どくどくだま: ターン終了時（かそく 等の後）に自分をやけど/もうどくにする。
    既に状態異常・タイプや特性で防がれる時は何も起きない。持ち物は消費しない"""
    st = _ORB_STATUS.get(poke.item or "")
    if st is None or not poke.is_alive or poke.ability == "ぶきよう" or poke.status is not None:
        return
    if poke.apply_status(st, field=field):
        if st == "badpoison":
            poke.bad_poison_count = 0
        logs.append(_sl(poke, f"{poke.name} は {poke.item} で {'やけど' if st == 'burn' else 'もうどく'} になった！"))


_MH_STATS = ("stage_attack", "stage_defense", "stage_sp_attack", "stage_sp_defense",
             "stage_speed", "stage_accuracy", "stage_evasion")


def mirror_herb_reset(holder: "BattlePokemon", foe) -> None:
    """ものまねハーブ: 持ち主が場に出た時点の相手の能力ランクを基準として覚える"""
    if foe is None:
        holder._mh_base = None  # type: ignore
        return
    holder._mh_base = tuple(getattr(foe, s, 0) for s in _MH_STATS)  # type: ignore
    holder._mh_foe = foe.name  # type: ignore


def mirror_herb_check(holder: "BattlePokemon", foe, logs: list) -> None:
    """ものまねハーブ: 相手の能力ランクが基準より上がっていたら、上がった分だけ自分も上げて消費する（1度だけ）。
    基準は持ち主の登場時・前回の確認時の相手のランク。相手が入れ替わっていたら基準は0（登場後に上がった分）"""
    if foe is None or holder is None:
        return
    cur = tuple(getattr(foe, s, 0) for s in _MH_STATS)
    base = getattr(holder, "_mh_base", None)
    if base is None:
        base = cur
    elif getattr(holder, "_mh_foe", None) != foe.name:
        base = (0,) * len(_MH_STATS)
    if holder.item == "ものまねハーブ" and holder.is_alive and holder.ability != "ぶきよう":
        ups = [(s, c - b) for s, c, b in zip(_MH_STATS, cur, base) if c > b]
        if ups:
            for s, d in ups:
                setattr(holder, s, min(6, getattr(holder, s, 0) + d))
            holder.item = None
            logs.append(_sl(holder, f"{holder.name} の ものまねハーブ！ 相手の能力上昇をまねした！"))
            on_item_consumed(holder, logs)
    holder._mh_base = cur  # type: ignore
    holder._mh_foe = foe.name  # type: ignore
