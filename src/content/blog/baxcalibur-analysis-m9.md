---
title: '【ポケモンチャンピオンズ】セグレイブ 考察 M-9 シーズン 使用率25位の4型解説'
description: 'M-9シーズン使用率25位（M-8: 15位）のセグレイブを考察。こおりのつぶて93.6%・じしん93.4%・きょけんとつげき80.3%、持ち物セグレイブナイト36.1%を軸に、メガ・つららおとし型、メガ・りゅうのまい型など4型を比較し、苦手・得意なポケモンとM-8からの採用率の変化をデータで解説します。'
pubDate: '2026-12-19'
updatedDate: '2026-12-19'
heroImage: '../../assets/hero-baxcalibur-m9.png'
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
  <img src="/images/pokemon/pokemon-0998-00.webp" alt="セグレイブ" />
  <div>
    <h2 style="margin:0 0 8px">セグレイブ</h2>
    <div style="display:flex;align-items:center;gap:6px;margin-top:6px">
      <img src="/images/types/type-15-dragon.png" alt="ドラゴン" style="width:44px;height:44px" />
      <img src="/images/types/type-14-ice.png" alt="こおり" style="width:44px;height:44px" />
    </div>
    <div style="margin-top:8px;font-size:0.9em;color:#555">
      使用率: <strong style="color:#e67e22">25位</strong>（M-8: 15位）　持ち物: <strong>セグレイブナイト 36.1%</strong>
    </div>
  </div>
</div>

※本記事の使用率・採用率データは2026-12-11時点のものです。

<!-- gate:rows start id=intro facts=e9980f53c524f2238de9477a44c82ab62755b8b5 -->
M-9シーズンのセグレイブは使用率25位です（M-8: 15位）。技はこおりのつぶて（93.6%）・じしん（93.4%）・きょけんとつげき（80.3%）の採用率が高く、持ち物はセグレイブナイト（36.1%）・きあいのタスキ（29.5%）が上位です。この記事では、採用率から推定した型を4つ取り上げます。
<!-- gate:rows end id=intro -->

---

## セグレイブの基本スペック

<!-- gate:rows start id=base_stats facts=e9980f53c524f2238de9477a44c82ab62755b8b5 -->
### 種族値（通常→メガセグレイブ）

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
      <div style="width:57.5%;background:linear-gradient(90deg,#f472b6,#db2777);height:12px;border-radius:4px"></div>
    </div>
    <span style="width:32px;text-align:right">115</span><span style="width:32px;text-align:right">115</span><span style="width:40px"></span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:5px 0;border-bottom:1px solid #e2e8f0">
    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">こうげき</span>
    <div style="flex:1;background:#eee;border-radius:4px;height:12px;overflow:hidden;display:flex">
      <div style="width:72.5%;background:linear-gradient(90deg,#fb923c,#ea580c);height:12px"></div>
      <div style="width:15%;background:linear-gradient(90deg,#fb923c,#ea580c);height:12px;opacity:0.35"></div>
    </div>
    <span style="width:32px;text-align:right">145</span><span style="width:32px;text-align:right"><strong style="color:#dc2626">175</strong></span><span style="width:40px;text-align:right;font-size:0.82em;font-weight:700;color:#059669">+30</span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:5px 0;border-bottom:1px solid #e2e8f0">
    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">ぼうぎょ</span>
    <div style="flex:1;background:#eee;border-radius:4px;height:12px;overflow:hidden;display:flex">
      <div style="width:46%;background:linear-gradient(90deg,#60a5fa,#2563eb);height:12px"></div>
      <div style="width:12.5%;background:linear-gradient(90deg,#60a5fa,#2563eb);height:12px;opacity:0.35"></div>
    </div>
    <span style="width:32px;text-align:right">92</span><span style="width:32px;text-align:right"><strong style="color:#dc2626">117</strong></span><span style="width:40px;text-align:right;font-size:0.82em;font-weight:700;color:#059669">+25</span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:5px 0;border-bottom:1px solid #e2e8f0">
    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">とくこう</span>
    <div style="flex:1;background:#eee;border-radius:4px;height:12px;overflow:hidden;display:flex">
      <div style="width:37.5%;background:linear-gradient(90deg,#c084fc,#7c3aed);height:12px"></div>
      <div style="width:15%;background:linear-gradient(90deg,#c084fc,#7c3aed);height:12px;opacity:0.35"></div>
    </div>
    <span style="width:32px;text-align:right">75</span><span style="width:32px;text-align:right"><strong style="color:#dc2626">105</strong></span><span style="width:40px;text-align:right;font-size:0.82em;font-weight:700;color:#059669">+30</span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:5px 0;border-bottom:1px solid #e2e8f0">
    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">とくぼう</span>
    <div style="flex:1;background:#eee;border-radius:4px;height:12px;overflow:hidden;display:flex">
      <div style="width:43%;background:linear-gradient(90deg,#34d399,#059669);height:12px"></div>
      <div style="width:7.5%;background:linear-gradient(90deg,#34d399,#059669);height:12px;opacity:0.35"></div>
    </div>
    <span style="width:32px;text-align:right">86</span><span style="width:32px;text-align:right"><strong style="color:#dc2626">101</strong></span><span style="width:40px;text-align:right;font-size:0.82em;font-weight:700;color:#059669">+15</span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:5px 0;border-bottom:1px solid #e2e8f0">
    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">すばやさ</span>
    <div style="flex:1;background:#eee;border-radius:4px;height:12px">
      <div style="width:43.5%;background:linear-gradient(90deg,#fbbf24,#d97706);height:12px;border-radius:4px"></div>
    </div>
    <span style="width:32px;text-align:right">87</span><span style="width:32px;text-align:right">87</span><span style="width:40px"></span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:8px 0;font-weight:700">
    <span style="width:72px;min-width:72px;color:#555;white-space:nowrap">合計</span>
    <div style="flex:1"></div>
    <span style="width:32px;text-align:right;color:#2563eb;white-space:nowrap">600</span><span style="width:32px;text-align:right;color:#2563eb;white-space:nowrap">700</span><span style="width:40px;text-align:right;font-size:0.82em;font-weight:700;color:#059669">+100</span>
  </div>
