#!/usr/bin/env python3
"""
ポケモン情報ページ（src/content/pokemon/）を自動生成するスクリプト
DBデータを参照し、ガブリアスページと同形式で生成する
"""

import sqlite3
import json
import re
import os
from pathlib import Path

DB_PATH = Path(__file__).parent / "pokenavi.db"
OUT_DIR = Path(__file__).parent.parent / "src/content/pokemon"

def _seasons_in_db(db_path):
    """DBに存在するシーズンを新しい順に返す。固定リストにすると新シーズン開始時に
    生成物だけ旧シーズンのまま取り残される。"""
    con = sqlite3.connect(db_path)
    rows = [r[0] for r in con.execute("SELECT DISTINCT season FROM pokemon_usage")]
    con.close()

    def key(s):
        m = re.match(r"M-(\d+)$", s or "")
        return (1, int(m.group(1))) if m else (0, 0)

    return sorted(rows, key=key, reverse=True)

def _season_with_detail(db_path):
    """使用率の順位だけでなく詳細（技・持ち物・性格・EV・チームメイト）が入っている最新のシーズン。

    新シーズンは順位が先に入り、詳細（OCR）は後日のフルクロールで入る。最新シーズンをそのまま使うと
    その数日間は詳細が0件のまま「使用率データ」セクションが空のページを作ってしまう
    （2026-10-07 のシーズン移行から 10/10 まで、本番の全ページで技・持ち物・性格・EV・チームメイトが
    消えたまま4日間 push され続けた）。詳細のあるシーズンまで遡る。"""
    seasons = _seasons_in_db(db_path)
    if not seasons:
        return 'M-6'
    con = sqlite3.connect(db_path)
    try:
        for s in seasons:
            n = con.execute("SELECT COUNT(*) FROM pokemon_moves WHERE season=? AND rule='single'", (s,)).fetchone()[0]
            if n:
                if s != seasons[0]:
                    print(f"⚠ {seasons[0]} はまだ詳細（技・持ち物…）が無いので {s} のデータでページを作る"
                          f"（詳細のフルクロール後に再実行する。PAGES_SEASON= で上書きできる）")
                return s
    finally:
        con.close()
    return seasons[0]


SEASON = os.environ.get('PAGES_SEASON') or _season_with_detail(DB_PATH)

# ---- 防御タイプ相性チャート（Gen 6+）----
# DEFENSE[守備タイプ] = {攻撃タイプ: 倍率}
DEFENSE = {
    "ノーマル":   {"かくとう": 2, "ゴースト": 0},
    "かくとう":   {"ひこう": 2, "エスパー": 2, "フェアリー": 2,
                   "いわ": 0.5, "むし": 0.5, "あく": 0.5},
    "ひこう":     {"でんき": 2, "こおり": 2, "いわ": 2,
                   "かくとう": 0.5, "むし": 0.5, "くさ": 0.5, "じめん": 0},
    "どく":       {"じめん": 2, "エスパー": 2,
                   "くさ": 0.5, "かくとう": 0.5, "どく": 0.5, "むし": 0.5, "フェアリー": 0.5},
    "じめん":     {"みず": 2, "くさ": 2, "こおり": 2,
                   "どく": 0.5, "いわ": 0.5, "でんき": 0},
    "いわ":       {"みず": 2, "くさ": 2, "かくとう": 2, "じめん": 2, "はがね": 2,
                   "ノーマル": 0.5, "ひこう": 0.5, "どく": 0.5, "ほのお": 0.5},
    "むし":       {"ほのお": 2, "ひこう": 2, "いわ": 2,
                   "かくとう": 0.5, "くさ": 0.5, "じめん": 0.5},
    "ゴースト":   {"ゴースト": 2, "あく": 2,
                   "どく": 0.5, "むし": 0.5, "ノーマル": 0, "かくとう": 0},
    "はがね":     {"ほのお": 2, "かくとう": 2, "じめん": 2,
                   "ノーマル": 0.5, "くさ": 0.5, "こおり": 0.5, "どく": 0,
                   "ひこう": 0.5, "エスパー": 0.5, "むし": 0.5, "いわ": 0.5,
                   "ドラゴン": 0.5, "はがね": 0.5, "フェアリー": 0.5},
    "ほのお":     {"みず": 2, "じめん": 2, "いわ": 2,
                   "ほのお": 0.5, "くさ": 0.5, "こおり": 0.5, "むし": 0.5,
                   "はがね": 0.5, "フェアリー": 0.5},
    "みず":       {"でんき": 2, "くさ": 2,
                   "ほのお": 0.5, "みず": 0.5, "こおり": 0.5, "はがね": 0.5},
    "くさ":       {"ほのお": 2, "こおり": 2, "どく": 2, "ひこう": 2, "むし": 2,
                   "みず": 0.5, "でんき": 0.5, "くさ": 0.5, "じめん": 0.5},
    "でんき":     {"じめん": 2,
                   "でんき": 0.5, "ひこう": 0.5, "はがね": 0.5},
    "エスパー":   {"むし": 2, "ゴースト": 2, "あく": 2,
                   "かくとう": 0.5, "エスパー": 0.5},
    "こおり":     {"ほのお": 2, "かくとう": 2, "いわ": 2, "はがね": 2,
                   "みず": 0.5, "こおり": 0.5},
    "ドラゴン":   {"こおり": 2, "ドラゴン": 2, "フェアリー": 2,
                   "ほのお": 0.5, "みず": 0.5, "でんき": 0.5, "くさ": 0.5},
    "あく":       {"かくとう": 2, "むし": 2, "フェアリー": 2,
                   "ゴースト": 0.5, "あく": 0.5, "エスパー": 0},
    "フェアリー": {"どく": 2, "はがね": 2,
                   "かくとう": 0.5, "むし": 0.5, "あく": 0.5, "ドラゴン": 0},
}

ALL_TYPES = ["ノーマル","かくとう","ひこう","どく","じめん","いわ","むし","ゴースト",
             "はがね","ほのお","みず","くさ","でんき","エスパー","こおり",
             "ドラゴン","あく","フェアリー"]

TYPE_NUM = {
    "ノーマル":"00","かくとう":"01","ひこう":"02","どく":"03","じめん":"04",
    "いわ":"05","むし":"06","ゴースト":"07","はがね":"08","ほのお":"09",
    "みず":"10","くさ":"11","でんき":"12","エスパー":"13","こおり":"14",
    "ドラゴン":"15","あく":"16","フェアリー":"17",
}
TYPE_SLUG = {
    "ノーマル":"normal","かくとう":"fighting","ひこう":"flying","どく":"poison",
    "じめん":"ground","いわ":"rock","むし":"bug","ゴースト":"ghost","はがね":"steel",
    "ほのお":"fire","みず":"water","くさ":"grass","でんき":"electric","エスパー":"psychic",
    "こおり":"ice","ドラゴン":"dragon","あく":"dark","フェアリー":"fairy",
}

# 特性が1種類しか無い種は、その特性による無効をタイプ相性表にも反映する
# (ロトム系・チリーン等のふゆう。特性を選べる種は表に反映しない)。移植元: src/scripts/party-builder/typechart.ts の ABILITY_IMMUNE
ABILITY_IMMUNE = {
    "ふゆう": "じめん", "もらいび": "ほのお", "そうしょく": "くさ", "ちょすい": "みず",
    "よびみず": "みず", "かんそうはだ": "みず", "ひらいしん": "でんき",
    "でんきエンジン": "でんき", "ちくでん": "でんき",
}


def sole_ability_immunity(pokemon: str):
    """特性が1種類だけで、それが無効化特性なら (特性名, 無効になる攻撃タイプ)。無ければ None。"""
    conn = get_conn()
    abil = [r[0] for r in conn.execute(
        "SELECT DISTINCT ability FROM pokemon_species_abilities WHERE pokemon_name=?", (pokemon,))]
    conn.close()
    if len(abil) == 1 and abil[0] in ABILITY_IMMUNE:
        return abil[0], ABILITY_IMMUNE[abil[0]]
    return None


def type_effectiveness(types: list) -> dict:
    """与えられたタイプリスト（1〜2種）に対する全タイプの効果倍率を返す"""
    result = {}
    for atk in ALL_TYPES:
        mult = 1.0
        for t in types:
            mult *= DEFENSE.get(t, {}).get(atk, 1.0)
        if mult != 1.0:
            result[atk] = mult
    return result

# ---- 技→タイプ マッピング ----
def get_move_type(move_name: str):
    conn = get_conn()
    row = conn.execute("SELECT type FROM move_master WHERE name_jp=?", (move_name,)).fetchone()
    conn.close()
    return row[0] if row else None

# ---- 性格 ----
VALID_NATURES = {
    "がんばりや","さみしがり","ゆうかん","いじっぱり","やんちゃ",
    "ずぶとい","すなお","のんき","わんぱく","のうてんき",
    "おくびょう","せっかち","ようき","むじゃき","おてんば",
    "ひかえめ","おっとり","れいせい","うっかりや","てれや",
    "おだやか","おとなしい","しんちょう","なまいき","まじめ",
}
NATURE_EFFECTS = {
    "ようき": ("S↑", "C↓"), "いじっぱり": ("A↑", "C↓"), "おくびょう": ("S↑", "A↓"),
    "ひかえめ": ("C↑", "A↓"), "わんぱく": ("B↑", "C↓"), "しんちょう": ("D↑", "C↓"),
    "なまいき": ("D↑", "S↓"), "ずぶとい": ("B↑", "A↓"), "むじゃき": ("S↑", "D↓"),
    "うっかりや": ("C↑", "D↓"), "さみしがり": ("A↑", "B↓"), "やんちゃ": ("C↑", "D↓"),
    "おっとり": ("C↑", "S↓"), "れいせい": ("C↑", "S↓"), "おだやか": ("D↑", "A↓"),
    "ゆうかん": ("A↑", "S↓"), "のうてんき": ("C↑", "B↓"), "てれや": ("A↑", "C↓"),
    "ひねくれ": ("D↑", "B↓"), "うるさい": ("S↑", "D↓"),
}

# ---- アイテムアイコン ----
ITEM_PNG = {
    "きあいのタスキ": "item-0275-tasuki.png",
    "こだわりスカーフ": "item-0287-scarf.png",
    "オボンのみ": "item-0158-obon.png",
    "ラムのみ": "item-0157-ram.png",
    "ヤチェのみ": "item-0188-yache.png",
    "ハバンのみ": "item-0197-haban.png",
    "ガブリアスナイト": "item-0683-garchompite.png",
    # pokedbのスプライトが未更新でモンスターボールの代替画像になるため、
    # クロール画像(2026-09-09 rank001 item_00.png)から切り出して差し替え
    "ボーマンダナイト": "item-0769-salamencite.png",
    # M-6の新メガストーン。pokedbのスプライトシートに未収録のため同様に切り出し
    "アブソルナイトZ": "item-absolite-z.png",
    "ガブリアスナイトZ": "item-garchompite-z.png",
    "グソクムシャナイト": "item-golisopodite.png",
    "セグレイブナイト": "item-baxcalibite.png",
    "ルカリオナイトZ": "item-lucarionite-z.png",
    # M-9 の新メガストーン。スプライトシートは未収録（シャリタツ・ヒードラン）か
    # モンスターボールの代替画像（ラティアス・ラティオス）なので 2026-12-03 のクロール画像から切り出し
    "ヒードラナイト": "item-heatranite.png",
    "ラティアスナイト": "item-latiasite.png",
    "ラティオスナイト": "item-latiosite.png",
    "シャリタツナイト": "item-tatsugirite.png",
    # ながねぎ も同じく代替画像だったので切り出し
    "ながねぎ": "item-0259-negi.png",
}
# 持ち物アイコンは item_ids.json（pokedbのitem_key）と item-sprite.css（座標の正本）
# から自動生成する。かつては座標を手書きしており、ゴツゴツメットにふうせんのID(541)を
# 振ってしまい風船が表示される等の誤りが起きていた。手書きには戻さないこと。
# 更新: python3 scripts/fetch_item_ids.py <season> scripts/item_ids.json
_ITEM_IDS_PATH = Path(__file__).parent / "item_ids.json"
_ITEM_CSS_PATH = Path(__file__).parent.parent / "public" / "images" / "items" / "item-sprite.css"
_SPRITE_SCALE = 0.375  # 64px セルを 24px で表示


def _build_item_sprite():
    if not (_ITEM_IDS_PATH.exists() and _ITEM_CSS_PATH.exists()):
        return {}
    ids = json.loads(_ITEM_IDS_PATH.read_text())
    css = _ITEM_CSS_PATH.read_text()
    pos = {a: (int(b), int(c))
           for a, b, c in re.findall(r"--item-(\d+):\s*(-?\d+)px (-?\d+)px", css)}
    out = {}
    for name, key in ids.items():
        p = pos.get(f"{int(key):04d}")
        if p:
            out[name] = (int(p[0] * _SPRITE_SCALE), int(p[1] * _SPRITE_SCALE))
    return out


ITEM_SPRITE = _build_item_sprite()



# ---- メガシンカデータ ----
MEGA_DATA = {
    "リザードン": [
        {"name": "メガリザードンX", "types": ["ほのお", "ドラゴン"],
         "stats": [78, 130, 111, 130, 85, 100], "ability": "かたいつめ"},
        {"name": "メガリザードンY", "types": ["ほのお", "ひこう"],
         "stats": [78, 104, 78, 159, 115, 100], "ability": "ひでり"},
    ],
    "ルカリオ": [
        {"name": "メガルカリオ", "types": ["かくとう", "はがね"],
         "stats": [70, 145, 88, 140, 70, 112], "ability": "てきおうりょく"},
    ],
    "ゲンガー": [
        {"name": "メガゲンガー", "types": ["ゴースト", "どく"],
         "stats": [60, 65, 80, 170, 95, 130], "ability": "かげふみ"},
    ],
    "ギャラドス": [
        {"name": "メガギャラドス", "types": ["みず", "あく"],
         "stats": [95, 155, 109, 70, 130, 81], "ability": "かたやぶり"},
    ],
    "ミミロップ": [
        {"name": "メガミミロップ", "types": ["ノーマル", "かくとう"],
         "stats": [65, 136, 94, 54, 96, 135], "ability": "こんじょう"},
    ],
    "ハッサム": [
        {"name": "メガハッサム", "types": ["むし", "はがね"],
         "stats": [70, 150, 140, 65, 100, 75], "ability": "テクニシャン"},
    ],
    "フシギバナ": [
        {"name": "メガフシギバナ", "types": ["くさ", "どく"],
         "stats": [80, 100, 123, 122, 120, 80], "ability": "あついしぼう"},
    ],
    "カメックス": [
        {"name": "メガカメックス", "types": ["みず"],
         "stats": [79, 103, 120, 135, 115, 78], "ability": "メガランチャー"},
    ],
    "ガルーラ": [
        {"name": "メガガルーラ", "types": ["ノーマル"],
         "stats": [105, 125, 100, 60, 100, 100], "ability": "おやこあい"},
    ],
    "バンギラス": [
        {"name": "メガバンギラス", "types": ["いわ", "あく"],
         "stats": [100, 164, 150, 95, 120, 71], "ability": "すなおこし"},
    ],
    "エルレイド": [
        {"name": "メガエルレイド", "types": ["エスパー", "かくとう"],
         "stats": [68, 165, 95, 65, 115, 110], "ability": "かたやぶり"},
    ],
}

# ---- 考察記事の自動検出 ----
# POKEMON_DATA["analysis"] の手書きリストは更新漏れが起きるため、
# src/content/blog/ の公開済み記事を実体として突き合わせる。
# タイトルは記事のfrontmatterから読む（シーズン表記の食い違いを構造的に防ぐ）。
BLOG_DIR = Path(__file__).parent.parent / "src" / "content" / "blog"


def load_published_articles():
    arts = {}
    for f in sorted(BLOG_DIR.glob("*.md")):
        head = f.read_text()[:3000]
        draft = re.search(r"^draft:\s*(\w+)", head, re.M)
        if draft and draft.group(1).lower() != "false":
            continue
        m = re.search(r"^title:\s*['\"](.+?)['\"]\s*$", head, re.M)
        arts[f.stem] = m.group(1) if m else f.stem
    return arts


PUBLISHED_ARTICLES = load_published_articles()


def _season_key(slug):
    m = re.search(r"-m(\d+)$", slug)
    return int(m.group(1)) if m else -1


def resolve_analysis_slugs(file_stem, manual):
    """手書きリストと自動検出をマージし、公開済みのみを新しいシーズン順で返す"""
    auto = [s for s in PUBLISHED_ARTICLES if s.startswith(f"{file_stem}-analysis")]
    merged = list(dict.fromkeys(list(manual) + auto))
    merged = [s for s in merged if s in PUBLISHED_ARTICLES]
    return sorted(merged, key=_season_key, reverse=True)

