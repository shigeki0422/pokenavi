"""
アイコンテンプレートマッチングでポケモン名を識別してpokemon_usageに投入
RANK_OVERRIDESで上書き可能（パンプジン・フォーム違い等）
"""
import os, sqlite3, cv2, numpy as np, sys
from pathlib import Path
from datetime import datetime, timezone

DB = Path(__file__).parent / "pokenavi.db"
CROP = (240, 10, 390, 135)

TEMPLATE_DATE = None  # build_templates() 内で自動決定

SEASON = "M-9"
# 取り込む順位の上限。通常は200。クロールが途中で止まった等で
# 上位のみ扱う場合に下げる（M-6初日は端末スリープで101位以降が取れず100件）
MAX_RANK = int(os.environ.get("MAX_RANK", 200))

CRAWL_ROOT = "/Users/shigeki/work/pokenavi/crawl_data"
# 同じ日付で2回撮った日は、その SEASON の実体が champ_crawl_<日付> ではない。
# テンプレートを別シーズンの画像から作らないための対応表（SEASON ごと）
CRAWL_DIRS = {
    ("M-8", "2026-11-04"): f"{CRAWL_ROOT}/champ_crawl_2026-11-04_M8",
}


def crawl_dir(date):
    return Path(CRAWL_DIRS.get((SEASON, date), f"{CRAWL_ROOT}/champ_crawl_{date}"))
  # 一覧が200未満で終わるシーズン初日は実測値を渡す
HEADER_MIN = 0.30       # これ未満はランキングの詳細でない画面とみなす（正常の下限 0.47 と異常の上限 0.15 の間）
RULE   = "single"
MATCH_THRESHOLD = 0.80  # 通常フォーマット用
MATCH_THRESHOLD_GRAY = 0.20  # 横長フォーマット(6/28〜)用

# _c_move_00.pngからメインアイコンを切り出す座標
# MAIN_ICON_BOX(980,5,1070,110) - CROP_BOX.x1(720)
ICON_BOX = (260, 5, 350, 110)
ICON_SIZE = (64, 64)

# 処理対象日とRANK_OVERRIDES
TARGETS = {
    "2026-06-21": {
        # パンプジン等フォーム違い、アイコン低スコア箇所を実行後に追記
    },
    "2026-06-23": {
        196: "レントラー",
        200: "ツンベアー",
    },
    "2026-06-24": {
        200: "レントラー",
    },
    "2026-06-28": {
        200: "レントラー",
    },
    "2026-06-29": {
    },
    "2026-06-30": {
    },
    "2026-07-01": {
        199: "アーボック",
        200: "ゴロンダ",
    },
    "2026-07-02": {
        199: "アーボック",
    },
    "2026-07-03": {
        57: "ヒスイゾロアーク",
        92: "ガラルヤドキング",
        162: "ヤドキング",
        163: "ゾロアーク",
        174: "ニャオニクス(オス)",
        195: "トリデプス",
        197: "アーボック",
        198: "ブースター",
    },
    "2026-07-04": {
        117: "ウェーニバル",
        130: "ヒスイジュナイパー",
        171: "タイレーツ",
        175: "ニャオニクス(オス)",
        178: "エンブオー",
        179: "クレベース",
        183: "マホイップ",
        184: "リーフィア",
        185: "サダイジャ",
        186: "ケンタロス:水",
        187: "ロズレイド",
        189: "エモンガ",
        190: "ガチゴラス",
        193: "バクーダ",
        194: "トリデプス",
        195: "ヒスイクレベース",
        196: "アーボック",
        197: "ドクロッグ",
        198: "ブースター",
        199: "ゴロンダ",
        200: "フラージェス",
    },
}

CRAWLED_DATE = "2027-01-02"  # ← 実行時に変更

TARGETS["2026-07-09"] = {
    124: "ケンタロス:炎",
    182: "パンプジン(ギガだましゅ)",
}

TARGETS["2026-07-10"] = {
    124: "ケンタロス:炎",
}

TARGETS["2026-07-11"] = {
    122: "ケンタロス:炎",
}

TARGETS["2026-07-12"] = {
    118: "ケンタロス:炎",
}

TARGETS["2026-07-13"] = {
    118: "ケンタロス:炎",
}

TARGETS["2026-07-14"] = {
    1: "ガブリアス",
    122: "ケンタロス:炎",
    200: "ケンタロス",
}

TARGETS["2026-07-15"] = {
    123: "ケンタロス:炎",
    200: "ケンタロス",
}

TARGETS["2026-07-16"] = {
    1: "ガブリアス",
    122: "ケンタロス:炎",
}

TARGETS["2026-07-17"] = {
    122: "ケンタロス:炎",
}

# 2026-09-11: move_00.png のヘッダーアイコンを目視確認
#   185位 スコア0.472でバクーダと誤判定。No.26だが40位(通常ライチュウ・茶)と別で、
#         黄色くサーフボード状の尻尾＝アローラライチュウ
#   174位 イキリンコが162位(グリーン)と重複 → 174位は黄色いイエロー
TARGETS["2026-09-11"] = {
    185: "アローラライチュウ",
    174: "イキリンコ(イエロー)",
}

# 2026-09-12: move_00.png のヘッダーを目視確認
#   190位 ドサイドンと誤判定 → No.571 あく単＝通常ゾロアーク
#   198位 マフィティフと誤判定 → No.83 カモネギ
#   200位 ブラッキーと誤判定 → No.678 青＝ニャオニクス(オス)
TARGETS["2026-09-12"] = {
    190: "ゾロアーク",
    198: "カモネギ",
    200: "ニャオニクス(オス)",
}

# 2026-09-14: move_00.png のヘッダーを目視確認
#   198位 ウェーニバルと誤判定(0.567) → No.706 ドラゴン単＝通常ヌメルゴン
#   75位  同じNo.706だがタイプがはがね＋ドラゴン＝ヒスイヌメルゴン
TARGETS["2026-09-14"] = {
    75: "ヒスイヌメルゴン",
    198: "ヌメルゴン",
}


REF_SIZE = (960, 965)  # 6/25の基準サイズ (w, h)

# 画像サイズごとのCROP座標 (x1, y1, x2, y2)
CROP_BY_SIZE = {
    (960, 965):   (240, 10, 390, 135),   # 通常サイズ
    (480, 482):   (240, 10, 390, 135),   # 半サイズ（リサイズ後に使用）
    (2400, 1080): (940, 5, 1075, 130),   # 6/28〜の横長フォーマット
}