</div>
<!-- gate:rows end id=base_stats -->

<!-- gate:rows start id=type_table facts=e9980f53c524f2238de9477a44c82ab62755b8b5 -->
### タイプ・弱点

<div class="type-row">
  <strong>タイプ（通常・メガセグレイブ）：</strong>
  <img src="/images/types/type-15-dragon.png" alt="ドラゴン" style="width:44px;height:44px;vertical-align:middle;margin:2px" />
  <img src="/images/types/type-14-ice.png" alt="こおり" style="width:44px;height:44px;vertical-align:middle;margin:2px" />
</div>

<div style="overflow-x:auto;margin:12px 0">
<table style="width:100%;border-collapse:collapse;font-size:0.92em;text-align:center">
<thead>
<tr style="background:#f1f5f9">
  <th style="padding:8px 12px;border:1px solid #cbd5e1">弱点（×2）</th>
  <th style="padding:8px 12px;border:1px solid #cbd5e1">耐性（×0.5）</th>
</tr>
</thead>
<tbody>
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <div style="display:flex;flex-wrap:wrap;justify-content:center;gap:6px">
      <span><img src="/images/types/type-01-fighting.png" alt="かくとう" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">かくとう</span>
      <span><img src="/images/types/type-05-rock.png" alt="いわ" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">いわ</span>
      <span><img src="/images/types/type-15-dragon.png" alt="ドラゴン" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">ドラゴン</span>
      <span><img src="/images/types/type-08-steel.png" alt="はがね" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">はがね</span>
      <span><img src="/images/types/type-17-fairy.png" alt="フェアリー" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">フェアリー</span>
    </div>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <div style="display:flex;flex-wrap:wrap;justify-content:center;gap:6px">
      <span><img src="/images/types/type-10-water.png" alt="みず" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">みず</span>
      <span><img src="/images/types/type-12-electric.png" alt="でんき" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">でんき</span>
      <span><img src="/images/types/type-11-grass.png" alt="くさ" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">くさ</span>
    </div>
  </td>
</tr>
</tbody>
</table>
</div>
<!-- gate:rows end id=type_table -->

<!-- gate:rows start id=abilities facts=e9980f53c524f2238de9477a44c82ab62755b8b5 -->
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
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left"><strong>ねつこうかん</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">98.5%</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left">ほのおタイプの技のダメージを受けると攻撃が1段階上がる。やけど状態にならない。</td>
</tr>
<tr>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left"><strong>ねつこうかん</strong><br><span style="font-size:0.8em;color:#64748b">メガセグレイブ（メガ進化後）</span></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">メガ後</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left">ほのおタイプの技のダメージを受けると攻撃が1段階上がる。やけど状態にならない。</td>
</tr>
</tbody>
</table>
</div>

<p style="font-size:0.85em;color:#64748b">採用率5%未満の特性は省略しています。</p>
<!-- gate:rows end id=abilities -->

---

## 主要な技と採用率