# ---- 各ポケモンの静的データ ----
# ⚠️ 考察記事リンク管理ルール（必ず守ること）:
# "analysis" リストに新シーズン記事を追加する際は【最新記事を先頭】に置く。
# 例: ["garchomp-analysis-m3", "garchomp-analysis-m2"]
# このスクリプトでページを再生成すると src/content/pokemon/*.md が上書きされる。
# 新しい考察記事を公開したら、必ずここの "analysis" を更新してから再生成すること。
# 更新を忘れると公開済みのM-3リンクが消える（実際に発生）。
POKEMON_DATA = {
    "フリージオ": {
        "file": "cryogonal", "dex": 615, "id": "0615-00",
        "types": ['こおり'],
        "stats": [80, 50, 50, 95, 135, 105],
    },
    "カクレオン": {
        "file": "kecleon", "dex": 352, "id": "0352-00",
        "types": ['ノーマル'],
        "stats": [60, 90, 70, 60, 120, 40],
    },
    "ブーピッグ": {
        "file": "grumpig", "dex": 326, "id": "0326-00",
        "types": ['エスパー'],
        "stats": [80, 45, 65, 90, 110, 80],
    },
    "ヒードラン": {
        "file": "heatran", "dex": 485, "id": "0485-00",
        "types": ['ほのお', 'はがね'],
        "stats": [91, 90, 106, 130, 106, 77],
    },
    "ラティオス": {
        "file": "latios", "dex": 381, "id": "0381-00",
        "types": ['ドラゴン', 'エスパー'],
        "stats": [80, 90, 80, 130, 110, 110],
    },
    "ヘイラッシャ": {
        "file": "dondozo", "dex": 977, "id": "0977-00",
        "types": ['みず'],
        "stats": [150, 100, 115, 65, 65, 35],
    },
    "レジエレキ": {
        "file": "regieleki", "dex": 894, "id": "0894-00",
        "types": ['でんき'],
        "stats": [80, 100, 50, 100, 50, 200],
    },
    "ラティアス": {
        "file": "latias", "dex": 380, "id": "0380-00",
        "types": ['ドラゴン', 'エスパー'],
        "stats": [80, 80, 90, 110, 130, 110],
    },
    "ゲッコウガ(きずな)": {
        "file": "greninja-ash", "dex": 658, "id": "0658-01",
        "types": ['みず', 'あく'],
        "stats": [72, 145, 67, 153, 71, 132],
    },
    "シャリタツ(そった)": {
        "file": "tatsugiri-curly", "dex": 978, "id": "0978-00",
        "types": ['ドラゴン', 'みず'],
        "stats": [68, 50, 60, 120, 95, 82],
    },
    "ザングース": {
        "file": "zangoose", "dex": 335, "id": "0335-00",
        "types": ['ノーマル'],
        "stats": [73, 115, 60, 60, 60, 90],
    },
    "ハブネーク": {
        "file": "seviper", "dex": 336, "id": "0336-00",
        "types": ['どく'],
        "stats": [73, 100, 60, 100, 60, 65],
    },
    "ポリゴンZ": {
        "file": "porygon-z", "dex": 474, "id": "0474-00",
        "types": ['ノーマル'],
        "stats": [85, 80, 70, 135, 75, 90],
    },
    "レジドラゴ": {
        "file": "regidrago", "dex": 895, "id": "0895-00",
        "types": ['ドラゴン'],
        "stats": [200, 100, 50, 100, 50, 80],
    },
    "レジロック": {
        "file": "regirock", "dex": 377, "id": "0377-00",
        "types": ['いわ'],
        "stats": [80, 100, 200, 50, 100, 50],
    },
    "テラキオン": {
        "file": "terrakion", "dex": 639, "id": "0639-00",
        "types": ['いわ', 'かくとう'],
        "stats": [91, 129, 90, 72, 90, 108],
    },
    "シャリタツ(たれた)": {
        "file": "tatsugiri-droopy", "dex": 978, "id": "0978-01",
        "types": ['ドラゴン', 'みず'],
        "stats": [68, 50, 60, 120, 95, 82],
    },
    "レジアイス": {
        "file": "regice", "dex": 378, "id": "0378-00",
        "types": ['こおり'],
        "stats": [80, 50, 100, 100, 200, 50],
    },
    "コバルオン": {
        "file": "cobalion", "dex": 638, "id": "0638-00",
        "types": ['はがね', 'かくとう'],
        "stats": [91, 90, 129, 90, 72, 108],
    },
    "シャリタツ(のびた)": {
        "file": "tatsugiri-stretchy", "dex": 978, "id": "0978-02",
        "types": ['ドラゴン', 'みず'],
        "stats": [68, 50, 60, 120, 95, 82],
    },
    "レジギガス": {
        "file": "regigigas", "dex": 486, "id": "0486-00",
        "types": ['ノーマル'],
        "stats": [110, 160, 110, 80, 110, 100],
    },
    "レジスチル": {
        "file": "registeel", "dex": 379, "id": "0379-00",
        "types": ['はがね'],
        "stats": [80, 75, 150, 75, 150, 50],
    },
    "カラミンゴ": {
        "file": "flamigo", "dex": 973, "id": "0973-00",
        "types": ['ひこう', 'かくとう'],
        "stats": [82, 115, 74, 75, 64, 90],
    },
    "フライゴン": {
        "file": "flygon", "dex": 330, "id": "0330-00",
        "types": ['じめん', 'ドラゴン'],
        "stats": [80, 100, 80, 80, 80, 100],
    },
    "タギングル": {
        "file": "grafaiai", "dex": 945, "id": "0945-00",
        "types": ['どく', 'ノーマル'],
        "stats": [63, 95, 65, 80, 72, 110],
    },
    "ビリジオン": {
        "file": "virizion", "dex": 640, "id": "0640-00",
        "types": ['くさ', 'かくとう'],
        "stats": [91, 90, 72, 90, 129, 108],
    },
    "オオニューラ": {
        "file": "sneasler", "dex": 903, "id": "0903-00",
        "types": ['かくとう', 'どく'],
        "stats": [80, 130, 60, 40, 80, 120],
        "analysis": ["sneasler-analysis-m6"],
    },
    "バリヤード": {
        "file": "mr-mime", "dex": 122, "id": "0122-00",
        "types": ['エスパー', 'フェアリー'],
        "stats": [40, 45, 65, 100, 120, 90],
    },
    "ゴーゴート": {
        "file": "gogoat", "dex": 673, "id": "0673-00",
        "types": ['くさ'],
        "stats": [123, 100, 62, 97, 81, 68],
    },
    "ニャイキング": {
        "file": "perrserker", "dex": 863, "id": "0863-00",
        "types": ['はがね'],
        "stats": [70, 110, 100, 50, 60, 50],
    },
    "イキリンコ(ブルー)": {
        "file": "squawkabilly-blue", "dex": 931, "id": "0931-01",
        "types": ['ノーマル', 'ひこう'],
        "stats": [82, 96, 51, 45, 51, 92],
    },
    "イキリンコ(ホワイト)": {
        "file": "squawkabilly-white", "dex": 931, "id": "0931-03",
        "types": ['ノーマル', 'ひこう'],
        "stats": [82, 96, 51, 45, 51, 92],
    },
    "イキリンコ(イエロー)": {
        "file": "squawkabilly-yellow", "dex": 931, "id": "0931-02",
        "types": ['ノーマル', 'ひこう'],
        "stats": [82, 96, 51, 45, 51, 92],
    },
    "ストリンダー(ハイ)": {
        "file": "toxtricity", "dex": 849, "id": "0849-00",
        "types": ['でんき', 'どく'],
        "stats": [75, 98, 70, 114, 70, 75],
    },
    "オリーヴァ": {
        "file": "arboliva", "dex": 930, "id": "0930-00",
        "types": ['くさ', 'ノーマル'],
        "stats": [78, 69, 90, 125, 109, 39],
    },
    "ストリンダー(ロー)": {
        "file": "toxtricity-low", "dex": 849, "id": "0849-01",
        "types": ['でんき', 'どく'],
        "stats": [75, 98, 70, 114, 70, 75],
    },
    "アローラペルシアン": {
        "file": "persian-alola", "dex": 53, "id": "0053-01",
        "types": ['あく'],
        "stats": [65, 60, 60, 75, 65, 115],
    },
    "プクリン": {
        "file": "wigglytuff", "dex": 40, "id": "0040-00",
        "types": ['ノーマル', 'フェアリー'],
        "stats": [140, 70, 45, 85, 50, 45],
    },
    "イキリンコ(グリーン)": {
        "file": "squawkabilly-green", "dex": 931, "id": "0931-00",
        "types": ['ノーマル', 'ひこう'],
        "stats": [82, 96, 51, 45, 51, 92],
    },
    "マフィティフ": {
        "file": "mabosstiff", "dex": 943, "id": "0943-00",
        "types": ['あく'],
        "stats": [80, 120, 90, 60, 70, 85],
    },
    "ペルシアン": {
        "file": "persian", "dex": 53, "id": "0053-00",
        "types": ['ノーマル'],
        "stats": [65, 70, 60, 65, 65, 115],
    },
    "フォクスライ": {
        "file": "thievul", "dex": 828, "id": "0828-00",
        "types": ['あく'],
        "stats": [70, 58, 58, 87, 92, 90],
    },
    "カモネギ": {
        "file": "farfetchd", "dex": 83, "id": "0083-00",
        "types": ['ノーマル', 'ひこう'],
        "stats": [52, 90, 55, 58, 62, 60],
    },
    "オトスパス": {
        "file": "grapploct", "dex": 853, "id": "0853-00",
        "types": ['かくとう'],
        "stats": [80, 118, 90, 70, 80, 42],
    },
    "ボーマンダ": {
        "file": "salamence", "dex": 373, "id": "0373-00",
        "types": ['ドラゴン', 'ひこう'],
        "stats": [95, 135, 80, 110, 80, 100],
    },
    "グソクムシャ": {
        "file": "golisopod", "dex": 768, "id": "0768-00",
        "types": ['むし', 'みず'],
        "stats": [75, 125, 140, 60, 90, 40],
    },
    "セグレイブ": {
        "file": "baxcalibur", "dex": 998, "id": "0998-00",
        "types": ['ドラゴン', 'こおり'],
        "stats": [115, 145, 92, 75, 86, 87],
    },
    "ゴリランダー": {
        "file": "rillaboom", "dex": 812, "id": "0812-00",
        "types": ['くさ'],
        "stats": [100, 125, 90, 60, 70, 85],
    },
    "エースバーン": {
        "file": "cinderace", "dex": 815, "id": "0815-00",
        "types": ['ほのお'],
        "stats": [80, 116, 75, 65, 75, 119],
    },
    "パーモット": {
        "file": "pawmot", "dex": 923, "id": "0923-00",
        "types": ['でんき', 'かくとう'],
        "stats": [70, 115, 70, 70, 60, 105],
    },
    "イエッサン(オス)": {
        "file": "indeedee", "dex": 876, "id": "0876-00",
        "types": ['エスパー', 'ノーマル'],
        "stats": [60, 65, 55, 105, 95, 95],
    },
    "マルノーム": {
        "file": "swalot", "dex": 317, "id": "0317-00",
        "types": ['どく'],
        "stats": [100, 73, 83, 73, 83, 55],
    },
    "ネギガナイト": {
        "file": "sirfetchd", "dex": 865, "id": "0865-00",
        "types": ['かくとう'],
        "stats": [62, 135, 95, 68, 82, 65],
    },
    "バチンウニ": {
        "file": "pincurchin", "dex": 871, "id": "0871-00",
        "types": ['でんき'],
        "stats": [48, 101, 95, 91, 85, 15],
    },
    "インテレオン": {
        "file": "inteleon", "dex": 818, "id": "0818-00",
        "types": ['みず'],
        "stats": [70, 85, 65, 125, 65, 120],
    },
    "イエッサン(メス)": {
        "file": "indeedee-f", "dex": 876, "id": "0876-01",
        "types": ['エスパー', 'ノーマル'],
        "stats": [70, 55, 65, 95, 105, 85],
    },
    "ガブリアス": {
        "file": "garchomp", "dex": 445, "id": "0445-00",
        "types": ["ドラゴン", "じめん"],
        "stats": [108, 130, 95, 80, 85, 102],
        "analysis": ["garchomp-analysis-m3", "garchomp-analysis-m2"],
    },
    "ブリジュラス": {
        "file": "archaludon", "analysis": ["archaludon-analysis-m3", "archaludon-analysis-m2"], "dex": 1018, "id": "1018-00",
        "types": ["ドラゴン", "はがね"],
        "stats": [90, 105, 130, 125, 65, 85],
    },
    "マスカーニャ": {
        "file": "meowscarada", "analysis": ["meowscarada-analysis-m3", "meowscarada-analysis-m2"], "dex": 908, "id": "0908-00",
        "types": ["くさ", "あく"],
        "stats": [76, 110, 70, 70, 70, 123],
    },
    "アシレーヌ": {
        "file": "primarina", "analysis": ["primarina-analysis-m2"], "dex": 730, "id": "0730-00",
        "types": ["みず", "フェアリー"],
        "stats": [80, 74, 74, 126, 116, 60],
    },
    "リザードン": {
        "file": "charizard", "dex": 6, "id": "0006-00",
        "types": ["ほのお", "ひこう"],
        "stats": [78, 84, 78, 109, 85, 100],
        "analysis": ["charizard-analysis-m3"]},
    "アーマーガア": {
        "file": "corviknight", "analysis": ["corviknight-analysis-m3", "corviknight-analysis-m2"], "dex": 823, "id": "0823-00",
        "types": ["はがね", "ひこう"],
        "stats": [98, 87, 105, 53, 85, 72],
    },
    "イダイトウ(オス)": {
        "file": "basculegion", "analysis": ["basculegion-analysis-m2"], "dex": 902, "id": "0902-00",
        "types": ["みず", "ゴースト"],
        "stats": [120, 112, 65, 80, 75, 78],
    },
    "カバルドン": {
        "file": "hippowdon", "analysis": ["hippowdon-analysis-m2"], "dex": 450, "id": "0450-00",
        "types": ["じめん"],
        "stats": [108, 112, 118, 68, 72, 47],
    },
    "ルカリオ": {
        "file": "lucario", "analysis": ["lucario-analysis-m2"], "dex": 448, "id": "0448-00",
        "types": ["かくとう", "はがね"],
        "stats": [70, 110, 70, 115, 70, 90],
    },
    "ゲンガー": {
        "file": "gengar", "dex": 94, "id": "0094-00",
        "types": ["ゴースト", "どく"],
        "stats": [60, 65, 60, 130, 75, 110],
        "analysis": ["gengar-analysis-m2"],
    },
    "ギャラドス": {
        "file": "gyarados", "dex": 130, "id": "0130-00",
        "types": ["みず", "ひこう"],
        "stats": [95, 125, 79, 60, 100, 81],
        "analysis": ["gyarados-analysis-m2"],
    },
    "ギルガルド": {
        "file": "aegislash", "analysis": ["aegislash-analysis-m2"], "dex": 681, "id": "0681-00",
        "types": ["はがね", "ゴースト"],
        "stats": [60, 50, 150, 50, 150, 60],
    },
    "フラエッテ(永遠)": {
        "file": "floette-eternal", "dex": 670, "id": "0670-05",
        "display_name": "フラエッテ（永遠）",
        "types": ["フェアリー"],
        "stats": [74, 65, 67, 125, 128, 92],
        "analysis": ["florette-analysis-m2"],
    },
    "キラフロル": {
        "file": "glimmora", "dex": 970, "id": "0970-00",
        "types": ["いわ", "どく"],
        "stats": [83, 55, 90, 125, 90, 81],
    },
    "ミミロップ": {
        "file": "lopunny", "analysis": ["lopunny-analysis-m2"], "dex": 428, "id": "0428-00",
        "types": ["ノーマル"],
        "stats": [65, 76, 84, 54, 96, 105],
    },
    "カイリュー": {
        "file": "dragonite", "dex": 149, "id": "0149-00",
        "types": ["ドラゴン", "ひこう"],
        "stats": [91, 134, 95, 100, 100, 80],
        "analysis": ["dragonite-analysis-m2"],
    },
    "ハッサム": {
        "file": "scizor", "analysis": ["scizor-analysis-m2"], "dex": 212, "id": "0212-00",
        "types": ["むし", "はがね"],
        "stats": [70, 130, 100, 55, 80, 65],
    },
    "ウルガモス": {
        "file": "volcarona", "analysis": ["volcarona-analysis-m2"], "dex": 637, "id": "0637-00",
        "types": ["ほのお", "むし"],
        "stats": [85, 60, 65, 135, 105, 100],
    },
    "ミミッキュ": {
        "file": "mimikyu", "analysis": ["mimikyu-analysis-m3", "mimikyu-analysis-m2"], "dex": 778, "id": "0778-00",
        "types": ["ゴースト", "フェアリー"],
        "stats": [55, 90, 80, 50, 105, 96],
    },
    "スターミー": {
        "file": "starmie", "dex": 121, "id": "0121-00",
        "types": ["みず", "エスパー"],
        "stats": [60, 75, 85, 100, 85, 115],
        "analysis": ["starmie-analysis-m2"],
    },
    "サザンドラ": {
        "file": "hydreigon", "analysis": ["hydreigon-analysis-m3", "hydreigon-analysis-m2"], "dex": 635, "id": "0635-00",
        "types": ["あく", "ドラゴン"],
        "stats": [92, 105, 90, 125, 90, 98],
    },
    "ウォッシュロトム": {
        "file": "rotom-wash", "analysis": ["rotom-wash-analysis-m2"], "dex": 479, "id": "0479-02",
        "types": ["みず", "でんき"],
        "stats": [50, 65, 107, 105, 107, 86],
    },
    "ヒスイダイケンキ": {
        "file": "samurott-hisui", "analysis": ["samurott-hisui-analysis-m2"], "dex": 503, "id": "0503-01",
        "display_name": "ダイケンキ（ヒスイ）",
        "types": ["みず", "あく"],
        "stats": [110, 135, 70, 65, 80, 55],
    },
    "ドドゲザン": {
        "file": "kingambit", "analysis": ["kingambit-analysis-m3", "kingambit-analysis-m2"], "dex": 983, "id": "0983-00",
        "types": ["あく", "はがね"],
        "stats": [100, 135, 120, 60, 85, 50],
    },
    "マフォクシー": {
        "file": "delphox", "analysis": ["delphox-analysis-m3", "delphox-analysis-m2"], "dex": 655, "id": "0655-00",
        "types": ["ほのお", "エスパー"],
        "stats": [75, 69, 72, 114, 100, 104],
    },
    "ラウドボーン": {
        "file": "skeledirge", "analysis": ["skeledirge-analysis-m2"], "dex": 911, "id": "0911-00",
        "types": ["ほのお", "ゴースト"],
        "stats": [104, 75, 100, 110, 75, 66],
    },
    "ソウブレイズ": {
        "file": "ceruledge", "analysis": ["ceruledge-analysis-m2"], "dex": 937, "id": "0937-00",
        "types": ["ほのお", "ゴースト"],
        "stats": [75, 125, 80, 60, 80, 85],
    },
    "ゲッコウガ": {
        "file": "greninja", "analysis": ["greninja-analysis-m2"], "dex": 658, "id": "0658-00",
        "types": ["みず", "あく"],
        "stats": [72, 95, 67, 103, 71, 122],
    },
    "フシギバナ": {
        "file": "venusaur", "analysis": ["venusaur-analysis-m2"], "dex": 3, "id": "0003-00",
        "types": ["くさ", "どく"],
        "stats": [80, 82, 83, 100, 100, 80],
    },
    "ブラッキー": {
        "file": "umbreon", "analysis": ["umbreon-analysis-m2"], "dex": 197, "id": "0197-00",
        "types": ["あく"],
        "stats": [95, 65, 110, 60, 130, 65],
    },
    "ハラバリー": {
        "file": "bellibolt", "analysis": ["bellibolt-analysis-m2"], "dex": 939, "id": "0939-00",
        "types": ["でんき"],
        "stats": [109, 64, 67, 91, 67, 43],
    },
    "カメックス": {
        "file": "blastoise", "analysis": ["blastoise-analysis-m2"], "dex": 9, "id": "0009-00",
        "types": ["みず"],
        "stats": [79, 83, 100, 85, 105, 78],
    },
    "ガルーラ": {
        "file": "kangaskhan", "analysis": ["kangaskhan-analysis-m2"], "dex": 115, "id": "0115-00",
        "types": ["ノーマル"],
        "stats": [105, 95, 80, 40, 80, 90],
    },
    "オオニューラ": {
        "file": "sneasler", "analysis": ["sneasler-analysis-m2"], "dex": 903, "id": "0903-00",
        "types": ["どく", "かくとう"],
        "stats": [80, 130, 60, 40, 65, 120],
    },
    "クエスパトラ": {
        "file": "espathra", "analysis": ["espathra-analysis-m2"], "dex": 956, "id": "0956-00",
        "types": ["エスパー"],
        "stats": [95, 60, 60, 101, 60, 105],
    },
    "ピクシー": {
        "file": "clefable", "analysis": ["clefable-analysis-m2"], "dex": 36, "id": "0036-00",
        "types": ["フェアリー"],
        "stats": [95, 70, 73, 85, 90, 60],
    },
    "メガニウム": {
        "file": "meganium", "analysis": ["meganium-analysis-m2"], "dex": 154, "id": "0154-00",
        "types": ["くさ"],
        "stats": [80, 82, 100, 83, 100, 80],
    },
    "ヒスイゾロアーク": {
        "file": "zoroark-hisui", "analysis": ["zoroark-hisui-analysis-m2"], "dex": 571, "id": "0571-01",
        "display_name": "ゾロアーク（ヒスイ）",
        "types": ["ノーマル", "ゴースト"],
        "stats": [55, 100, 60, 100, 60, 105],
    },
    "バンギラス": {
        "file": "tyranitar", "analysis": ["tyranitar-analysis-m2"], "dex": 248, "id": "0248-00",
        "types": ["いわ", "あく"],
        "stats": [100, 134, 110, 95, 100, 61],
    },
    "オニシズクモ": {
        "file": "araquanid", "analysis": ["araquanid-analysis-m2"], "dex": 752, "id": "0752-00",
        "types": ["みず", "むし"],
        "stats": [68, 70, 92, 50, 132, 42],
    },
    "ニンフィア": {
        "file": "sylveon", "analysis": ["sylveon-analysis-m2"], "dex": 700, "id": "0700-00",
        "types": ["フェアリー"],
        "stats": [95, 65, 65, 110, 130, 60],
    },
    "ペリッパー": {
        "file": "pelipper", "analysis": ["pelipper-analysis-m3", "pelipper-analysis-m2"], "dex": 279, "id": "0279-00",
        "types": ["みず", "ひこう"],
        "stats": [60, 50, 100, 85, 70, 65],
    },
    "エルフーン": {
        "file": "whimsicott", "analysis": ["whimsicott-analysis-m3", "whimsicott-analysis-m2"], "dex": 547, "id": "0547-00",
        "types": ["くさ", "フェアリー"],
        "stats": [60, 67, 85, 77, 75, 116],
    },
    "マンムー": {
        "file": "mamoswine", "analysis": ["mamoswine-analysis-m2"], "dex": 473, "id": "0473-00",
        "types": ["こおり", "じめん"],
        "stats": [110, 130, 80, 70, 60, 80],
    },
    "カビゴン": {
        "file": "snorlax", "analysis": ["snorlax-analysis-m2"], "dex": 143, "id": "0143-00",
        "types": ["ノーマル"],
        "stats": [160, 110, 65, 65, 110, 30],
    },
    "エアームド": {
        "file": "skarmory", "analysis": ["skarmory-analysis-m2"], "dex": 227, "id": "0227-00",
        "types": ["はがね", "ひこう"],
        "stats": [65, 80, 140, 40, 70, 70],
    },
    "スコヴィラン": {
        "file": "scovillain", "analysis": ["scovillain-analysis-m2"], "dex": 952, "id": "0952-00",
        "types": ["くさ", "ほのお"],
        "stats": [65, 108, 65, 108, 65, 75],
    },
    "エルレイド": {
        "file": "gallade", "analysis": ["gallade-analysis-m2"], "dex": 475, "id": "0475-00",
        "types": ["エスパー", "かくとう"],
        "stats": [68, 125, 65, 65, 115, 80],
    },
    "ヒートロトム": {
        "file": "rotom-heat", "analysis": ["rotom-heat-analysis-m2"], "dex": 479, "id": "0479-01",
        "types": ["ほのお", "でんき"],
        "stats": [50, 65, 107, 105, 107, 86],
    },
    "バイバニラ": {
        "file": "vanilluxe", "analysis": ["vanilluxe-analysis-m2"], "dex": 584, "id": "0584-00",
        "types": ["こおり"],
        "stats": [71, 95, 85, 110, 95, 79],
    },
    # --- 追加分 (rank 50-213) ---
    "ミロカロス": {
        "file": "milotic", "dex": 350, "id": "0350-00",
        "types": ["みず"],
        "stats": [95, 60, 79, 100, 125, 81],
        "analysis": ['milotic-analysis-m2'],
    },
    "ドラパルト": {
        "file": "dragapult", "dex": 887, "id": "0887-00",
        "types": ["ドラゴン", "ゴースト"],
        "stats": [88, 120, 75, 100, 75, 142],
        "analysis": ['dragapult-analysis-m2'],
    },
    "アローラキュウコン": {
        "display_name": "キュウコン（アローラ）",
        "file": "ninetales-alola", "dex": 38, "id": "0038-01",
        "types": ["こおり", "フェアリー"],
        "stats": [73, 67, 75, 81, 100, 109],
        "analysis": ['ninetales-alola-analysis-m2'],
    },
    "サーナイト": {
        "file": "gardevoir", "dex": 282, "id": "0282-00",
        "types": ["エスパー", "フェアリー"],
        "stats": [68, 65, 65, 125, 115, 80],
        "analysis": ['gardevoir-analysis-m2'],
    },
    "ドリュウズ": {
        "file": "excadrill", "dex": 530, "id": "0530-00",
        "types": ["じめん", "はがね"],
        "stats": [110, 135, 60, 50, 65, 88],
        "analysis": ['excadrill-analysis-m2'],
    },
    "ガラルヤドキング": {
        "display_name": "ヤドキング（ガラル）",
        "file": "slowking-galar", "dex": 199, "id": "0199-01",
        "types": ["どく", "エスパー"],
        "stats": [95, 65, 80, 110, 110, 30],
        "analysis": ['slowking-galar-analysis-m2'],
    },
    "ドヒドイデ": {
        "file": "toxapex", "dex": 748, "id": "0748-00",
        "types": ["どく", "みず"],
        "stats": [50, 63, 152, 53, 142, 35],
        "analysis": ['toxapex-analysis-m2'],
    },
    "エンペルト": {
        "file": "empoleon", "dex": 395, "id": "0395-00",
        "types": ["みず", "はがね"],
        "stats": [84, 86, 88, 111, 101, 60],
        "analysis": ['empoleon-analysis-m2'],
    },
    "ジュペッタ": {
        "file": "banette", "dex": 354, "id": "0354-00",
        "types": ["ゴースト"],
        "stats": [64, 115, 65, 83, 63, 65],
        "analysis": ['banette-analysis-m2'],
    },
    "ユキメノコ": {
        "file": "froslass", "dex": 478, "id": "0478-00",
        "types": ["こおり", "ゴースト"],
        "stats": [70, 80, 70, 80, 70, 110],
        "analysis": ['froslass-analysis-m2'],
    },
    "ローブシン": {
        "file": "conkeldurr", "dex": 534, "id": "0534-00",
        "types": ["かくとう"],
        "stats": [105, 140, 95, 55, 65, 45],
        "analysis": ['conkeldurr-analysis-m2'],
    },
    "ポットデス": {
        "file": "polteageist", "dex": 855, "id": "0855-00",
        "types": ["ゴースト"],
        "stats": [60, 65, 65, 134, 114, 70],
        "analysis": ['polteageist-analysis-m2'],
    },
    "バサギリ": {
        "file": "kleavor", "dex": 900, "id": "0900-00",
        "types": ["むし", "いわ"],
        "stats": [70, 135, 95, 45, 70, 85],
        "analysis": ['kleavor-analysis-m2'],
    },
    "ホルード": {
        "file": "diggersby", "dex": 660, "id": "0660-00",
        "types": ["ノーマル", "じめん"],
        "stats": [85, 56, 77, 50, 77, 78],
        "analysis": ['greedent-analysis-m2'],
    },
    "ヘラクロス": {
        "file": "heracross", "dex": 214, "id": "0214-00",
        "types": ["むし", "かくとう"],
        "stats": [80, 125, 75, 40, 95, 85],
        "analysis": ['heracross-analysis-m2'],
    },
    "メタモン": {
        "file": "ditto", "dex": 132, "id": "0132-00",
        "types": ["ノーマル"],
        "stats": [48, 48, 48, 48, 48, 48],
        "analysis": ['ditto-analysis-m2'],
    },
    "ヒスイヌメルゴン": {
        "display_name": "ヌメルゴン（ヒスイ）",
        "file": "goodra-hisui", "dex": 706, "id": "0706-01",
        "types": ["はがね", "ドラゴン"],
        "stats": [80, 100, 100, 110, 150, 60],
        "analysis": ['goodra-hisui-analysis-m2'],
    },
    "マリルリ": {
        "file": "azumarill", "dex": 184, "id": "0184-00",
        "types": ["みず", "フェアリー"],
        "stats": [100, 50, 80, 60, 80, 50],
        "analysis": ['azumarill-analysis-m2'],
    },
    "ウツボット": {
        "file": "victreebel", "dex": 71, "id": "0071-00",
        "types": ["くさ", "どく"],
        "stats": [80, 105, 65, 100, 70, 70],
        "analysis": ['victreebel-analysis-m2'],
    },
    "ヤドラン": {
        "file": "slowbro", "dex": 80, "id": "0080-00",
        "types": ["みず", "エスパー"],
        "stats": [95, 75, 110, 100, 80, 30],
        "analysis": ['slowbro-analysis-m2'],
    },
    "ドデカバシ": {
        "file": "toucannon", "dex": 733, "id": "0733-00",
        "types": ["ノーマル", "ひこう"],
        "stats": [80, 120, 75, 75, 75, 60],
    },
    "ブリムオン": {
        "file": "hatterene", "dex": 858, "id": "0858-00",
        "types": ["エスパー", "フェアリー"],
        "stats": [80, 85, 75, 110, 100, 70],
    },
    "ガメノデス": {
        "file": "barbaracle", "dex": 689, "id": "0689-00",
        "types": ["いわ", "みず"],
        "stats": [72, 105, 115, 54, 86, 68],
        "analysis": ["barbaracle-analysis-m3"]},
    "カラマネロ": {
        "file": "malamar", "dex": 687, "id": "0687-00",
        "types": ["あく", "エスパー"],
        "stats": [86, 92, 88, 68, 75, 73],
    },
    "ムシャーナ": {
        "file": "musharna", "dex": 518, "id": "0518-00",
        "types": ["エスパー"],
        "stats": [116, 55, 85, 107, 95, 29],
    },
    "ビビヨン": {
        "file": "vivillon", "dex": 666, "id": "0666-18",
        "types": ["むし", "ひこう"],
        "stats": [80, 52, 50, 90, 50, 89],
    },
    "ジャローダ": {
        "file": "serperior", "dex": 497, "id": "0497-00",
        "types": ["くさ"],
        "stats": [75, 75, 95, 75, 95, 113],
    },
    "エレザード": {
        "file": "heliolisk", "dex": 695, "id": "0695-00",
        "types": ["でんき", "ノーマル"],
        "stats": [62, 55, 52, 109, 94, 109],
    },
    "ヤミラミ": {
        "file": "sableye", "dex": 302, "id": "0302-00",
        "types": ["あく", "ゴースト"],
        "stats": [50, 75, 75, 65, 65, 50],
    },
    "デカヌチャン": {
        "file": "tinkaton", "dex": 959, "id": "0959-00",
        "types": ["フェアリー", "はがね"],
        "stats": [85, 75, 77, 70, 105, 94],
    },
    "グレンアルマ": {
        "file": "armarouge", "dex": 936, "id": "0936-00",
        "types": ["ほのお", "エスパー"],
        "stats": [85, 60, 100, 125, 80, 75],
    },
    "ヒスイウインディ": {
        "display_name": "ウインディ（ヒスイ）",
        "file": "arcanine-hisui", "dex": 59, "id": "0059-01",
        "types": ["ほのお", "いわ"],
        "stats": [95, 115, 80, 95, 80, 90],
    },
    "ガオガエン": {
        "file": "incineroar", "dex": 727, "id": "0727-00",
        "types": ["ほのお", "あく"],
        "stats": [95, 115, 90, 80, 90, 60],
    },
    "ヤバソチャ": {
        "file": "sinistcha", "dex": 1013, "id": "1013-00",
        "types": ["くさ", "ゴースト"],
        "stats": [71, 60, 106, 121, 80, 70],
    },
    "ウェーニバル": {
        "file": "quaquaval", "dex": 914, "id": "0914-00",
        "types": ["みず", "かくとう"],
        "stats": [85, 120, 80, 85, 75, 85],
    },
    "シャンデラ": {
        "file": "chandelure", "dex": 609, "id": "0609-00",
        "types": ["ゴースト", "ほのお"],
        "stats": [60, 55, 90, 145, 90, 80],
    },
    "ルチャブル": {
        "file": "hawlucha", "dex": 701, "id": "0701-00",
        "types": ["かくとう", "ひこう"],
        "stats": [78, 92, 75, 74, 63, 118],
    },
    "サメハダー": {
        "file": "sharpedo", "dex": 319, "id": "0319-00",
        "types": ["みず", "あく"],
        "stats": [70, 120, 40, 95, 40, 95],
    },
    "エーフィ": {
        "file": "espeon", "dex": 196, "id": "0196-00",
        "types": ["エスパー"],
        "stats": [65, 65, 60, 130, 95, 110],
    },
    "プテラ": {
        "file": "aerodactyl", "dex": 142, "id": "0142-00",
        "types": ["いわ", "ひこう"],
        "stats": [80, 105, 65, 60, 75, 130],
    },
    "イッカネズミ": {
        "file": "maushold", "dex": 925, "id": "0925-00",
        "types": ["ノーマル"],
        "stats": [74, 75, 70, 65, 75, 111],
    },
    "シャワーズ": {
        "file": "vaporeon", "dex": 134, "id": "0134-00",
        "types": ["みず"],
        "stats": [130, 65, 60, 110, 95, 65],
    },
    "ブリガロン": {
        "file": "chesnaught", "dex": 652, "id": "0652-00",
        "types": ["くさ", "かくとう"],
        "stats": [88, 107, 122, 74, 75, 64],
    },
    "ミミズズ": {
        "file": "orthworm", "dex": 968, "id": "0968-00",
        "types": ["はがね"],
        "stats": [70, 85, 145, 60, 55, 65],
    },
    "カイロス": {
        "file": "pinsir", "dex": 127, "id": "0127-00",
        "types": ["むし"],
        "stats": [65, 125, 100, 55, 70, 85],
    },
    "ゴウカザル": {
        "file": "infernape", "dex": 392, "id": "0392-00",
        "types": ["ほのお", "かくとう"],
        "stats": [76, 104, 71, 104, 71, 108],
    },
    "ヒスイジュナイパー": {
        "display_name": "ジュナイパー（ヒスイ）",
        "file": "decidueye-hisui", "dex": 724, "id": "0724-01",
        "types": ["くさ", "かくとう"],
        "stats": [88, 112, 80, 95, 95, 60],
    },
    "ボスゴドラ": {
        "file": "aggron", "dex": 306, "id": "0306-00",
        "types": ["はがね", "いわ"],
        "stats": [70, 110, 180, 60, 60, 50],
    },
    "チリーン": {
        "file": "chimecho", "dex": 358, "id": "0358-00",
        "types": ["エスパー"],
        "stats": [75, 50, 80, 95, 90, 65],
    },
    "ガラルヤドラン": {
        "display_name": "ヤドラン（ガラル）",
        "file": "slowbro-galar", "dex": 80, "id": "0080-02",
        "types": ["どく", "エスパー"],
        "stats": [95, 100, 95, 100, 70, 30],
    },
    "イダイトウ(メス)": {
        "display_name": "イダイトウ（メス）",
        "file": "basculegion-f", "dex": 902, "id": "0902-01",
        "types": ["みず", "ゴースト"],
        "stats": [120, 92, 65, 100, 75, 78],
    },
    "スピアー": {
        "file": "beedrill", "dex": 15, "id": "0015-00",
        "types": ["むし", "どく"],
        "stats": [65, 90, 40, 45, 80, 75],
    },
    "オーダイル": {
        "file": "feraligatr", "dex": 160, "id": "0160-00",
        "types": ["みず"],
        "stats": [85, 105, 100, 79, 83, 78],
    },
    "フーディン": {
        "file": "alakazam", "dex": 65, "id": "0065-00",
        "types": ["エスパー"],
        "stats": [55, 50, 45, 135, 95, 120],
    },
    "ケケンカニ": {
        "file": "crabominable", "dex": 740, "id": "0740-00",
        "types": ["かくとう", "こおり"],
        "stats": [97, 132, 77, 62, 67, 43],
    },
    "ウインディ": {
        "file": "arcanine", "dex": 59, "id": "0059-00",
        "types": ["ほのお"],
        "stats": [90, 110, 80, 100, 80, 95],
    },
    "ユキノオー": {
        "file": "abomasnow", "dex": 460, "id": "0460-00",
        "types": ["くさ", "こおり"],
        "stats": [90, 92, 75, 92, 85, 60],
    },
    "グライオン": {
        "file": "gliscor", "dex": 472, "id": "0472-00",
        "types": ["じめん", "ひこう"],
        "stats": [75, 95, 125, 45, 75, 95],
    },
    "ピジョット": {
        "file": "pidgeot", "dex": 18, "id": "0018-00",
        "types": ["ノーマル", "ひこう"],
        "stats": [83, 80, 75, 70, 70, 101],
    },
    "イルカマン": {
        "file": "palafin", "dex": 964, "id": "0964-00",
        "types": ["みず"],
        "stats": [100, 70, 72, 53, 62, 100],
    },
    "ヒスイバクフーン": {
        "display_name": "バクフーン（ヒスイ）",
        "file": "typhlosion-hisui", "dex": 157, "id": "0157-01",
        "types": ["ほのお", "ゴースト"],
        "stats": [73, 84, 78, 119, 85, 95],
    },
    "ファイアロー": {
        "file": "talonflame", "dex": 663, "id": "0663-00",
        "types": ["ほのお", "ひこう"],
        "stats": [78, 81, 71, 74, 69, 126],
    },
    "バンバドロ": {
        "file": "mudsdale", "dex": 750, "id": "0750-00",
        "types": ["じめん"],
        "stats": [100, 125, 100, 55, 85, 35],
    },
    "エンニュート": {
        "file": "salazzle", "dex": 758, "id": "0758-00",
        "types": ["どく", "ほのお"],
        "stats": [68, 64, 60, 111, 60, 117],
    },
    "マニューラ": {
        "file": "weavile", "dex": 461, "id": "0461-00",
        "types": ["あく", "こおり"],
        "stats": [70, 120, 65, 45, 85, 125],
    },
    "チャーレム": {
        "file": "medicham", "dex": 308, "id": "0308-00",
        "types": ["かくとう", "エスパー"],
        "stats": [60, 60, 75, 60, 75, 80],
    },
    "ルガルガン(たそがれ)": {
        "display_name": "ルガルガン（たそがれ）",
        "file": "lycanroc-dusk", "dex": 745, "id": "0745-02",
        "types": ["いわ"],
        "stats": [75, 117, 65, 55, 65, 110],
    },
    "ケンタロス:炎": {
        "display_name": "ケンタロス（炎）",
        "file": "tauros-blaze", "dex": 128, "id": "0128-02",
        "types": ["かくとう", "ほのお"],
        "stats": [75, 110, 105, 30, 70, 100],
    },
    "デンリュウ": {
        "file": "ampharos", "dex": 181, "id": "0181-00",
        "types": ["でんき"],
        "stats": [90, 75, 85, 115, 90, 55],
    },
    "アリアドス": {
        "file": "ariados", "dex": 168, "id": "0168-00",
        "types": ["むし", "どく"],
        "stats": [70, 90, 70, 60, 70, 40],
    },
    "チルタリス": {
        "file": "altaria", "dex": 334, "id": "0334-00",
        "types": ["ドラゴン", "ひこう"],
        "stats": [75, 70, 90, 70, 105, 80],
    },
    "ジャラランガ": {
        "file": "kommo-o", "dex": 784, "id": "0784-00",
        "types": ["ドラゴン", "かくとう"],
        "stats": [75, 110, 125, 100, 105, 85],
    },
    "ワルビアル": {
        "file": "krookodile", "dex": 553, "id": "0553-00",
        "types": ["じめん", "あく"],
        "stats": [95, 117, 80, 65, 70, 92],
    },
    "グレイシア": {
        "file": "glaceon", "dex": 471, "id": "0471-00",
        "types": ["こおり"],
        "stats": [65, 60, 110, 130, 95, 65],
    },
    "エンブオー": {
        "file": "emboar", "dex": 500, "id": "0500-00",
        "types": ["ほのお", "かくとう"],
        "stats": [110, 123, 65, 100, 65, 65],
    },
    "ドダイトス": {
        "file": "torterra", "dex": 389, "id": "0389-00",
        "types": ["くさ", "じめん"],
        "stats": [95, 109, 105, 75, 85, 56],
    },
    "ライボルト": {
        "file": "manectric", "dex": 310, "id": "0310-00",
        "types": ["でんき"],
        "stats": [70, 75, 60, 105, 60, 105],
    },
    "フォレトス": {
        "file": "forretress", "dex": 205, "id": "0205-00",
        "types": ["むし", "はがね"],
        "stats": [75, 90, 140, 60, 60, 40],
    },
    "ペロリーム": {
        "file": "slurpuff", "dex": 685, "id": "0685-00",
        "types": ["フェアリー"],
        "stats": [82, 80, 86, 85, 75, 72],
    },
    "アマージョ": {
        "file": "tsareena", "dex": 763, "id": "0763-00",
        "types": ["くさ"],
        "stats": [72, 120, 98, 50, 98, 72],
    },
    "ブロスター": {
        "file": "clawitzer", "dex": 693, "id": "0693-00",
        "types": ["みず"],
        "stats": [71, 73, 88, 120, 89, 59],
    },
    "カイリキー": {
        "file": "machamp", "dex": 68, "id": "0068-00",
        "types": ["かくとう"],
        "stats": [90, 130, 80, 65, 85, 55],
    },
    "サンダース": {
        "file": "jolteon", "dex": 135, "id": "0135-00",
        "types": ["でんき"],
        "stats": [65, 65, 60, 110, 95, 130],
    },
    "コータス": {
        "file": "torkoal", "dex": 324, "id": "0324-00",
        "types": ["ほのお"],
        "stats": [70, 85, 140, 85, 70, 20],
    },
    "キョジオーン": {
        "file": "garganacl", "dex": 934, "id": "0934-00",
        "types": ["いわ"],
        "stats": [100, 100, 130, 45, 90, 35],
    },
    "デスバーン": {
        "file": "runerigus", "dex": 867, "id": "0867-00",
        "types": ["じめん", "ゴースト"],
        "stats": [58, 95, 145, 50, 105, 30],
    },
    "デスカーン": {
        "file": "cofagrigus", "dex": 563, "id": "0563-00",
        "types": ["ゴースト"],
        "stats": [58, 50, 145, 95, 105, 30],
    },
    "アブソル": {
        "file": "absol", "dex": 359, "id": "0359-00",
        "types": ["あく"],
        "stats": [65, 130, 60, 75, 60, 75],
    },
    "オニゴーリ": {
        "file": "glalie", "dex": 362, "id": "0362-00",
        "types": ["こおり"],
        "stats": [80, 80, 80, 80, 80, 80],
    },
    "カットロトム": {
        "file": "rotom-mow", "dex": 479, "id": "0479-05",
        "types": ["でんき", "くさ"],
        "stats": [50, 65, 107, 105, 107, 86],
    },
    "オンバーン": {
        "file": "noivern", "dex": 715, "id": "0715-00",
        "types": ["ひこう", "ドラゴン"],
        "stats": [85, 70, 80, 97, 80, 123],
    },
    "モルペコ": {
        "file": "morpeko", "dex": 877, "id": "0877-00",
        "types": ["でんき", "あく"],
        "stats": [58, 95, 58, 70, 58, 97],
    },
    "ヘルガー": {
        "file": "houndoom", "dex": 229, "id": "0229-00",
        "types": ["あく", "ほのお"],
        "stats": [75, 90, 50, 110, 80, 95],
    },
    "ピカチュウ": {
        "file": "pikachu", "dex": 25, "id": "0025-00",
        "types": ["でんき"],
        "stats": [35, 55, 40, 50, 50, 90],
    },
    "ミカルゲ": {
        "file": "spiritomb", "dex": 442, "id": "0442-00",
        "types": ["ゴースト", "あく"],
        "stats": [50, 92, 108, 92, 108, 35],
    },
    "リキキリン": {
        "file": "farigiraf", "dex": 981, "id": "0981-00",
        "types": ["ノーマル", "エスパー"],
        "stats": [120, 90, 70, 110, 70, 60],
    },
    "ゾロアーク": {
        "file": "zoroark", "dex": 571, "id": "0571-00",
        "types": ["あく"],
        "stats": [60, 105, 60, 120, 60, 105],
    },
    "ドクロッグ": {
        "file": "toxicroak", "dex": 454, "id": "0454-00",
        "types": ["どく", "かくとう"],
        "stats": [83, 106, 65, 86, 65, 85],
    },
    "ジジーロン": {
        "file": "drampa", "dex": 780, "id": "0780-00",
        "types": ["ノーマル", "ドラゴン"],
        "stats": [78, 60, 85, 135, 91, 36],
    },
    "クレッフィ": {
        "file": "klefki", "dex": 707, "id": "0707-00",
        "types": ["はがね", "フェアリー"],
        "stats": [57, 80, 91, 80, 87, 75],
    },
    "ロズレイド": {
        "file": "roserade", "dex": 407, "id": "0407-00",
        "types": ["くさ", "どく"],
        "stats": [60, 70, 65, 125, 105, 90],
    },
    "ニョロトノ": {
        "file": "politoed", "dex": 186, "id": "0186-00",
        "types": ["みず"],
        "stats": [90, 75, 75, 90, 100, 70],
    },
    "ゴロンダ": {
        "file": "pangoro", "dex": 675, "id": "0675-00",
        "types": ["かくとう", "あく"],
        "stats": [95, 124, 78, 69, 71, 58],
    },
    "ヤドキング": {
        "file": "slowking", "dex": 199, "id": "0199-00",
        "types": ["みず", "エスパー"],
        "stats": [95, 75, 80, 100, 110, 30],
    },
    "ドサイドン": {
        "file": "rhyperior", "dex": 464, "id": "0464-00",
        "types": ["じめん", "いわ"],
        "stats": [115, 140, 130, 55, 55, 40],
    },
    "ハガネール": {
        "file": "steelix", "dex": 208, "id": "0208-00",
        "types": ["はがね", "じめん"],
        "stats": [75, 85, 200, 55, 65, 30],
    },
    "キュウコン": {
        "file": "ninetales", "dex": 38, "id": "0038-00",
        "types": ["ほのお"],
        "stats": [73, 76, 75, 81, 100, 100],
    },
    "ランクルス": {
        "file": "reuniclus", "dex": 579, "id": "0579-00",
        "types": ["エスパー"],
        "stats": [110, 65, 75, 125, 85, 30],
    },
    "カミツオロチ": {
        "file": "hydrapple", "dex": 1019, "id": "1019-00",
        "types": ["くさ", "ドラゴン"],
        "stats": [106, 80, 110, 120, 80, 44],
    },
    "ヌメルゴン": {
        "file": "goodra", "dex": 706, "id": "0706-00",
        "types": ["ドラゴン"],
        "stats": [90, 100, 70, 110, 150, 80],
    },
    "ゴルーグ": {
        "file": "golurk", "dex": 623, "id": "0623-00",
        "types": ["じめん", "ゴースト"],
        "stats": [89, 124, 80, 55, 80, 55],
    },
    "バクフーン": {
        "file": "typhlosion", "dex": 157, "id": "0157-00",
        "types": ["ほのお"],
        "stats": [78, 84, 78, 109, 85, 100],
    },
    "マホイップ": {
        "file": "alcremie", "dex": 869, "id": "0869-00",
        "types": ["フェアリー"],
        "stats": [65, 60, 75, 110, 121, 64],
    },
    "バクーダ": {
        "file": "camerupt", "dex": 323, "id": "0323-00",
        "types": ["ほのお", "じめん"],
        "stats": [70, 100, 70, 105, 75, 40],
    },
    "ケンタロス:水": {
        "display_name": "ケンタロス（水）",
        "file": "tauros-aqua", "dex": 128, "id": "0128-03",
        "types": ["かくとう", "みず"],
        "stats": [75, 110, 105, 30, 70, 100],
    },
    "ニャオニクス(オス)": {
        "display_name": "ニャオニクス（オス）",
        "file": "meowstic", "dex": 678, "id": "0678-00",
        "types": ["エスパー"],
        "stats": [74, 48, 76, 83, 81, 104],
    },
    "サダイジャ": {
        "file": "sandaconda", "dex": 844, "id": "0844-00",
        "types": ["じめん"],
        "stats": [72, 107, 125, 65, 70, 71],
    },
    "オーロット": {
        "file": "trevenant", "dex": 709, "id": "0709-00",
        "types": ["ゴースト", "くさ"],
        "stats": [85, 110, 76, 65, 82, 56],
    },
    "クレベース": {
        "file": "avalugg", "dex": 713, "id": "0713-00",
        "types": ["こおり"],
        "stats": [95, 117, 184, 44, 46, 28],
    },
    "ガチゴラス": {
        "file": "tyrantrum", "dex": 697, "id": "0697-00",
        "types": ["いわ", "ドラゴン"],
        "stats": [82, 121, 119, 69, 59, 71],
    },
    "レントラー": {
        "file": "luxray", "dex": 405, "id": "0405-00",
        "types": ["でんき"],
        "stats": [80, 120, 79, 95, 79, 70],
    },
    "トリデプス": {
        "file": "bastiodon", "dex": 411, "id": "0411-00",
        "types": ["いわ", "はがね"],
        "stats": [60, 52, 168, 47, 138, 30],
    },
    "フラージェス": {
        "file": "florges", "dex": 671, "id": "0671-00",
        "types": ["フェアリー"],
        "stats": [78, 65, 68, 112, 154, 75],
    },
    "アヤシシ": {
        "file": "wyrdeer", "dex": 899, "id": "0899-00",
        "types": ["ノーマル", "エスパー"],
        "stats": [103, 105, 72, 105, 75, 65],
    },
    "リーフィア": {
        "file": "leafeon", "dex": 470, "id": "0470-00",
        "types": ["くさ"],
        "stats": [65, 110, 130, 60, 65, 95],
    },
    "マッギョ": {
        "file": "stunfisk", "dex": 618, "id": "0618-00",
        "types": ["じめん", "でんき"],
        "stats": [109, 66, 84, 81, 99, 32],
    },
    "エモンガ": {
        "file": "emolga", "dex": 587, "id": "0587-00",
        "types": ["でんき", "ひこう"],
        "stats": [55, 75, 60, 75, 60, 103],
    },
    "アマルルガ": {
        "file": "aurorus", "dex": 699, "id": "0699-00",
        "types": ["いわ", "こおり"],
        "stats": [123, 77, 72, 99, 92, 58],
    },
    "ブースター": {
        "file": "flareon", "dex": 136, "id": "0136-00",
        "types": ["ほのお"],
        "stats": [65, 130, 60, 95, 110, 65],
    },
    "ヒスイクレベース": {
        "display_name": "クレベース（ヒスイ）",
        "file": "avalugg-hisui", "dex": 713, "id": "0713-01",
        "types": ["こおり", "いわ"],
        "stats": [95, 127, 184, 34, 36, 38],
    },
    "アーボック": {
        "file": "arbok", "dex": 24, "id": "0024-00",
        "types": ["どく"],
        "stats": [60, 95, 69, 65, 79, 80],
    },
    "フロストロトム": {
        "file": "rotom-frost", "dex": 479, "id": "0479-03",
        "types": ["でんき", "こおり"],
        "stats": [50, 65, 107, 105, 107, 86],
    },
    "パンプジン(ギガだましゅ)": {
        "display_name": "パンプジン（とくだい）",
        "file": "gourgeist-super", "dex": 711, "id": "0711-03",
        "types": ["ゴースト", "くさ"],
        "stats": [85, 100, 122, 58, 75, 54],
    },
    "タブンネ": {
        "file": "audino", "dex": 531, "id": "0531-00",
        "types": ["ノーマル"],
        "stats": [103, 60, 86, 60, 86, 50],
    },
    "アローラライチュウ": {
        "display_name": "ライチュウ（アローラ）",
        "file": "raichu-alola", "dex": 26, "id": "0026-01",
        "types": ["でんき", "エスパー"],
        "stats": [60, 85, 50, 95, 85, 110],
    },
    "レパルダス": {
        "file": "liepard", "dex": 510, "id": "0510-00",
        "types": ["あく"],
        "stats": [64, 88, 50, 88, 50, 106],
    },
    "ジュナイパー": {
        "file": "decidueye", "dex": 724, "id": "0724-00",
        "types": ["くさ", "ゴースト"],
        "stats": [78, 107, 75, 100, 100, 70],
    },
    "ガラルマッギョ": {
        "display_name": "マッギョ（ガラル）",
        "file": "stunfisk-galar", "dex": 618, "id": "0618-01",
        "types": ["じめん", "はがね"],
        "stats": [109, 81, 99, 66, 84, 32],
    },
    "スピンロトム": {
        "file": "rotom-fan", "dex": 479, "id": "0479-04",
        "types": ["でんき", "ひこう"],
        "stats": [50, 65, 107, 105, 107, 86],
    },
    "ライチュウ": {
        "file": "raichu", "dex": 26, "id": "0026-00",
        "types": ["でんき"],
        "stats": [60, 90, 55, 90, 80, 110],
        "analysis": ["raichu-y-analysis-m3"]},
    "デデンネ": {
        "file": "dedenne", "dex": 702, "id": "0702-00",
        "types": ["でんき", "フェアリー"],
        "stats": [67, 58, 57, 81, 67, 101],
    },
    "バリコオル": {
        "file": "mr-rime", "dex": 866, "id": "0866-00",
        "types": ["こおり", "むし"],
        "stats": [80, 85, 75, 110, 100, 70],
    },
    "ダストダス": {
        "file": "garbodor", "dex": 569, "id": "0569-00",
        "types": ["どく"],
        "stats": [80, 95, 82, 60, 82, 75],
    },
    "ニャオニクス(メス)": {
        "display_name": "ニャオニクス（メス）",
        "file": "meowstic-f", "dex": 678, "id": "0678-01",
        "types": ["エスパー"],
        "stats": [74, 48, 76, 83, 81, 104],
    },
    "ツンベアー": {
        "file": "beartic", "dex": 614, "id": "0614-00",
        "types": ["こおり"],
        "stats": [95, 130, 80, 70, 80, 50],
    },
    "ラムパルド": {
        "file": "rampardos", "dex": 409, "id": "0409-00",
        "types": ["いわ"],
        "stats": [97, 165, 60, 65, 50, 58],
    },
    "ルガルガン(昼)": {
        "display_name": "ルガルガン（まひる）",
        "file": "lycanroc-midday", "dex": 745, "id": "0745-00",
        "types": ["いわ"],
        "stats": [75, 115, 65, 55, 65, 112],
    },
    "トリミアン": {
        "file": "furfrou", "dex": 676, "id": "0676-00",
        "types": ["ノーマル"],
        "stats": [75, 80, 60, 65, 90, 102],
    },
    "タルップル": {
        "file": "appletun", "dex": 842, "id": "0842-00",
        "types": ["くさ", "ドラゴン"],
        "stats": [110, 85, 80, 100, 80, 30],
    },
    "ヒヤッキー": {
        "file": "simipour", "dex": 516, "id": "0516-00",
        "types": ["みず"],
        "stats": [75, 98, 63, 98, 63, 101],
    },
    "ナゲツケサル": {
        "file": "passimian", "dex": 766, "id": "0766-00",
        "types": ["かくとう"],
        "stats": [100, 120, 90, 40, 60, 80],
    },
    "パンプジン(ちゅうだましゅ)": {
        "display_name": "パンプジン（ふつう）",
        "file": "gourgeist", "dex": 711, "id": "0711-00",
        "types": ["ゴースト", "くさ"],
        "stats": [65, 90, 122, 58, 75, 84],
    },
    "ルガルガン(まよなか)": {
        "display_name": "ルガルガン（まよなか）",
        "file": "lycanroc-midnight", "dex": 745, "id": "0745-01",
        "types": ["いわ"],
        "stats": [85, 115, 75, 55, 75, 82],
    },
    "ケンタロス": {
        "file": "tauros", "dex": 128, "id": "0128-00",
        "types": ["ノーマル"],
        "stats": [75, 100, 95, 40, 70, 110],
    },
    "バオッキー": {
        "file": "simisear", "dex": 514, "id": "0514-00",
        "types": ["ほのお"],
        "stats": [75, 98, 63, 98, 63, 101],
    },
    "アップリュー": {
        "file": "flapple", "dex": 841, "id": "0841-00",
        "types": ["くさ", "ドラゴン"],
        "stats": [70, 110, 80, 95, 60, 70],
    },
    "ヤレユータン": {
        "file": "oranguru", "dex": 765, "id": "0765-00",
        "types": ["ノーマル", "エスパー"],
        "stats": [90, 60, 80, 90, 110, 60],
    },
    "ヤナッキー": {
        "file": "simisage", "dex": 512, "id": "0512-00",
        "types": ["くさ"],
        "stats": [75, 98, 63, 98, 63, 101],
    },
    "ダイケンキ": {
        "file": "samurott", "dex": 503, "id": "0503-00",
        "types": ["みず"],
        "stats": [95, 100, 85, 108, 70, 70],
    },
    "ポワルン": {
        "file": "castform", "dex": 351, "id": "0351-00",
        "types": ["ノーマル"],
        "stats": [70, 70, 70, 70, 70, 70],
    },
    "フレフワン": {
        "file": "aromatisse", "dex": 683, "id": "0683-00",
        "types": ["フェアリー"],
        "stats": [57, 80, 99, 80, 87, 50],
    },
    "ミルホッグ": {
        "file": "watchog", "dex": 505, "id": "0505-00",
        "types": ["ノーマル"],
        "stats": [60, 85, 69, 60, 69, 77],
    },
    "ロトム": {
        "file": "rotom", "dex": 479, "id": "0479-00",
        "types": ["でんき", "ゴースト"],
        "stats": [50, 50, 77, 95, 77, 91],
    },
    "パンプジン(こだましゅ)": {
        "display_name": "パンプジン（ちいさい）",
        "file": "gourgeist-small", "dex": 711, "id": "0711-01",
        "types": ["ゴースト", "くさ"],
        "stats": [55, 85, 122, 58, 75, 99],
    },
    "パンプジン(おおだましゅ)": {
        "display_name": "パンプジン（おおきい）",
        "file": "gourgeist-large", "dex": 711, "id": "0711-02",
        "types": ["ゴースト", "くさ"],
        "stats": [75, 95, 122, 58, 75, 69],
    },
    "ケンタロス:格": {
        "display_name": "ケンタロス（格）",
        "file": "tauros-combat", "dex": 128, "id": "0128-01",
        "types": ["かくとう"],
        "stats": [75, 110, 105, 30, 70, 100],
    },
    # --- M-3新規ポケモン ---
    "ラグラージ": {"file": "swampert", "dex": 260, "id": "0260-00", "types": ["みず", "じめん"], "stats": [100, 110, 90, 85, 90, 60], "analysis": ["swampert-analysis-m3"]},
    "ムクホーク": {"file": "staraptor", "dex": 398, "id": "0398-00", "types": ["ノーマル", "ひこう"], "stats": [85, 120, 70, 50, 60, 100], "analysis": ["staraptor-analysis-m3"]},
    "メタグロス": {"file": "metagross", "dex": 376, "id": "0376-00", "types": ["はがね", "エスパー"], "stats": [80, 135, 130, 95, 90, 70], "analysis": ["metagross-analysis-m3"]},
    "サーフゴー": {"file": "gholdengo", "dex": 1000, "id": "1000-00", "types": ["はがね", "ゴースト"], "stats": [87, 60, 95, 133, 91, 84], "analysis": ["gholdengo-analysis-m3"]},
    "バシャーモ": {"file": "blaziken", "dex": 257, "id": "0257-00", "types": ["ほのお", "かくとう"], "stats": [80, 120, 70, 110, 70, 80], "analysis": ["blaziken-analysis-m3"]},
    "クチート": {"file": "mawile", "dex": 303, "id": "0303-00", "types": ["はがね", "フェアリー"], "stats": [50, 85, 85, 55, 55, 50], "analysis": ["mawile-analysis-m3"]},
    "オーロンゲ": {"file": "grimmsnarl", "dex": 861, "id": "0861-00", "types": ["あく", "フェアリー"], "stats": [95, 120, 65, 95, 75, 60], "analysis": ["grimmsnarl-analysis-m3"]},
    "コノヨザル": {"file": "annihilape", "dex": 979, "id": "0979-00", "types": ["かくとう", "ゴースト"], "stats": [110, 115, 80, 50, 90, 90], "analysis": ["annihilape-analysis-m3"]},
    "ハカドッグ": {"file": "houndstone", "dex": 972, "id": "0972-00", "types": ["ゴースト"], "stats": [72, 101, 100, 50, 97, 68]},
    "ハリーマン": {"file": "overqwil", "dex": 904, "id": "0904-00", "types": ["あく", "どく"], "stats": [85, 115, 95, 65, 65, 85], "analysis": ["overqwil-analysis-m3"]},
    "ドラミドロ": {"file": "dragalge", "dex": 691, "id": "0691-00", "types": ["どく", "ドラゴン"], "stats": [65, 75, 90, 97, 123, 44], "analysis": ["dragalge-analysis-m3"]},
    "シビルドン": {"file": "eelektross", "dex": 604, "id": "0604-00", "types": ["でんき"], "stats": [85, 115, 80, 105, 80, 50], "analysis": ["eelektross-analysis-m3"]},
    "ジュカイン": {"file": "sceptile", "dex": 254, "id": "0254-00", "types": ["くさ"], "stats": [70, 85, 65, 105, 85, 120], "analysis": ["sceptile-analysis-m3"]},
    "ズルズキン": {"file": "scrafty", "dex": 560, "id": "0560-00", "types": ["あく", "かくとう"], "stats": [65, 90, 115, 45, 115, 58], "analysis": ["scrafty-analysis-m3"]},
    "ペンドラー": {"file": "scolipede", "dex": 545, "id": "0545-00", "types": ["むし", "どく"], "stats": [60, 100, 89, 55, 69, 112], "analysis": ["scolipede-analysis-m3"]},
    "カエンジシ": {"file": "pyroar", "dex": 668, "id": "0668-00", "types": ["ほのお", "ノーマル"], "stats": [86, 68, 72, 109, 66, 106], "analysis": ["pyroar-analysis-m3"]},
    "タイレーツ": {"file": "falinks", "dex": 870, "id": "0870-00", "types": ["かくとう"], "stats": [65, 100, 100, 70, 60, 75]},
    "ラフレシア": {"file": "vileplume", "dex": 45, "id": "0045-00", "types": ["くさ", "どく"], "stats": [75, 80, 85, 110, 90, 50]},
    "ハリーセン": {"file": "qwilfish", "dex": 211, "id": "0211-00", "types": ["みず", "どく"], "stats": [65, 95, 85, 55, 55, 85]},
}