def crop_icon(img_path):
    img = cv2.imread(str(img_path))
    if img is None:
        return None
    h, w = img.shape[:2]
    crop_coords = CROP_BY_SIZE.get((w, h))
    if crop_coords is None:
        # 未知サイズは基準サイズにリサイズ
        img = cv2.resize(img, REF_SIZE)
        crop_coords = CROP
    x1, y1, x2, y2 = crop_coords
    return img[y1:y2, x1:x2]


def extract_main_icon(rank_dir: Path) -> np.ndarray | None:
    """アイコン画像からメインポケモンアイコンを切り出して64x64にリサイズ"""
    # build_templates と同じ順で探す。_c_(150x125) と フル(135x125) は切り出し範囲が
    # 違い、64x64に伸ばすと絵の位置がずれてTM_CCOEFF_NORMEDが0.4台まで落ちる
    # （2026-09-23にフルクロールで _c_ が先に出来て発覚）。
    for fname in ["move_00.png", "_c_move_00.png", "_c_ability_00.png", "ability_00.png"]:
        img_path = rank_dir / fname
        if img_path.exists():
            break
    else:
        img_path = rank_dir / "_c_move_00.png"
    icon = crop_icon(img_path)
    if icon is None:
        return None
    return cv2.resize(icon, ICON_SIZE)


REF_DIR = Path(__file__).parent / "icon_refs"
ICON_CACHE_DIR = Path(__file__).parent / "icon_cache"

def _load_cache(pokemon):
    """キャッシュから読み込む"""
    p = ICON_CACHE_DIR / f"{pokemon}.png"
    if p.exists():
        img = cv2.imread(str(p))
        if img is not None:
            return img
    return None

def _save_cache(pokemon, icon):
    """アイコンをキャッシュに保存"""
    ICON_CACHE_DIR.mkdir(exist_ok=True)
    cv2.imwrite(str(ICON_CACHE_DIR / f"{pokemon}.png"), icon)

def _find_icon(pokemon, conn, exclude_date):
    """ポケモン名に対応するクロール画像を過去から探して返す"""
    rows = conn.execute(
        "SELECT crawled_date, rank FROM pokemon_usage WHERE pokemon=? AND season=? AND rule=? AND crawled_date<? ORDER BY crawled_date DESC",
        (pokemon, SEASON, RULE, exclude_date)
    ).fetchall()
    for date, rank in rows:
        d = crawl_dir(date) / "detail"
        for fname in ["move_00.png", "_c_move_00.png", "_c_ability_00.png"]:
            p = d / f"{rank:03d}" / fname
            if p.exists():
                icon = crop_icon(p)
                if icon is not None:
                    return cv2.resize(icon, ICON_SIZE)
    return None


# クロールずれが発生した日付はテンプレートとして使わない
SKIP_TEMPLATE_DATES = {"2026-08-27"}


def build_templates(conn):
    # 直前の投入済み日付をDBから自動取得（SKIPリストを除く）
    rows = conn.execute(
        "SELECT DISTINCT crawled_date FROM pokemon_usage WHERE season=? AND rule=? AND crawled_date<? ORDER BY crawled_date DESC",
        (SEASON, RULE, CRAWLED_DATE)
    ).fetchall()
    template_date = None
    for (d,) in rows:
        if d not in SKIP_TEMPLATE_DATES:
            template_date = d
            break
    if template_date is None:
        # 新シーズン初日は同シーズンの前日データが無い。icon_cache は
        # シーズン非依存の蓄積なので、これだけでテンプレートを構築する。
        cached_names = [p.stem for p in ICON_CACHE_DIR.glob("*.png")] if ICON_CACHE_DIR.exists() else []
        templates = {}
        for pokemon in cached_names:
            cached = _load_cache(pokemon)
            if cached is not None:
                templates[pokemon] = cached
        print(f"⚠ 同シーズンの直前データなし → icon_cache のみで構築: {len(templates)}件")
        return templates
    template_dir = crawl_dir(template_date) / "detail"
    print(f"テンプレート日付: {template_date}")

    rows = conn.execute(
        "SELECT rank, pokemon FROM pokemon_usage WHERE crawled_date=? AND season=? AND rule=? ORDER BY rank",
        (template_date, SEASON, RULE)
    ).fetchall()
    templates = {}
    fallback = []
    for rank, pokemon in rows:
        for fname in ["move_00.png", "_c_move_00.png", "_c_ability_00.png"]:
            img_path = template_dir / f"{rank:03d}" / fname
            if img_path.exists():
                break
        else:
            fallback.append(pokemon)
            continue
        icon = crop_icon(img_path)
        if icon is not None:
            templates[pokemon] = cv2.resize(icon, ICON_SIZE)

    # 画像がなかったポケモンは過去に遡って探す → なければキャッシュ
    for pokemon in fallback:
        icon = _find_icon(pokemon, conn, template_date)
        if icon is not None:
            templates[pokemon] = icon
        else:
            cached = _load_cache(pokemon)
            if cached is not None:
                templates[pokemon] = cached
                print(f"  📦 キャッシュ使用: {pokemon}")
            else:
                print(f"  ⚠ テンプレート画像なし: {pokemon}")

    # 前日データにないポケモン（今日新たに圏内に入ってきた可能性）もキャッシュで補完
    # → DBにない = templates未登録 = マッチング対象外になるので、キャッシュ全件を追加
    cached_names = [p.stem for p in ICON_CACHE_DIR.glob("*.png")] if ICON_CACHE_DIR.exists() else []
    for pokemon in cached_names:
        if pokemon not in templates:
            cached = _load_cache(pokemon)
            if cached is not None:
                templates[pokemon] = cached

    return templates


def match_icon(icon, templates, use_gray=False):
    best_name, best_score = None, 0.0
    for pokemon, template in templates.items():
        t = template
        if t.shape != icon.shape:
            t = cv2.resize(t, (icon.shape[1], icon.shape[0]))
        res = cv2.matchTemplate(icon, t, cv2.TM_CCOEFF_NORMED)
        score = float(res.max())
        if score > best_score:
            best_score = score
            best_name = pokemon
    return best_name, best_score


import datetime as _datetime

LARGE_FORMAT_SINCE = _datetime.date(2026, 6, 28)


# ヘッダーのタイプアイコン領域（2400x1080）。姿違いはここでしか見分けられない。
TYPE_BOX1 = (1402, 32, 1466, 96)
TYPE_BOX2 = (1475, 32, 1539, 96)