<!-- gate:rows start id=move_table facts=e9980f53c524f2238de9477a44c82ab62755b8b5 -->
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
<td style="padding:8px 12px;border:1px solid #cbd5e1"><strong>こおりのつぶて</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-14-ice.png" alt="こおり" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">40</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><strong style="color:#dc2626">93.6%</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">優先度+1。優先度0の技より先に出せる。</td>
</tr>
<tr style="background:#fafafa">
<td style="padding:8px 12px;border:1px solid #cbd5e1"><strong>じしん</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-04-ground.png" alt="じめん" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">100</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><strong style="color:#dc2626">93.4%</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">地中状態の相手には威力が2倍になる。グラスフィールド状態の時、威力が1/2になる。</td>
</tr>
<tr>
<td style="padding:8px 12px;border:1px solid #cbd5e1"><strong>きょけんとつげき</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-15-dragon.png" alt="ドラゴン" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">120</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><strong style="color:#dc2626">80.3%</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">次に自分が行動するまで、自分は無防備状態になる。</td>
</tr>
<tr style="background:#fafafa">
<td style="padding:8px 12px;border:1px solid #cbd5e1"><strong>つららおとし</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-14-ice.png" alt="こおり" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">85</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><strong style="color:#dc2626">48.5%</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">30%の確率で相手をひるませる。</td>
</tr>
<tr>
<td style="padding:8px 12px;border:1px solid #cbd5e1"><strong>つるぎのまい</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-00-normal.png" alt="ノーマル" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">—</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><strong style="color:#dc2626">28.7%</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">自分の攻撃を2段階上げる。</td>
</tr>
<tr style="background:#fafafa">
<td style="padding:8px 12px;border:1px solid #cbd5e1">つららばり</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-14-ice.png" alt="こおり" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">25</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">17.4%</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">2〜5回連続で攻撃する。</td>
</tr>
<tr>
<td style="padding:8px 12px;border:1px solid #cbd5e1">りゅうのまい</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-15-dragon.png" alt="ドラゴン" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">—</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">17.2%</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">自分の攻撃、素早さを1段階上げる。</td>
</tr>
<tr style="background:#fafafa">
<td style="padding:8px 12px;border:1px solid #cbd5e1">かみなりのキバ</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-12-electric.png" alt="でんき" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">65</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">13.1%</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">10%の確率で相手をまひ状態にする。10%の確率で相手をひるませる。</td>
</tr>
</tbody>
</table>
</div>
<!-- gate:rows end id=move_table -->

---

## 主な型

### 型1：メガ・つららおとし型

<div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;padding:16px;margin:16px 0">
<div class="build-header">
  <img src="/images/pokemon/pokemon-0998-00.webp" alt="セグレイブ" style="width:48px;height:48px">
  <strong style="font-size:1.05em">メガ・つららおとし型</strong>
</div>

<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;font-size:0.92em">
<div>
<strong>特性:</strong> ねつこうかん（98.5%）<br>
<strong>性格:</strong> いじっぱり<br>
<strong>EV:</strong> H2-A32-S32<br>
<strong>持ち物:</strong> セグレイブナイト
</div>
<div>
<strong>技構成:</strong><br>
・こおりのつぶて<br>
・きょけんとつげき<br>
・つららおとし<br>
・じしん<br>

</div>
</div>
</div>

<!-- gate:rows start id=card:1 facts=e9980f53c524f2238de9477a44c82ab62755b8b5 -->
**他の型との違い:**

- こだわりハチマキ型との違い：4技は同じで、持ち物がこの型はセグレイブナイト、こだわりハチマキ型はこだわりハチマキ
- メガ・りゅうのまい型との技の違い：この型はつららおとし、メガ・りゅうのまい型はりゅうのまい
<!-- gate:rows end id=card:1 -->

---

### 型2：メガ・りゅうのまい型

<div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;padding:16px;margin:16px 0">
<div class="build-header">
  <img src="/images/pokemon/pokemon-0998-00.webp" alt="セグレイブ" style="width:48px;height:48px">
  <strong style="font-size:1.05em">メガ・りゅうのまい型</strong>
</div>

<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;font-size:0.92em">
<div>
<strong>特性:</strong> ねつこうかん（98.5%）<br>
<strong>性格:</strong> いじっぱり<br>
<strong>EV:</strong> H2-A32-S32<br>
<strong>持ち物:</strong> セグレイブナイト
</div>
<div>
<strong>技構成:</strong><br>
・こおりのつぶて<br>
・きょけんとつげき<br>
・じしん<br>
・りゅうのまい<br>
選択技：つるぎのまい・かみなりのキバ

</div>
</div>
</div>