STAT_NAMES = ["HP", "こうげき", "ぼうぎょ", "とくこう", "とくぼう", "すばやさ"]
STAT_COLORS = [
    "linear-gradient(90deg,#60a5fa,#3b82f6)",
    "linear-gradient(90deg,#f97316,#dc2626)",
    "linear-gradient(90deg,#60a5fa,#3b82f6)",
    "linear-gradient(90deg,#c084fc,#7c3aed)",
    "linear-gradient(90deg,#60a5fa,#3b82f6)",
    "linear-gradient(90deg,#34d399,#059669)",
]

def get_ability_desc(ability_name: str) -> str:
    """DBのability_masterからeffect_textを取得する"""
    conn = get_conn()
    row = conn.execute(
        "SELECT effect_text FROM ability_master WHERE name_jp=?", (ability_name,)
    ).fetchone()
    conn.close()
    if row and row[0]:
        return row[0]
    return "—"


def get_move_desc(move_name: str) -> str:
    conn = get_conn()
    row = conn.execute(
        "SELECT type, category, power, pp, accuracy, effect_text FROM move_master WHERE name_jp=?", (move_name,)
    ).fetchone()
    conn.close()
    if not row:
        return ""
    type_jp, cat, power, pp, accuracy, effect = row

    CAT_COLOR = {"physical": "#ef4444", "special": "#3b82f6", "status": "#10b981"}
    cat_jp = {"physical": "物理", "special": "特殊", "status": "変化"}.get(cat, cat or "")
    cat_color = CAT_COLOR.get(cat, "#6b7280")

    # タイプバッジ
    type_num = TYPE_NUM.get(type_jp, "00")
    type_slug = TYPE_SLUG.get(type_jp, "normal")
    type_badge = (f'<img src="/images/types/type-{type_num}-{type_slug}.png" '
                  f'alt="{type_jp}" style="height:16px;vertical-align:middle">')

    # カテゴリバッジ
    cat_badge = (f'<span style="background:{cat_color};color:#fff;font-size:0.72em;'
                 f'padding:1px 5px;border-radius:3px;font-weight:600">{cat_jp}</span>')

    # スタットチップ
    def chip(label, val, color="#475569"):
        return (f'<span style="background:#f1f5f9;color:{color};font-size:0.78em;'
                f'padding:2px 6px;border-radius:4px;white-space:nowrap">'
                f'<span style="color:#94a3b8;font-size:0.85em">{label}</span> <b>{val}</b></span>')

    chips = []
    if power:
        chips.append(chip("威力", power, "#1e293b"))
    if accuracy:
        chips.append(chip("命中", f"{accuracy}%", "#1e293b"))
    if pp:
        chips.append(chip("PP", pp))
    chips_html = f'<div style="display:flex;gap:4px;flex-wrap:wrap;margin-top:4px">{"".join(chips)}</div>' if chips else ''

    effect_html = f'<div style="font-size:0.8em;color:#374151;margin-top:6px;line-height:1.45">{effect}</div>' if effect else ''

    return (
        f'<div style="display:flex;align-items:center;gap:6px;margin-bottom:2px">'
        f'{type_badge}{cat_badge}'
        f'</div>'
        f'{chips_html}'
        f'{effect_html}'
    )


