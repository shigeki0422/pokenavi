---
title: '【ポケモンチャンピオンズ】ルカリオ 考察 M-9 シーズン 使用率17位の3型解説'
description: 'M-9シーズン使用率17位（M-8: 7位）のルカリオを考察。あくのはどう56.4%・はどうだん52.4%、持ち物ルカリオナイトZ60.6%を軸に、わるだくみ型、てっていこうせん型、つるぎのまい型の3型を比較し、苦手・得意なポケモンとM-8からの採用率の変化をデータで解説します。'
pubDate: '2026-12-19'
updatedDate: '2026-12-19'
heroImage: '../../assets/hero-lucario-m9.png'
draft: false
---

<style>
.poke-header { display:flex; align-items:center; gap:16px; margin:20px 0; }
.poke-header img { width:96px; height:96px; }
.build-header { display:flex; align-items:center; gap:8px; margin-bottom:8px; }
.partner-grid { display:grid; grid-template-columns:repeat(auto-fill,minmax(120px,1fr)); gap:12px; margin:16px 0; }
.partner-card { text-align:center; padding:8px; border:1px solid #e2e8f0; border-radius:8px; }
.partner-card img { width:56px; height:56px; display:block; margin:0 auto 4px; }
.partner-card .name { font-size:0.75rem; font-weight:bold; }
.partner-card .rate { font-size:0.7rem; color:#666; }
.type-row { display:flex; align-items:center; gap:8px; margin:8px 0; }
</style>

<div class="poke-header">
  <img src="/images/pokemon/pokemon-0448-00.webp" alt="ルカリオ" />
  <div>
    <h2 style="margin:0 0 8px">ルカリオ</h2>
    <div style="display:flex;align-items:center;gap:6px;margin-top:6px">
      <img src="/images/types/type-01-fighting.png" alt="かくとう" style="width:44px;height:44px" />
      <img src="/images/types/type-08-steel.png" alt="はがね" style="width:44px;height:44px" />
    </div>
    <div style="margin-top:8px;font-size:0.9em;color:#555">
      使用率: <strong style="color:#e67e22">17位</strong>（M-8: 7位）　持ち物: <strong>ルカリオナイトZ 60.6%</strong>
    </div>
  </div>
</div>

※本記事の使用率・採用率データは2026-12-11時点のものです。

<!-- gate:rows start id=intro facts=bfec731bf4b23807db7a4c3aec0cead003e34343 -->
M-9シーズンのルカリオは使用率17位です（M-8: 7位）。技はあくのはどう（56.4%）・はどうだん（52.4%）の採用率が高く、持ち物はルカリオナイトZ（60.6%）・ルカリオナイト（38.5%）が上位です。この記事では、採用率から推定した型を3つ取り上げます。
<!-- gate:rows end id=intro -->

---

## ルカリオの基本スペック

<!-- gate:rows start id=base_stats facts=bfec731bf4b23807db7a4c3aec0cead003e34343 -->
### 種族値（通常→メガルカリオZ／メガルカリオ）

<p style="margin:12px 0 0;font-size:0.85em;font-weight:600;color:#555">通常→メガルカリオZ</p>

<div style="max-width:480px;margin:16px 0;font-size:0.9em">
  <div style="display:flex;align-items:center;gap:4px;padding:4px 0;font-size:0.8em;color:#666;border-bottom:2px solid #e2e8f0;margin-bottom:4px">
    <span style="width:72px;min-width:72px"></span>
    <div style="flex:1"></div>
    <span style="width:32px;text-align:right">通常</span>
    <span style="width:32px;text-align:right">メガ後</span>
    <span style="width:40px;text-align:right">差分</span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:5px 0;border-bottom:1px solid #e2e8f0">
    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">HP</span>
    <div style="flex:1;background:#eee;border-radius:4px;height:12px">
      <div style="width:35%;background:linear-gradient(90deg,#f472b6,#db2777);height:12px;border-radius:4px"></div>
    </div>
    <span style="width:32px;text-align:right">70</span><span style="width:32px;text-align:right">70</span><span style="width:40px"></span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:5px 0;border-bottom:1px solid #e2e8f0">
    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">こうげき</span>
    <div style="flex:1;background:#eee;border-radius:4px;height:12px;overflow:hidden;display:flex">
      <div style="width:50%;background:linear-gradient(90deg,#fb923c,#ea580c);height:12px"></div>
      <div style="width:5%;background:#dc2626;height:12px"></div>
    </div>
    <span style="width:32px;text-align:right">110</span><span style="width:32px;text-align:right">100</span><span style="width:40px;text-align:right;font-size:0.82em;font-weight:700;color:#dc2626">-10</span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:5px 0;border-bottom:1px solid #e2e8f0">
    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">ぼうぎょ</span>
    <div style="flex:1;background:#eee;border-radius:4px;height:12px">
      <div style="width:35%;background:linear-gradient(90deg,#60a5fa,#2563eb);height:12px;border-radius:4px"></div>
    </div>
    <span style="width:32px;text-align:right">70</span><span style="width:32px;text-align:right">70</span><span style="width:40px"></span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:5px 0;border-bottom:1px solid #e2e8f0">
    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">とくこう</span>
    <div style="flex:1;background:#eee;border-radius:4px;height:12px;overflow:hidden;display:flex">
      <div style="width:57.5%;background:linear-gradient(90deg,#c084fc,#7c3aed);height:12px"></div>
      <div style="width:24.5%;background:linear-gradient(90deg,#c084fc,#7c3aed);height:12px;opacity:0.35"></div>
    </div>
    <span style="width:32px;text-align:right">115</span><span style="width:32px;text-align:right"><strong style="color:#dc2626">164</strong></span><span style="width:40px;text-align:right;font-size:0.82em;font-weight:700;color:#059669">+49</span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:5px 0;border-bottom:1px solid #e2e8f0">
    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">とくぼう</span>
    <div style="flex:1;background:#eee;border-radius:4px;height:12px">
      <div style="width:35%;background:linear-gradient(90deg,#34d399,#059669);height:12px;border-radius:4px"></div>
    </div>
    <span style="width:32px;text-align:right">70</span><span style="width:32px;text-align:right">70</span><span style="width:40px"></span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:5px 0;border-bottom:1px solid #e2e8f0">
    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">すばやさ</span>
    <div style="flex:1;background:#eee;border-radius:4px;height:12px;overflow:hidden;display:flex">
      <div style="width:45%;background:linear-gradient(90deg,#fbbf24,#d97706);height:12px"></div>
      <div style="width:30.5%;background:linear-gradient(90deg,#fbbf24,#d97706);height:12px;opacity:0.35"></div>
    </div>
    <span style="width:32px;text-align:right">90</span><span style="width:32px;text-align:right"><strong style="color:#dc2626">151</strong></span><span style="width:40px;text-align:right;font-size:0.82em;font-weight:700;color:#059669">+61</span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:8px 0;font-weight:700">
    <span style="width:72px;min-width:72px;color:#555;white-space:nowrap">合計</span>
    <div style="flex:1"></div>
    <span style="width:32px;text-align:right;color:#2563eb;white-space:nowrap">525</span><span style="width:32px;text-align:right;color:#2563eb;white-space:nowrap">625</span><span style="width:40px;text-align:right;font-size:0.82em;font-weight:700;color:#059669">+100</span>
  </div>
</div>

<p style="margin:12px 0 0;font-size:0.85em;font-weight:600;color:#555">通常→メガルカリオ</p>

<div style="max-width:480px;margin:16px 0;font-size:0.9em">
  <div style="display:flex;align-items:center;gap:4px;padding:4px 0;font-size:0.8em;color:#666;border-bottom:2px solid #e2e8f0;margin-bottom:4px">
    <span style="width:72px;min-width:72px"></span>
    <div style="flex:1"></div>
    <span style="width:32px;text-align:right">通常</span>
    <span style="width:32px;text-align:right">メガ後</span>
    <span style="width:40px;text-align:right">差分</span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:5px 0;border-bottom:1px solid #e2e8f0">
    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">HP</span>
    <div style="flex:1;background:#eee;border-radius:4px;height:12px">
      <div style="width:35%;background:linear-gradient(90deg,#f472b6,#db2777);height:12px;border-radius:4px"></div>
    </div>
    <span style="width:32px;text-align:right">70</span><span style="width:32px;text-align:right">70</span><span style="width:40px"></span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:5px 0;border-bottom:1px solid #e2e8f0">
    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">こうげき</span>
    <div style="flex:1;background:#eee;border-radius:4px;height:12px;overflow:hidden;display:flex">
      <div style="width:55%;background:linear-gradient(90deg,#fb923c,#ea580c);height:12px"></div>
      <div style="width:17.5%;background:linear-gradient(90deg,#fb923c,#ea580c);height:12px;opacity:0.35"></div>
    </div>
    <span style="width:32px;text-align:right">110</span><span style="width:32px;text-align:right"><strong style="color:#dc2626">145</strong></span><span style="width:40px;text-align:right;font-size:0.82em;font-weight:700;color:#059669">+35</span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:5px 0;border-bottom:1px solid #e2e8f0">
    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">ぼうぎょ</span>
    <div style="flex:1;background:#eee;border-radius:4px;height:12px;overflow:hidden;display:flex">
      <div style="width:35%;background:linear-gradient(90deg,#60a5fa,#2563eb);height:12px"></div>
      <div style="width:9%;background:linear-gradient(90deg,#60a5fa,#2563eb);height:12px;opacity:0.35"></div>
    </div>
    <span style="width:32px;text-align:right">70</span><span style="width:32px;text-align:right"><strong style="color:#dc2626">88</strong></span><span style="width:40px;text-align:right;font-size:0.82em;font-weight:700;color:#059669">+18</span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:5px 0;border-bottom:1px solid #e2e8f0">
    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">とくこう</span>
    <div style="flex:1;background:#eee;border-radius:4px;height:12px;overflow:hidden;display:flex">
      <div style="width:57.5%;background:linear-gradient(90deg,#c084fc,#7c3aed);height:12px"></div>
      <div style="width:12.5%;background:linear-gradient(90deg,#c084fc,#7c3aed);height:12px;opacity:0.35"></div>
    </div>
    <span style="width:32px;text-align:right">115</span><span style="width:32px;text-align:right"><strong style="color:#dc2626">140</strong></span><span style="width:40px;text-align:right;font-size:0.82em;font-weight:700;color:#059669">+25</span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:5px 0;border-bottom:1px solid #e2e8f0">
    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">とくぼう</span>
    <div style="flex:1;background:#eee;border-radius:4px;height:12px">
      <div style="width:35%;background:linear-gradient(90deg,#34d399,#059669);height:12px;border-radius:4px"></div>
    </div>
    <span style="width:32px;text-align:right">70</span><span style="width:32px;text-align:right">70</span><span style="width:40px"></span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:5px 0;border-bottom:1px solid #e2e8f0">
    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">すばやさ</span>
    <div style="flex:1;background:#eee;border-radius:4px;height:12px;overflow:hidden;display:flex">
      <div style="width:45%;background:linear-gradient(90deg,#fbbf24,#d97706);height:12px"></div>
      <div style="width:11%;background:linear-gradient(90deg,#fbbf24,#d97706);height:12px;opacity:0.35"></div>
    </div>
    <span style="width:32px;text-align:right">90</span><span style="width:32px;text-align:right"><strong style="color:#dc2626">112</strong></span><span style="width:40px;text-align:right;font-size:0.82em;font-weight:700;color:#059669">+22</span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:8px 0;font-weight:700">
    <span style="width:72px;min-width:72px;color:#555;white-space:nowrap">合計</span>
    <div style="flex:1"></div>
    <span style="width:32px;text-align:right;color:#2563eb;white-space:nowrap">525</span><span style="width:32px;text-align:right;color:#2563eb;white-space:nowrap">625</span><span style="width:40px;text-align:right;font-size:0.82em;font-weight:700;color:#059669">+100</span>
  </div>
</div>
<!-- gate:rows end id=base_stats -->

<!-- gate:rows start id=type_table facts=bfec731bf4b23807db7a4c3aec0cead003e34343 -->
### タイプ・弱点

<div class="type-row">
  <strong>タイプ（通常・メガルカリオZ・メガルカリオ）：</strong>
  <img src="/images/types/type-01-fighting.png" alt="かくとう" style="width:44px;height:44px;vertical-align:middle;margin:2px" />
  <img src="/images/types/type-08-steel.png" alt="はがね" style="width:44px;height:44px;vertical-align:middle;margin:2px" />
</div>

<div style="overflow-x:auto;margin:12px 0">
<table style="width:100%;border-collapse:collapse;font-size:0.92em;text-align:center">
<thead>
<tr style="background:#f1f5f9">
  <th style="padding:8px 12px;border:1px solid #cbd5e1">弱点（×2）</th>
  <th style="padding:8px 12px;border:1px solid #cbd5e1">耐性（×0.5）</th>
  <th style="padding:8px 12px;border:1px solid #cbd5e1">耐性（×0.25）</th>
  <th style="padding:8px 12px;border:1px solid #cbd5e1">無効</th>
</tr>
</thead>
<tbody>
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <div style="display:flex;flex-wrap:wrap;justify-content:center;gap:6px">
      <span><img src="/images/types/type-09-fire.png" alt="ほのお" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">ほのお</span>
      <span><img src="/images/types/type-01-fighting.png" alt="かくとう" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">かくとう</span>
      <span><img src="/images/types/type-04-ground.png" alt="じめん" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">じめん</span>
    </div>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <div style="display:flex;flex-wrap:wrap;justify-content:center;gap:6px">
      <span><img src="/images/types/type-00-normal.png" alt="ノーマル" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">ノーマル</span>
      <span><img src="/images/types/type-11-grass.png" alt="くさ" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">くさ</span>
      <span><img src="/images/types/type-14-ice.png" alt="こおり" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">こおり</span>
      <span><img src="/images/types/type-15-dragon.png" alt="ドラゴン" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">ドラゴン</span>
      <span><img src="/images/types/type-16-dark.png" alt="あく" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">あく</span>
      <span><img src="/images/types/type-08-steel.png" alt="はがね" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">はがね</span>
    </div>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <div style="display:flex;flex-wrap:wrap;justify-content:center;gap:6px">
      <span><img src="/images/types/type-06-bug.png" alt="むし" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">むし</span>
      <span><img src="/images/types/type-05-rock.png" alt="いわ" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">いわ</span>
    </div>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <div style="display:flex;flex-wrap:wrap;justify-content:center;gap:6px">
      <span><img src="/images/types/type-03-poison.png" alt="どく" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">どく</span>
    </div>
  </td>
</tr>
</tbody>
</table>
</div>
<!-- gate:rows end id=type_table -->

<!-- gate:rows start id=abilities facts=bfec731bf4b23807db7a4c3aec0cead003e34343 -->
### 特性

<div style="overflow-x:auto;margin:12px 0">
<table style="width:100%;border-collapse:collapse;font-size:0.92em">
<thead>
<tr style="background:#f1f5f9">
<th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left">特性</th>
<th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">採用率</th>
<th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left">効果</th>
</tr>
</thead>
<tbody>
<tr>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left"><strong>せいしんりょく</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">85.1%</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left">相手の攻撃にひるまず、いかくも効かない。</td>
</tr>
<tr>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left"><strong>ふくつのこころ</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">8.7%</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left">ひるむと素早さが1段階上がる。</td>
</tr>
<tr>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left"><strong>せいぎのこころ</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">6.2%</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left">あくタイプの技のダメージを受けると攻撃が1段階上がる。</td>
</tr>
<tr>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left"><strong>はどうのぼうご</strong><br><span style="font-size:0.8em;color:#64748b">メガルカリオZ（メガ進化後）</span></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">メガ後</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left">接触技で受けるダメージが半減する。</td>
</tr>
<tr>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left"><strong>てきおうりょく</strong><br><span style="font-size:0.8em;color:#64748b">メガルカリオ（メガ進化後）</span></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">メガ後</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left">自分と同じタイプの技の威力が1.5倍ではなく2倍になる。</td>
</tr>
</tbody>
</table>
</div>
<!-- gate:rows end id=abilities -->

---

## 主要な技と採用率

<!-- gate:rows start id=move_table facts=bfec731bf4b23807db7a4c3aec0cead003e34343 -->
<div style="overflow-x:auto;margin:12px 0">
<table style="width:100%;border-collapse:collapse;font-size:0.92em">
<thead>
<tr style="background:#f1f5f9">
<th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left">技名</th>
<th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">タイプ</th>
<th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">威力</th>
<th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">採用率</th>
<th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left">効果</th>
</tr>
</thead>
<tbody>
<tr>
<td style="padding:8px 12px;border:1px solid #cbd5e1"><strong>あくのはどう</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-16-dark.png" alt="あく" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">80</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><strong style="color:#dc2626">56.4%</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">20%の確率で相手をひるませる。</td>
</tr>
<tr style="background:#fafafa">
<td style="padding:8px 12px;border:1px solid #cbd5e1"><strong>はどうだん</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-01-fighting.png" alt="かくとう" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">80</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><strong style="color:#dc2626">52.4%</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">相手に必ず命中する。</td>
</tr>
<tr>
<td style="padding:8px 12px;border:1px solid #cbd5e1"><strong>インファイト</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-01-fighting.png" alt="かくとう" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">120</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><strong style="color:#dc2626">36.7%</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">自分の防御と特防が1段階下がる。</td>
</tr>
<tr style="background:#fafafa">
<td style="padding:8px 12px;border:1px solid #cbd5e1"><strong>ラスターカノン</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-08-steel.png" alt="はがね" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">80</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><strong style="color:#dc2626">34.7%</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">10%の確率で相手の特防を1段階下げる。</td>
</tr>
<tr>
<td style="padding:8px 12px;border:1px solid #cbd5e1"><strong>わるだくみ</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-16-dark.png" alt="あく" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">—</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><strong style="color:#dc2626">34.5%</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">自分の特攻を2段階上げる。</td>
</tr>
<tr style="background:#fafafa">
<td style="padding:8px 12px;border:1px solid #cbd5e1"><strong>しんくうは</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-01-fighting.png" alt="かくとう" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">40</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><strong style="color:#dc2626">32.2%</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">優先度+1。優先度0の技より先に出せる。</td>
</tr>
<tr>
<td style="padding:8px 12px;border:1px solid #cbd5e1"><strong>コメットパンチ</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-08-steel.png" alt="はがね" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">90</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><strong style="color:#dc2626">32.2%</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">20%の確率で自分の攻撃を1段階上げる。</td>
</tr>
<tr style="background:#fafafa">
<td style="padding:8px 12px;border:1px solid #cbd5e1"><strong>てっていこうせん</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-08-steel.png" alt="はがね" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">140</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><strong style="color:#dc2626">31.7%</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">攻撃した後自分の最大HPの1/2のダメージを受ける。</td>
</tr>
<tr>
<td style="padding:8px 12px;border:1px solid #cbd5e1"><strong>つるぎのまい</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-00-normal.png" alt="ノーマル" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">—</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><strong style="color:#dc2626">28.7%</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">自分の攻撃を2段階上げる。</td>
</tr>
<tr style="background:#fafafa">
<td style="padding:8px 12px;border:1px solid #cbd5e1"><strong>バレットパンチ</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-08-steel.png" alt="はがね" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">40</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><strong style="color:#dc2626">24.5%</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">優先度+1。優先度0の技より先に出せる。</td>
</tr>
<tr>
<td style="padding:8px 12px;border:1px solid #cbd5e1">じしん</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-04-ground.png" alt="じめん" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">100</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">上位圏外</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">地中状態の相手には威力が2倍になる。グラスフィールド状態の時、威力が1/2になる。</td>
</tr>
</tbody>
</table>
</div>
<!-- gate:rows end id=move_table -->

---

## 主な型

### 型1：わるだくみ型

<div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;padding:16px;margin:16px 0">
<div class="build-header">
  <img src="/images/pokemon/pokemon-0448-00.webp" alt="ルカリオ" style="width:48px;height:48px">
  <strong style="font-size:1.05em">わるだくみ型</strong>
</div>

<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;font-size:0.92em">
<div>
<strong>特性:</strong> せいしんりょく（85.1%）／メガ進化後：はどうのぼうご<br>
<strong>性格:</strong> おくびょう<br>
<strong>EV:</strong> H2-C32-S32<br>
<strong>持ち物:</strong> ルカリオナイトZ
</div>
<div>
<strong>技構成:</strong><br>
・わるだくみ<br>
・あくのはどう<br>
・はどうだん<br>
・ラスターカノン<br>
選択技：しんくうは・てっていこうせん

</div>
</div>
</div>

<!-- gate:rows start id=card:1 facts=bfec731bf4b23807db7a4c3aec0cead003e34343 -->
**他の型との違い:**

- 他の型に無い技：わるだくみ
- ラスターカノン：この型は4技に入れ、てっていこうせん型では選択技
<!-- gate:rows end id=card:1 -->

---

### 型2：てっていこうせん型

<div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;padding:16px;margin:16px 0">
<div class="build-header">
  <img src="/images/pokemon/pokemon-0448-00.webp" alt="ルカリオ" style="width:48px;height:48px">
  <strong style="font-size:1.05em">てっていこうせん型</strong>
</div>

<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;font-size:0.92em">
<div>
<strong>特性:</strong> せいしんりょく（85.1%）／メガ進化後：はどうのぼうご<br>
<strong>性格:</strong> おくびょう<br>
<strong>EV:</strong> H2-C32-S32<br>
<strong>持ち物:</strong> ルカリオナイトZ
</div>
<div>
<strong>技構成:</strong><br>
・あくのはどう<br>
・はどうだん<br>
・てっていこうせん<br>
・しんくうは<br>
選択技：ラスターカノン

</div>
</div>
</div>

<!-- gate:rows start id=card:2 facts=bfec731bf4b23807db7a4c3aec0cead003e34343 -->
**他の型との違い:**

- てっていこうせん：この型は4技に入れ、わるだくみ型では選択技
- しんくうは：この型は4技に入れ、わるだくみ型では選択技
<!-- gate:rows end id=card:2 -->

---

### 型3：つるぎのまい型

<div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;padding:16px;margin:16px 0">
<div class="build-header">
  <img src="/images/pokemon/pokemon-0448-00.webp" alt="ルカリオ" style="width:48px;height:48px">
  <strong style="font-size:1.05em">つるぎのまい型</strong>
</div>

<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;font-size:0.92em">
<div>
<strong>特性:</strong> せいしんりょく（85.1%）／メガ進化後：てきおうりょく<br>
<strong>性格:</strong> ようき<br>
<strong>EV:</strong> H2-A32-S32<br>
<strong>持ち物:</strong> ルカリオナイト
</div>
<div>
<strong>技構成:</strong><br>
・つるぎのまい<br>
・インファイト<br>
・コメットパンチ<br>
・バレットパンチ<br>
選択技：しんそく・じしん

</div>
</div>
</div>

<!-- gate:rows start id=card:3 facts=bfec731bf4b23807db7a4c3aec0cead003e34343 -->
**他の型との違い:**

- 他の型に無い技：つるぎのまい・インファイト・コメットパンチ・バレットパンチ
- 持ち物：ルカリオナイト
- 3つの型で最も高い実数値：こうげき197・ぼうぎょ108
- 3つの型で最も低い実数値：すばやさ180
<!-- gate:rows end id=card:3 -->

---

### 型による有利不利の違い

<!-- gate:rows start id=arch_grid facts=bfec731bf4b23807db7a4c3aec0cead003e34343 -->
<div style="overflow-x:auto;margin:12px 0">
<table style="width:100%;border-collapse:collapse;font-size:0.9em;text-align:center">
<thead>
<tr>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9;text-align:left">相手（性格・持ち物個体）</th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">わるだくみ型</th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">てっていこうせん型</th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">つるぎのまい型</th>
</tr>
</thead>
<tbody>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">アシレーヌ（ひかえめ・とつげきチョッキ）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">▲※</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ヒードラン（ひかえめ・ふうせん）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ラティオス（おくびょう・こだわりメガネ）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">▲</td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ラティオス（おくびょう・こだわりスカーフ）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">▲</td><td style="padding:6px 8px;border:1px solid #cbd5e1">▲</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガボーマンダ（むじゃき・ボーマンダナイト ほか1個体）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎※</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ゴリランダー（いじっぱり・こだわりハチマキ）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ゴリランダー（いじっぱり・とつげきチョッキ）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">△※</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">▲</td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガラティアス（おくびょう・ラティアスナイト）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">▲※</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">アーマーガア（わんぱく・ゴツゴツメット）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">▲</td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">グライオン（わんぱく・どくどくだま）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎※</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">▲</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガギャラドス（いじっぱり・ギャラドスナイト）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td></tr>
<tr class="note"><td colspan="4" style="padding:6px 8px;border:1px solid #cbd5e1;font-size:0.85em;color:#64748b;text-align:left">◎有利 ○やや有利 △五分 ▲やや不利 ×不利。相手の型によって勝敗が割れるため苦手/得意表に載せない相手のうち、自分の型で判定が変わる個体。※＝上の型の技構成に無い選択技での判定。採用率10%未満の技が決め手になる個体2件は除く</td></tr>
</tbody>
</table>
</div>
<!-- gate:rows end id=arch_grid -->

---

## データ分析：M-8からの技・持ち物・特性・性格採用率の変化

<!-- gate:rows start id=adopt_compare facts=bfec731bf4b23807db7a4c3aec0cead003e34343 -->
<div style="overflow-x:auto;margin:12px 0">
<table style="width:100%;border-collapse:collapse;font-size:0.9em;text-align:center">
<thead><tr><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">技</th><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">M-8採用率</th><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">M-9採用率</th><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">変化</th></tr></thead>
<tbody>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">あくのはどう</td><td style="padding:6px 8px;border:1px solid #cbd5e1">81.7%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">56.4%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-25.3pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">はどうだん</td><td style="padding:6px 8px;border:1px solid #cbd5e1">72.2%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">52.4%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-19.8pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">インファイト</td><td style="padding:6px 8px;border:1px solid #cbd5e1">11.0%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">36.7%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#059669">+25.7pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ラスターカノン</td><td style="padding:6px 8px;border:1px solid #cbd5e1">38.7%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">34.7%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-4.0pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">わるだくみ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">44.4%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">34.5%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-9.9pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">しんくうは</td><td style="padding:6px 8px;border:1px solid #cbd5e1">55.4%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">32.2%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-23.2pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">コメットパンチ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">8.0%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">32.2%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#059669">+24.2pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">てっていこうせん</td><td style="padding:6px 8px;border:1px solid #cbd5e1">51.6%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">31.7%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-19.9pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">つるぎのまい</td><td style="padding:6px 8px;border:1px solid #cbd5e1">7.0%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">28.7%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#059669">+21.7pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">バレットパンチ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">7.5%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">24.5%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#059669">+17.0pt</td></tr>
</tbody>
</table>
</div>

<div style="overflow-x:auto;margin:12px 0">
<table style="width:100%;border-collapse:collapse;font-size:0.9em;text-align:center">
<thead><tr><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">持ち物・特性・性格</th><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">M-8採用率</th><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">M-9採用率</th><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">変化</th></tr></thead>
<tbody>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ルカリオナイトZ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">85.6%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">60.6%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-25.0pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ルカリオナイト</td><td style="padding:6px 8px;border:1px solid #cbd5e1">13.6%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">38.5%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#059669">+24.9pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">せいしんりょく</td><td style="padding:6px 8px;border:1px solid #cbd5e1">84.1%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">85.1%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#059669">+1.0pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ふくつのこころ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">10.4%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">8.7%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-1.7pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">せいぎのこころ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">5.5%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">6.2%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#059669">+0.7pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">おくびょう</td><td style="padding:6px 8px;border:1px solid #cbd5e1">56.5%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">41.1%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-15.4pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ようき</td><td style="padding:6px 8px;border:1px solid #cbd5e1">7.7%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">30.3%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#059669">+22.6pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ひかえめ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">30.8%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">20.5%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-10.3pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">いじっぱり</td><td style="padding:6px 8px;border:1px solid #cbd5e1">3.5%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">6.7%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#059669">+3.2pt</td></tr>
</tbody>
</table>
</div>
<!-- gate:rows end id=adopt_compare -->

<!-- gate:rows start id=diff_movers facts=bfec731bf4b23807db7a4c3aec0cead003e34343 -->
- インファイト：11.0%→36.7%（+25.7pt）。記事の型ではつるぎのまい型だけが持ちますが、記事に載せていない型にもあるため、型の増減とは言い切れません。
- あくのはどう：81.7%→56.4%（-25.3pt）。てっていこうせん型、わるだくみ型に共通のため、型の増減とは言えません。
- ルカリオナイトZ：85.6%→60.6%（-25.0pt）。わるだくみ型、てっていこうせん型が持つため、型の増減とは言い切れません。
- ルカリオナイト：13.6%→38.5%（+24.9pt）。つるぎのまい型が持つほか、記事に載せていない型の個体も持つため、型の増減とは言い切れません。
- コメットパンチ：8.0%→32.2%（+24.2pt）。記事の型ではつるぎのまい型だけが持ちますが、記事に載せていない型にもあるため、型の増減とは言い切れません。
- しんくうは：55.4%→32.2%（-23.2pt）。てっていこうせん型が持ち、わるだくみ型でも選択技のため、型の増減とは言えません。
- ようき：7.7%→30.3%（+22.6pt）。つるぎのまい型が選んでいるほか、記事に載せていない型の個体も選んでいるため、型の増減とは言い切れません。
- つるぎのまい：7.0%→28.7%（+21.7pt）。つるぎのまい型だけが持つため、この変化はその型の増減を示します。
<!-- gate:rows end id=diff_movers -->

---

## 苦手なポケモン

使用率上位のうち、相手の型が変わっても一貫して不利になる相手のみを掲載します。

<div style="overflow-x:auto;margin:12px 0">
<table style="width:100%;border-collapse:collapse;font-size:0.9em">
<thead>
<tr style="background:#f1f5f9">
  <th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left">ポケモン</th>
  <th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">使用率</th>
  <th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left">苦手な理由</th>
</tr>
</thead>
<tbody>
<!-- gate:rows start id=weak facts=bfec731bf4b23807db7a4c3aec0cead003e34343 -->
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0445-00.webp" alt="ガブリアス" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">ガブリアス<br><span style="font-size:0.8em;color:#64748b">メガガブリアスZで判定</span>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">2位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">つるぎのまい型のインファイトは乱数1発（50%）。メガガブリアスZのかえんほうしゃ（採用率28.3%）は乱数1発（88%）で、S180対S223で後手のため、先に倒されます。</td>
</tr>
<tr style="background:#fafafa">
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0149-00.webp" alt="カイリュー" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">カイリュー<br><span style="font-size:0.8em;color:#64748b">メガカイリューで判定</span>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">9位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">わるだくみ型の選択技てっていこうせんは確定2発。メガカイリューのかえんほうしゃ（採用率27.9%）は確定1発で、S223対S152で先手を取れますが確定数で下回り、先に倒されます。</td>
</tr>
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0450-00.webp" alt="カバルドン" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">カバルドン
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">10位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">わるだくみ型の選択技てっていこうせんは確定2発。カバルドンのじしん（採用率97.6%）は確定1発で、S223対S67で先手を取れますが確定数で下回り、先に倒されます。</td>
</tr>
<tr style="background:#fafafa">
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0006-00.webp" alt="メガリザードンX" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">メガリザードンX
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">15位（リザードナイトX36.8%）</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">つるぎのまい型の選択技じしんは確定1発。メガリザードンXのフレアドライブ（採用率33.9%）は確定1発で、S180対S167で先手を取りますが、確定数どおりには進まず、先に倒されます。</td>
</tr>
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0006-00.webp" alt="メガリザードンY" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">メガリザードンY
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">15位（リザードナイトY61.5%）</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">つるぎのまい型のインファイトは確定2発。メガリザードンYのかえんほうしゃ（採用率44.9%）は確定1発で、S180対S152で先手を取れますが確定数で下回り、先に倒されます。</td>
</tr>
<tr style="background:#fafafa">
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0815-00.webp" alt="エースバーン" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">エースバーン
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">23位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">つるぎのまい型の選択技じしんは確定1発。エースバーンのかえんボール（採用率99.2%）は確定1発で、S180対S188で後手のため、先に倒されます。</td>
</tr>
<tr class="note"><td colspan="3" style="padding:6px 12px;border:1px solid #cbd5e1;font-size:0.85em;color:#64748b">※相手は型ごとに判定が最も僅差になる個体。技の採用率は種全体の値（メガ形態も同じ）。自分の技の採用率は「主要な技と採用率」の表を参照。「選択技」は型の4技には無いが、その型で採用されることがある技。</td></tr>
<!-- gate:rows end id=weak -->
</tbody>
</table>
</div>

---

## 得意なポケモン

同じ基準で掲載します。

<div style="overflow-x:auto;margin:12px 0">
<table style="width:100%;border-collapse:collapse;font-size:0.9em">
<thead>
<tr style="background:#f1f5f9">
  <th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left">ポケモン</th>
  <th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">使用率</th>
  <th style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left">有利な理由</th>
</tr>
</thead>
<tbody>
<!-- gate:rows start id=strong facts=bfec731bf4b23807db7a4c3aec0cead003e34343 -->
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0768-00.webp" alt="グソクムシャ" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">グソクムシャ<br><span style="font-size:0.8em;color:#64748b">メガグソクムシャで判定</span>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">3位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">つるぎのまい型のインファイトは確定2発。メガグソクムシャのアイアンヘッド（採用率56.7%）は確定2発で、S180対S60で先手を取り、先に倒せます。</td>
</tr>
<tr style="background:#fafafa">
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0908-00.webp" alt="マスカーニャ" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">マスカーニャ
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">8位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">わるだくみ型の選択技てっていこうせんは確定2発。マスカーニャのトリックフラワー（採用率89.0%）は確定3発で、最後は優先度+1の選択技しんくうはで先に倒せます。</td>
</tr>
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0778-00.webp" alt="ミミッキュ" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">ミミッキュ
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">12位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">つるぎのまい型のバレットパンチは確定2発。ミミッキュのシャドークロー（採用率52.5%）は確定2発で、優先度+1のバレットパンチで先に動き、倒せます。</td>
</tr>
<tr style="background:#fafafa">
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-1018-00.webp" alt="ブリジュラス" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">ブリジュラス
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">13位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">つるぎのまい型のインファイトは確定1発。ブリジュラスのはどうだん（採用率27.3%）は確定1発で、S180対S137で先手を取り、先に倒せます。</td>
</tr>
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0658-01.webp" alt="ゲッコウガ(きずな)" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">ゲッコウガ(きずな)<br><span style="font-size:0.8em;color:#64748b">メガゲッコウガで判定</span>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">24位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">わるだくみ型のはどうだんは確定2発。メガゲッコウガのみずしゅりけん（採用率44.5%）は確定3発で、S223対S213で先手を取り、先に倒せます。</td>
</tr>
<tr style="background:#fafafa">
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0094-00.webp" alt="ゲンガー" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">ゲンガー<br><span style="font-size:0.8em;color:#64748b">メガゲンガーで判定</span>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">26位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">わるだくみ型の選択技てっていこうせんは確定1発。メガゲンガーのシャドーボール（採用率67.6%）は確定1発で、S223対S200で先手を取り、先に倒せます。</td>
</tr>
<tr class="note"><td colspan="3" style="padding:6px 12px;border:1px solid #cbd5e1;font-size:0.85em;color:#64748b">※相手は型ごとに判定が最も僅差になる個体。技の採用率は種全体の値（メガ形態も同じ）。自分の技の採用率は「主要な技と採用率」の表を参照。「選択技」は型の4技には無いが、その型で採用されることがある技。</td></tr>
<!-- gate:rows end id=strong -->
</tbody>
</table>
</div>

---

## 同居率・パートナー

M-9でルカリオと同じパーティに入る頻度が高いポケモン（同居率1〜10位）は以下のとおりです。

<div class="partner-grid">
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0730-00.webp" alt="アシレーヌ" loading="lazy">
    <div class="name">アシレーヌ</div>
    <div class="rate">同居率1位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0445-00.webp" alt="ガブリアス" loading="lazy">
    <div class="name">ガブリアス</div>
    <div class="rate">同居率2位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0450-00.webp" alt="カバルドン" loading="lazy">
    <div class="name">カバルドン</div>
    <div class="rate">同居率3位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0149-00.webp" alt="カイリュー" loading="lazy">
    <div class="name">カイリュー</div>
    <div class="rate">同居率4位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0373-00.webp" alt="ボーマンダ" loading="lazy">
    <div class="name">ボーマンダ</div>
    <div class="rate">同居率5位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0902-00.webp" alt="イダイトウ(オス)" loading="lazy">
    <div class="name">イダイトウ(オス)</div>
    <div class="rate">同居率6位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0812-00.webp" alt="ゴリランダー" loading="lazy">
    <div class="name">ゴリランダー</div>
    <div class="rate">同居率7位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0778-00.webp" alt="ミミッキュ" loading="lazy">
    <div class="name">ミミッキュ</div>
    <div class="rate">同居率8位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0908-00.webp" alt="マスカーニャ" loading="lazy">
    <div class="name">マスカーニャ</div>
    <div class="rate">同居率9位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-1018-00.webp" alt="ブリジュラス" loading="lazy">
    <div class="name">ブリジュラス</div>
    <div class="rate">同居率10位</div>
  </div>
</div>

<!-- gate:rows start id=partner_grid facts=bfec731bf4b23807db7a4c3aec0cead003e34343 -->
<div style="overflow-x:auto;margin:12px 0">
<table style="width:100%;border-collapse:collapse;font-size:0.9em;text-align:center">
<thead>
<tr>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9;text-align:left">苦手な相手</th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">アシレーヌ<br><span style="font-weight:normal;font-size:0.85em">同居率1位</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">ガブリアス<br><span style="font-weight:normal;font-size:0.85em">同居率2位</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">カバルドン<br><span style="font-weight:normal;font-size:0.85em">同居率3位</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">カイリュー<br><span style="font-weight:normal;font-size:0.85em">同居率4位</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">ボーマンダ<br><span style="font-weight:normal;font-size:0.85em">同居率5位・メガボーマンダで判定</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">イダイトウ(オス)<br><span style="font-weight:normal;font-size:0.85em">同居率6位</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">ゴリランダー<br><span style="font-weight:normal;font-size:0.85em">同居率7位</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">ミミッキュ<br><span style="font-weight:normal;font-size:0.85em">同居率8位</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">マスカーニャ<br><span style="font-weight:normal;font-size:0.85em">同居率9位</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">ブリジュラス<br><span style="font-weight:normal;font-size:0.85em">同居率10位</span></th>
</tr>
</thead>
<tbody>
<tr style="background:#eff6ff"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガルカリオZの弱点：かくとう技</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">無効</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">無効</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td></tr>
<tr style="background:#eff6ff"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガルカリオZの弱点：じめん技</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">無効</td><td style="padding:6px 8px;border:1px solid #cbd5e1">無効</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td></tr>
<tr style="background:#eff6ff"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガルカリオZの弱点：ほのお技</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ガブリアス</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">—</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">カイリュー</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">—</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">カバルドン</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">—</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガリザードンX</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガリザードンY</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">エースバーン</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left"><strong>受けられる相手の数</strong></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎1・○4</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎0・○4</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎0・○0</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎3・○2</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎3・○3</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎0・○5</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎1・○0</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎0・○0</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎1・○0</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎0・○0</td></tr>
<tr class="note"><td colspan="11" style="padding:6px 8px;border:1px solid #cbd5e1;font-size:0.85em;color:#64748b;text-align:left">◎＝苦手表で負ける原因の技と主力技（採用率30%以上の攻撃技）をすべて半減以下で受けられる、○＝負ける原因の技（各相手の先頭の技）を半減以下で受けられる、空欄＝負ける原因の技が等倍以上で通る。青い行＝メガルカリオZの弱点タイプの技を、◎＝半減以下で受けられる／無効＝無効にできる。—＝相手と同じ種族。列はパートナーの同居率順。メガ石の採用率が50%以上の種はメガ形態で判定。メガ形態が複数ある種（メガリザードンX・Yなど）は、その形態の型が多く持つ攻撃技（採用率20%以上）を主力技とする。判定した技（先頭が負ける原因の技）：ガブリアス＝かえんほうしゃ・じしん；カイリュー＝かえんほうしゃ・しんそく・じしん・ほのおのパンチ；カバルドン＝じしん；メガリザードンX＝フレアドライブ・ドラゴンクロー；メガリザードンY＝かえんほうしゃ・ソーラービーム・ねっさのだいち；エースバーン＝かえんボール・とびひざげり・ダストシュート・ふいうち・とんぼがえり</td></tr>
</tbody>
</table>
</div>
<!-- gate:rows end id=partner_grid -->

---

## まとめ

<!-- gate:rows start id=summary facts=bfec731bf4b23807db7a4c3aec0cead003e34343 -->
**強み**

- 得意な相手は6体です。使用率上位では、グソクムシャ（3位・メガグソクムシャで判定）につるぎのまい型のインファイト、マスカーニャ（8位）にわるだくみ型の選択技のてっていこうせん（最後はしんくうは）、ミミッキュ（12位）につるぎのまい型のバレットパンチで勝てます。
- タイプ相性では、ノーマル・くさ・こおり・むし・いわ・ドラゴン・あく・はがねを半減以下、どくを無効で受けられます。

**弱み**

- 苦手な相手は6体です。使用率上位では、ガブリアス（2位・メガガブリアスZで判定）・カイリュー（9位・メガカイリューで判定）のかえんほうしゃ、カバルドン（10位）のじしんで先に倒されます。
- 弱点はほのお・かくとう・じめんです。

**型の違い**

- 「わるだくみ型」：他の型に無い技はわるだくみです。
- 「てっていこうせん型」：てっていこうせんを4技に入れます（わるだくみ型では選択技）。
- 「つるぎのまい型」：他の型に無い技はつるぎのまい・インファイト・コメットパンチ・バレットパンチです。
- 型によって勝敗が変わる相手は「型による有利不利の違い」の表にまとめています。

**M-8からの変化**

- 使用率は17位です（M-8: 7位）。
- 採用率の変化が大きいのはインファイト（11.0%→36.7%、+25.7pt）・あくのはどう（81.7%→56.4%、-25.3pt）・ルカリオナイトZ（85.6%→60.6%、-25.0pt）です。
<!-- gate:rows end id=summary -->

---

*関連記事：[ルカリオ考察 M-7](/blog/lucario-analysis-m7/)*
