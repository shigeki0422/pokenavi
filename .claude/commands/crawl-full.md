# クロール詳細版

ポケモンチャンピオンズの全データを取得してDBに保存・ローカル反映する。
ランキングに加えて同居率（画像マッチング）＋技/持ち物/特性/性格/EV（OCR）を取得する。

**デバイス（Champions起動・ランキング画面）をUSB接続した状態で実行すること。**

## 手順

### 1. デバイス接続確認
```bash
adb devices
```
→ deviceが1件以上あることを確認。なければ中断。

### 2. ADBキャプチャ（簡易版と共通）
```bash
cd /Users/shigeki/work/pokenavi && LAUNCH=1 SKIP_TOP=1 python3 scripts/crawl_champions.py
```
200位まで自動撮影（6パネル・1体52秒・**約3時間**）。完了まで待機。
`PANELS` は付けない（付けると技のパネルしか撮らない＝簡易版になる）。
`LAUNCH=1` で画面オフから起動し、終わったら画面を消す。詳細は `/crawl-simple` の手順2。

### 3. クロップ（簡易版と共通）
```bash
python3 scripts/crop_panels.py crawl_data/champ_crawl_$(date +%Y-%m-%d)
```

### 4. ランキング取り込み（簡易版と同じ手順4〜5を実施）
`scripts/insert_ranking_from_icons.py` の日付を更新してから：
```bash
python3 scripts/insert_ranking_from_icons.py
```

### 5. 画像の縮小 → OCR
```bash
python3 scripts/shrink_panels.py crawl_data/champ_crawl_$(date +%Y-%m-%d)
```
`_c_*.png` から `_s_*.png`（ヘッダー除去＋0.6倍）を作る。**これを飛ばすとOCRのコストが3倍近くになる**
（1ランク 4.3MB → 1.7MB。2026-10-24 実測）。

そのうえで `scripts/ocr_prompt_template.txt` の `{DATE}` `{OUT_DIR}` `{RANKS}` を置換し、
**Agent ツールで11〜13体に分けて並列実行**する（haiku・1体あたり16〜24ランク）。
出力は `{OUT_DIR}/{rank3桁}.json`。

- `scripts/ocr_workflow_template.js`（Workflow で200件並列）は**古いので使わない**。
  `CRAWL_DIR` が `/tmp/champ_crawl_*` のままで実体（`crawl_data/`）と違い、縮小前の `_c_` を読む作りになっている
- 1ランクに1エージェントを割り当てると起動のオーバーヘッドが大きい。16ランクずつまとめる

### 6. 同居ポケモン（パートナー）の画像マッチング → DB投入
OCRワークフローが返した `partners` リストのアイコン画像（`_c_partner_*.png`）に対して
`insert_detail_from_journal.py` 内の `resolve_partner_form()` がコサイン類似度マッチングを行い
フォーム識別（キュウコン/アローラキュウコン、ロトム系等）付きで `pokemon_partners` テーブルに投入する。
技/持ち物/特性/性格/EVも同じスクリプトで一括投入される。

```bash
python3 scripts/insert_detail_from_journal.py
```
- `⚠ パートナー不一致` が出た場合はアイコン画像を確認して `OCR_POKEMON` に補正を追記
- EVが32超・無効性格名はスキップログで確認
- 性格は VALID_NATURES ゲートで自動フィルタ（25種以外はDB投入されない）

### 7. ページ再生成
```bash
python3 scripts/generate_pokemon_pages.py
python3 scripts/inject_faq_frontmatter.py
python3 scripts/gen_builder_data.py   # パーティ工房のデータ(選択できるポケモン/型/仮想敵)を最新シーズンで再生成。scripts/builder_targets.json と提案キャッシュの一覧の記号(scripts/suggest_cache.json、_refresh_panel.py MATCHUP_ONLY=1)も続けて作り直す
python3 scripts/gen_learnset_data.py  # ポケモン情報ページ「覚える技」用データ(gen_builder_data.py の後に実行)
```

- `gen_builder_data.py` を流したら、`public/builder-data/`・`scripts/builder_targets.json`・`scripts/suggest_cache.json` を**必ず一緒にコミット**する（2026-10-16〜19 は targets.json だけコミットされ、簡単構築の一覧の記号が古い相手のまま残った。test_all 46 が検出する）。コミット前に `cd scripts && PYTHONHASHSEED=0 venv/bin/python tests/test_all.py`（約3分）で 46（一覧の相手・記号の鮮度）を含む全件パスを確認し、コミット後に `git status --short public/builder-data scripts/builder_targets.json scripts/suggest_cache.json` が空であることを確認。suggest_cache.json が変わったら Cloud Run（pokenavi-suggest）の再デプロイが要るのでユーザーに伝える

### 7-2. 想定型・1v1の型の週次更新（詳細データを入れたこの手順では必ず実行）
```bash
scripts/venv/bin/python scripts/update_type_pool.py
```
- 新しい詳細データで型プール→系統表→想定型（src/data/archetypes.json）と1v1の代表型・仮想敵（public/builder-data）を同じ版から作り直す。エラーなら止まるので直してから再実行
- 出力の `report.md`（パスは実行ログの最後）を読み、警告（前回比の大きな変化・「生成側の疑い」・使用率との差）をユーザーに要約して見せる。詳しい読み方は `.claude/commands/weekly-pool-update.md`
- コミット時は `src/data/archetypes.json`・`public/builder-data/`・`scripts/pool_versions.json`・`scripts/builder_targets.json`・`scripts/suggest_cache.json` も含める。含め忘れの確認は `cmp scripts/builder_targets.json public/builder-data/targets.json` と、コミット後に `git status --short public/builder-data scripts/builder_targets.json scripts/suggest_cache.json` が空であること
- DB を更新すると手元の `scripts/_rust_engine/datapack.json`（git 管理外・Cloud Run に載る）も古くなり、Rust 経路が無効になる。Cloud Run を再デプロイする前に `cd scripts && venv/bin/python _rust_engine/datapack_export.py` → `./_rust_engine/run_gates.sh all`（R2 の乖離は `IN='_rust_engine/cases/turn_*.jsonl' venv/bin/python _rust_engine/gen_r2_cases.py` で採り直して再実行）

