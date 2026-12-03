"""datapack.json エクスポータ（Rustエンジン用）

Python側の正本（simulator/data.py・damage.py・pokemon.py）が参照する静的データを
そのままRustへ渡すための単一ファイルを生成する。simulator/** は一切変更しない。

出力: scripts/_rust_engine/datapack.json
"""
import hashlib
import json
import os
import re
import sqlite3
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT)

DB = os.path.join(ROOT, "pokenavi.db")
OUT = os.path.join(HERE, "datapack.json")

from simulator.data import NATURE_MODS, _chart_raw, _types, DataLoader, default_season  # noqa: E402
from simulator.damage import _is_secondary_effect, effect_text_of  # noqa: E402
from simulator.ability_categories import CATEGORIES as _ABIL_CATS, ABILITY_CAT_BITS as _ABIL_CAT_BITS  # noqa: E402

# 既定は DB にある詳細（pokemon_moves）のシーズン全部。ここを固定の一覧にしていたため
# M-9 開始時に datapack へ M-9 の使用率が入らず、Python が M-9 の型プールで動いているのに
# Rust 側が M-9 を知らない状態になり、信念パリティが 0/40 になった（2026-12-03）
def _all_seasons():
    import sqlite3 as _sq
    _c = _sq.connect(os.path.join(HERE, "..", "pokenavi.db"))
    try:
        rows = [r[0] for r in _c.execute(
            "SELECT DISTINCT season FROM pokemon_moves WHERE rule='single'")]
    finally:
        _c.close()
    return ",".join(sorted(rows, key=lambda s: int(s.split("-")[1])))


SEASONS = os.environ.get("DATAPACK_SEASONS", _all_seasons()).split(",")

TOPN = {"moves": 12, "items": 5, "abilities": 3, "natures": 3, "evs": 3}


def _stat1(path):
    try:
        st = os.stat(path)
        return [st.st_size, st.st_mtime_ns]
    except OSError:
        return None


def source_stat():
    """素材の安価な署名（size, mtime_ns）。一致していれば重いダイジェストを省略できる。
    ※ SQLite は WAL モードだと本体ファイルの stat を変えずに内容が変わるため、
       -wal / -shm も必ず署名に含める（これを外すと staleness を取り逃す）。"""
    return {"db": [_stat1(DB), _stat1(DB + "-wal"), _stat1(DB + "-shm")],
            "net": [_stat1(os.path.join(ROOT, "az_net_np.json"))]}


def source_hashes(con=None):
    """データパックの「素材」のダイジェスト。datapack.json 本体のハッシュは
    エクスポート結果しか守らないため、素材（ネット重み・DB由来テーブル・simulator/**）が
    変わったのに再エクスポートしていない状態（staleness）はこちらで検出する。
    engine_dispatch から呼ばれるので import 副作用なし・0.3秒以内で完了すること。"""
    own = con is None
    if own:
        con = sqlite3.connect(DB)
    d = hashlib.sha256()
    for tb in ("move_master", "pokemon_base_stats", "pokemon_mega_stats"):
        for r in con.execute(f"SELECT * FROM {tb} ORDER BY id"):
            d.update(repr(tuple(r)).encode())
    # 使用率表は export が読む行（SEASONS のシーズン・種ごとの最新日（pokemon_moves 基準）・rank 順の上位 TOPN）だけを入れる。
    # 他シーズンの行や古い日の行で stale にすると、日々のクロールのたびに Rust が無効になる。
    qs = ",".join("?" * len(SEASONS))
    for tb, k in (("pokemon_moves", "moves"), ("pokemon_items", "items"), ("pokemon_abilities", "abilities"),
                  ("pokemon_natures", "natures"), ("pokemon_evs", "evs")):
        d.update(tb.encode())
        for r in con.execute(
                f"SELECT * FROM (SELECT t.*, ROW_NUMBER() OVER (PARTITION BY t.season, t.pokemon "
                f"ORDER BY t.rank) AS _rn FROM {tb} t JOIN (SELECT season, pokemon, MAX(crawled_date) AS cd "
                f"FROM pokemon_moves WHERE rule='single' AND season IN ({qs}) GROUP BY season, pokemon) m "
                f"ON t.season=m.season AND t.pokemon=m.pokemon AND t.crawled_date=m.cd "
                f"WHERE t.rule='single') WHERE _rn<=? ORDER BY season, pokemon, _rn",
                (*SEASONS, TOPN[k])):
            d.update(repr(tuple(r)).encode())
    d.update(b"usage_names_in_moves")
    for (p,) in con.execute("SELECT DISTINCT pokemon FROM pokemon_moves WHERE rule='single' ORDER BY pokemon"):
        d.update(p.encode() + b"\n")
    # pre_mega（simulator/data.py pre_mega_abilities）: 種族の特性表（全体）と POOL_SEASON の特性表（種ごとの最新日）。templates は素材ではない
    d.update(b"pokemon_species_abilities")
    for r in con.execute("SELECT * FROM pokemon_species_abilities ORDER BY pokemon_name, slot"):
        d.update(repr(tuple(r)).encode())
    d.update(b"pre_mega")
    for r in con.execute(
            "SELECT a.pokemon, a.ability, a.usage_rate FROM pokemon_abilities a JOIN "
            "(SELECT pokemon, MAX(crawled_date) AS cd FROM pokemon_abilities WHERE season=? GROUP BY pokemon) m "
            "ON a.pokemon=m.pokemon AND a.crawled_date=m.cd WHERE a.season=? "
            "AND a.pokemon IN (SELECT base_pokemon_jp FROM pokemon_mega_stats) "
            "ORDER BY a.pokemon, a.usage_rate DESC, a.ability",
            (os.environ.get("POOL_SEASON") or default_season(),) * 2):
        d.update(repr(tuple(r)).encode())
    if own:
        con.close()
    npath = os.path.join(ROOT, "az_net_np.json")
    nh = hashlib.sha256(open(npath, "rb").read()).hexdigest() if os.path.exists(npath) else None
    sd = hashlib.sha256()
    simdir = os.path.join(ROOT, "simulator")
    for fn in sorted(os.listdir(simdir)):
        if fn.endswith(".py"):
            sd.update(fn.encode())
            sd.update(open(os.path.join(simdir, fn), "rb").read())
    return {"db_tables": d.hexdigest(), "az_net_np": nh, "simulator_py": sd.hexdigest()}


