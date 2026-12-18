"""
ポケモンチャンピオンズ 使用率ランキング クローラー（全件）
・詳細→バックでリストはn+1位が最下段になる（n>=4）
・n<=3はトップ(1-5位)に戻る
・slot_for_rank()でスクロール不要のナビゲーション

【止まる原因と対策】
- adbサイレント失敗: stderr をログに出力
- screencap空ファイル: サイズ検証＋リトライ
- どこで止まったか不明: タイムスタンプ＋経過秒ログ
- last_rank.txt に最後に完了したrankを保存する（進捗の記録用。**再開には使えない**:
  リストの位置は「詳細から BACK した回数」で進むので、途中の順位から始めても一覧は先頭のままで別の種を撮る。
  中断したら一覧の先頭に戻して最初からやり直す）
"""

import subprocess
import time
import os
import hashlib
import sys
from datetime import date
from PIL import Image

# OUT_DIR: シーズン切替日など同じ日に2回撮る時に既存分を上書きしないための退避先
OUTPUT_DIR    = os.environ.get(
    "OUT_DIR", f"/Users/shigeki/work/pokenavi/crawl_data/champ_crawl_{date.today().isoformat()}")
TOTAL_POKEMON = 200

LIST_X        = 1600
LIST_ENTRY_Y  = [350, 482, 614, 746, 878]

PANEL_X       = 1200
PANEL_BOT     = 720
ARROW_RIGHT   = (2330, 540)
ARROW_LEFT    = (70, 540)
BACK_BTN      = (308, 49)

PANELS = ["move", "item", "partner", "nature", "ev", "ability"]
# ランキングだけ要る日は撮るパネルを絞れる（PANELS=move）。順位の判定は move_00.png の
# ヘッダーのアイコンだけを使う（insert_ranking_from_icons.py）ので、残り5枚は詳細 OCR 専用。
# 6枚すべて撮ると1体あたり12ページぶんのスクロールになり、200体で約3時間かかる
if os.environ.get("PANELS"):
    _want = [p.strip() for p in os.environ["PANELS"].split(",") if p.strip()]
    _bad = [p for p in _want if p not in PANELS]
    if _bad:
        raise SystemExit(f"PANELS に知らないパネル {_bad}（指定できるのは {PANELS}）")
    PANELS = [p for p in PANELS if p in _want]   # 画面の並び順は変えない
PANEL_MAX_SCROLL = {"move": 1, "item": 1, "partner": 1, "nature": 1, "ev": 8, "ability": 0}
if os.environ.get("PANEL_SCROLL"):   # 例: PANEL_SCROLL=move=0（ランキングだけ要る日）
    for _kv in os.environ["PANEL_SCROLL"].split(","):
        _k, _v = _kv.split("=")
        if _k.strip() not in PANEL_MAX_SCROLL:
            raise SystemExit(f"PANEL_SCROLL に知らないパネル {_k}")
        PANEL_MAX_SCROLL[_k.strip()] = int(_v)

PROGRESS_FILE = f"{OUTPUT_DIR}/last_rank.txt"


def log(msg):
    ts = time.strftime("%H:%M:%S")
    print(f"[{ts}] {msg}", flush=True)


def adb(cmd, check=False):
    result = subprocess.run(f"adb {cmd}", shell=True, capture_output=True, text=True)
    if result.returncode != 0 and check:
        log(f"⚠️ adb失敗: adb {cmd}")
        log(f"   stderr: {result.stderr.strip()}")
    return result


def check_adb():
    result = adb("devices")
    lines = [l for l in result.stdout.strip().splitlines() if "device" in l and "List" not in l]
    if not lines:
        log("❌ ADB接続なし。デバイスを確認してください。")
        sys.exit(1)
    log(f"ADB接続OK: {lines[0].split()[0]}")


def tap(x, y, wait=1.0):
    adb(f"shell input tap {x} {y}", check=True)
    time.sleep(wait)


def swipe(x1, y1, x2, y2, dur=800, wait=1.0):
    adb(f"shell input swipe {x1} {y1} {x2} {y2} {dur}", check=True)
    time.sleep(wait)


def screenshot(path, retries=3):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    for attempt in range(retries):
        subprocess.run(f"adb exec-out screencap -p > {path}", shell=True)
        size = os.path.getsize(path) if os.path.exists(path) else 0
        if size > 50_000:
            return True
        log(f"⚠️ screencap異常({size}bytes, attempt {attempt+1}/{retries}): {os.path.basename(path)}")
        time.sleep(1.5)
    log(f"❌ screencap失敗(3回リトライ後): {path}")
    return False