def _type_icons(rank_dir):
    for fname in ("move_00.png", "ability_00.png"):
        p = rank_dir / fname
        if not p.exists():
            continue
        im = cv2.imread(str(p))
        if im is None or im.shape[1] < TYPE_BOX2[2]:
            continue
        a = im[TYPE_BOX1[1]:TYPE_BOX1[3], TYPE_BOX1[0]:TYPE_BOX1[2]]
        b = im[TYPE_BOX2[1]:TYPE_BOX2[3], TYPE_BOX2[0]:TYPE_BOX2[2]]
        return a, b
    return None


# 特性パネルの1行目（2400x1080 の技パネルの画面。左端に特性欄が写るので
# ランキングだけの日でも読める）。ability_00.png は特性欄が中央に来るので使わない。
ABILITY_BOX = (60, 320, 560, 420)
ABILITY_REF_DIR = Path(__file__).parent / "ability_refs"
ABILITY_MATCH_MIN = 0.80

# 図鑑番号もタイプも同じで特性だけが違う姿。タイプアイコン（check_forms）では
# 見分けられず、アイコン照合は両方を同じ名前に寄せるので毎日 重複で止まっていた。
# {基本の名前: (既定の名前, {1行目の特性: その姿の名前})}
ABILITY_FORMS = {
    "ゲッコウガ": ("ゲッコウガ", {"きずなへんげ": "ゲッコウガ(きずな)"}),
}


def _ability_templates():
    if not ABILITY_REF_DIR.exists():
        return {}
    t = {p.stem: cv2.imread(str(p)) for p in ABILITY_REF_DIR.glob("*.png")}
    return {k: v for k, v in t.items() if v is not None}


def read_first_ability(rank_dir, templates):
    """特性パネルの1行目の特性名を返す。読めなければ (None, スコア)。"""
    p = rank_dir / "move_00.png"
    if not p.exists() or not templates:
        return None, 0.0
    im = cv2.imread(str(p))
    x0, y0, x1, y1 = ABILITY_BOX
    if im is None or im.shape[1] < x1 or im.shape[0] < y1:
        return None, 0.0
    row = im[y0:y1, x0:x1]
    best, score = None, -1.0
    for name, t in templates.items():
        sc = float(cv2.matchTemplate(row, t, cv2.TM_CCOEFF_NORMED).max())
        if sc > score:
            best, score = name, sc
    return (best if score >= ABILITY_MATCH_MIN else None), score


def resolve_ability_forms(matched, target_dir):
    """特性だけが違う姿を、特性パネルの1行目を読んで正しい名前に振り直す。"""
    group = {}
    for base, (default, by_ability) in ABILITY_FORMS.items():
        for n in (default, *by_ability.values()):
            group[n] = base
    templates = _ability_templates()
    fixed, unread = [], []
    for rank in sorted(matched):
        name, score, method = matched[rank]
        if method == "override" or name not in group:
            continue
        default, by_ability = ABILITY_FORMS[group[name]]
        ability, sc = read_first_ability(target_dir / f"{rank:03d}", templates)
        if ability is None:
            unread.append((rank, name, sc))
            continue
        want = by_ability.get(ability, default)
        if want != name:
            matched[rank] = (want, score, "ability")
        fixed.append((rank, want, ability))
    return fixed, unread


def check_forms(conn, matched, target_dir):
    """ヘッダーのタイプアイコンを読み、マスターのタイプと食い違う行を返す。

    アイコン照合は前日のDB名でテンプレートを作るため、いったん基本種名が付くと
    正しい絵に誤った名前が付いたまま毎日スコア1.0で自己伝播する（2026-09-13〜22に
    ヒスイダイケンキ等5種で55件発生）。ゲーム画面も地方フォルムを「ダイケンキ」としか
    表示しないので、名前照合でも目視でも検出できない。タイプアイコンだけが手がかりで、
    かつ**その日のデータ自身を参照にすると誤りごと一致してしまう**ため、
    scripts/type_icons/ の固定テンプレートと突き合わせる。
    """
    tdir = Path(__file__).parent / "type_icons"
    if not tdir.exists():
        return []
    tmpl = {p.stem: cv2.imread(str(p)) for p in tdir.glob("*.png")}
    tmpl = {k: v for k, v in tmpl.items() if v is not None}
    if not tmpl:
        return []
    types = {n: (t1, t2) for n, t1, t2 in
             conn.execute("SELECT pokemon_name, type1, type2 FROM pokemon_base_stats")}

    def read_type(img):
        best, score = None, -1.0
        for name, t in tmpl.items():
            sc = float(cv2.matchTemplate(img, t, cv2.TM_CCOEFF_NORMED).max())
            if sc > score:
                best, score = name, sc
        return (None if best == "__NONE__" else best), score

    warn = []
    for rank, name in sorted(matched.items()):
        # 呼び出し側の matched は {順位: (名前, スコア, 方法)}。そのまま渡すと
        # name がタプルになり types に無いので全件 continue し、検査が丸ごと
        # 素通りしていた（2026-12-06 まで気づかず）
        if not isinstance(name, str):
            raise TypeError("check_forms には {順位: 名前} を渡す")
        if name not in types:
            continue
        ic = _type_icons(target_dir / f"{rank:03d}")
        if ic is None:
            continue
        got1, s1 = read_type(ic[0])
        got2, s2 = read_type(ic[1])
        if min(s1, s2) < 0.8:
            continue
        if (got1, got2) != types[name]:
            warn.append((rank, name, types[name], (got1, got2)))
    return warn