<!-- gate:rows start id=card:2 facts=e9980f53c524f2238de9477a44c82ab62755b8b5 -->
**他の型との違い:**

- りゅうのまい：この型は4技に入れ、つるぎのまい型では選択技
<!-- gate:rows end id=card:2 -->

---

### 型3：つるぎのまい型

<div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;padding:16px;margin:16px 0">
<div class="build-header">
  <img src="/images/pokemon/pokemon-0998-00.webp" alt="セグレイブ" style="width:48px;height:48px">
  <strong style="font-size:1.05em">つるぎのまい型</strong>
</div>

<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;font-size:0.92em">
<div>
<strong>特性:</strong> ねつこうかん（98.5%）<br>
<strong>性格:</strong> いじっぱり<br>
<strong>EV:</strong> H2-A32-S32<br>
<strong>持ち物:</strong> きあいのタスキ
</div>
<div>
<strong>技構成:</strong><br>
・こおりのつぶて<br>
・きょけんとつげき<br>
・じしん<br>
・つるぎのまい<br>
選択技：つららばり・りゅうのまい・かみなりのキバ

</div>
</div>
</div>

<!-- gate:rows start id=card:3 facts=e9980f53c524f2238de9477a44c82ab62755b8b5 -->
**他の型との違い:**

- つるぎのまい：この型は4技に入れ、メガ・りゅうのまい型では選択技
- 持ち物：きあいのタスキ（HPが満タンの時、一撃でひんしになる技のダメージを受けてもHPを1残して耐える。1度使うと無くなる）
<!-- gate:rows end id=card:3 -->

---

### 型4：こだわりハチマキ型

<div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;padding:16px;margin:16px 0">
<div class="build-header">
  <img src="/images/pokemon/pokemon-0998-00.webp" alt="セグレイブ" style="width:48px;height:48px">
  <strong style="font-size:1.05em">こだわりハチマキ型</strong>
</div>

<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;font-size:0.92em">
<div>
<strong>特性:</strong> ねつこうかん（98.5%）<br>
<strong>性格:</strong> いじっぱり<br>
<strong>EV:</strong> H2-A32-S32<br>
<strong>持ち物:</strong> こだわりハチマキ
</div>
<div>
<strong>技構成:</strong><br>
・こおりのつぶて<br>
・きょけんとつげき<br>
・つららおとし<br>
・じしん<br>

</div>
</div>
</div>

<!-- gate:rows start id=card:4 facts=e9980f53c524f2238de9477a44c82ab62755b8b5 -->
**他の型との違い:**

- メガ・つららおとし型との違い：4技は同じで、持ち物がこの型はこだわりハチマキ、メガ・つららおとし型はセグレイブナイト
- メガ・りゅうのまい型との技の違い：この型はつららおとし、メガ・りゅうのまい型はりゅうのまい
- 持ち物：こだわりハチマキ（同じ技しか出せなくなるが、物理技の威力が1.5倍になる）
<!-- gate:rows end id=card:4 -->

---

### 型による有利不利の違い

<!-- gate:rows start id=arch_grid facts=e9980f53c524f2238de9477a44c82ab62755b8b5 -->
<div style="overflow-x:auto;margin:12px 0">
<table style="width:100%;border-collapse:collapse;font-size:0.9em;text-align:center">
<thead>
<tr>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9;text-align:left">相手（性格・持ち物個体）</th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">メガ・つららおとし型</th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">メガ・りゅうのまい型</th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">つるぎのまい型</th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">こだわりハチマキ型</th>
</tr>
</thead>
<tbody>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">アシレーヌ（ひかえめ・とつげきチョッキ）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">▲</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○※</td><td style="padding:6px 8px;border:1px solid #cbd5e1">▲※</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガガブリアスZ（おくびょう・ガブリアスナイトZ）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ヒードラン（ひかえめ・ふうせん）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">▲</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ラティオス（おくびょう・こだわりメガネ ほか1個体）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガボーマンダ（むじゃき・ボーマンダナイト）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎※</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガカイリュー（ひかえめ・カイリュナイト）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎※</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">カイリュー（いじっぱり・じゃくてんほけん・H32-A32-S2）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎※</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">カイリュー（いじっぱり・じゃくてんほけん・H2-A32-S32）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">▲</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎※</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ブリジュラス（ひかえめ・レッドカード ほか1個体）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ブリジュラス（おだやか・オボンのみ）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガリザードンX（ようき・リザードナイトX）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガリザードンY（ひかえめ・リザードナイトY・H2-C32-S32）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガリザードンY（ひかえめ・リザードナイトY・H32-B22-C12）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガルカリオZ（おくびょう・ルカリオナイトZ）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガルカリオ（ようき・ルカリオナイト）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガギャラドス（いじっぱり・ギャラドスナイト）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">▲</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">▲</td></tr>
<tr class="note"><td colspan="5" style="padding:6px 8px;border:1px solid #cbd5e1;font-size:0.85em;color:#64748b;text-align:left">◎有利 ○やや有利 △五分 ▲やや不利 ×不利。相手の型によって勝敗が割れるため苦手/得意表に載せない相手のうち、自分の型で判定が変わる個体。※＝上の型の技構成に無い選択技での判定</td></tr>
</tbody>
</table>
</div>
<!-- gate:rows end id=arch_grid -->