def get_item_desc(item_name: str) -> str:
    conn = get_conn()
    row = conn.execute(
        "SELECT effect_text FROM item_master WHERE name_jp=?", (item_name,)
    ).fetchone()
    conn.close()
    return row[0] if row and row[0] else ""




def generate_mega_section(pokemon_name: str, base_types: list, base_stats: list) -> str:
    conn = get_conn()
    db_rows = conn.execute(
        "SELECT mega_name_jp, mega_stone, type1, type2, hp, attack, defense, sp_attack, sp_defense, speed, ability "
        "FROM pokemon_mega_stats WHERE base_pokemon_jp=? ORDER BY id",
        (pokemon_name,)
    ).fetchall()
    conn.close()
    if db_rows:
        mega_list = []
        for row in db_rows:
            types = [row["type1"]] + ([row["type2"]] if row["type2"] else [])
            mega_list.append({
                "name": row["mega_name_jp"],
                "types": types,
                "stats": [row["hp"], row["attack"], row["defense"], row["sp_attack"], row["sp_defense"], row["speed"]],
                "ability": row["ability"],
            })
    else:
        mega_list = MEGA_DATA.get(pokemon_name)
    if not mega_list:
        return ""

    def cells_html(type_list):
        if not type_list:
            return '<td style="padding:10px 12px;border:1px solid #cbd5e1"><div style="display:flex;justify-content:center;gap:4px;color:#aaa">—</div></td>'
        icons = "".join(type_icon_html(t, 36) for t in type_list)
        return f'<td style="padding:10px 12px;border:1px solid #cbd5e1"><div style="display:flex;justify-content:center;gap:4px;flex-wrap:wrap">{icons}</div></td>'

    blocks = []
    for mega in mega_list:
        name = mega["name"]
        types = mega["types"]
        stats = mega["stats"]
        ability = mega["ability"]
        total = sum(stats)

        type_icons = "".join(
            f'<img src="/images/types/type-{TYPE_NUM[t]}-{TYPE_SLUG[t]}.png" alt="{t}" style="width:36px;height:36px;vertical-align:middle" />'
            for t in types
        )
        ability_desc = get_ability_desc(ability)

        stat_lines = []
        for i in range(6):
            val = stats[i]
            delta = val - base_stats[i]
            pct = min(int(val / 180 * 100), 100)
            if val >= 120:
                s_color = "#059669" if i == 5 else "#dc2626"
                val_str = f'<strong style="color:{s_color}">{val}</strong>'
            else:
                val_str = str(val)
            if delta > 0:
                delta_html = f'<span style="width:40px;text-align:right;font-size:0.82em;font-weight:700;color:#059669">+{delta}</span>'
            elif delta < 0:
                delta_html = f'<span style="width:40px;text-align:right;font-size:0.82em;font-weight:700;color:#dc2626">{delta}</span>'
            else:
                delta_html = '<span style="width:40px"></span>'
            stat_lines.append(
                f'  <div style="display:flex;align-items:center;gap:8px;padding:6px 0;border-bottom:1px solid #e2e8f0">\n'
                f'    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">{STAT_NAMES[i]}</span>\n'
                f'    <div style="flex:1;background:#eee;border-radius:4px;height:12px">\n'
                f'      <div style="width:{pct}%;background:{STAT_COLORS[i]};height:12px;border-radius:4px"></div>\n'
                f'    </div>\n'
                f'    <span style="width:32px;text-align:right">{val_str}</span>{delta_html}\n'
                f'  </div>'
            )
        stat_bars = "\n".join(stat_lines)

        type_changed = types != base_types
        type_section = ""
        if type_changed:
            eff = type_effectiveness(types)
            x4   = [t for t in ALL_TYPES if eff.get(t) == 4]
            x2   = [t for t in ALL_TYPES if eff.get(t) == 2]
            x025 = [t for t in ALL_TYPES if eff.get(t) == 0.25]
            x05  = [t for t in ALL_TYPES if eff.get(t) == 0.5]
            x0   = [t for t in ALL_TYPES if eff.get(t) == 0]
            has_x025 = bool(x025)
            x025_col = '<th style="padding:8px 12px;border:1px solid #cbd5e1">×¼ 耐性</th>' if has_x025 else ""
            x025_td  = cells_html(x025) if has_x025 else ""
            type_section = f"""
<p style="font-size:0.85rem;font-weight:600;margin:14px 0 6px">タイプ相性（メガシンカ後）</p>
<div style="overflow-x:auto;margin:6px 0">
<table style="width:100%;border-collapse:collapse;font-size:0.85em;text-align:center">
<thead><tr style="background:#f1f5f9">
  <th style="padding:8px 12px;border:1px solid #cbd5e1">×4 弱点</th>
  <th style="padding:8px 12px;border:1px solid #cbd5e1">×2 弱点</th>
  <th style="padding:8px 12px;border:1px solid #cbd5e1">×½ 耐性</th>
  {x025_col}
  <th style="padding:8px 12px;border:1px solid #cbd5e1">×0 無効</th>
</tr></thead>
<tbody><tr>
  {cells_html(x4)}
  {cells_html(x2)}
  {cells_html(x05)}
  {x025_td}
  {cells_html(x0)}
</tr></tbody>
</table>
</div>"""

        blocks.append(f"""
<div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:10px;padding:16px 20px;margin:12px 0">

### {name}

<div style="display:flex;align-items:center;gap:6px;margin:4px 0 10px">{type_icons}</div>

**特性：{ability}** — {ability_desc}

<div style="max-width:560px;margin:10px 0;font-size:0.9em">
{stat_bars}
  <div style="display:flex;align-items:center;gap:8px;padding:8px 0;font-weight:700">
    <span style="width:72px;min-width:72px;color:#555;white-space:nowrap">合計</span>
    <div style="flex:1"></div>
    <span style="width:32px;text-align:right;color:#2563eb;white-space:nowrap">{total}</span><span style="width:40px"></span>
  </div>
</div>
{type_section}
</div>""")

    return f"""
## メガシンカ
{"".join(blocks)}

---"""