def img_hash(path):
    img = Image.open(path).crop((900, 200, 1600, 900))
    return hashlib.md5(img.tobytes()).hexdigest()


def scroll_to_top():
    # リスト件数が増えると戻り切らず、途中の順位から始まって全体がずれる
    # （2026-09-16に262件へ増えて発生。8回→40回でも262位から94位までしか
    #  戻れなかった）。末尾からでも確実に先頭へ戻る回数にする。
    for _ in range(140):
        swipe(LIST_X, 400, LIST_X, 800, 600, wait=0.25)
    time.sleep(1.0)


def slot_for_rank(rank):
    return rank - 1 if rank <= 4 else 4


def capture_panel(save_dir, panel):
    max_s = PANEL_MAX_SCROLL.get(panel, 1)
    hashes = []
    for page in range(max_s + 1):
        path = f"{save_dir}/{panel}_{page:02d}.png"
        time.sleep(0.8)
        ok = screenshot(path)
        if not ok:
            break
        h = img_hash(path)
        if h in hashes:
            os.remove(path)
            break
        hashes.append(h)
        if page < max_s:
            if panel == "ev":
                swipe(PANEL_X, PANEL_BOT, PANEL_X, PANEL_BOT - 320, 800, wait=0.8)
            else:
                swipe(PANEL_X, PANEL_BOT, PANEL_X, PANEL_BOT - 400, 400, wait=0.5)
    return len(hashes)


BOX_RANK = (690, 20, 1010, 95)   # 詳細ヘッダーの「N位」表示（verify_crawl_order.py と同じ領域）


def _rank_mask(path):
    """順位表示を二値化して返す。画面遷移中のコマは全体が暗くなるため輝度差では比較できない。"""
    import cv2
    import numpy as np
    g = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
    if g is None:
        return None
    x1, y1, x2, y2 = BOX_RANK
    if g.shape[1] < x2 or g.shape[0] < y2:
        return None
    sub = g[y1:y2, x1:x2]
    return (sub < sub.mean() - 20).astype(np.uint8)


def same_rank_shown(path_a, path_b):
    """2枚が同じ順位を表示しているか。実測 同一0.98 / 別表示0.60〜0.73。"""
    a, b = _rank_mask(path_a), _rank_mask(path_b)
    if a is None or b is None:
        return False
    return (a & b).sum() / max((a | b).sum(), 1) >= 0.93


PKG = "jp.pokemon.pokemonchampions"
LAUNCH_REF_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "launch_refs")
MATCH_MIN = 0.80
# 画面オフからランキング画面まで。座標直打ちだと項目が1行増えた日に全部空振りする
# （2026-12-11 にバトルメニューへ「オンライン大会」が入り、起動シーケンスが丸ごと失敗した）。
# 押したいラベルを画面から探して、見つかった位置を押す。
# (参照画像, 探す範囲(x1,y1,x2,y2), 押した後の待ち秒)。範囲は同じ文字が別の場所にもある時の
# 取り違え防止（「ランクバトル」はバトルメニューにもバトルデータ画面にもある）。
LAUNCH_STEPS = [
    ("title_start",     (880, 740, 1520, 1030), 35),
    ("home_battle",     (1230, 160, 1750, 440), 8),
    ("menu_battledata", (1150, 140, 2150, 1060), 8),
    ("bd_rankbattle",   (250, 140, 1200, 1060), 8),
    ("rank_pokemontab", (1680, 90, 2080, 240), 8),
]
# 起動時に割り込む全画面ダイアログ（お知らせ・大会の告知）。「閉じる」を見つけたら閉じる。
# ボタンの地色と大きさがダイアログごとに違い、1枚のテンプレートでは拾えない
# （2026-12-18 のグローバルチャレンジ告知は お知らせ版 と 0.69 しか一致しなかった）。
# 新しい意匠が出たら、止まったときのプローブから「閉じる」ボタンを切り出してここへ足す。
# 「大会へ」のような隣のボタンを押さないよう、ボタン1つに収まる範囲で切ること
DIALOG_CLOSE_REFS = ["dialog_close", "dialog_close_gc"]