---

## データ分析：M-8からの技・持ち物・特性・性格採用率の変化

<!-- gate:rows start id=adopt_compare facts=e9980f53c524f2238de9477a44c82ab62755b8b5 -->
<div style="overflow-x:auto;margin:12px 0">
<table style="width:100%;border-collapse:collapse;font-size:0.9em;text-align:center">
<thead><tr><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">技</th><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">M-8採用率</th><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">M-9採用率</th><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">変化</th></tr></thead>
<tbody>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">こおりのつぶて</td><td style="padding:6px 8px;border:1px solid #cbd5e1">90.0%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">93.6%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#059669">+3.6pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">じしん</td><td style="padding:6px 8px;border:1px solid #cbd5e1">89.2%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">93.4%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#059669">+4.2pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">きょけんとつげき</td><td style="padding:6px 8px;border:1px solid #cbd5e1">75.3%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">80.3%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#059669">+5.0pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">つららおとし</td><td style="padding:6px 8px;border:1px solid #cbd5e1">56.2%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">48.5%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-7.7pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">つるぎのまい</td><td style="padding:6px 8px;border:1px solid #cbd5e1">39.5%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">28.7%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-10.8pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">つららばり</td><td style="padding:6px 8px;border:1px solid #cbd5e1">9.9%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">17.4%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#059669">+7.5pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">りゅうのまい</td><td style="padding:6px 8px;border:1px solid #cbd5e1">20.6%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">17.2%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-3.4pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">かみなりのキバ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">10.2%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">13.1%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#059669">+2.9pt</td></tr>
</tbody>
</table>
</div>

<div style="overflow-x:auto;margin:12px 0">
<table style="width:100%;border-collapse:collapse;font-size:0.9em;text-align:center">
<thead><tr><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">持ち物・特性・性格</th><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">M-8採用率</th><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">M-9採用率</th><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">変化</th></tr></thead>
<tbody>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">セグレイブナイト</td><td style="padding:6px 8px;border:1px solid #cbd5e1">46.0%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">36.1%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-9.9pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">きあいのタスキ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">36.0%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">29.5%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-6.5pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">とつげきチョッキ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">上位圏外</td><td style="padding:6px 8px;border:1px solid #cbd5e1">10.2%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">—</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">こだわりハチマキ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">上位圏外</td><td style="padding:6px 8px;border:1px solid #cbd5e1">8.7%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">—</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">いのちのたま</td><td style="padding:6px 8px;border:1px solid #cbd5e1">7.9%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">6.9%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-1.0pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ねつこうかん</td><td style="padding:6px 8px;border:1px solid #cbd5e1">98.3%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">98.5%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#059669">+0.2pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">いじっぱり</td><td style="padding:6px 8px;border:1px solid #cbd5e1">72.0%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">77.3%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#059669">+5.3pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ようき</td><td style="padding:6px 8px;border:1px solid #cbd5e1">25.2%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">20.1%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-5.1pt</td></tr>
<tr class="note"><td colspan="4" style="padding:6px 8px;border:1px solid #cbd5e1;font-size:0.85em;color:#64748b;text-align:left">「上位圏外」は、そのシーズンの採用率上位10件に入っていない項目です。</td></tr>
</tbody>
</table>
</div>
<!-- gate:rows end id=adopt_compare -->