def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def latest(conn, table, pokemon, field=None):
    if field is None:
        field = f"season='{SEASON}' AND rule='single'"
    row = conn.execute(
        f"SELECT MAX(crawled_date) FROM {table} WHERE {field} AND pokemon=?", (pokemon,)
    ).fetchone()
    return row[0] if row else None


def query_db(conn, table, pokemon, col, alias=None):
    date = latest(conn, table, pokemon)
    if not date:
        return []
    rows = conn.execute(
        f"SELECT * FROM {table} WHERE season='{SEASON}' AND rule='single' AND pokemon=? AND crawled_date=? ORDER BY usage_rate DESC LIMIT 10",
        (pokemon, date)
    ).fetchall()
    return rows


def item_icon_html(item_name: str) -> str:
    if item_name in ITEM_PNG:
        return f'<img src="/images/items/{ITEM_PNG[item_name]}" alt="{item_name}" style="width:24px;height:24px" loading="lazy">'
    if item_name in ITEM_SPRITE and ITEM_SPRITE[item_name]:
        x, y = ITEM_SPRITE[item_name]
        return (f'<span style="display:inline-block;width:24px;height:24px;'
                f'background-image:url(\'/images/items/item-sprite.png\');'
                f'background-size:480px 648px;background-position:{x}px {y}px;'
                f'flex-shrink:0"></span>')
    return ""


def type_icon_html(t: str, size: int = 20) -> str:
    num = TYPE_NUM.get(t, "00")
    slug = TYPE_SLUG.get(t, "normal")
    return f'<img src="/images/types/type-{num}-{slug}.png" alt="{t}" style="width:{size}px;height:{size}px">'


def stat_bar_html(label: str, value: int, color: str, bold=False, s_color=None) -> str:
    pct = min(int(value / 180 * 100), 100)
    val_span = f'<strong style="color:{s_color}">{value}</strong>' if s_color else (f'<strong>{value}</strong>' if bold else str(value))
    return f'''  <div style="display:flex;align-items:center;gap:8px;padding:6px 0;border-bottom:1px solid #e2e8f0">
    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">{label}</span>
    <div style="flex:1;background:#eee;border-radius:4px;height:12px">
      <div style="width:{pct}%;background:{color};height:12px;border-radius:4px"></div>
    </div>
    <span style="width:32px;text-align:right">{val_span}</span>
  </div>'''


CHART_COLORS = ['#3b82f6','#ef4444','#10b981','#f59e0b','#8b5cf6','#ec4899','#06b6d4','#84cc16','#f97316','#a855f7']


def _fmt_date(d: str) -> str:
    p = d.split('-')
    return f"{int(p[1])}/{int(p[2])}"