def find_ref(screen_path, ref_name, region=None, ref_dir=None):
    """参照画像が画面のどこにあるか。(score, cx, cy) を返す。見つからなければ score が低い値"""
    import cv2
    ref = cv2.imread(os.path.join(ref_dir or LAUNCH_REF_DIR, f"{ref_name}.png"))
    cur = cv2.imread(screen_path)
    if ref is None:
        log(f"❌ 参照画像が無い: {ref_name}.png")
        sys.exit(1)
    if cur is None:
        return (0.0, 0, 0)
    ox = oy = 0
    if region:
        x1, y1, x2, y2 = region
        x1, y1 = max(x1, 0), max(y1, 0)
        x2, y2 = min(x2, cur.shape[1]), min(y2, cur.shape[0])
        if x2 - x1 < ref.shape[1] or y2 - y1 < ref.shape[0]:
            return (0.0, 0, 0)
        cur, ox, oy = cur[y1:y2, x1:x2], x1, y1
    if cur.shape[0] < ref.shape[0] or cur.shape[1] < ref.shape[1]:
        return (0.0, 0, 0)
    res = cv2.matchTemplate(cur, ref, cv2.TM_CCOEFF_NORMED)
    _, score, _, loc = cv2.minMaxLoc(res)
    return (float(score), ox + loc[0] + ref.shape[1] // 2, oy + loc[1] + ref.shape[0] // 2)


def wait_and_tap(ref_name, region, wait_after, timeout=60):
    """ラベルが出るまで待ってから、その位置を押す。
    割り込みダイアログが被っている間は閉じて待ち続ける（アプリ更新直後はロードが長い）"""
    probe = f"{OUTPUT_DIR}/_probe_{ref_name}.png"
    deadline = time.time() + timeout
    closed = 0
    while True:
        if screenshot(probe, retries=1):
            score, cx, cy = find_ref(probe, ref_name, region)
            if score >= MATCH_MIN:
                tap(cx, cy, wait=wait_after)
                return
            d_score, dx, dy = max(
                (find_ref(probe, r) for r in DIALOG_CLOSE_REFS), key=lambda t: t[0])
            if d_score >= MATCH_MIN and closed < 4:
                closed += 1
                log(f"起動シーケンス: 割り込みダイアログを閉じる（{closed}回目）")
                tap(dx, dy, wait=6)
                continue
        if time.time() >= deadline:
            log(f"❌ 起動シーケンス: 『{ref_name}』が {timeout}秒 待っても画面に出ない（一致率={score:.3f}）")
            log(f"   {probe} を確認する。項目が増減して文字の見た目が変わったなら launch_refs/{ref_name}.png を撮り直す")
            sys.exit(1)
        time.sleep(2)


def launch_to_ranking():
    """画面オフの状態からランキング画面（1位が見えている）まで運ぶ。LAUNCH=1 で実行する"""
    log("起動シーケンス: 画面オン")
    adb("shell input keyevent KEYCODE_WAKEUP", check=True)
    time.sleep(2)
    log("起動シーケンス: 前日のアプリを終了")
    adb(f"shell am force-stop {PKG}", check=True)
    time.sleep(2)
    log("起動シーケンス: アプリ起動")
    adb(f"shell monkey -p {PKG} -c android.intent.category.LAUNCHER 1")
    time.sleep(20)
    for ref_name, region, wait_after in LAUNCH_STEPS:
        log(f"起動シーケンス: {ref_name}")
        wait_and_tap(ref_name, region, wait_after)
    log("起動シーケンス: 完了（ランキング画面のはず。この後の先頭確認で検証する）")


def crawl_detail(rank):
    save_dir = f"{OUTPUT_DIR}/detail/{rank:03d}"
    os.makedirs(save_dir, exist_ok=True)
    counts = {}
    # 画面遷移が間に合わないと前の順位をもう一度撮り、以降が全部1つずれて最後が欠落する
    # （2026-09-21に141位と129位で連続発生し、2回とも200件を捨てた）。
    # 1枚目を撮った時点で直前のランクと見比べ、同じならタップし直して撮り直す。
    prev = f"{OUTPUT_DIR}/detail/{rank - 1:03d}/{PANELS[0]}_00.png"
    for attempt in range(4):
        first = f"{save_dir}/{PANELS[0]}_00.png"
        time.sleep(0.8)
        if not screenshot(first):
            continue
        if rank == 1 or not os.path.exists(prev) or not same_rank_shown(first, prev):
            break
        log(f"[{rank:3d}位] 直前と同じ画面 → 撮り直し {attempt + 1}/4")
        tap(*BACK_BTN, wait=2.5)
        tap(LIST_X, LIST_ENTRY_Y[slot_for_rank(rank)], wait=2.5)
    else:
        # 4回とも直前と同じ＝ランキング一覧から離れている（お知らせ・大会告知などが割り込んだ）。
        # 以前はそのまま保存して次へ進んでいたため、別画面を撮り続けたまま気づけなかった
        # （2026-10-14 に 147〜156位の10件が大会告知とスカウト画面になった）。ここで止める。
        log(f"❌ [{rank:3d}位] 4回撮り直しても直前と同じ画面のまま。アプリがランキング一覧から離れている")
        log(f"   {save_dir}/{PANELS[0]}_00.png を確認し、ランキング一覧（1位が見える状態）に戻してから最初からやり直す")
        sys.exit(1)
    for i, panel in enumerate(PANELS):
        n = capture_panel(save_dir, panel)
        counts[panel] = n
        if i < len(PANELS) - 1:
            tap(*ARROW_RIGHT, wait=1.0)
    return counts


def save_progress(rank):
    with open(PROGRESS_FILE, "w") as f:
        f.write(str(rank))


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    log(f"保存先: {OUTPUT_DIR}")
    check_adb()

    if os.environ.get("LAUNCH") == "1":
        launch_to_ranking()

    # アプリの起動からランキング画面まで辿ってきたときは必ず1位が見えているので、
    # 140回スワイプして先頭へ戻す必要がない（実測 2分17秒。SKIP_TOP=1 で省く）。
    # 手でランキング画面を開いて単体で動かすときは、どこまでスクロールしているか分からないので既定どおり戻す
    if os.environ.get("SKIP_TOP") == "1":
        log("先頭へのスクロールを省く（SKIP_TOP=1。1位が見えている前提）")
    else:
        scroll_to_top()
        time.sleep(1)

    # 先頭に戻れているか確認する。戻れていないと全体が別の順位から始まり、
    # 200件すべてが使えなくなる（2026-09-16に発生）。
    # 判定はリスト一覧の1行目に出る順位数字で行う（詳細画面のヘッダーではない）。
    ref_path = os.path.join(os.path.dirname(__file__), "list_top_reference.png")
    probe = f"{OUTPUT_DIR}/_probe_top.png"
    if os.path.exists(ref_path) and screenshot(probe):
        import cv2, numpy as np
        BOX = (1240, 290, 1330, 380)   # 一覧1行目の順位数字

        def _mask(path):
            g = cv2.imread(path, cv2.IMREAD_GRAYSCALE)
            x1, y1, x2, y2 = BOX
            sub = g[y1:y2, x1:x2]
            return (sub < sub.mean() - 20).astype(np.uint8)

        ref, cur = _mask(ref_path), _mask(probe)
        iou = (ref & cur).sum() / max((ref | cur).sum(), 1)
        if iou < 0.85:
            log(f"❌ 先頭に戻れていない（1位との一致率={iou:.3f}）: {probe} を確認")
            log("   リスト件数が増えたら scroll_to_top() の回数を増やすこと")
            sys.exit(1)
        log(f"先頭確認OK（1位との一致率={iou:.3f}）")

    for rank in range(1, TOTAL_POKEMON + 1):
        slot = slot_for_rank(rank)
        t0 = time.time()
        log(f"[{rank:3d}位] slot={slot} 開始")
        tap(LIST_X, LIST_ENTRY_Y[slot], wait=2.0)

        counts = crawl_detail(rank)
        elapsed = time.time() - t0
        log(f"[{rank:3d}位] 完了 {elapsed:.0f}s {counts}")

        save_progress(rank)
        tap(*BACK_BTN, wait=2.0)

    log(f"完了: {TOTAL_POKEMON}件")
    # 画面オフから起動したときは元に戻す（LAUNCH=1 のときだけ。手でランキング画面を開いて
    # 実行したときは画面を使っている最中かもしれないので消さない）。
    # 異常終了（sys.exit）の経路はここを通らないので、止まった画面はそのまま残る
    if os.environ.get("LAUNCH") == "1":
        log("画面オフ")
        adb("shell input keyevent KEYCODE_SLEEP", check=True)


if __name__ == "__main__":
    main()