<!-- gate:rows start id=diff_movers facts=e9980f53c524f2238de9477a44c82ab62755b8b5 -->
- つるぎのまい：39.5%→28.7%（-10.8pt）。つるぎのまい型が持ち、メガ・りゅうのまい型でも選択技のため、型の増減とは言えません。
- セグレイブナイト：46.0%→36.1%（-9.9pt）。メガ・つららおとし型、メガ・りゅうのまい型が持つため、型の増減とは言い切れません。
- とつげきチョッキ：上位圏外→10.2%。この記事の型の持ち物には含まれません。
- こだわりハチマキ：上位圏外→8.7%。こだわりハチマキ型だけが持つため、この変化はその型の増減を示します。
- つららおとし：56.2%→48.5%（-7.7pt）。こだわりハチマキ型、メガ・つららおとし型と、記事に載せていない型に共通のため、型の増減とは言えません。
- つららばり：9.9%→17.4%（+7.5pt）。つるぎのまい型の選択技のため、型の増減とは言えません。
- きあいのタスキ：36.0%→29.5%（-6.5pt）。つるぎのまい型が持つほか、記事に載せていない型の個体も持つため、型の増減とは言い切れません。
- いじっぱり：72.0%→77.3%（+5.3pt）。記事のすべての型が選んでいるため、型の増減とは言えません。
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
<!-- gate:rows start id=weak facts=e9980f53c524f2238de9477a44c82ab62755b8b5 -->
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0768-00.webp" alt="グソクムシャ" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">グソクムシャ<br><span style="font-size:0.8em;color:#64748b">メガグソクムシャで判定</span>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">3位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">つるぎのまい型のじしんは乱数4発（70%）。メガグソクムシャのアイアンヘッド（採用率56.7%）は確定2発（セグレイブのきあいのタスキ込み）で、最後は優先度+1のふいうちで先に倒されます。</td>
</tr>
<tr style="background:#fafafa">
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0778-00.webp" alt="ミミッキュ" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">ミミッキュ
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">12位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">メガ・つららおとし型のつららおとしは確定2発。ミミッキュのじゃれつく（採用率96.4%）は確定2発で、S139対S148で後手のため、先に倒されます。</td>
</tr>
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0823-00.webp" alt="アーマーガア" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">アーマーガア
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">14位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">メガ・つららおとし型のつららおとしは確定5発。アーマーガアのボディプレス（採用率69.5%）は確定3発で、S139対S87で先手を取れますが確定数で下回り、先に倒されます。</td>
</tr>
<tr style="background:#fafafa">
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0376-00.webp" alt="メタグロス" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">メタグロス<br><span style="font-size:0.8em;color:#64748b">メガメタグロスで判定</span>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">22位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">メガ・つららおとし型のじしんは確定2発。メガメタグロスのサイコファング（採用率76.4%）は確定2発で、S139対S162で後手のため、先に倒されます。</td>
</tr>
<tr class="note"><td colspan="3" style="padding:6px 12px;border:1px solid #cbd5e1;font-size:0.85em;color:#64748b">※相手は型ごとに判定が最も僅差になる個体。技の採用率は種全体の値（メガ形態も同じ）。自分の技の採用率は「主要な技と採用率」の表を参照。</td></tr>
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
<!-- gate:rows start id=strong facts=e9980f53c524f2238de9477a44c82ab62755b8b5 -->
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0812-00.webp" alt="ゴリランダー" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">ゴリランダー
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">7位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">メガ・りゅうのまい型のきょけんとつげきは確定2発。ゴリランダーの10まんばりき（採用率76.7%）は確定2発で、S139対S107で先手を取り、先に倒せます。</td>
</tr>
<tr style="background:#fafafa">
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0908-00.webp" alt="マスカーニャ" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">マスカーニャ
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">8位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">メガ・つららおとし型のきょけんとつげきは確定1発。マスカーニャのトリプルアクセル（採用率90.4%）は確定2発で、S139対S288（スカーフ込み）で後手ですが確定数で上回り、先に倒せます。</td>
</tr>
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0450-00.webp" alt="カバルドン" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">カバルドン
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">10位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">メガ・りゅうのまい型のきょけんとつげきは確定2発（相手のオボンのみ込み）。カバルドンのじしん（採用率97.6%）は確定2発で、S139対S67で先手を取り、先に倒せます。</td>
</tr>
<tr style="background:#fafafa">
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0380-00.webp" alt="ラティアス" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">ラティアス<br><span style="font-size:0.8em;color:#64748b">メガラティアスで判定</span>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">11位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">メガ・つららおとし型のきょけんとつげきは確定1発。メガラティアスのミストボール（採用率73.0%）は確定2発で、S139対S178で後手ですが確定数で上回り、先に倒せます。</td>
</tr>
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0902-00.webp" alt="イダイトウ(オス)" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">イダイトウ(オス)
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">16位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">つるぎのまい型のきょけんとつげきは確定1発。イダイトウ(オス)のウェーブタックル（採用率94.3%）は確定2発で、S139対S214（スカーフ込み）で後手ですが確定数で上回り、先に倒せます。</td>
</tr>
<tr style="background:#fafafa">
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0472-00.webp" alt="グライオン" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">グライオン
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">18位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">メガ・りゅうのまい型のこおりのつぶては確定2発。グライオンのじしん（採用率92.5%）は確定4発で、優先度+1のこおりのつぶてで先に動き、倒せます。</td>
</tr>
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0894-00.webp" alt="レジエレキ" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">レジエレキ
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">20位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">メガ・つららおとし型のきょけんとつげきは確定1発。レジエレキの10まんボルト（採用率67.5%）は確定3発で、S139対S252で後手ですが確定数で上回り、先に倒せます。</td>
</tr>
<tr style="background:#fafafa">
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0658-01.webp" alt="ゲッコウガ(きずな)" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">ゲッコウガ(きずな)<br><span style="font-size:0.8em;color:#64748b">メガゲッコウガで判定</span>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">24位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">メガ・つららおとし型のきょけんとつげきは確定1発。メガゲッコウガのヘドロウェーブ（採用率76.8%）は確定2発で、S139対S213で後手ですが確定数で上回り、先に倒せます。</td>
</tr>
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0094-00.webp" alt="ゲンガー" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">ゲンガー<br><span style="font-size:0.8em;color:#64748b">メガゲンガーで判定</span>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">26位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">メガ・つららおとし型のきょけんとつげきは確定1発。メガゲンガーのヘドロウェーブ（採用率77.3%）は確定2発で、S139対S200で後手ですが確定数で上回り、先に倒せます。</td>
</tr>
<tr style="background:#fafafa">
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0479-02.webp" alt="ウォッシュロトム" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">ウォッシュロトム
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">34位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">メガ・つららおとし型のきょけんとつげきは乱数2発（>99%）。ウォッシュロトムの10まんボルト（採用率56.2%）は確定3発で、S139対S106で先手を取り、先に倒せます。</td>
</tr>
<tr class="note"><td colspan="3" style="padding:6px 12px;border:1px solid #cbd5e1;font-size:0.85em;color:#64748b">※相手は型ごとに判定が最も僅差になる個体。技の採用率は種全体の値（メガ形態も同じ）。自分の技の採用率は「主要な技と採用率」の表を参照。</td></tr>
<!-- gate:rows end id=strong -->
</tbody>
</table>
</div>