def _make_trend_svg(filled: list, w=240, h=72) -> str:
    """filled=[(date,value)...] のSVGトレンドチャート（グラデーション面塗り＋グリッド線）"""
    pad_l, pad_r, pad_t, pad_b = 8, 8, 8, 18
    cw = w - pad_l - pad_r
    ch = h - pad_t - pad_b
    vs = [v for _, v in filled]
    lo, hi = min(vs), max(vs)
    rng = hi - lo if hi > lo else max(hi * 0.1, 1)
    lo = max(0, lo - rng * 0.15)
    hi = min(100, hi + rng * 0.15)
    rng = hi - lo

    def px(i): return pad_l + cw * i / max(len(filled) - 1, 1)
    def py(v): return pad_t + ch * (1 - (v - lo) / rng)

    # グリッド線（横3本）
    grid = ''
    for frac in [0.0, 0.5, 1.0]:
        gy = pad_t + ch * frac
        gv = hi - rng * frac
        grid += (f'<line x1="{pad_l}" y1="{gy:.1f}" x2="{w-pad_r}" y2="{gy:.1f}" '
                 f'stroke="#e2e8f0" stroke-width="1" stroke-dasharray="3,3"/>'
                 f'<text x="{pad_l-2}" y="{gy+3:.1f}" font-size="7" fill="#94a3b8" text-anchor="end">{gv:.0f}</text>')

    # 面塗りポリゴン（グラデーション）
    area_pts = ' '.join(f'{px(i):.1f},{py(v):.1f}' for i, (_, v) in enumerate(filled))
    bottom_y = pad_t + ch
    area_pts_closed = (area_pts
                       + f' {px(len(filled)-1):.1f},{bottom_y:.1f}'
                       + f' {px(0):.1f},{bottom_y:.1f}')

    # ドット＆値ラベル（最初・最後・最大・最小）
    special = {0, len(filled)-1, vs.index(max(vs)), vs.index(min(vs))}
    dots = ''
    labels = ''
    for i, (d, v) in enumerate(filled):
        cx, cy = px(i), py(v)
        is_last = (i == len(filled) - 1)
        fill = '#ef4444' if is_last else '#3b82f6'
        r = 3.5 if is_last else 2.5
        dots += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{fill}" stroke="#fff" stroke-width="1.5"/>'
        if i in special:
            dy = -7 if cy > pad_t + ch * 0.5 else 12
            anchor = 'start' if i == 0 else ('end' if i == len(filled)-1 else 'middle')
            labels += f'<text x="{cx:.1f}" y="{cy+dy:.1f}" font-size="8.5" fill="#1e293b" font-weight="600" text-anchor="{anchor}">{v}%</text>'

    # X軸日付
    date_labels = ''
    n = len(filled)
    step = max(1, (n - 1) // 4)
    for idx in range(n):
        if idx == 0 or idx == n - 1 or idx % step == 0:
            anchor = 'start' if idx == 0 else ('end' if idx == n-1 else 'middle')
            date_labels += (f'<text x="{px(idx):.1f}" y="{h:.1f}" font-size="7.5" fill="#6b7280" '
                            f'text-anchor="{anchor}">{_fmt_date(filled[idx][0])}</text>')

    total_h = h + 2
    return (
        f'<svg width="{w}" height="{total_h}" viewBox="0 0 {w} {total_h}" xmlns="http://www.w3.org/2000/svg">'
        f'<defs><linearGradient id="ag" x1="0" y1="0" x2="0" y2="1">'
        f'<stop offset="0%" stop-color="#3b82f6" stop-opacity="0.25"/>'
        f'<stop offset="100%" stop-color="#3b82f6" stop-opacity="0.02"/>'
        f'</linearGradient></defs>'
        f'{grid}'
        f'<polygon points="{area_pts_closed}" fill="url(#ag)"/>'
        f'<polyline points="{area_pts}" fill="none" stroke="#3b82f6" stroke-width="2"/>'
        f'{dots}{labels}{date_labels}'
        f'</svg>'
    )


def make_rate_bar_cell(rate: float, values: list, dates: list, effect: str = "", prev_rate=None) -> str:
    """
    採用率を横バーで表示。ホバーでポップアップ（効果説明＋トレンドチャート）表示。
    CSSクラス pn-rate-wrap / pn-popup を使用（style要素は section_data で一括注入）。
    """
    bar_pct = min(rate, 100)
    if prev_rate is not None:
        diff = round(rate - prev_rate, 1)
        sign = '+' if diff > 0 else ''
        delta_color = '#16a34a' if diff > 0 else ('#dc2626' if diff < 0 else '#94a3b8')
        delta_inner = f'<span style="font-size:0.78em;color:{delta_color};white-space:nowrap">{sign}{diff}</span>'
    else:
        delta_inner = ''
    bar = (
        f'<div style="display:flex;align-items:center;gap:4px">'
        f'<div style="position:relative;flex:1;min-width:0;background:#e2e8f0;border-radius:3px;height:20px;overflow:hidden">'
        f'<div style="position:absolute;inset:0;background:#bfdbfe;width:{bar_pct}%"></div>'
        f'<span style="position:relative;z-index:1;font-weight:600;font-size:0.88em;padding:0 6px;line-height:20px;white-space:nowrap">'
        f'{rate}%'
        f'</span>'
        f'</div>'
        f'<span style="width:40px;flex-shrink:0;text-align:right">{delta_inner}</span>'
        f'</div>'
    )

    filled = [(d, v) for d, v in zip(dates, values) if v is not None]
    has_trend = len(filled) >= 2
    has_popup = effect or has_trend

    if not has_popup:
        return f'<div style="padding:2px 0">{bar}</div>'

    # 効果HTML
    effect_block = f'<div style="max-width:260px;white-space:normal;line-height:1.5;margin-bottom:{"8" if has_trend else "0"}px">{effect}</div>' if effect else ''

    # セパレーター
    sep = '<div style="border-top:1px solid #e2e8f0;margin:8px 0"></div>' if (effect and has_trend) else ''

    # トレンドチャート
    chart_block = ''
    if has_trend:
        svg = _make_trend_svg(filled)
        chart_block = (
            f'<div style="font-size:0.75em;color:#64748b;font-weight:600;margin-bottom:4px;letter-spacing:0.02em">採用率の推移</div>'
            f'{svg}'
        )

    popup = (
        f'<div class="pn-popup">'
        f'{effect_block}{sep}{chart_block}'
        f'</div>'
    )
    return f'<div class="pn-rate-wrap">{bar}{popup}</div>'


def make_trend_chart(series: list, dates: list, top_n: int = 7) -> str:
    """
    series: [{name: str, values: [float|None]}] aligned with dates
    Returns SVG line chart + HTML legend, or '' when < 2 dates.
    """
    if len(dates) < 2:
        return ''
    series = [s for s in series if any(v is not None for v in s['values'])][:top_n]
    if not series:
        return ''

    W, H = 560, 210
    ML, MR, MT, MB = 38, 8, 12, 26
    pw, ph = W - ML - MR, H - MT - MB

    def px(i): return ML + pw * i / max(len(dates) - 1, 1)
    def py(v): return MT + ph * (1 - v / 100)

    out = [f'<svg viewBox="0 0 {W} {H}" style="width:100%;max-width:{W}px;height:auto;display:block;margin:4px 0" xmlns="http://www.w3.org/2000/svg">']
    out.append(f'<rect x="{ML}" y="{MT}" width="{pw}" height="{ph}" fill="#fafafa" rx="2"/>')

    for pct in [0, 25, 50, 75, 100]:
        y = py(pct)
        out.append(f'<line x1="{ML}" y1="{y:.0f}" x2="{ML+pw}" y2="{y:.0f}" stroke="#e2e8f0" stroke-width="1"/>')
        out.append(f'<text x="{ML-3}" y="{y+4:.0f}" text-anchor="end" fill="#94a3b8" font-size="9">{pct}%</text>')

    n = len(dates)
    label_step = max(1, (n - 1) // 6)  # 最大7ラベルに間引く

    for i, d in enumerate(dates):
        x = px(i)
        out.append(f'<line x1="{x:.0f}" y1="{MT}" x2="{x:.0f}" y2="{MT+ph}" stroke="#e2e8f0" stroke-width="1" stroke-dasharray="3,3"/>')
        if i == 0 or i == n - 1 or i % label_step == 0:
            out.append(f'<text x="{x:.0f}" y="{H-4}" text-anchor="middle" fill="#64748b" font-size="11" font-weight="500">{_fmt_date(d)}</text>')

    for si, s in enumerate(series):
        color = CHART_COLORS[si % len(CHART_COLORS)]
        pts = [(i, v) for i, v in enumerate(s['values']) if v is not None]
        if not pts:
            continue
        if len(pts) >= 2:
            out.append(f'<polyline points="{" ".join(f"{px(i):.0f},{py(v):.0f}" for i,v in pts)}" fill="none" stroke="{color}" stroke-width="2" stroke-linejoin="round"/>')
        for i, v in pts:
            r = "4" if n <= 10 else "2.5"
            out.append(f'<circle cx="{px(i):.0f}" cy="{py(v):.0f}" r="{r}" fill="{color}" stroke="#fff" stroke-width="1.5"><title>{_fmt_date(dates[i])}: {v}%</title></circle>')

    out.append('</svg>')

    leg = []
    for si, s in enumerate(series):
        color = CHART_COLORS[si % len(CHART_COLORS)]
        last_v = next((v for v in reversed(s['values']) if v is not None), None)
        leg.append(
            f'<span style="display:inline-flex;align-items:center;gap:4px;margin:0 10px 4px 0;font-size:0.78em">'
            f'<svg width="20" height="3" style="flex-shrink:0"><line x1="0" y1="1.5" x2="20" y2="1.5" stroke="{color}" stroke-width="2.5"/></svg>'
            f'{s["name"]}<span style="color:#64748b"> {last_v}%</span></span>'
        )
    out.append(f'<div style="display:flex;flex-wrap:wrap;margin:2px 0 6px {ML}px">{"".join(leg)}</div>')
    return '\n'.join(out)


def _make_rank_mini_svg(rank_vals: list, dates: list, w=240, h=72) -> str:
    """ランク推移SVG（1位=上）。rank_valsはdatesと同順でNone許容。"""
    pad_l, pad_r, pad_t, pad_b = 8, 8, 8, 18
    valid = [(i, v) for i, v in enumerate(rank_vals) if v is not None]
    if len(valid) < 2:
        return ''
    R_MIN, R_MAX = 1, 10
    pw, ph = w - pad_l - pad_r, h - pad_t - pad_b

    def px(i): return pad_l + pw * i / max(len(dates) - 1, 1)
    def py(r): return pad_t + ph * (r - R_MIN) / max(R_MAX - R_MIN, 1)

    n = len(dates)
    label_step = max(1, (n - 1) // 4)
    out = [f'<svg viewBox="0 0 {w} {h}" style="width:100%;max-width:{w}px;height:auto;display:block" xmlns="http://www.w3.org/2000/svg">']
    for r in [1, 5, 10]:
        y = py(r)
        out.append(f'<line x1="{pad_l}" y1="{y:.0f}" x2="{w-pad_r}" y2="{y:.0f}" stroke="#e2e8f0" stroke-width="1"/>')
        out.append(f'<text x="{pad_l-2}" y="{y+3:.0f}" text-anchor="end" fill="#94a3b8" font-size="8">{r}</text>')
    for i, d in enumerate(dates):
        if i == 0 or i == n - 1 or i % label_step == 0:
            out.append(f'<text x="{px(i):.0f}" y="{h-2}" text-anchor="middle" fill="#64748b" font-size="9">{_fmt_date(d)}</text>')
    pts_str = ' '.join(f'{px(i):.0f},{py(v):.0f}' for i, v in valid)
    out.append(f'<polyline points="{pts_str}" fill="none" stroke="#8b5cf6" stroke-width="2" stroke-linejoin="round"/>')
    for i, v in valid:
        out.append(f'<circle cx="{px(i):.0f}" cy="{py(v):.0f}" r="3" fill="#8b5cf6" stroke="#fff" stroke-width="1.5"/>')
    latest_i, latest_v = valid[-1]
    out.append(f'<text x="{px(latest_i):.0f}" y="{py(latest_v)-6:.0f}" text-anchor="middle" fill="#8b5cf6" font-size="9" font-weight="bold">{latest_v}位</text>')
    out.append('</svg>')
    return '\n'.join(out)


def make_rank_trend_chart(rank_history: dict, dates: list, top_n: int = 7) -> str:
    """
    rank_history: {name: {date: rank(int)}}
    Y axis inverted: rank 1 at top. Returns '' when < 2 dates.
    """
    if len(dates) < 2:
        return ''
    entries = sorted(rank_history.keys(), key=lambda p: sum(rank_history[p].get(d, 99) for d in dates))[:top_n]
    if not entries:
        return ''

    W, H = 560, 200
    ML, MR, MT, MB = 38, 8, 12, 26
    pw, ph = W - ML - MR, H - MT - MB
    R_MIN, R_MAX = 1, 10

    def px(i): return ML + pw * i / max(len(dates) - 1, 1)
    def py(r): return MT + ph * (r - R_MIN) / (R_MAX - R_MIN)

    out = [f'<svg viewBox="0 0 {W} {H}" style="width:100%;max-width:{W}px;height:auto;display:block;margin:4px 0" xmlns="http://www.w3.org/2000/svg">']
    out.append(f'<rect x="{ML}" y="{MT}" width="{pw}" height="{ph}" fill="#fafafa" rx="2"/>')

    for r in [1, 3, 5, 7, 10]:
        y = py(r)
        out.append(f'<line x1="{ML}" y1="{y:.0f}" x2="{ML+pw}" y2="{y:.0f}" stroke="#e2e8f0" stroke-width="1"/>')
        out.append(f'<text x="{ML-3}" y="{y+4:.0f}" text-anchor="end" fill="#94a3b8" font-size="9">{r}位</text>')

    n2 = len(dates)
    label_step2 = max(1, (n2 - 1) // 6)

    for i, d in enumerate(dates):
        x = px(i)
        out.append(f'<line x1="{x:.0f}" y1="{MT}" x2="{x:.0f}" y2="{MT+ph}" stroke="#e2e8f0" stroke-width="1" stroke-dasharray="3,3"/>')
        if i == 0 or i == n2 - 1 or i % label_step2 == 0:
            out.append(f'<text x="{x:.0f}" y="{H-4}" text-anchor="middle" fill="#64748b" font-size="11" font-weight="500">{_fmt_date(d)}</text>')

    for si, name in enumerate(entries):
        color = CHART_COLORS[si % len(CHART_COLORS)]
        pts = [(i, rank_history[name][d]) for i, d in enumerate(dates) if d in rank_history[name]]
        if not pts:
            continue
        if len(pts) >= 2:
            out.append(f'<polyline points="{" ".join(f"{px(i):.0f},{py(r):.0f}" for i,r in pts)}" fill="none" stroke="{color}" stroke-width="2" stroke-linejoin="round"/>')
        for i, r in pts:
            dot_r = "4" if n2 <= 10 else "2.5"
            out.append(f'<circle cx="{px(i):.0f}" cy="{py(r):.0f}" r="{dot_r}" fill="{color}" stroke="#fff" stroke-width="1.5"><title>{_fmt_date(dates[i])}: {r}位</title></circle>')

    out.append('</svg>')

    leg = []
    for si, name in enumerate(entries):
        color = CHART_COLORS[si % len(CHART_COLORS)]
        last_r = rank_history[name].get(dates[-1])
        rank_str = f" {last_r}位" if last_r is not None else ""
        leg.append(
            f'<span style="display:inline-flex;align-items:center;gap:4px;margin:0 10px 4px 0;font-size:0.78em">'
            f'<svg width="20" height="3" style="flex-shrink:0"><line x1="0" y1="1.5" x2="20" y2="1.5" stroke="{color}" stroke-width="2.5"/></svg>'
            f'{name}<span style="color:#64748b">{rank_str}</span></span>'
        )
    out.append(f'<div style="display:flex;flex-wrap:wrap;margin:2px 0 6px {ML}px">{"".join(leg)}</div>')
    return '\n'.join(out)


def delta_html(prev, curr: float) -> str:
    if prev is None:
        return '<span style="color:#9ca3af">—</span>'
    diff = curr - prev
    if abs(diff) < 0.05:
        return '<span style="color:#9ca3af">±0.0</span>'
    color = '#16a34a' if diff > 0 else '#dc2626'
    sign = '+' if diff > 0 else ''
    return f'<span style="color:{color};font-weight:600">{sign}{diff:.1f}</span>'


def get_all_dates(conn, table: str, pokemon: str) -> list:
    rows = conn.execute(
        f"SELECT DISTINCT crawled_date FROM {table} WHERE season='{SEASON}' AND rule='single' AND pokemon=? ORDER BY crawled_date",
        (pokemon,)
    ).fetchall()
    return [r[0] for r in rows]


def get_partner_rank_history(conn, pokemon: str, dates: list) -> dict:
    """Returns {partner: {date: position(int)}} — position is row order (1-10), not DB rank column"""
    result = {}
    for d in dates:
        rows = conn.execute(
            f"SELECT partner FROM pokemon_partners WHERE season='{SEASON}' AND rule='single' AND pokemon=? AND crawled_date=? LIMIT 10",
            (pokemon, d)
        ).fetchall()
        for i, row in enumerate(rows, 1):
            p = row[0]
            if p not in result:
                result[p] = {}
            result[p][d] = i
    return result


def known_abilities(conn, pokemon: str) -> list:
    """当季の採用率が無い(圏外)ポケモン向けに特性名だけを拾う。
    採用率は当季のものではないのでページ側ではハイフン表示にする。

    まず過去のクロール実績を使う。チャンピオンズで実際に使われた特性が正であり、
    PokeAPI由来の種族特性リストは一部のフォルム(ヒスイ種など)で本編の値になって
    いるため。一度もランクインしていないポケモンだけ種族特性リストに落とす。"""
    d = conn.execute(
        "SELECT MAX(crawled_date) FROM pokemon_abilities WHERE rule='single' AND pokemon=?",
        (pokemon,)
    ).fetchone()[0]
    if d:
        return [r[0] for r in conn.execute(
            "SELECT ability FROM pokemon_abilities WHERE rule='single' AND pokemon=? AND crawled_date=? "
            "ORDER BY usage_rate DESC", (pokemon, d)
        )]
    return [r[0] for r in conn.execute(
        "SELECT ability FROM pokemon_species_abilities WHERE pokemon_name=? ORDER BY slot", (pokemon,)
    )]


def make_dash_cell(effect: str = "") -> str:
    """採用率の数値が無いセル。効果説明のポップアップだけは出す。"""
    dash = '<div style="padding:2px 0;color:#94a3b8">—</div>'
    if not effect:
        return dash
    return (f'<div class="pn-rate-wrap">{dash}'
            f'<div class="pn-popup"><div style="max-width:260px;white-space:normal;line-height:1.5">{effect}</div></div>'
            f'</div>')


def get_history(conn, table: str, pokemon: str, key_col: str, dates: list) -> dict:
    result = {}
    for d in dates:
        rows = conn.execute(
            f"SELECT {key_col}, usage_rate FROM {table} WHERE season='{SEASON}' AND rule='single' AND pokemon=? AND crawled_date=? ORDER BY usage_rate DESC LIMIT 10",
            (pokemon, d)
        ).fetchall()
        for row in rows:
            k, rate = row[0], float(row[1])
            if k not in result:
                result[k] = {}
            result[k][d] = rate
    return result


def generate_page(pokemon_name: str, usage_rank: int) -> str:
    pdata = POKEMON_DATA[pokemon_name]
    display_name = pdata.get("display_name", pokemon_name)
    file_id = pdata["id"]
    types = pdata["types"]
    stats = pdata["stats"]  # H A B C D S
    total = sum(stats)
    analysis_slugs = resolve_analysis_slugs(pdata["file"], pdata.get("analysis", []))

    conn = get_conn()

    # 集計日（採用率データが1件も無いポケモンは集計日自体が意味を持たないので出さない）
    date = latest(conn, "pokemon_moves", pokemon_name)
    date_line = (f'<div style="font-size:0.78rem;color:#999;margin-top:4px">データ集計日：{date}</div>'
                 if date else '')
    date = date or "2026-05-24"

    # 各データ取得
    moves = query_db(conn, "pokemon_moves", pokemon_name, "move")
    items = query_db(conn, "pokemon_items", pokemon_name, "item")
    abilities = query_db(conn, "pokemon_abilities", pokemon_name, "ability")
    # 圏外ポケモンは当季の採用率が無いが、どの特性を持つかは分かっているので名前だけ並べる
    ability_names_only = [] if abilities else known_abilities(conn, pokemon_name)
    _natures_raw = query_db(conn, "pokemon_natures", pokemon_name, "nature")
    natures = [r for r in _natures_raw if r["nature"] in VALID_NATURES]

    ev_date = latest(conn, "pokemon_evs", pokemon_name)
    evs = conn.execute(
        f"SELECT rank, ev_spread, ev_h, ev_a, ev_b, ev_c, ev_d, ev_s, usage_rate "
        # ステータス振りは30件クロールしているので全件出す（表示側はスクロール）
        f"FROM pokemon_evs WHERE season='{SEASON}' AND rule='single' AND pokemon=? AND crawled_date=? ORDER BY usage_rate DESC LIMIT 30",
        (pokemon_name, ev_date)
    ).fetchall() if ev_date else []

    # 全日付（トレンド用）
    all_move_dates = get_all_dates(conn, "pokemon_moves", pokemon_name)
    all_item_dates = get_all_dates(conn, "pokemon_items", pokemon_name)
    all_partner_dates = get_all_dates(conn, "pokemon_partners", pokemon_name)
    all_nature_dates = get_all_dates(conn, "pokemon_natures", pokemon_name)
    all_ev_dates = get_all_dates(conn, "pokemon_evs", pokemon_name)
    all_ability_dates = get_all_dates(conn, "pokemon_abilities", pokemon_name)
    has_move_trend = len(all_move_dates) >= 2
    has_item_trend = len(all_item_dates) >= 2
    has_partner_trend = len(all_partner_dates) >= 2
    has_nature_trend = len(all_nature_dates) >= 2
    has_ev_trend = len(all_ev_dates) >= 2
    has_ability_trend = len(all_ability_dates) >= 2
    move_history = get_history(conn, "pokemon_moves", pokemon_name, "move", all_move_dates) if has_move_trend else {}
    item_history = get_history(conn, "pokemon_items", pokemon_name, "item", all_item_dates) if has_item_trend else {}
    partner_rank_history = get_partner_rank_history(conn, pokemon_name, all_partner_dates) if has_partner_trend else {}
    nature_history = get_history(conn, "pokemon_natures", pokemon_name, "nature", all_nature_dates) if has_nature_trend else {}
    ev_history = get_history(conn, "pokemon_evs", pokemon_name, "ev_spread", all_ev_dates) if has_ev_trend else {}
    ability_history = get_history(conn, "pokemon_abilities", pokemon_name, "ability", all_ability_dates) if has_ability_trend else {}

    # チームメイト
    partner_date = latest(conn, "pokemon_partners", pokemon_name)
    usage_date = conn.execute(
        f"SELECT MAX(crawled_date) FROM pokemon_usage WHERE season='{SEASON}' AND rule='single'"
    ).fetchone()[0]
    partners = conn.execute(
        f"""SELECT p.rank, p.partner,
               (SELECT u.pokemon_id FROM pokemon_usage u
                WHERE u.pokemon=p.partner AND u.season=p.season AND u.rule=p.rule
                  AND u.pokemon_id IS NOT NULL
                ORDER BY u.crawled_date DESC LIMIT 1) AS pokemon_id
           FROM pokemon_partners p
           WHERE p.pokemon=? AND p.season='{SEASON}' AND p.rule='single' AND p.crawled_date=?
           ORDER BY p.rank""",
        (pokemon_name, partner_date)
    ).fetchall() if partner_date else []

    conn.close()

    # タイプ相性計算
    eff = type_effectiveness(types)
    _imm = sole_ability_immunity(pokemon_name)
    if _imm:
        eff[_imm[1]] = 0
    imm_note = (f'<p style="font-size:0.85em;color:#64748b;margin:-4px 0 12px">'
                f'※唯一の特性「{_imm[0]}」により、{_imm[1]}技は無効です。</p>\n') if _imm else ""
    x4  = [t for t in ALL_TYPES if eff.get(t) == 4]
    x2  = [t for t in ALL_TYPES if eff.get(t) == 2]
    x025 = [t for t in ALL_TYPES if eff.get(t) == 0.25]
    x05 = [t for t in ALL_TYPES if eff.get(t) == 0.5]
    x0  = [t for t in ALL_TYPES if eff.get(t) == 0]
    has_x025 = bool(x025)

    # ---- フロントマター ----
    type_str = "/".join(types)
    rank_str = "圏外" if usage_rank > 200 else f"{usage_rank}位"
    # 圏外(200位外)は技・持ち物などの採用率データ自体が無いので、あるものだけ書く
    desc = (f"ポケモンチャンピオンズの{display_name}基礎データ。種族値・タイプ相性・特性と、"
            f"技・持ち物・性格・チームメイトの使用率TOP10を掲載。使用率{rank_str}。"
            if usage_rank <= 200 else
            f"ポケモンチャンピオンズの{display_name}基礎データ。種族値・タイプ相性・特性・覚える技を掲載。使用率圏外。")
    id_form = pdata["id"].split("-")[1]
    image_form_line = f"\nimageForm: '{id_form}'" if id_form != "00" else ""
    front = f"""---
title: '{display_name} | ポケモンチャンピオンズ 使用率・基礎データ'
description: '{desc}'
pokemonName: '{display_name}'
dexNumber: {pdata['dex']}
usageRank: {usage_rank}{image_form_line}
pubDate: '{date}'
draft: false
{f"analysisSlug: '{analysis_slugs[0]}'" if len(analysis_slugs) == 1 else ""}
---"""

    # ---- ヘッダー ----
    type_icons = "".join(
        f'\n      <img src="/images/types/type-{TYPE_NUM[t]}-{TYPE_SLUG[t]}.png" alt="{t}" style="width:40px;height:40px;vertical-align:middle" />'
        for t in types
    )
    header = f"""
<div style="display:flex;align-items:center;gap:16px;margin:0 0 24px">
  <img src="/images/pokemon/pokemon-{file_id}.webp" alt="{display_name}" style="width:96px;height:96px" loading="eager" />
  <div>
    <h1 style="margin:0 0 6px;font-size:1.6rem">{display_name}</h1>
    <div style="display:flex;align-items:center;gap:6px;margin-bottom:6px">{type_icons}
    </div>
    <div style="font-size:0.85rem;color:#555">
      全国図鑑 <strong>No.{pdata['dex']}</strong>　／　使用率 <strong style="color:#dc2626">{rank_str}</strong>
    </div>
    {date_line}
  </div>
</div>

---"""

    # ---- 種族値 ----
    stat_bars = "\n".join(
        stat_bar_html(
            STAT_NAMES[i], stats[i], STAT_COLORS[i],
            bold=(stats[i] >= 120),
            s_color="#059669" if i == 5 else ("#dc2626" if stats[i] >= 120 else None)
        )
        for i in range(6)
    )
    section_stats = f"""
## 種族値

<div style="max-width:560px;margin:16px 0;font-size:0.9em">
{stat_bars}
  <div style="display:flex;align-items:center;gap:8px;padding:8px 0;font-weight:700">
    <span style="width:72px;min-width:72px;color:#555;white-space:nowrap">合計</span>
    <div style="flex:1"></div>
    <span style="min-width:40px;text-align:right;color:#2563eb;white-space:nowrap">{total}</span>
  </div>
</div>

---"""

    # ---- タイプ相性 ----
    def cells_html(type_list):
        if not type_list:
            return '<td style="padding:10px 12px;border:1px solid #cbd5e1"><div style="display:flex;justify-content:center;gap:4px;color:#aaa">—</div></td>'
        icons = "".join(type_icon_html(t, 36) for t in type_list)
        return f'<td style="padding:10px 12px;border:1px solid #cbd5e1"><div style="display:flex;justify-content:center;gap:4px;flex-wrap:wrap">{icons}</div></td>'

    x025_col = f'<th style="padding:8px 12px;border:1px solid #cbd5e1">×¼ 耐性</th>' if has_x025 else ""
    x025_td = cells_html(x025) if has_x025 else ""
    section_type = f"""
## タイプ相性

<div style="overflow-x:auto;margin:12px 0">
<table style="width:100%;border-collapse:collapse;font-size:0.88em;text-align:center">
<thead>
<tr style="background:#f1f5f9">
  <th style="padding:8px 12px;border:1px solid #cbd5e1">×4 弱点</th>
  <th style="padding:8px 12px;border:1px solid #cbd5e1">×2 弱点</th>
  <th style="padding:8px 12px;border:1px solid #cbd5e1">×½ 耐性</th>
  {x025_col}
  <th style="padding:8px 12px;border:1px solid #cbd5e1">×0 無効</th>
</tr>
</thead>
<tbody>
<tr>
  {cells_html(x4)}
  {cells_html(x2)}
  {cells_html(x05)}
  {x025_td}
  {cells_html(x0)}
</tr>
</tbody>
</table>
</div>
{imm_note}
---"""

    RATE_CELL_STYLE = """<style>
.pn-rate-wrap{position:relative;display:inline-block;width:100%}
.pn-hover-name{cursor:help}
.pn-hover-name:hover{background:#f8fafc}
.pn-popup{display:none;position:fixed;z-index:200;background:#fff;border:1px solid #cbd5e1;border-radius:8px;padding:10px 12px;box-shadow:0 4px 16px rgba(0,0,0,.12);white-space:normal;max-width:min(320px,80vw);word-break:break-word}
</style>
<script>
document.addEventListener('DOMContentLoaded',function(){
document.querySelectorAll('.pn-rate-wrap').forEach(function(wrap){
  var popup=wrap.querySelector('.pn-popup');
  if(!popup)return;
  function adjust(anchor){
    var wr=anchor.getBoundingClientRect();
    popup.style.left=wr.left+'px';
    popup.style.right='auto';
    popup.style.top=(wr.bottom+4)+'px';
    popup.style.bottom='auto';
    popup.style.visibility='hidden';
    popup.style.display='block';
    var r=popup.getBoundingClientRect();
    if(r.right>window.innerWidth-8){
      popup.style.left='auto';
      popup.style.right=(window.innerWidth-wr.right)+'px';
    }
    if(r.bottom>window.innerHeight-8){
      popup.style.top='auto';
      popup.style.bottom=(window.innerHeight-wr.top+4)+'px';
    }
    popup.style.visibility='';
  }
  function bind(el){
    el.addEventListener('mouseenter',function(){adjust(el);popup.style.display='block';});
    el.addEventListener('mouseleave',function(){popup.style.display='';});
    el.addEventListener('touchstart',function(e){
      e.preventDefault();
      adjust(el);
      popup.style.display='block';
      function hide(ev){if(!el.contains(ev.target)){popup.style.display='';document.removeEventListener('touchstart',hide);}}
      setTimeout(function(){document.addEventListener('touchstart',hide,{passive:true});},0);
    });
  }
  bind(wrap);
  // 採用率セルだけでなく、同じ行の特性名・技名・持ち物セルからも同じ説明を開く
  var row=wrap.closest('tr');
  var name=row&&row.querySelector('.pn-hover-name');
  if(name)bind(name);
});
});
</script>"""

    # ---- 特性 ----
    ability_rows = ""
    for i, row in enumerate(abilities):
        ab = row["ability"]
        rate = float(row["usage_rate"])
        desc_text = get_ability_desc(ab)
        bg = ' style="background:#fef9c3"' if i == 0 else (' style="background:#fafafa"' if i % 2 == 0 else "")
        vals = [ability_history.get(ab, {}).get(d) for d in all_ability_dates] if has_ability_trend else []
        prev = ability_history.get(ab, {}).get(all_ability_dates[-2]) if has_ability_trend else None
        rate_cell = make_rate_bar_cell(rate, vals, all_ability_dates, effect=desc_text, prev_rate=prev)
        ability_rows += f'''<tr{bg}>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center;{'font-weight:bold' if i==0 else ''}">{i+1}</td>
  <td class="pn-hover-name" style="padding:8px 12px;border:1px solid #cbd5e1;{'font-weight:bold' if i==0 else ''}">{ab}</td>
  <td style="padding:6px 12px;border:1px solid #cbd5e1">{rate_cell}</td>
</tr>
'''
    for i, ab in enumerate(ability_names_only):
        bg = ' style="background:#fafafa"' if i % 2 == 0 else ""
        ability_rows += f'''<tr{bg}>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">{i+1}</td>
  <td class="pn-hover-name" style="padding:8px 12px;border:1px solid #cbd5e1">{ab}</td>
  <td style="padding:6px 12px;border:1px solid #cbd5e1">{make_dash_cell(get_ability_desc(ab))}</td>
</tr>
'''
    section_ability = f"""
## 特性

{RATE_CELL_STYLE}

<div style="margin:12px 0;overflow:visible">
<table style="width:100%;border-collapse:collapse;font-size:0.9em">
<thead>
<tr style="background:#f1f5f9">
  <th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center;width:44px">順位</th>
  <th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left;width:30%">特性名</th>
  <th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left">採用率 <span style="font-size:0.8em;color:#94a3b8;font-weight:400">{'ⓘ 効果・推移' if has_ability_trend else 'ⓘ 効果'}</span></th>
</tr>
</thead>
<tbody>
{ability_rows}</tbody>
</table>
</div>

---"""

    # ---- 使用率データ ----
    def table_header(cols):
        ths = "".join(f'<th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:{a};{w}">{n}</th>'
                      for n, a, w in cols)
        return f'<tr style="background:#f1f5f9">{ths}</tr>'

    partner_chart = make_rank_trend_chart(partner_rank_history, all_partner_dates) if has_partner_trend else ''

    # 技テーブル
    move_rows = ""
    for i, row in enumerate(moves):
        mv = row["move"]
        rate = float(row["usage_rate"])
        bg = ' style="background:#fef9c3"' if i == 0 else (' style="background:#fafafa"' if i % 2 == 0 else "")
        mt = get_move_type(mv)
        icon = f'{type_icon_html(mt)} ' if mt else ""
        vals = [move_history.get(mv, {}).get(d) for d in all_move_dates] if has_move_trend else []
        prev = move_history.get(mv, {}).get(all_move_dates[-2]) if has_move_trend else None
        rate_cell = make_rate_bar_cell(rate, vals, all_move_dates, effect=get_move_desc(mv), prev_rate=prev)
        move_rows += f'''<tr{bg}>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center;{'font-weight:bold' if i==0 else ''}">{i+1}</td>
  <td class="pn-hover-name" style="padding:8px 12px;border:1px solid #cbd5e1;{'font-weight:bold' if i==0 else ''}"><div style="display:flex;align-items:center;gap:6px">{icon}{mv}</div></td>
  <td style="padding:6px 12px;border:1px solid #cbd5e1">{rate_cell}</td>
</tr>
'''

    # 持ち物テーブル
    item_rows = ""
    for i, row in enumerate(items):
        it = row["item"]
        rate = float(row["usage_rate"])
        bg = ' style="background:#fef9c3"' if i == 0 else (' style="background:#fafafa"' if i % 2 == 0 else "")
        icon = item_icon_html(it)
        icon_wrap = f'<div style="display:flex;align-items:center;gap:6px">{icon}{it}</div>' if icon else it
        vals = [item_history.get(it, {}).get(d) for d in all_item_dates] if has_item_trend else []
        prev = item_history.get(it, {}).get(all_item_dates[-2]) if has_item_trend else None
        rate_cell = make_rate_bar_cell(rate, vals, all_item_dates, effect=get_item_desc(it), prev_rate=prev)
        item_rows += f'''<tr{bg}>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center;{'font-weight:bold' if i==0 else ''}">{i+1}</td>
  <td class="pn-hover-name" style="padding:8px 12px;border:1px solid #cbd5e1;{'font-weight:bold' if i==0 else ''}">{icon_wrap}</td>
  <td style="padding:6px 12px;border:1px solid #cbd5e1">{rate_cell}</td>
</tr>
'''

    # 性格テーブル
    nature_rows = ""
    for i, row in enumerate(natures):
        nat = row["nature"]
        rate = float(row["usage_rate"])
        bg = ' style="background:#fef9c3"' if i == 0 else (' style="background:#fafafa"' if i % 2 == 0 else "")
        eff_str = ""
        if nat in NATURE_EFFECTS:
            up, dn = NATURE_EFFECTS[nat]
            eff_str = f' <small style="color:#666">（{up} {dn}）</small>'
        vals = [nature_history.get(nat, {}).get(d) for d in all_nature_dates] if has_nature_trend else []
        prev = nature_history.get(nat, {}).get(all_nature_dates[-2]) if has_nature_trend else None
        rate_cell = make_rate_bar_cell(rate, vals, all_nature_dates, prev_rate=prev)
        nature_rows += f'''<tr{bg}>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center;{'font-weight:bold' if i==0 else ''}">{i+1}</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;{'font-weight:bold' if i==0 else ''}">{nat}{eff_str}</td>
  <td style="padding:6px 12px;border:1px solid #cbd5e1">{rate_cell}</td>
</tr>
'''

    # EVテーブル
    def ev_cell(val):
        if val == 0:
            return f'<td style="padding:8px 10px;border:1px solid #cbd5e1;text-align:center;color:#aaa">0</td>'
        bold = "<strong>" if val == 32 else ""
        bold_end = "</strong>" if val == 32 else ""
        return f'<td style="padding:8px 10px;border:1px solid #cbd5e1;text-align:center">{bold}{val}{bold_end}</td>'

    ev_rows = ""
    for i, row in enumerate(evs):
        bg = ' style="background:#fef9c3"' if i == 0 else (' style="background:#fafafa"' if i % 2 == 0 else "")
        rate = float(row["usage_rate"])
        vals = [ev_history.get(row["ev_spread"], {}).get(d) for d in all_ev_dates] if has_ev_trend else []
        prev = ev_history.get(row["ev_spread"], {}).get(all_ev_dates[-2]) if has_ev_trend else None
        rate_cell = make_rate_bar_cell(rate, vals, all_ev_dates, prev_rate=prev)
        ev_rows += f'''<tr{bg}>
  <td style="padding:8px 10px;border:1px solid #cbd5e1;text-align:center;{'font-weight:bold' if i==0 else ''}">{i+1}</td>
  {ev_cell(row["ev_h"])}{ev_cell(row["ev_a"])}{ev_cell(row["ev_b"])}{ev_cell(row["ev_c"])}{ev_cell(row["ev_d"])}{ev_cell(row["ev_s"])}
  <td style="padding:6px 10px;border:1px solid #cbd5e1">{rate_cell}</td>
</tr>
'''

    # 5つの表を縦に並べるとページが間延びするのでタブで切り替える。
    # 見出し文字列は en/ko 変換スクリプトの辞書に載っているものをそのまま使う。
    tab_defs = [("moves", "技"), ("items", "持ち物"), ("natures", "性格"),
                ("evs", "ステータス振り")] + ([("partners", "同じチーム")] if partners else [])
    tab_bar = "".join(
        f'<button type="button" class="pn-tab{" is-on" if i == 0 else ""}" '
        f'data-tab="{key}" role="tab" aria-selected="{"true" if i == 0 else "false"}">{label}</button>'
        for i, (key, label) in enumerate(tab_defs))

    section_data = f"""
## 使用率データ

{RATE_CELL_STYLE}

<div class="pn-tabs">

<div class="pn-tabbar" role="tablist">{tab_bar}</div>

<div class="pn-tabpanel is-on" data-tab="moves" role="tabpanel">

<div style="margin:12px 0;overflow:visible">
<table style="width:100%;border-collapse:collapse;font-size:0.9em">
<thead><tr style="background:#f1f5f9">
  <th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center;width:44px">順位</th>
  <th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left">技名</th>
  <th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left;width:45%">採用率{'  <span style=\"font-size:0.8em;color:#94a3b8;font-weight:400\">ⓘ 詳細</span>' if has_move_trend else ''}</th>
</tr></thead>
<tbody>
{move_rows}</tbody>
</table>
</div>

</div>

<div class="pn-tabpanel" data-tab="items" role="tabpanel">

<div style="margin:12px 0;overflow:visible">
<table style="width:100%;border-collapse:collapse;font-size:0.9em">
<thead><tr style="background:#f1f5f9">
  <th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center;width:44px">順位</th>
  <th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left">持ち物</th>
  <th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left;width:45%">採用率{'  <span style=\"font-size:0.8em;color:#94a3b8;font-weight:400\">ⓘ 詳細</span>' if has_item_trend else ''}</th>
</tr></thead>
<tbody>
{item_rows}</tbody>
</table>
</div>

</div>

<div class="pn-tabpanel" data-tab="natures" role="tabpanel">

<div style="margin:12px 0;overflow:visible">
<table style="width:100%;border-collapse:collapse;font-size:0.9em">
<thead><tr style="background:#f1f5f9">
  <th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center;width:44px">順位</th>
  <th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left">性格</th>
  <th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left;width:45%">採用率{'  <span style=\"font-size:0.8em;color:#94a3b8;font-weight:400\">ⓘ 詳細</span>' if has_nature_trend else ''}</th>
</tr></thead>
<tbody>
{nature_rows}</tbody>
</table>
</div>

</div>

<div class="pn-tabpanel" data-tab="evs" role="tabpanel">

<div class="pn-ev-scroll" style="margin:12px 0">
<table style="border-collapse:collapse;font-size:0.9em">
<thead><tr style="background:#f1f5f9">
  <th style="padding:8px 10px;border:1px solid #cbd5e1;text-align:center;width:36px">順位</th>
  <th style="padding:8px 10px;border:1px solid #cbd5e1;text-align:center">H</th>
  <th style="padding:8px 10px;border:1px solid #cbd5e1;text-align:center">A</th>
  <th style="padding:8px 10px;border:1px solid #cbd5e1;text-align:center">B</th>
  <th style="padding:8px 10px;border:1px solid #cbd5e1;text-align:center">C</th>
  <th style="padding:8px 10px;border:1px solid #cbd5e1;text-align:center">D</th>
  <th style="padding:8px 10px;border:1px solid #cbd5e1;text-align:center">S</th>
  <th style="padding:8px 10px;border:1px solid #cbd5e1;text-align:left;width:45%">採用率{'  <span style=\"font-size:0.8em;color:#94a3b8;font-weight:400\">ⓘ 詳細</span>' if has_ev_trend else ''}</th>
</tr></thead>
<tbody>
{ev_rows}</tbody>
</table>
</div>
<p style="font-size:0.8em;color:#666;margin:4px 0 0">H=HP A=こうげき B=ぼうぎょ C=とくこう D=とくぼう S=すばやさ</p>

</div>"""

    # ---- チームメイト ----
    partner_rows = ""
    for i, row in enumerate(partners, 1):
        partner = row["partner"]
        pid = row["pokemon_id"]
        rank = i  # partner rank in DB is unreliable for M-3; use position
        bg = ' style="background:#fef9c3"' if rank == 1 else (' style="background:#fafafa"' if rank % 2 == 0 else "")
        partner_file = POKEMON_DATA.get(partner, {}).get("file")
        partner_url = f'/pokemon/{partner_file}/' if partner_file else None
        effective_pid = pid or POKEMON_DATA.get(partner, {}).get("id")
        if effective_pid:
            img_html = f'<img src="/images/pokemon/pokemon-{effective_pid}.webp" alt="{partner}" style="width:28px;height:28px;vertical-align:middle;margin-right:6px" loading="lazy">'
        else:
            img_html = ""

        rank_vals = [partner_rank_history.get(partner, {}).get(d) for d in all_partner_dates] if has_partner_trend else []
        filled_vals = [v for v in rank_vals if v is not None]
        prev_rank = partner_rank_history.get(partner, {}).get(all_partner_dates[-2]) if has_partner_trend and len(all_partner_dates) >= 2 else None

        info_parts = []
        if filled_vals:
            avg = sum(filled_vals) / len(filled_vals)
            info_parts.append(f'<span style="font-size:0.9em;color:#1e293b">平均 <strong>{avg:.1f}位</strong></span>')
        if prev_rank is not None:
            diff = prev_rank - rank
            sign = '+' if diff > 0 else ''
            delta_color = '#16a34a' if diff > 0 else ('#dc2626' if diff < 0 else '#94a3b8')
            info_parts.append(f'<span style="font-size:0.82em;color:{delta_color}">前回比 {sign}{diff}</span>')

        info_html = f'<div style="display:flex;align-items:center;gap:12px;padding:2px 0">{"".join(info_parts)}</div>' if info_parts else '<div style="padding:2px 0;color:#94a3b8;font-size:0.85em">—</div>'

        if has_partner_trend and filled_vals:
            chart_svg = _make_rank_mini_svg(rank_vals, all_partner_dates)
            popup = (
                f'<div class="pn-popup" style="min-width:220px">'
                f'<div style="font-size:0.8em;color:#64748b;margin-bottom:6px">順位推移（数字が小さいほど多く同居）</div>'
                f'{chart_svg}'
                f'</div>'
            )
            info_cell = f'<div class="pn-rate-wrap">{info_html}{popup}</div>'
        else:
            info_cell = info_html

        partner_rows += f'''<tr{bg}>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center;{'font-weight:bold' if rank==1 else ''}">{rank}</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;{'font-weight:bold' if rank==1 else ''}"><div style="display:flex;align-items:center">{img_html}{'<a href="' + partner_url + '" style="color:inherit;text-decoration:none">' + partner + '</a>' if partner_url else partner}</div></td>
  <td style="padding:6px 12px;border:1px solid #cbd5e1">{info_cell}</td>
</tr>
'''

    rank_header = f'平均順位・前回比 <span style="font-size:0.8em;color:#94a3b8;font-weight:400">{"ⓘ 推移" if has_partner_trend else ""}</span>'

    section_partners = f"""
<div class="pn-tabpanel" data-tab="partners" role="tabpanel">

<div style="margin:12px 0;overflow:visible">
<table style="width:100%;border-collapse:collapse;font-size:0.9em">
<thead>
<tr style="background:#f1f5f9">
  <th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center;width:44px">順位</th>
  <th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left;width:30%">ポケモン</th>
  <th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left">{rank_header}</th>
</tr>
</thead>
<tbody>
{partner_rows}</tbody>
</table>
</div>

</div>

</div>

---"""

    # ---- 考察記事 ----
    section_analysis = ""
    if analysis_slugs:
        cards = ""
        for slug in analysis_slugs:
            # タイトルは記事本体のfrontmatterから取る（シーズン表記の食い違いを防ぐ）
            season = _season_key(slug)
            fallback = f"【ポケモンチャンピオンズ】{display_name}考察" + (f" M-{season}" if season > 0 else "")
            title = PUBLISHED_ARTICLES.get(slug) or fallback
            cards += f'''<a href="/blog/{slug}/" style="display:flex;align-items:center;gap:12px;padding:16px;border:1px solid #e2e8f0;border-radius:8px;text-decoration:none;background:#f8fafc;transition:box-shadow 0.2s;margin-bottom:8px" onmouseover="this.style.boxShadow='0 4px 12px rgba(0,0,0,0.1)'" onmouseout="this.style.boxShadow=''">
  <img src="/images/pokemon/pokemon-{file_id}.webp" alt="{display_name}" style="width:56px;height:56px;flex-shrink:0" loading="lazy">
  <div>
    <div style="font-size:0.75rem;color:#0369a1;font-weight:700;margin-bottom:2px">考察記事</div>
    <div style="font-size:0.95rem;font-weight:bold;color:#1e293b">{title}</div>
  </div>
</a>
'''
        # ページ内の並び順（覚える技→考察記事）をCSSのorderで制御するための目印
        section_analysis = f"""
<div class="pn-analysis">

## 考察記事

{cards}
</div>"""

    # 一度もランクインしていないポケモンは採用率データが1件も無い。
    # 空のテーブルだけが並ぶことになるので「使用率データ」ごと出さない。
    if not any([moves, items, natures, evs, partners]):
        section_data = ""
        section_partners = ""

    section_mega = generate_mega_section(pokemon_name, types, stats)

    parts = [front, header, section_stats, section_mega, section_type, section_ability]
    parts += [section_data, section_partners, section_analysis]
    return "\n".join(parts)


TARGET_POKEMON_ALL = [
    # M-9 新規ランクイン（2026-12-03・一覧が200位まで伸びた分）
    ("フリージオ", 140), ("カクレオン", 158), ("ブーピッグ", 198),
    # M-9 新規ランクイン（2026-12-02）
    ("ヒードラン", 3), ("ラティオス", 5), ("ヘイラッシャ", 11), ("レジエレキ", 18), ("ラティアス", 21), ("ゲッコウガ(きずな)", 26), ("シャリタツ(たれた)", 41), ("ザングース", 43), ("ポリゴンZ", 49), ("レジドラゴ", 56), ("レジロック", 70), ("テラキオン", 73), ("シャリタツ(そった)", 77), ("レジアイス", 79), ("コバルオン", 86), ("シャリタツ(のびた)", 89), ("レジギガス", 100), ("レジスチル", 103), ("カラミンゴ", 127), ("フライゴン", 128), ("タギングル", 130), ("ビリジオン", 154),
    ("ガブリアス", 1), ("ブリジュラス", 2), ("マスカーニャ", 3), ("アシレーヌ", 4), ("リザードン", 5),
    ("アーマーガア", 6), ("イダイトウ(オス)", 7), ("カバルドン", 8), ("ルカリオ", 9),
    ("ゲンガー", 10), ("ギャラドス", 11), ("ギルガルド", 12), ("フラエッテ(永遠)", 13),
    ("キラフロル", 14), ("ミミロップ", 15), ("カイリュー", 16), ("ハッサム", 17),
    ("ウルガモス", 18), ("ミミッキュ", 19), ("スターミー", 20),
    ("サザンドラ", 21), ("ウォッシュロトム", 22), ("ヒスイダイケンキ", 23),
    ("ドドゲザン", 24), ("マフォクシー", 25), ("ラウドボーン", 26), ("ソウブレイズ", 27),
    ("ゲッコウガ", 28), ("フシギバナ", 29), ("ブラッキー", 30), ("ハラバリー", 31),
    ("カメックス", 32), ("ガルーラ", 33), ("オオニューラ", 34), ("クエスパトラ", 35),
    ("ピクシー", 36), ("メガニウム", 37), ("ヒスイゾロアーク", 38), ("バンギラス", 39),
    ("オニシズクモ", 40), ("ニンフィア", 41), ("ペリッパー", 42), ("エルフーン", 43),
    ("マンムー", 44), ("カビゴン", 45), ("エアームド", 46), ("スコヴィラン", 47),
    ("エルレイド", 48), ("ヒートロトム", 49), ("バイバニラ", 50),
    # --- 追加分 rank 50-213 ---
    ("ミロカロス", 50),
    ("ドラパルト", 51),
    ("アローラキュウコン", 52),
    ("サーナイト", 54),
    ("ドリュウズ", 55),
    ("ガラルヤドキング", 56),
    ("ドヒドイデ", 57),
    ("エンペルト", 58),
    ("ジュペッタ", 59),
    ("ユキメノコ", 60),
    ("ローブシン", 61),
    ("ポットデス", 62),
    ("バサギリ", 63),
    ("ホルード", 64),
    ("ヘラクロス", 65),
    ("メタモン", 66),
    ("ヒスイヌメルゴン", 67),
    ("マリルリ", 68),
    ("ウツボット", 69),
    ("ヤドラン", 70),
    ("ドデカバシ", 71),
    ("ブリムオン", 72),
    ("ガメノデス", 79),
    ("カラマネロ", 141),
    ("ムシャーナ", 169),
    ("ビビヨン", 73),
    ("ジャローダ", 74),
    ("エレザード", 75),
    ("ヤミラミ", 76),
    ("デカヌチャン", 77),
    ("グレンアルマ", 78),
    ("ヒスイウインディ", 79),
    ("ガオガエン", 80),
    ("ヤバソチャ", 81),
    ("ウェーニバル", 82),
    ("シャンデラ", 83),
    ("ルチャブル", 84),
    ("サメハダー", 85),
    ("エーフィ", 86),
    ("プテラ", 87),
    ("イッカネズミ", 88),
    ("シャワーズ", 89),
    ("ブリガロン", 90),
    ("ミミズズ", 91),
    ("カイロス", 92),
    ("ゴウカザル", 93),
    ("ヒスイジュナイパー", 94),
    ("ボスゴドラ", 95),
    ("チリーン", 96),
    ("ガラルヤドラン", 97),
    ("イダイトウ(メス)", 98),
    ("スピアー", 99),
    ("オーダイル", 100),
    ("フーディン", 101),
    ("ケケンカニ", 102),
    ("ウインディ", 103),
    ("ユキノオー", 104),
    ("グライオン", 105),
    ("ピジョット", 106),
    ("イルカマン", 107),
    ("ヒスイバクフーン", 108),
    ("ファイアロー", 109),
    ("バンバドロ", 110),
    ("エンニュート", 111),
    ("マニューラ", 112),
    ("チャーレム", 113),
    ("ルガルガン(たそがれ)", 114),
    ("ケンタロス:炎", 115),
    ("デンリュウ", 116),
    ("アリアドス", 117),
    ("チルタリス", 118),
    ("ジャラランガ", 119),
    ("ワルビアル", 120),
    ("グレイシア", 121),
    ("エンブオー", 122),
    ("ドダイトス", 123),
    ("ライボルト", 124),
    ("フォレトス", 125),
    ("ペロリーム", 126),
    ("アマージョ", 127),
    ("ブロスター", 128),
    ("カイリキー", 129),
    ("サンダース", 130),
    ("コータス", 131),
    ("キョジオーン", 132),
    ("デスバーン", 133),
    ("デスカーン", 134),
    ("アブソル", 135),
    ("オニゴーリ", 136),
    ("カットロトム", 137),
    ("オンバーン", 138),
    ("モルペコ", 139),
    ("ヘルガー", 140),
    ("ピカチュウ", 141),
    ("ミカルゲ", 142),
    ("リキキリン", 143),
    ("ゾロアーク", 144),
    ("ドクロッグ", 145),
    ("ジジーロン", 146),
    ("クレッフィ", 147),
    ("ロズレイド", 148),
    ("ニョロトノ", 149),
    ("ゴロンダ", 150),
    ("ヤドキング", 151),
    ("ドサイドン", 152),
    ("ハガネール", 153),
    ("キュウコン", 154),
    ("ランクルス", 155),
    ("カミツオロチ", 156),
    ("ヌメルゴン", 157),
    ("ゴルーグ", 158),
    ("バクフーン", 159),
    ("マホイップ", 160),
    ("バクーダ", 161),
    ("ケンタロス:水", 162),
    ("ニャオニクス(オス)", 163),
    ("サダイジャ", 164),
    ("オーロット", 165),
    ("クレベース", 166),
    ("ガチゴラス", 167),
    ("レントラー", 168),
    ("トリデプス", 169),
    ("フラージェス", 170),
    ("アヤシシ", 171),
    ("リーフィア", 172),
    ("マッギョ", 173),
    ("エモンガ", 174),
    ("アマルルガ", 175),
    ("ブースター", 176),
    ("ヒスイクレベース", 177),
    ("アーボック", 178),
    ("フロストロトム", 179),
    ("パンプジン(ギガだましゅ)", 180),
    ("タブンネ", 181),
    ("アローラライチュウ", 182),
    ("レパルダス", 183),
    ("ジュナイパー", 184),
    ("ガラルマッギョ", 185),
    ("スピンロトム", 186),
    ("ライチュウ", 187),
    ("デデンネ", 188),
    ("バリコオル", 189),
    ("ダストダス", 190),
    ("ニャオニクス(メス)", 191),
    ("ツンベアー", 192),
    ("ラムパルド", 193),
    ("ルガルガン(昼)", 194),
    ("トリミアン", 195),
    ("タルップル", 196),
    ("ヒヤッキー", 197),
    ("ナゲツケサル", 198),
    ("パンプジン(ちゅうだましゅ)", 199),
    ("ルガルガン(まよなか)", 200),
    ("ケンタロス", 201),
    ("バオッキー", 202),
    ("アップリュー", 203),
    ("ヤレユータン", 204),
    ("ヤナッキー", 205),
    ("ダイケンキ", 206),
    ("ポワルン", 207),
    ("フレフワン", 208),
    ("ミルホッグ", 209),
    ("ロトム", 210),
    ("パンプジン(こだましゅ)", 211),
    ("パンプジン(おおだましゅ)", 212),
    ("ケンタロス:格", 213),
    # --- M-3新規ポケモン ---
    ("ラグラージ", 3),
    ("ムクホーク", 8),
    ("メタグロス", 10),
    ("サーフゴー", 12),
    ("バシャーモ", 16),
    ("クチート", 17),
    ("オーロンゲ", 22),
    ("コノヨザル", 27),
    ("ドラミドロ", 35),
    ("シビルドン", 38),
    ("ジュカイン", 81),
    ("ズルズキン", 82),
    ("ペンドラー", 83),
    ("カエンジシ", 86),
    ("タイレーツ", 90),
    ("ラフレシア", 131),
    ("ハリーセン", 140),
    ("ハカドッグ", 141),
    ("ハリーマン", 97),
    # M-6で新規圏内入り（2026-09-09）
    ("ボーマンダ", 1),
    ("グソクムシャ", 5),
    ("セグレイブ", 9),
    ("ゴリランダー", 11),
    ("エースバーン", 21),
    ("パーモット", 36),
    ("イエッサン(オス)", 43),
    ("マルノーム", 76),
    ("ネギガナイト", 77),
    ("バチンウニ", 81),
    ("インテレオン", 87),
    ("イエッサン(メス)", 98),
    # M-9 12/04で新規圏内入り
    ("ハブネーク", 180),
    # M-6 9/10で新規圏内入り
    ("ストリンダー(ハイ)", 87),
    ("オリーヴァ", 96),
    ("ストリンダー(ロー)", 100),
    ("アローラペルシアン", 123),
    ("プクリン", 125),
    ("イキリンコ(グリーン)", 154),
    ("マフィティフ", 172),
    ("ペルシアン", 181),
    ("フォクスライ", 185),
    ("カモネギ", 186),
    ("オトスパス", 198),
    ("イキリンコ(イエロー)", 174),
    ("オオニューラ", 19),
    # 一度もランクインしていないため使用率データは無い(特性・種族値・覚える技のみ)
    ("バリヤード", 999),
    ("ゴーゴート", 999),
    ("ニャイキング", 999),
    ("イキリンコ(ブルー)", 999),
    ("イキリンコ(ホワイト)", 999),
]
TARGET_POKEMON = TARGET_POKEMON_ALL

if __name__ == "__main__":
    import sys
    # DBから最新の使用率順位を取得
    _conn = sqlite3.connect(DB_PATH)
    _latest_date = _conn.execute(
        f"SELECT MAX(crawled_date) FROM pokemon_usage WHERE season='{SEASON}' AND rule='single'"
    ).fetchone()[0]
    _rank_map = {row[0]: row[1] for row in _conn.execute(
        f"SELECT pokemon, rank FROM pokemon_usage WHERE season='{SEASON}' AND rule='single' AND crawled_date=?",
        (_latest_date,)
    ).fetchall()}
    _conn.close()

    targets = TARGET_POKEMON
    if len(sys.argv) > 1:
        names = set(sys.argv[1:])
        targets = [(p, r) for p, r in TARGET_POKEMON_ALL if p in names or POKEMON_DATA.get(p, {}).get("file", "") in names]
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for pokemon, _static_rank in targets:
        pdata = POKEMON_DATA[pokemon]
        rank = _rank_map.get(pokemon, 999)
        rank_label = "圏外" if rank > 200 else f"{rank}位"
        filename = OUT_DIR / f"{pdata['file']}.md"
        print(f"  生成: {filename.name} ({pokemon} 使用率{rank_label})")
        content = generate_page(pokemon, rank)
        filename.write_text(content, encoding="utf-8")
    print(f"\n完了: {len(targets)}件")