### 8. ローカル確認
```bash
npm run dev
```
→ http://localhost:4321 でランキング・詳細データが正しく反映されているか確認してもらい「パブリッシュ」を待つ。
デプロイはユーザーが `git push origin main` で実施。

## 新シーズン初日の確認項目（2026-12-02 M-9 で全部踏んだ）

シーズンが替わった直後は下記を順に確認する。どれも「手順どおり流すと途中で止まる」類で、原因が分かれば数分で済む。

1. **シーズン名を更新する**: `insert_ranking_from_icons.py` と `insert_detail_from_journal.py` の `SEASON`。アプリのランキング画面（左上「シーズンM-9」）で実物を確認してから変える
2. **一覧が200位まで無いことがある**: 初日は母数が少なく、M-9 は160位で終わっていた。クローラは200件固定なので存在しない順位で「4回撮り直しても直前と同じ画面」と言って止まる。端末で一覧の最後までスクロールして実際の件数を確かめ、`MAX_RANK=<実数>` を両方の投入スクリプトに渡す
3. **起動時に告知ダイアログが出る／メニューの項目が増減する**: 起動シーケンスは押したいラベルを画面から探して押すので、項目が1行増えても追従し、「閉じる」のあるダイアログは自動で閉じる（最大4枚）。`❌ 起動シーケンス: 『<名前>』が…出ない` で止まったときだけ手が要る。`crawl_data/<日付>/_probe_<名前>.png` を見て、ラベルの見た目自体が変わっていたら `scripts/launch_refs/<名前>.png` を撮り直す。閉じるボタンの無い画面が割り込んだのなら、手で閉じてランキング画面まで進め、`LAUNCH` を外して実行する
4. **アイコンマッチングが大量に重複する**: 新規ランクインはテンプレート（前日のアイコン）が無いので既存種に誤マッチする。`move_00.png` のヘッダー（順位・図鑑No.・種名）を目視して `TARGETS[日付]` に入れる。ヘッダーを横に並べた画像を作ると数十件でも一度に読める
5. **新しいフォームはマスターに無い**: 同じ図鑑番号で複数エントリが出たらフォーム違い（M-9 はシャリタツ3形・ゲッコウガ2形）。種族値・覚える技・特性を複製して追加する。**ユーザーに命名を確認してから入れる**
6. **新しい技がマスターに無い**: 新規ランクインの固有技は `move_master`・`pokemon_learnsets` に無く GATE_NAME で止まる。PokeAPI から和名を照合して取る（英語名を推測で入れない）
7. **スプライト画像が無い**: `public/images/pokemon/pokemon-<図鑑4桁>-<フォーム2桁>.webp` が無い種は `species.json` から落ち、**想定型も作られない**（型プールの警告「ランキングにあるが想定型が無い」）。pokedb の `assets/pokemon/icons_128/` から取る
8. **メガ石を持つ新フォーム**: `pokemon_mega_stats` は `mega_name_jp` が一意なのでフォームごとに行を置けない。`_gen_type_pool.py` は図鑑番号で広げて引くようにしてある（2026-12-03）。ここが切れると「他種のメガ石」扱いで**その種の型が1つも作れない**
9. **datapack に新シーズンが入らない**: `datapack_export.py` の `SEASONS` は固定の一覧だった（M-8 まで）。
   入っていないと Python が新シーズンの型プールで動いているのに Rust 側がそのシーズンを知らず、
   **信念パリティが 0/40 になる**（2026-12-03 に遭遇。実装の不一致ではない）。DB の `pokemon_moves` の
   シーズンから自動で決めるよう直したので通常は不要だが、`usage_keys` の件数が増えているかで確認できる
10. **情報ページが生成されない**: `generate_pokemon_pages.py` の対象は DB ではなく手書きの
    `POKEMON_DATA` / `TARGET_POKEMON_ALL`。新規ランクイン種を足さないと**黙ってページが作られず本番が404になる**
    （「完了: N件」は対象リストの件数なので、実ファイル数と食い違っていても気づきにくい）。
    確認は `ls src/content/pokemon | wc -l` と、DB のランキングに居て `POKEMON_DATA` に無い種の差分。
    ファイル名・図鑑番号・アイコンID・タイプ・種族値はすべて DB から引ける（2026-12-03 は22種を追加）
11. **サンプルが少なく規則を満たせない種**: 初日は1件しかデータが無い種がある（M-9 のルチャブルは エレキシード100% で「型が全部シード」エラー）。`update_type_pool.py` の `DETAIL_SEASON_OVERRIDE` に入れて前シーズンの詳細で作る。**データが増えたら外す**

## 注意事項
- `crawl_data/champ_crawl_*` は絶対に削除しない（destructive_guard.py が拒否する）
- 同居ポケモンのフォーム識別はパートナー画像のアイコンマッチングで自動判別（キュウコン/アローラキュウコン、ロトム系等）
- OCR誤読性格は `insert_detail_from_journal.py` の `OCR_NATURES` で自動補正
- DB投入後に `[SKIP_NATURE]` ログが多い場合は新しい誤読パターンなので `OCR_NATURES` に追記する
- デプロイは `git push origin main` のみ