---

## 同居率・パートナー

M-9でセグレイブと同じパーティに入る頻度が高いポケモン（同居率1〜10位）は以下のとおりです。

<div class="partner-grid">
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0730-00.webp" alt="アシレーヌ" loading="lazy">
    <div class="name">アシレーヌ</div>
    <div class="rate">同居率1位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0768-00.webp" alt="グソクムシャ" loading="lazy">
    <div class="name">グソクムシャ</div>
    <div class="rate">同居率2位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0445-00.webp" alt="ガブリアス" loading="lazy">
    <div class="name">ガブリアス</div>
    <div class="rate">同居率3位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0485-00.webp" alt="ヒードラン" loading="lazy">
    <div class="name">ヒードラン</div>
    <div class="rate">同居率4位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0381-00.webp" alt="ラティオス" loading="lazy">
    <div class="name">ラティオス</div>
    <div class="rate">同居率5位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0812-00.webp" alt="ゴリランダー" loading="lazy">
    <div class="name">ゴリランダー</div>
    <div class="rate">同居率6位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0373-00.webp" alt="ボーマンダ" loading="lazy">
    <div class="name">ボーマンダ</div>
    <div class="rate">同居率7位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0450-00.webp" alt="カバルドン" loading="lazy">
    <div class="name">カバルドン</div>
    <div class="rate">同居率8位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0006-00.webp" alt="リザードン" loading="lazy">
    <div class="name">リザードン</div>
    <div class="rate">同居率9位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0149-00.webp" alt="カイリュー" loading="lazy">
    <div class="name">カイリュー</div>
    <div class="rate">同居率10位</div>
  </div>
</div>