def check_headers(target_dir):
    """撮れている画面がランキングの詳細かどうかを、ヘッダー帯（上部150px）で全件見る。

    クロール中にアプリがランキング一覧から離れると、お知らせや大会告知の画面を撮り続ける。
    アイコンのマッチングは「ヘッダーのどこか」を切り出して照合するだけなので、別画面でも
    それらしいスコアが出てしまい素通りする（2026-10-14 に 147〜156位の10件が大会告知と
    スカウト画面のまま投入されかけた）。投入の前にここで止める。"""
    dirs = sorted(d for d in target_dir.iterdir() if d.is_dir() and d.name.isdigit())
    imgs = {}
    for d in dirs:
        f = d / "move_00.png"
        if not f.exists():
            f = d / "_c_move_00.png"
        if f.exists():
            im = cv2.imread(str(f))
            if im is not None and im.shape[0] >= 150:
                imgs[int(d.name)] = im[:150]
    if len(imgs) < 3:
        return []
    # 参照は自分自身の中から等間隔に5枚選ぶ（固定の見本を置くとアプリの更新で古くなる）。
    # 正常なヘッダーどうしの一致は実測 0.47〜1.00、別画面は 0.15 以下（2026-10-14 の大会告知）
    # から -0.08（タイトル画面）。間を取って HEADER_MIN で切る
    ranks = sorted(imgs)
    refs = [imgs[ranks[len(ranks) * i // 6]] for i in (1, 2, 3, 4, 5)]
    bad = []
    for r in ranks:
        sc = max(float(cv2.matchTemplate(imgs[r], ref, cv2.TM_CCOEFF_NORMED).max()) for ref in refs)
        if sc < HEADER_MIN:
            bad.append((r, round(sc, 3)))
    return bad


def main():
    overrides = TARGETS.get(CRAWLED_DATE, {})
    target_dir = Path(os.environ["OUT_DIR"]) / "detail" if os.environ.get("OUT_DIR") else crawl_dir(CRAWLED_DATE) / "detail"

    bad = check_headers(target_dir)
    if bad:
        print(f"🚫 ランキングの詳細でない画面が {len(bad)}件: {bad[:12]}")
        print("   アプリが一覧から離れたまま撮り続けている。画像を確認し、撮り直してから投入する")
        sys.exit(1)

    conn = sqlite3.connect(DB)
    pokemon_master = set(r[0] for r in conn.execute("SELECT pokemon_name FROM pokemon_base_stats"))

    print(f"=== {CRAWLED_DATE} テンプレート構築 ===")
    templates = build_templates(conn)
    print(f"テンプレート: {len(templates)}件")

    print(f"\n=== {CRAWLED_DATE} アイコンマッチング ===")
    matched = {}
    no_image = []
    low_score = []

    for rank in range(1, MAX_RANK + 1):
        rank_dir = target_dir / f"{rank:03d}"

        # RANK_OVERRIDESが設定されていればマッチングをスキップ
        if rank in overrides:
            matched[rank] = (overrides[rank], 1.0, "override")
            continue

        icon = extract_main_icon(rank_dir)
        if icon is None:
            no_image.append(rank)
            continue

        name, score = match_icon(icon, templates)
        matched[rank] = (name, score, "match")
        if score < MATCH_THRESHOLD:
            low_score.append((rank, name, score))

    # 画像なし
    if no_image:
        print(f"🚨 画像なし: rank={no_image}")

    # 低スコア
    if low_score:
        print(f"\n⚠ 類似度低 (<{MATCH_THRESHOLD}): {len(low_score)}件")
        for rank, name, score in sorted(low_score, key=lambda x: x[2]):
            print(f"  rank={rank:3d} → {name} (score={score:.3f})")
            print(f"    画像: {target_dir}/{rank:03d}/_c_ability_00.png")

    # 特性だけが違う姿（ゲッコウガ）を先に振り分ける
    ab_fixed, ab_unread = resolve_ability_forms(matched, target_dir)
    if ab_fixed:
        print(f"\n特性で姿を確定: {len(ab_fixed)}件")
        for rank, name, ability in ab_fixed:
            print(f"  rank={rank:3d} → {name}（1行目の特性 {ability}）")
    if ab_unread:
        print(f"\n⚠ 特性が読めず姿を確定できない: {len(ab_unread)}件")
        for rank, name, sc in ab_unread:
            print(f"  rank={rank:3d} {name}（最良スコア {sc:.3f}）")
            print(f"    画像: {target_dir}/{rank:03d}/move_00.png")

    # 重複チェック
    seen = {}
    dupes = []
    master_miss = []
    candidates = []

    for rank in sorted(matched):
        name, score, method = matched[rank]
        if name not in pokemon_master:
            master_miss.append((rank, name))
            continue
        if name in seen:
            dupes.append((rank, name, seen[name]))
        else:
            seen[name] = rank
            candidates.append((rank, name))

    if master_miss:
        print(f"\n🚨 マスター不一致: {[(r, n) for r, n in master_miss]}")

    if dupes:
        print(f"\n🚨 重複あり: {len(dupes)}件")
        for rank, name, first in dupes:
            print(f"  rank={rank} {name} (rank={first}と重複)")
            print(f"    画像: {target_dir}/{rank:03d}/_c_ability_00.png")
            print(f"    画像: {target_dir}/{first:03d}/_c_ability_00.png")
        print(f"\n🚫 投入中止: TARGETS[\"{CRAWLED_DATE}\"]に追加して再実行")
        conn.close()
        return

    if len(candidates) < MAX_RANK:
        print(f"\n🚫 投入中止: {len(candidates)}件（{MAX_RANK}件必須）")
        conn.close()
        return

    # POKEMON_DATAからpokemon_idを引く
    from generate_pokemon_pages import POKEMON_DATA
    id_map = {name: data.get("id") for name, data in POKEMON_DATA.items()}

    form_warn = check_forms(conn, {r: v[0] for r, v in matched.items()}, target_dir)
    if form_warn:
        print(f"\n🚨 タイプ不一致 {len(form_warn)}件（姿違いの取り違えの疑い）:")
        for rank, name, want, got in form_warn:
            print(f"  rank={rank} '{name}' マスター={want} 画像={got}")
            print(f"     画像: {target_dir}/{rank:03d}/move_00.png")
        print("  → 画像でタイプを確認し、TARGETS に正しい名前を入れて再実行すること")
        sys.exit(1)

    print(f"\n✅ 重複なし・{MAX_RANK}件確認 → 投入開始")
    now = datetime.now(timezone.utc).isoformat()
    inserted = 0
    for rank, name in candidates:
        pid = id_map.get(name)
        conn.execute(
            "INSERT OR IGNORE INTO pokemon_usage(season,rule,rank,pokemon,pokemon_id,source,crawled_date,crawled_at) VALUES(?,?,?,?,?,?,?,?)",
            (SEASON, RULE, rank, name, pid, "champions_adb", CRAWLED_DATE, now)
        )
        inserted += conn.execute("SELECT changes()").fetchone()[0]
    conn.commit()
    conn.close()
    print(f"pokemon_usage: {inserted}件投入")

    # アイコンキャッシュを更新（override含む全200件）
    rank_dir_base = target_dir
    cache_updated = 0
    for rank, name in candidates:
        icon = extract_main_icon(rank_dir_base / f"{rank:03d}")
        if icon is not None:
            _save_cache(name, icon)
            cache_updated += 1
    print(f"icon_cache: {cache_updated}件更新")



TARGETS["2026-07-30"] = {
    35: "ウルガモス",
    36: "ミミロップ",
    37: "メガニウム",
    38: "オーロンゲ",
    39: "ニンフィア",
    40: "フシギバナ",
    41: "クチート",
    42: "ドリュウズ",
    43: "ソウブレイズ",
    44: "ペリッパー",
    45: "エルフーン",
    46: "ドヒドイデ",
    47: "バンギラス",
    48: "ピクシー",
    49: "スコヴィラン",
    50: "カメックス",
    51: "オオニューラ",
    52: "クエスパトラ",
    53: "フラエッテ(永遠)",
    54: "ドラミドロ",
    55: "イッカネズミ",
    56: "バイバニラ",
    57: "ヒートロトム",
    58: "カビゴン",
    59: "マンムー",
    60: "コノヨザル",
    61: "ジュカイン",
    62: "ヒスイゾロアーク",
    63: "ミロカロス",
    64: "オニシズクモ",
    65: "ペンドラー",
    66: "ヤミラミ",
    67: "ヒスイヌメルゴン",
    68: "マリルリ",
    69: "ヤバソチャ",
    70: "メタモン",
    71: "ガルーラ",
    72: "ビビヨン",
    73: "ヤドラン",
    74: "バサギリ",
    75: "ジャローダ",
    76: "ジュペッタ",
    77: "エアームド",
    78: "ブリムオン",
    79: "サーナイト",
    80: "エルレイド",
    81: "ユキメノコ",
    82: "エンペルト",
    83: "ガオガエン",
    84: "ハリーマン",
    85: "ミミズズ",
    86: "グレンアルマ",
    87: "ラフレシア",
    88: "シャンデラ",
    89: "エーフィ",
    90: "ウツボット",
    91: "ハカドッグ",
    92: "ローブシン",
    93: "ズルズキン",
    94: "グライオン",
    95: "ドデカバシ",
    96: "ポットデス",
    97: "ホルード",
    98: "カエンジシ",
    99: "ヒスイウインディ",
    100: "ガラルヤドキング",
    101: "シビルドン",
    102: "ヘラクロス",
    103: "デカヌチャン",
    104: "イルカマン",
    105: "シャワーズ",
    106: "ランクルス",
    107: "プテラ",
    108: "サメハダー",
    109: "ボスゴドラ",
    110: "ブリガロン",
    111: "ウェーニバル",
    112: "ガラルヤドラン",
    113: "エレザード",
    114: "ユキノオー",
    115: "マニューラ",
    116: "カイロス",
    117: "ファイアロー",
    118: "ヒスイジュナイパー",
    119: "エンニュート",
    120: "イダイトウ(メス)",
    121: "オーダイル",
    122: "コータス",
    123: "フーディン",
    124: "カラマネロ",
    125: "ヒスイバクフーン",
    126: "チルタリス",
    127: "スピアー",
    128: "ルガルガン(たそがれ)",
    129: "ゴウカザル",
    130: "デスバーン",
    131: "ケンタロス:炎",
    132: "サンダース",
    133: "ルチャブル",
    134: "チリーン",
    135: "ウインディ",
    136: "バンバドロ",
    137: "グレイシア",
    138: "オニゴーリ",
    139: "ミカルゲ",
    140: "デスカーン",
    141: "ニョロトノ",
    142: "ドダイトス",
    143: "ジャラランガ",
    144: "カットロトム",
    145: "ワルビアル",
    146: "ブロスター",
    147: "ガメノデス",
    148: "ケケンカニ",
    149: "ピジョット",
    150: "クレッフィ",
    151: "アリアドス",
    152: "キョジオーン",
    153: "アマージョ",
    154: "オンバーン",
    155: "キュウコン",
    156: "チャーレム",
    157: "ハガネール",
    158: "カイリキー",
    159: "デンリュウ",
    160: "モルペコ",
    161: "ヘルガー",
    162: "ムシャーナ",
    163: "ペロリーム",
    164: "ゴルーグ",
    165: "フォレトス",
    166: "ヌメルゴン",
    167: "オーロット",
    168: "ヤドキング",
    169: "カミツオロチ",
    170: "ゾロアーク",
    171: "ジュナイパー",
    172: "アブソル",
    173: "サダイジャ",
    174: "ピカチュウ",
    175: "ロズレイド",
    176: "リキキリン",
    177: "ジジーロン",
    178: "ドサイドン",
    179: "マホイップ",
    180: "リーフィア",
    181: "アーボック",
    182: "ケンタロス:水",
    183: "タブンネ",
    184: "タイレーツ",
    185: "クレベース",
    186: "アマルルガ",
    187: "エモンガ",
    188: "フラージェス",
    189: "ニャオニクス(オス)",
    190: "バクーダ",
    191: "レパルダス",
    192: "ガチゴラス",
    193: "ライボルト",
    194: "バリコオル",
    195: "ゴロンダ",
    196: "バクフーン",
    197: "トリデプス",
    198: "マッギョ",
    199: "ブースター",
    200: "ドクロッグ",
}


TARGETS["2026-08-06"] = {
    166: "ナゲツケサル",
    197: "パンプジン(ちゅうだましゅ)",
}


TARGETS["2026-08-07"] = {
    60: "ヒスイゾロアーク",
    61: "エルレイド",
    62: "ヒートロトム",
    63: "コノヨザル",
    64: "ユキメノコ",
    65: "メタモン",
    66: "イッカネズミ",
    67: "ミロカロス",
    68: "ジュペッタ",
    69: "ヤドラン",
    70: "ミミズズ",
    71: "ヒスイヌメルゴン",
    72: "エンペルト",
    73: "オニシズクモ",
    74: "ビビヨン",
    75: "バサギリ",
    76: "ヤミラミ",
    77: "マリルリ",
    78: "サーナイト",
    79: "ジュカイン",
    80: "ジャローダ",
    81: "エアームド",
    82: "ドラミドロ",
    83: "ハリーマン",
    84: "ローブシン",
    85: "ホルード",
    86: "ブリムオン",
    87: "ガラルヤドキング",
    88: "ヤバソチャ",
    89: "ポットデス",
    90: "シャンデラ",
    91: "カエンジシ",
    92: "ヒスイウインディ",
    93: "ドデカバシ",
    94: "カイロス",
    95: "ガオガエン",
    96: "ランクルス",
    97: "ブリガロン",
    98: "ヘラクロス",
    99: "コータス",
    100: "エーフィ",
    101: "ハカドッグ",
    102: "グレンアルマ",
    103: "イルカマン",
    104: "イダイトウ(メス)",
    105: "ズルズキン",
    106: "デカヌチャン",
    107: "ボスゴドラ",
    108: "ユキノオー",
    109: "ラフレシア",
    110: "グライオン",
    111: "サメハダー",
    112: "シャワーズ",
    113: "ウェーニバル",
    114: "チルタリス",
    115: "ケンタロス:炎",
    116: "オーダイル",
    117: "エレザード",
    118: "マニューラ",
    119: "プテラ",
    120: "ヒスイジュナイパー",
    121: "ゴウカザル",
    122: "ルガルガン(たそがれ)",
    123: "ヤドキング",
    124: "シビルドン",
    125: "オニゴーリ",
    126: "スピアー",
    127: "オンバーン",
    128: "ワルビアル",
    129: "エンニュート",
    130: "ピジョット",
    131: "ウインディ",
    132: "カラマネロ",
    133: "ファイアロー",
    134: "チャーレム",
    135: "バンバドロ",
    136: "ニョロトノ",
    137: "フーディン",
    138: "ガラルヤドラン",
    139: "アリアドス",
    140: "タブンネ",
    141: "ケケンカニ",
    142: "ドダイトス",
    143: "ペロリーム",
    144: "グレイシア",
    145: "ムシャーナ",
    146: "ジャラランガ",
    147: "ルチャブル",
    148: "ヘルガー",
    149: "カイリキー",
    150: "キュウコン",
    151: "クレッフィ",
    152: "サンダース",
    153: "サダイジャ",
    154: "デスバーン",
    155: "ガメノデス",
    156: "カットロトム",
    157: "キョジオーン",
    158: "ブロスター",
    159: "オーロット",
    160: "ドサイドン",
    161: "デスカーン",
    162: "アマージョ",
    163: "バリコオル",
    164: "チリーン",
    165: "モルペコ",
    166: "アーボック",
    167: "ハガネール",
    168: "アブソル",
    169: "ケンタロス:水",
    170: "フォレトス",
    171: "リーフィア",
    172: "ピカチュウ",
    173: "レパルダス",
    174: "アマルルガ",
    175: "パンプジン(ギガだましゅ)",
    176: "ジュナイパー",
    177: "デデンネ",
    178: "ミカルゲ",
    179: "ゾロアーク",
    180: "フロストロトム",
    181: "ヒスイバクフーン",
    182: "デンリュウ",
    183: "ゴルーグ",
    184: "ロズレイド",
    185: "ヤナッキー",
    186: "ライボルト",
    187: "トリデプス",
    188: "マホイップ",
    189: "タイレーツ",
    190: "ダストダス",
    191: "バクーダ",
    192: "クレベース",
    193: "ラムパルド",
    194: "ジジーロン",
    195: "ゴロンダ",
    196: "ヌメルゴン",
    197: "ポワルン",
    198: "カミツオロチ",
    199: "ニャオニクス(メス)",
    200: "ナゲツケサル",
}


TARGETS["2026-08-08"] = {
    169: "エンブオー",
    200: "ジュナイパー",
}


TARGETS["2026-08-09"] = {
    169: "エンブオー",
    200: "ジュナイパー",
}

TARGETS["2026-08-10"] = {
    128: "オンバーン",
    129: "エンニュート",
    130: "オニゴーリ",
    131: "キュウコン",
    132: "チルタリス",
    133: "ピジョット",
    134: "カットロトム",
    135: "ジャラランガ",
    136: "ニョロトノ",
    137: "ルチャブル",
    138: "カラマネロ",
    139: "ウインディ",
    140: "ケケンカニ",
    141: "ワルビアル",
    142: "ヒスイバクフーン",
    143: "チリーン",
    144: "ドダイトス",
    145: "アリアドス",
    146: "デスバーン",
    147: "チャーレム",
    148: "グレイシア",
    149: "バンバドロ",
    150: "サンダース",
    151: "アマージョ",
    152: "ブロスター",
    153: "デンリュウ",
    154: "ハガネール",
    155: "ミカルゲ",
    156: "カイリキー",
    157: "ペロリーム",
    158: "デスカーン",
    159: "ガメノデス",
    160: "ムシャーナ",
    161: "ヘルガー",
    162: "クレッフィ",
    163: "ピカチュウ",
    164: "タブンネ",
    165: "フォレトス",
    166: "ロズレイド",
    167: "アーボック",
    168: "モルペコ",
    169: "クレベース",
    170: "キョジオーン",
    171: "エンブオー",
    172: "ドサイドン",
    173: "オーロット",
    174: "アブソル",
    175: "リーフィア",
    176: "ケンタロス:水",
    177: "ヌメルゴン",
    178: "ゴルーグ",
    179: "ゾロアーク",
    180: "カミツオロチ",
    181: "サダイジャ",
    182: "ライボルト",
    183: "ゴロンダ",
    184: "リキキリン",
    185: "ドクロッグ",
    186: "レパルダス",
    187: "バリコオル",
    188: "バクフーン",
    189: "マホイップ",
    190: "アマルルガ",
    191: "フラージェス",
    192: "ヒスイクレベース",
    193: "タイレーツ",
    194: "ジジーロン",
    195: "エモンガ",
    196: "マッギョ",
    197: "パンプジン(ギガだましゅ)",
    198: "ブースター",
    199: "ニャオニクス(オス)",
    200: "バクーダ",
}

TARGETS["2026-08-11"] = {}
TARGETS["2026-08-12"] = {}
TARGETS["2026-08-13"] = {
    200: "マツギヨ",
}
TARGETS["2026-08-15"] = {
    195: "ガチゴラス",
    200: "パンプジン(ギガだましゅ)",
}
TARGETS["2026-08-16"] = {}
TARGETS["2026-08-17"] = {}
TARGETS["2026-08-18"] = {}
TARGETS["2026-08-19"] = {
    200: "ツンベアー",
}

TARGETS["2026-08-20"] = {
    199: "ツンベアー",
}

TARGETS["2026-08-21"] = {
    199: "ツンベアー",
}

TARGETS["2026-08-22"] = {}

TARGETS["2026-08-23"] = {}

TARGETS["2026-08-24"] = {}

TARGETS["2026-08-25"] = {
    200: "バリコオル",
}

TARGETS["2026-08-26"] = {
    199: "タイレーツ",
}

TARGETS["2026-08-27"] = {
    163: "モルペコ",
    164: "フォレトス",
    165: "ピカチュウ",
    166: "カミツオロチ",
    167: "エンブオー",
    168: "アブソル",
    169: "オーロット",
    170: "ヌメルゴン",
    171: "ロズレイド",
    172: "ゴルーグ",
    173: "ゾロアーク",
    174: "ドサイドン",
    175: "ケンタロス:水",
    176: "クレベース",
    177: "ムシャーナ",
    178: "リキキリン",
    179: "リーフィア",
    180: "アーボック",
    181: "レパルダス",
    182: "サダイジャ",
    183: "ジジーロン",
    184: "タブンネ",
    185: "マホイップ",
    186: "トリデプス",
    187: "ゴロンダ",
    188: "アマルルガ",
    189: "ライボルト",
    190: "ガチゴラス",
    191: "ブースター",
    192: "ドクロッグ",
    193: "ニャオニクス(オス)",
    194: "エモンガ",
    195: "フラージェス",
    196: "パンプジン(ギガだましゅ)",
    197: "バクフーン",
    198: "バクーダ",
    199: "タイレーツ",
    200: "バリコオル",
}

TARGETS["2026-08-28"] = {
    190: "ガチゴラス",
    191: "ブースター",
    192: "ドクロッグ",
    193: "ニャオニクス(オス)",
    194: "エモンガ",
    195: "フラージェス",
    196: "バクフーン",
    197: "パンプジン(ギガだましゅ)",
    198: "バクーダ",
    199: "タイレーツ",
    200: "バリコオル",
}

TARGETS["2026-08-29"] = {
    200: "バリコオル",
}

TARGETS["2026-08-30"] = {
    200: "ツンベアー",
}

TARGETS["2026-08-31"] = {
    200: "バリコオル",
}

TARGETS["2026-09-01"] = {}

TARGETS["2026-09-02"] = {}

TARGETS["2026-09-03"] = {}

TARGETS["2026-09-04"] = {}

TARGETS["2026-09-05"] = {}

TARGETS["2026-09-06"] = {}

TARGETS["2026-09-18"] = {}

TARGETS["2026-09-19"] = {}

TARGETS["2026-09-20"] = {}

TARGETS["2026-09-21"] = {}

TARGETS["2026-09-22"] = {}

# タイプアイコンで目視確認して確定（アイコン照合は姿違いを基本種と取り違える）
TARGETS["2026-09-23"] = {
    56: "ヒスイダイケンキ",      # みず/あく（通常はみず単）
    117: "アローラペルシアン",   # あく（通常はノーマル）
    119: "ケンタロス:炎",        # かくとう/ほのお
    145: "ヒスイバクフーン",     # ほのお/ゴースト（通常はほのお単）
    156: "ヒスイジュナイパー",   # くさ/かくとう（通常はくさ/ひこう）
}

TARGETS["2026-09-24"] = {
    200: "トリデプス",   # No.411 いわ/はがね（アイコン照合がマフィティフと誤判定）
}

TARGETS["2026-09-25"] = {}

TARGETS["2026-09-26"] = {
    53: "ハラバリー",   # No.939（ゴリランダーと誤判定）
}

TARGETS["2026-09-27"] = {}

TARGETS["2026-09-28"] = {}

TARGETS["2026-09-29"] = {}

TARGETS["2026-09-30"] = {}

TARGETS["2026-10-01"] = {}

TARGETS["2026-10-02"] = {}

TARGETS["2026-10-03"] = {}

TARGETS["2026-10-04"] = {}

TARGETS["2026-10-05"] = {}

TARGETS["2026-10-06"] = {}

TARGETS["2026-10-07"] = {}

TARGETS["2026-10-07"] = {}

TARGETS["2026-10-08"] = {
    162: "エモンガ",      # No.587 でんき/ひこう
    178: "ヤナッキー",    # No.512 くさ
    181: "マッギョ",      # No.618 じめん/でんき（通常種・アイコン照合が未登録名を返した）
    193: "ペルシアン",    # No.53 ノーマル（通常種）
}

TARGETS["2026-10-09"] = {
    184: "バクフーン",   # No.157 ほのお単（通常種。153位のヒスイと誤判定された）
}

TARGETS["2026-10-10"] = {}

TARGETS["2026-10-11"] = {}

TARGETS["2026-10-28"] = {}
TARGETS["2026-10-29"] = {}
TARGETS["2026-10-31"] = {}
TARGETS["2026-11-01"] = {}
TARGETS["2026-11-02"] = {}
TARGETS["2026-11-03"] = {}
TARGETS["2026-12-26"] = {}
TARGETS["2026-12-27"] = {}
TARGETS["2026-12-28"] = {}
TARGETS["2026-12-29"] = {}
TARGETS["2026-12-30"] = {}
TARGETS["2026-12-31"] = {}
TARGETS["2027-01-01"] = {}
TARGETS["2027-01-02"] = {}








TARGETS["2026-12-25"] = {}

TARGETS["2026-12-24"] = {}

TARGETS["2026-12-23"] = {}

TARGETS["2026-12-22"] = {}

TARGETS["2026-12-21"] = {}

TARGETS["2026-12-20"] = {}

TARGETS["2026-12-19"] = {}

TARGETS["2026-12-18"] = {}

TARGETS["2026-12-16"] = {}

TARGETS["2026-12-15"] = {}

TARGETS["2026-12-14"] = {}

TARGETS["2026-12-13"] = {}

TARGETS["2026-12-12"] = {}

# 2026-12-02: M-9初日。新規ランクインが多くテンプレート（M-8のアイコン）が無いため誤マッチが多発。
# 下記はすべて move_00.png のヘッダー（順位・図鑑No.・種名）を目視確認したもの。
#   26位/50位 はどちらも No.658 ゲッコウガ。特性で判別（26位=きずなへんげ100%、50位=へんげんじざい82.5%）
#   41位/77位/89位 はどれも No.978 シャリタツ。スプライトの色で判別
#   （オレンジ=そった・ピンク=たれた・黄=のびた。PokeAPI の tatsugiri-curly/droopy/stretchy で確認。
#     2026-12-03 まで そった/たれた を逆に書いていた＝41位と77位が入れ替わっていたので是正した）
TARGETS["2026-12-11"] = {}

TARGETS["2026-12-10"] = {}

TARGETS["2026-12-09"] = {}

# 2026-12-03: 161-200位が新規ランクインで前日のテンプレートが無く誤マッチ。
#   move_00.png のヘッダー（順位・図鑑No.・種名）と特性を目視して確定した。
#   20位=きずなへんげ / 45位=へんげんじざい でゲッコウガ2形を判別。
#   50位(水/悪・きれあじ)=ヒスイダイケンキ / 196位(水単・シェルアーマー)=ダイケンキ。
#   183位は名前表示が「マツギヨ」に見えるが No.618・でんき/じめん でマッギョ。
# 20位(きずなへんげ100%)=ゲッコウガ(きずな) / 45位(へんげんじざい82.6%)=通常ゲッコウガ。
# 181位は No.336 どく単・すりぬけ96.9% でハブネーク（バチンウニ score=0.649 の誤マッチ）。
TARGETS["2026-12-08"] = {}

TARGETS["2026-12-07"] = {}

# 2026-12-06: ゲッコウガ2形は resolve_ability_forms が特性パネルの1行目で自動判別する
# （この日まで毎日 重複で止まり、手でオーバーライドを書いていた）。
TARGETS["2026-12-06"] = {}

# 2026-12-05: 21位(きずなへんげ)=ゲッコウガ(きずな) / 50位(へんげんじざい・げきりゅう)=通常ゲッコウガ。
#   ランキングのみの日は特性パネルを撮らないが、技パネルの画面左に特性欄が写るのでそこで判別した。
TARGETS["2026-12-05"] = {
    50: "ゲッコウガ",
}

TARGETS["2026-12-04"] = {
    45: "ゲッコウガ",
    181: "ハブネーク",
}
TARGETS["2026-12-03"] = {
    45: "ゲッコウガ",
    140: "フリージオ",
    158: "カクレオン",
    183: "マッギョ",
    196: "ダイケンキ",
    198: "ブーピッグ",
}
TARGETS["2026-12-02"] = {
    3: "ヒードラン",
    5: "ラティオス",
    11: "ヘイラッシャ",
    18: "レジエレキ",
    21: "ラティアス",
    26: "ゲッコウガ(きずな)",
    41: "シャリタツ(たれた)",
    43: "ザングース",
    49: "ポリゴンZ",
    50: "ゲッコウガ",
    56: "レジドラゴ",
    70: "レジロック",
    73: "テラキオン",
    77: "シャリタツ(そった)",
    79: "レジアイス",
    86: "コバルオン",
    89: "シャリタツ(のびた)",
    100: "レジギガス",
    103: "レジスチル",
    127: "カラミンゴ",
    128: "フライゴン",
    130: "タギングル",
    154: "ビリジオン",
}
TARGETS["2026-12-01"] = {}
TARGETS["2026-11-29"] = {}
TARGETS["2026-11-28"] = {}
TARGETS["2026-11-27"] = {}
TARGETS["2026-11-26"] = {}
TARGETS["2026-11-25"] = {}
TARGETS["2026-11-24"] = {}
TARGETS["2026-11-23"] = {}
TARGETS["2026-11-22"] = {}
TARGETS["2026-11-21"] = {}
TARGETS["2026-11-20"] = {}
TARGETS["2026-11-19"] = {}
TARGETS["2026-11-18"] = {}
TARGETS["2026-11-17"] = {}
TARGETS["2026-11-16"] = {}

TARGETS["2026-11-15"] = {
    # 画像のヘッダで確認。No.479 でんき/ひこう・特性ふゆう・エアスラッシュ94.2% ＝ スピンロトム
    # （フロストロトムは でんき/こおり）。直近の登場が 2026-08-06 でテンプレートに無く誤マッチ
    200: "スピンロトム",
}
TARGETS["2026-11-14"] = {}
TARGETS["2026-11-13"] = {}
TARGETS["2026-11-12"] = {}
TARGETS["2026-11-11"] = {}
TARGETS["2026-11-10"] = {}
TARGETS["2026-11-09"] = {}

TARGETS["2026-11-08"] = {
    # 画像のヘッダで確認。M-8 のテンプレートに無い種（直近は M-4）のため誤マッチ
    197: "ハリーセン",  # No.211 みず/どく・いかく/すいすい（キラフロル 0.715 と誤マッチ・17位の本物と重複）
}

TARGETS["2026-11-07"] = {}
TARGETS["2026-11-06"] = {}

TARGETS["2026-11-05"] = {
    # 画像のヘッダで確認（161位以降は前日の M-8 160件にテンプレートが無く誤マッチする）
    153: "デデンネ",     # No.702（バチンウニ 0.606 と誤マッチ・152位の本物と重複）
    162: "ジュナイパー",  # No.724 くさ/ゴースト（ヒスイ種はくさ/かくとう）
    186: "フレフワン",    # No.683（モルペコ 0.641 と誤マッチ）
    194: "タルップル",    # No.842（ドドゲザン 0.656 と誤マッチ・31位の本物と重複）
}

TARGETS["2026-11-04"] = {
    # M-8 初日。同シーズンの前日が無く icon_cache だけで組むため誤マッチが出る。画像のヘッダで確認
    123: "バクーダ",    # No.323（ドサイドン 0.658 と誤マッチ・110位の本物と重複）
    132: "バオッキー",   # No.514（ミカルゲ 0.628 と誤マッチ）
    150: "マッギョ",    # No.618 じめん/でんき（ガラルマッギョではない）
    153: "トリミアン",   # No.676（モルペコ 0.642 と誤マッチ・159位の本物と重複）
}

TARGETS["2026-10-27"] = {}

TARGETS["2026-10-26"] = {}

TARGETS["2026-10-25"] = {}

TARGETS["2026-10-24"] = {}

TARGETS["2026-10-23"] = {}

TARGETS["2026-10-22"] = {}

TARGETS["2026-10-20"] = {}

TARGETS["2026-10-19"] = {}

TARGETS["2026-10-18"] = {}

TARGETS["2026-10-17"] = {}

TARGETS["2026-10-16"] = {}

TARGETS["2026-10-15"] = {}

TARGETS["2026-10-14"] = {}

TARGETS["2026-10-13"] = {}

TARGETS["2026-10-12"] = {
    # 画像のヘッダーを目視確認（_c_move_00.png）
    194: "ガラルマッギョ",  # No.618 じめん/はがね・トラバサミ80.4%（191位の原種はじめん/でんき・10まんボルト72.1%）
    197: "ゴルーグ",        # No.623 じめん/ゴースト・ポルターガイスト79.2%（ヒスイウインディ score=0.627 の誤判定）
}

if __name__ == "__main__":
    main()
