#!/usr/bin/env python3
"""起動シーケンスの回帰テスト。

座標直打ちだった頃は、メニュー項目が1行増えた日に全ステップが空振りした
（2026-12-11「オンライン大会」追加）。ラベルを画面から探して押す方式が、
位置がずれても見つけられること・別画面の同じ文字を拾わないことを固定する。
"""
import sys
from pathlib import Path

import cv2
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import crawl_champions as cc

PASS = FAIL = 0


def check(desc, cond, detail=""):
    global PASS, FAIL
    if cond:
        PASS += 1
    else:
        FAIL += 1
        print(f"  ✗ FAIL: {desc}" + (f" → {detail}" if detail else ""))


def screen_with(ref_name, x, y, out):
    """2400x1080 の画面に参照画像を指定位置へ貼った合成スクショを作る"""
    ref = cv2.imread(str(ROOT / "launch_refs" / f"{ref_name}.png"))
    canvas = np.full((1080, 2400, 3), 40, dtype=np.uint8)
    h, w = ref.shape[:2]
    canvas[y:y + h, x:x + w] = ref
    cv2.imwrite(str(out), canvas)
    return (x + w // 2, y + h // 2)


def main():
    tmp = Path("/tmp/_test_crawl_launch")
    tmp.mkdir(exist_ok=True)

    for ref_name, region, _wait in cc.LAUNCH_STEPS:
        path = ROOT / "launch_refs" / f"{ref_name}.png"
        check(f"{ref_name}: 参照画像がある", path.exists())

    # 項目が増えてラベルが下へずれても、ずれた先で見つかる
    shot = tmp / "shifted.png"
    cx, cy = screen_with("menu_battledata", 1300, 700, shot)
    score, fx, fy = cc.find_ref(str(shot), "menu_battledata", (1150, 140, 2150, 1060))
    check("ずれた位置のラベルを見つける", score >= cc.MATCH_MIN, f"score={score:.3f}")
    check("見つけた位置がラベルの中心", abs(fx - cx) <= 3 and abs(fy - cy) <= 3, f"{(fx, fy)} != {(cx, cy)}")

    # 探す範囲の外にあるものは拾わない（バトルメニューの「ランクバトル」を
    # バトルデータ画面のつもりで押すと、ランクバトル画面へ行けないまま進んでしまう）
    shot2 = tmp / "outside.png"
    screen_with("bd_rankbattle", 1300, 240, shot2)
    score2, _, _ = cc.find_ref(str(shot2), "bd_rankbattle", (250, 140, 1200, 1060))
    check("範囲外のラベルは拾わない", score2 < cc.MATCH_MIN, f"score={score2:.3f}")

    # ラベルが無い画面では押さない（出るまで待つ側へ倒す）
    blank = tmp / "blank.png"
    cv2.imwrite(str(blank), np.full((1080, 2400, 3), 40, dtype=np.uint8))
    score3, _, _ = cc.find_ref(str(blank), "home_battle", (1230, 160, 1750, 440))
    check("ラベルが無ければ見つけない", score3 < cc.MATCH_MIN, f"score={score3:.3f}")

    # 割り込みダイアログは画面のどこにあっても閉じられる。ボタンの意匠はダイアログごとに違い、
    # 1枚のテンプレートでは拾えない（2026-12-18 のグローバルチャレンジ告知で起動が止まった）ので、
    # 登録済みの意匠はすべて「どれか1つが当たれば閉じられる」ことを固定する
    check("閉じるの参照画像が2種類以上ある", len(cc.DIALOG_CLOSE_REFS) >= 2, f"{cc.DIALOG_CLOSE_REFS}")
    for ref_name in cc.DIALOG_CLOSE_REFS:
        dlg = tmp / f"dialog_{ref_name}.png"
        dcx, dcy = screen_with(ref_name, 600, 820, dlg)
        score4, dx, dy = max((cc.find_ref(str(dlg), r) for r in cc.DIALOG_CLOSE_REFS),
                             key=lambda t: t[0])
        check(f"{ref_name}: 割り込みダイアログの閉じるを見つける",
              score4 >= cc.MATCH_MIN, f"score={score4:.3f}")
        check(f"{ref_name}: 閉じるの位置が正しい",
              abs(dx - dcx) <= 3 and abs(dy - dcy) <= 3, f"{(dx, dy)} != {(dcx, dcy)}")

    print(f"PASS={PASS} FAIL={FAIL}")
    return 1 if FAIL else 0


if __name__ == "__main__":
    sys.exit(main())