<!-- gate:rows start id=partner_grid facts=e9980f53c524f2238de9477a44c82ab62755b8b5 -->
<div style="overflow-x:auto;margin:12px 0">
<table style="width:100%;border-collapse:collapse;font-size:0.9em;text-align:center">
<thead>
<tr>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9;text-align:left">苦手な相手</th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">アシレーヌ<br><span style="font-weight:normal;font-size:0.85em">同居率1位</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">グソクムシャ<br><span style="font-weight:normal;font-size:0.85em">同居率2位・メガグソクムシャで判定</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">ガブリアス<br><span style="font-weight:normal;font-size:0.85em">同居率3位</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">ヒードラン<br><span style="font-weight:normal;font-size:0.85em">同居率4位</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">ラティオス<br><span style="font-weight:normal;font-size:0.85em">同居率5位</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">ゴリランダー<br><span style="font-weight:normal;font-size:0.85em">同居率6位</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">ボーマンダ<br><span style="font-weight:normal;font-size:0.85em">同居率7位・メガボーマンダで判定</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">カバルドン<br><span style="font-weight:normal;font-size:0.85em">同居率8位</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">リザードン<br><span style="font-weight:normal;font-size:0.85em">同居率9位・メガリザードンYで判定</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">カイリュー<br><span style="font-weight:normal;font-size:0.85em">同居率10位</span></th>
</tr>
</thead>
<tbody>
<tr style="background:#eff6ff"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">セグレイブの弱点：いわ技</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td></tr>
<tr style="background:#eff6ff"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">セグレイブの弱点：かくとう技</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td></tr>
<tr style="background:#eff6ff"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">セグレイブの弱点：はがね技</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td></tr>
<tr style="background:#eff6ff"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">セグレイブの弱点：ドラゴン技</td><td style="padding:6px 8px;border:1px solid #cbd5e1">無効</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td></tr>
<tr style="background:#eff6ff"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">セグレイブの弱点：フェアリー技</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">グソクムシャ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">—</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ミミッキュ</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">アーマーガア</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メタグロス</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left"><strong>受けられる相手の数</strong></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎1・○1</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎0・○2</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎0・○0</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎0・○2</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎0・○2</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎0・○0</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎1・○0</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎0・○0</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎1・○1</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎1・○0</td></tr>
<tr class="note"><td colspan="11" style="padding:6px 8px;border:1px solid #cbd5e1;font-size:0.85em;color:#64748b;text-align:left">◎＝苦手表で負ける原因の技と主力技（採用率30%以上の攻撃技）をすべて半減以下で受けられる、○＝負ける原因の技（各相手の先頭の技）を半減以下で受けられる、空欄＝負ける原因の技が等倍以上で通る。青い行＝セグレイブの弱点タイプの技を、◎＝半減以下で受けられる／無効＝無効にできる。—＝相手と同じ種族。列はパートナーの同居率順。メガ石の採用率が50%以上の種はメガ形態で判定。判定した技（先頭が負ける原因の技）：グソクムシャ＝ふいうち・アイアンヘッド・であいがしら・きゅうけつ・とんぼがえり・インファイト；ミミッキュ＝じゃれつく・かげうち・シャドークロー；アーマーガア＝ボディプレス・とんぼがえり；メタグロス＝サイコファング・バレットパンチ・れいとうパンチ・じしん</td></tr>
</tbody>
</table>
</div>
<!-- gate:rows end id=partner_grid -->

---

## まとめ

<!-- gate:rows start id=summary facts=e9980f53c524f2238de9477a44c82ab62755b8b5 -->
**強み**

- 得意な相手は10体です。使用率上位では、ゴリランダー（7位）・カバルドン（10位）にメガ・りゅうのまい型のきょけんとつげき、マスカーニャ（8位）にメガ・つららおとし型のきょけんとつげきで勝てます。
- タイプ相性では、みず・でんき・くさを半減以下で受けられます。

**弱み**

- 苦手な相手は4体です。使用率上位では、グソクムシャ（3位・メガグソクムシャで判定）のアイアンヘッド（最後はふいうち）、ミミッキュ（12位）のじゃれつく、アーマーガア（14位）のボディプレスで先に倒されます。
- 弱点はかくとう・いわ・ドラゴン・はがね・フェアリーです。

**型の違い**

- 「メガ・つららおとし型」：こだわりハチマキ型との違いは4技は同じで、持ち物がこの型はセグレイブナイト、こだわりハチマキ型はこだわりハチマキです。
- 「メガ・りゅうのまい型」：りゅうのまいを4技に入れます（つるぎのまい型では選択技）。
- 「つるぎのまい型」：つるぎのまいを4技に入れます（メガ・りゅうのまい型では選択技）。
- 「こだわりハチマキ型」：メガ・つららおとし型との違いは4技は同じで、持ち物がこの型はこだわりハチマキ、メガ・つららおとし型はセグレイブナイトです。
- 型によって勝敗が変わる相手は「型による有利不利の違い」の表にまとめています。

**M-8からの変化**

- 使用率は25位です（M-8: 15位）。
- 採用率の変化が大きいのはつるぎのまい（39.5%→28.7%、-10.8pt）・セグレイブナイト（46.0%→36.1%、-9.9pt）・とつげきチョッキ（上位圏外→10.2%）です。
<!-- gate:rows end id=summary -->

---

*関連記事：[セグレイブ考察 M-7](/blog/baxcalibur-analysis-m7/)*