def export():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row

    # ---- move_master (501) ----
    moves = []
    secondary = []
    for r in con.execute("SELECT * FROM move_master ORDER BY id"):
        eff = effect_text_of(r["name_jp"], r["effect_text"])
        moves.append({
            "name_jp": r["name_jp"], "name_en": r["name_en"], "type": r["type"],
            "category": r["category"], "power": r["power"], "accuracy": r["accuracy"],
            "priority": r["priority"], "pp": r["pp"], "effect_id": r["effect_id"],
            "effect_text": eff,
        })
        if _is_secondary_effect(eff):
            secondary.append(r["name_jp"])

    # ---- pokemon_base_stats (237) : id順 = LIKEフォールバックの先頭一致順 ----
    base = []
    for r in con.execute("SELECT * FROM pokemon_base_stats ORDER BY id"):
        base.append({k: r[k] for k in r.keys()})

    # ---- pokemon_mega_stats (75) ----
    mega = []
    for r in con.execute("SELECT * FROM pokemon_mega_stats ORDER BY id"):
        mega.append({k: r[k] for k in r.keys()})

    # ---- usage: (season, usage_name) ごとの top-N（data.pyのSQLと同一意味論） ----
    names = set()
    for tbl, col in (("pokemon_moves", "move"), ("pokemon_items", "item"),
                     ("pokemon_abilities", "ability"), ("pokemon_natures", "nature"),
                     ("pokemon_evs", "ev_spread")):
        for (p,) in con.execute(f"SELECT DISTINCT pokemon FROM {tbl} WHERE rule='single'"):
            names.add(p)
    names = sorted(names)

    # 名前解決用: pokemon_moves(rule='single') に存在する名前（season無関係のEXISTS判定）
    moves_names = sorted({p for (p,) in con.execute(
        "SELECT DISTINCT pokemon FROM pokemon_moves WHERE rule='single'")})

    usage = {}
    for season in SEASONS:
        cd = ("(SELECT MAX(crawled_date) FROM pokemon_moves "
              "WHERE season=? AND rule='single' AND pokemon=?)")
        for name in names:
            args = (season, name, season, name)
            mv = con.execute(f"""
                SELECT move, usage_rate FROM pokemon_moves
                WHERE season=? AND rule='single' AND pokemon=? AND crawled_date={cd}
                ORDER BY rank LIMIT 12""", args).fetchall()
            it = con.execute(f"""
                SELECT item, usage_rate FROM pokemon_items
                WHERE season=? AND rule='single' AND pokemon=? AND crawled_date={cd}
                ORDER BY rank LIMIT 5""", args).fetchall()
            ab = con.execute(f"""
                SELECT ability, usage_rate FROM pokemon_abilities
                WHERE season=? AND rule='single' AND pokemon=? AND crawled_date={cd}
                ORDER BY rank LIMIT 3""", args).fetchall()
            na = con.execute(f"""
                SELECT nature, usage_rate FROM pokemon_natures
                WHERE season=? AND rule='single' AND pokemon=? AND crawled_date={cd}
                ORDER BY rank LIMIT 3""", args).fetchall()
            ev = con.execute(f"""
                SELECT ev_spread, ev_h, ev_a, ev_b, ev_c, ev_d, ev_s, usage_rate FROM pokemon_evs
                WHERE season=? AND rule='single' AND pokemon=? AND crawled_date={cd}
                ORDER BY rank LIMIT 3""", args).fetchall()
            if not (mv or it or ab or na or ev):
                continue
            usage[f"{season}\t{name}"] = {
                "moves": [[r[0], r[1]] for r in mv],
                "items": [[r[0], r[1]] for r in it],
                "abilities": [[r[0], r[1]] for r in ab],
                "natures": [[r[0], r[1]] for r in na],
                "evs": [{"H": r["ev_h"], "A": r["ev_a"], "B": r["ev_b"], "C": r["ev_c"],
                         "D": r["ev_d"], "S": r["ev_s"], "spread": r["ev_spread"],
                         "rate": r["usage_rate"]} for r in ev],
            }
    con.close()

    # ---- ネット重み ----
    net = None
    npath = os.path.join(ROOT, "az_net_np.json")
    if os.path.exists(npath):
        with open(npath) as f:
            nd = json.load(f)
        # vbins（価値の two-hot の区間数。0=スカラー価値）は Rust net.rs がトップレベルから読むので重みと同じ階層に置く。
        # _meta に入れると Rust は常に vbins=0 と読み、vbins>0 のネットで価値の形が合わなくなる。
        _top = ("W1", "b1", "W2", "b2", "Wv", "bv", "Wp", "bp", "vbins")
        net = {k: nd[k] for k in nd if k in _top}
        net["_meta"] = {k: nd[k] for k in nd if k not in _top}

    # ---- 特性効果カテゴリ（features.py の _ability_cats 用） ----
    abil_cats = {"names": list(_ABIL_CATS),
                 "bits": {k: [int(b) for b in v] for k, v in _ABIL_CAT_BITS.items()}}

    # ---- 型プール（_gen_type_pool.py の出力）----
    # 使用率マージナルと対戦の常識的制約から作った「型まるごと」の候補。
    # 決定化で使う（既定ON。JOINT_BUILD=0 で無効）。
    build_pool = {}
    import pool_versions as PV
    _bp = os.environ.get("BUILD_POOL") or PV.path("type_pool", PV.pointer("season"))
    if os.path.exists(_bp):
        with open(_bp) as _f:
            for _r in json.load(_f):
                out = []
                for _b in _r["builds"]:
                    out.append({
                        "weight": _b["weight"],
                        "item": _b["item"],
                        "nature": _b["nature"],
                        "ability": _b["ability"],
                        "ev": list(_b["ev"]),
                        "moves": sorted(_b["moves"]),
                        # 系統（phys/spec/mix）。AIの読みの表示用（simulator/predict.py）
                        "side": _b.get("side", ""),
                    })
                build_pool[_r["species"]] = out
        print(f"build_pool: {len(build_pool)}種")

    _ldr = DataLoader()

    pack = {
        "header": {"version": 2, "seasons": SEASONS, "topn": TOPN, "content_hash": None},
        "types": _types,
        "type_chart": _chart_raw,
        "nature_mods": {k: list(v) for k, v in NATURE_MODS.items()},
        "form_aliases": DataLoader.FORM_ALIASES,
        "region_prefixes": ["ガラル", "アローラ", "ヒスイ", "パルデア"],
        "move_master": moves,
        "secondary_moves": sorted(secondary),
        "pokemon_base_stats": base,
        "pokemon_mega_stats": mega,
        "usage_names_in_moves": moves_names,
        "usage": usage,
        "net": net,
        "ability_cats": abil_cats,
        "build_pool": build_pool,
        # メガ前の特性（simulator/data.py DataLoader.pre_mega_abilities と同じ規則。Rust の build_poke が使う）
        "pre_mega": {k: {"pick": v["pick"], "legal": v["legal"], "mega": v["mega"]}
                     for k, v in _ldr.pre_mega_abilities().items()},
    }
    body = {k: v for k, v in pack.items() if k != "header"}
    blob = json.dumps(body, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    pack["header"]["content_hash"] = hashlib.sha256(blob.encode()).hexdigest()
    pack["header"]["source_hashes"] = source_hashes()
    pack["header"]["source_stat"] = source_stat()

    with open(OUT, "w") as f:
        json.dump(pack, f, ensure_ascii=False, separators=(",", ":"))
    file_hash = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    with open(OUT + ".sha256", "w") as f:
        f.write(file_hash + "\n")
    size = os.path.getsize(OUT)
    print(f"wrote {OUT} bytes={size} hash={pack['header']['content_hash']}")
    print(f"file_sha256={file_hash}")
    print(f"source_hashes={pack['header']['source_hashes']}")
    print(f"abil_cats={len(abil_cats['bits'])}x{len(abil_cats['names'])}")
    print(f"moves={len(moves)} secondary={len(secondary)} base={len(base)} "
          f"mega={len(mega)} usage_keys={len(usage)} net={'yes' if net else 'no'}")


if __name__ == "__main__":
    export()
