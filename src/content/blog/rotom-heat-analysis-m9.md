---
title: '【ポケモンチャンピオンズ】ヒートロトム 考察 M-9 シーズン 使用率35位の4型解説'
description: 'M-9シーズン使用率35位（M-8: 26位）のヒートロトムを考察。オーバーヒート97.2%・ボルトチェンジ91.6%・おにび71.7%、持ち物ゴツゴツメット27.5%を軸に、いたみわけ型、オボンのみ型、こだわりスカーフ型など4型を比較し、苦手・得意なポケモンとM-8からの採用率の変化をデータで解説します。'
pubDate: '2026-12-19'
updatedDate: '2026-12-19'
heroImage: '../../assets/hero-rotom-heat-m9.png'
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
  <img src="/images/pokemon/pokemon-0479-01.webp" alt="ヒートロトム" />
  <div>
    <h2 style="margin:0 0 8px">ヒートロトム</h2>
    <div style="display:flex;align-items:center;gap:6px;margin-top:6px">
      <img src="/images/types/type-12-electric.png" alt="でんき" style="width:44px;height:44px" />
      <img src="/images/types/type-09-fire.png" alt="ほのお" style="width:44px;height:44px" />
    </div>
    <div style="margin-top:8px;font-size:0.9em;color:#555">
      使用率: <strong style="color:#e67e22">35位</strong>（M-8: 26位）　持ち物: <strong>ゴツゴツメット 27.5%</strong>
    </div>
  </div>
</div>

※本記事の使用率・採用率データは2026-12-11時点のものです。

<!-- gate:rows start id=intro facts=48f2cb9eb2e51f38efd026fdb6c9daf01c945397 -->
M-9シーズンのヒートロトムは使用率35位です（M-8: 26位）。技はオーバーヒート（97.2%）・ボルトチェンジ（91.6%）・おにび（71.7%）の採用率が高く、持ち物はゴツゴツメット（27.5%）・たべのこし（24.1%）が上位です。この記事では、採用率から推定した型を4つ取り上げます。
<!-- gate:rows end id=intro -->

---

## ヒートロトムの基本スペック

<!-- gate:rows start id=base_stats facts=48f2cb9eb2e51f38efd026fdb6c9daf01c945397 -->
### 種族値

<div style="max-width:480px;margin:16px 0;font-size:0.9em">
  <div style="display:flex;align-items:center;gap:4px;padding:5px 0;border-bottom:1px solid #e2e8f0">
    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">HP</span>
    <div style="flex:1;background:#eee;border-radius:4px;height:12px">
      <div style="width:25%;background:linear-gradient(90deg,#f472b6,#db2777);height:12px;border-radius:4px"></div>
    </div>
    <span style="width:32px;text-align:right">50</span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:5px 0;border-bottom:1px solid #e2e8f0">
    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">こうげき</span>
    <div style="flex:1;background:#eee;border-radius:4px;height:12px">
      <div style="width:32.5%;background:linear-gradient(90deg,#fb923c,#ea580c);height:12px;border-radius:4px"></div>
    </div>
    <span style="width:32px;text-align:right">65</span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:5px 0;border-bottom:1px solid #e2e8f0">
    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">ぼうぎょ</span>
    <div style="flex:1;background:#eee;border-radius:4px;height:12px">
      <div style="width:53.5%;background:linear-gradient(90deg,#60a5fa,#2563eb);height:12px;border-radius:4px"></div>
    </div>
    <span style="width:32px;text-align:right">107</span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:5px 0;border-bottom:1px solid #e2e8f0">
    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">とくこう</span>
    <div style="flex:1;background:#eee;border-radius:4px;height:12px">
      <div style="width:52.5%;background:linear-gradient(90deg,#c084fc,#7c3aed);height:12px;border-radius:4px"></div>
    </div>
    <span style="width:32px;text-align:right">105</span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:5px 0;border-bottom:1px solid #e2e8f0">
    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">とくぼう</span>
    <div style="flex:1;background:#eee;border-radius:4px;height:12px">
      <div style="width:53.5%;background:linear-gradient(90deg,#34d399,#059669);height:12px;border-radius:4px"></div>
    </div>
    <span style="width:32px;text-align:right">107</span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:5px 0;border-bottom:1px solid #e2e8f0">
    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">すばやさ</span>
    <div style="flex:1;background:#eee;border-radius:4px;height:12px">
      <div style="width:43%;background:linear-gradient(90deg,#fbbf24,#d97706);height:12px;border-radius:4px"></div>
    </div>
    <span style="width:32px;text-align:right">86</span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:8px 0;font-weight:700">
    <span style="width:72px;min-width:72px;color:#555;white-space:nowrap">合計</span>
    <div style="flex:1"></div>
    <span style="width:32px;text-align:right;color:#2563eb;white-space:nowrap">520</span>
  </div>
</div>
<!-- gate:rows end id=base_stats -->

<!-- gate:rows start id=type_table facts=48f2cb9eb2e51f38efd026fdb6c9daf01c945397 -->
### タイプ・弱点

<div class="type-row">
  <strong>タイプ：</strong>
  <img src="/images/types/type-12-electric.png" alt="でんき" style="width:44px;height:44px;vertical-align:middle;margin:2px" />
  <img src="/images/types/type-09-fire.png" alt="ほのお" style="width:44px;height:44px;vertical-align:middle;margin:2px" />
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
      <span><img src="/images/types/type-10-water.png" alt="みず" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">みず</span>
      <span><img src="/images/types/type-05-rock.png" alt="いわ" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">いわ</span>
    </div>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <div style="display:flex;flex-wrap:wrap;justify-content:center;gap:6px">
      <span><img src="/images/types/type-09-fire.png" alt="ほのお" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">ほのお</span>
      <span><img src="/images/types/type-12-electric.png" alt="でんき" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">でんき</span>
      <span><img src="/images/types/type-11-grass.png" alt="くさ" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">くさ</span>
      <span><img src="/images/types/type-14-ice.png" alt="こおり" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">こおり</span>
      <span><img src="/images/types/type-02-flying.png" alt="ひこう" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">ひこう</span>
      <span><img src="/images/types/type-06-bug.png" alt="むし" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">むし</span>
      <span><img src="/images/types/type-17-fairy.png" alt="フェアリー" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">フェアリー</span>
    </div>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <div style="display:flex;flex-wrap:wrap;justify-content:center;gap:6px">
      <span><img src="/images/types/type-08-steel.png" alt="はがね" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">はがね</span>
    </div>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <div style="display:flex;flex-wrap:wrap;justify-content:center;gap:6px">
      <span><img src="/images/types/type-04-ground.png" alt="じめん" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">じめん（特性ふゆう）</span>
    </div>
  </td>
</tr>
</tbody>
</table>
</div>
<!-- gate:rows end id=type_table -->

<!-- gate:rows start id=abilities facts=48f2cb9eb2e51f38efd026fdb6c9daf01c945397 -->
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
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left"><strong>ふゆう</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">100.0%</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left">地面にいないことになり、じめん技・まきびし・どくびし・ねばねばネットが効かない。</td>
</tr>
</tbody>
</table>
</div>
<!-- gate:rows end id=abilities -->

---

## 主要な技と採用率

<!-- gate:rows start id=move_table facts=48f2cb9eb2e51f38efd026fdb6c9daf01c945397 -->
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
<td style="padding:8px 12px;border:1px solid #cbd5e1"><strong>オーバーヒート</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-09-fire.png" alt="ほのお" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">130</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><strong style="color:#dc2626">97.2%</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">自分の特攻を2段階下げる。</td>
</tr>
<tr style="background:#fafafa">
<td style="padding:8px 12px;border:1px solid #cbd5e1"><strong>ボルトチェンジ</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-12-electric.png" alt="でんき" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">70</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><strong style="color:#dc2626">91.6%</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">攻撃した後、手持ちの他のポケモンと交代する。</td>
</tr>
<tr>
<td style="padding:8px 12px;border:1px solid #cbd5e1"><strong>おにび</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-09-fire.png" alt="ほのお" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">—</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><strong style="color:#dc2626">71.7%</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">相手をやけど状態にする。</td>
</tr>
<tr style="background:#fafafa">
<td style="padding:8px 12px;border:1px solid #cbd5e1"><strong>いたみわけ</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-00-normal.png" alt="ノーマル" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">—</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><strong style="color:#dc2626">53.6%</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">自分と相手の残りHPを足して互いに1/2ずつに分ける。</td>
</tr>
<tr>
<td style="padding:8px 12px;border:1px solid #cbd5e1"><strong>10まんボルト</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-12-electric.png" alt="でんき" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">90</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><strong style="color:#dc2626">31.1%</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">10%の確率で相手をまひ状態にする。</td>
</tr>
<tr style="background:#fafafa">
<td style="padding:8px 12px;border:1px solid #cbd5e1">トリック</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-13-psychic.png" alt="エスパー" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">—</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">15.7%</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">相手と自分が持っている道具を入れ替える。</td>
</tr>
<tr>
<td style="padding:8px 12px;border:1px solid #cbd5e1">イカサマ</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-16-dark.png" alt="あく" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">95</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">10.8%</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">自分の攻撃ではなく相手の攻撃の能力値でダメージが決まる。</td>
</tr>
<tr style="background:#fafafa">
<td style="padding:8px 12px;border:1px solid #cbd5e1">わるだくみ</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-16-dark.png" alt="あく" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">—</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">6.0%</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">自分の特攻を2段階上げる。</td>
</tr>
</tbody>
</table>
</div>
<!-- gate:rows end id=move_table -->

---

## 主な型

### 型1：いたみわけ型

<div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;padding:16px;margin:16px 0">
<div class="build-header">
  <img src="/images/pokemon/pokemon-0479-01.webp" alt="ヒートロトム" style="width:48px;height:48px">
  <strong style="font-size:1.05em">いたみわけ型</strong>
</div>

<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;font-size:0.92em">
<div>
<strong>特性:</strong> ふゆう（100.0%）<br>
<strong>性格:</strong> ずぶとい<br>
<strong>EV:</strong> H32-B32-D2<br>
<strong>持ち物:</strong> ゴツゴツメット
</div>
<div>
<strong>技構成:</strong><br>
・いたみわけ<br>
・おにび<br>
・オーバーヒート<br>
・ボルトチェンジ<br>
</div>
</div>
</div>

<!-- gate:rows start id=card:1 facts=48f2cb9eb2e51f38efd026fdb6c9daf01c945397 -->
**他の型との違い:**

- 他の型に無い技：いたみわけ
- 持ち物：ゴツゴツメット（接触技を受けると相手に最大HPの1/6のダメージを与える）
<!-- gate:rows end id=card:1 -->

---

### 型2：オボンのみ型

<div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;padding:16px;margin:16px 0">
<div class="build-header">
  <img src="/images/pokemon/pokemon-0479-01.webp" alt="ヒートロトム" style="width:48px;height:48px">
  <strong style="font-size:1.05em">オボンのみ型</strong>
</div>

<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;font-size:0.92em">
<div>
<strong>特性:</strong> ふゆう（100.0%）<br>
<strong>性格:</strong> ずぶとい<br>
<strong>EV:</strong> H32-B32-D2<br>
<strong>持ち物:</strong> オボンのみ
</div>
<div>
<strong>技構成:</strong><br>
・10まんボルト<br>
・おにび<br>
・オーバーヒート<br>
・ボルトチェンジ<br>
</div>
</div>
</div>

<!-- gate:rows start id=card:2 facts=48f2cb9eb2e51f38efd026fdb6c9daf01c945397 -->
**他の型との違い:**

- いたみわけ型との技の違い：この型は10まんボルト、いたみわけ型はいたみわけ
- 持ち物：オボンのみ（HPが最大HPの1/2以下になった時、最大HPの1/4回復する。1度使うと無くなる）
<!-- gate:rows end id=card:2 -->

---

### 型3：こだわりスカーフ型

<div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;padding:16px;margin:16px 0">
<div class="build-header">
  <img src="/images/pokemon/pokemon-0479-01.webp" alt="ヒートロトム" style="width:48px;height:48px">
  <strong style="font-size:1.05em">こだわりスカーフ型</strong>
</div>

<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;font-size:0.92em">
<div>
<strong>特性:</strong> ふゆう（100.0%）<br>
<strong>性格:</strong> ひかえめ<br>
<strong>EV:</strong> H2-C32-S32<br>
<strong>持ち物:</strong> こだわりスカーフ
</div>
<div>
<strong>技構成:</strong><br>
・10まんボルト<br>
・オーバーヒート<br>
・トリック<br>
・ボルトチェンジ<br>
</div>
</div>
</div>

<!-- gate:rows start id=card:3 facts=48f2cb9eb2e51f38efd026fdb6c9daf01c945397 -->
**他の型との違い:**

- こだわりメガネ型との違い：4技は同じで、持ち物がこの型はこだわりスカーフ、こだわりメガネ型はこだわりメガネ
- オボンのみ型との技の違い：この型はトリック、オボンのみ型はおにび
- 持ち物：こだわりスカーフ（素早さが1.5倍になるが、同じ技しか出せなくなる）
- 4つの型で最も高い実数値：すばやさ207（こだわりスカーフ込み）
<!-- gate:rows end id=card:3 -->

---

### 型4：こだわりメガネ型

<div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;padding:16px;margin:16px 0">
<div class="build-header">
  <img src="/images/pokemon/pokemon-0479-01.webp" alt="ヒートロトム" style="width:48px;height:48px">
  <strong style="font-size:1.05em">こだわりメガネ型</strong>
</div>

<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;font-size:0.92em">
<div>
<strong>特性:</strong> ふゆう（100.0%）<br>
<strong>性格:</strong> ひかえめ<br>
<strong>EV:</strong> H2-C32-S32<br>
<strong>持ち物:</strong> こだわりメガネ
</div>
<div>
<strong>技構成:</strong><br>
・10まんボルト<br>
・オーバーヒート<br>
・トリック<br>
・ボルトチェンジ<br>
</div>
</div>
</div>

<!-- gate:rows start id=card:4 facts=48f2cb9eb2e51f38efd026fdb6c9daf01c945397 -->
**他の型との違い:**

- こだわりスカーフ型との違い：4技は同じで、持ち物がこの型はこだわりメガネ、こだわりスカーフ型はこだわりスカーフ
- オボンのみ型との技の違い：この型はトリック、オボンのみ型はおにび
- 持ち物：こだわりメガネ（同じ技しか出せなくなるが、特殊技の威力が1.5倍になる）
<!-- gate:rows end id=card:4 -->

---

### 型による有利不利の違い

<!-- gate:rows start id=arch_grid facts=48f2cb9eb2e51f38efd026fdb6c9daf01c945397 -->
<div style="overflow-x:auto;margin:12px 0">
<table style="width:100%;border-collapse:collapse;font-size:0.9em;text-align:center">
<thead>
<tr>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9;text-align:left">相手（性格・持ち物個体）</th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">いたみわけ型</th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">オボンのみ型</th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">こだわりスカーフ型</th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">こだわりメガネ型</th>
</tr>
</thead>
<tbody>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ヒードラン（ひかえめ・ふうせん）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">▲</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガボーマンダ（いじっぱり・ボーマンダナイト ほか1個体）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">△</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガボーマンダ（むじゃき・ボーマンダナイト）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">▲</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">△</td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">カイリュー（いじっぱり・じゃくてんほけん）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">▲</td><td style="padding:6px 8px;border:1px solid #cbd5e1">▲</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">カバルドン（わんぱく・オボンのみ）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">△</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ミミッキュ（いじっぱり・いのちのたま ほか1個体）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">▲</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ブリジュラス（ひかえめ・レッドカード）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">▲</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ブリジュラス（ひかえめ・しろいハーブ）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">▲</td><td style="padding:6px 8px;border:1px solid #cbd5e1">▲</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ブリジュラス（おだやか・オボンのみ）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">▲</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガリザードンY（ひかえめ・リザードナイトY・H2-C32-S32）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガリザードンY（ひかえめ・リザードナイトY・H32-B22-C12）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">▲</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガルカリオ（ようき・ルカリオナイト）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ギャラドス（いじっぱり・ゴツゴツメット）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガギャラドス（いじっぱり・ギャラドスナイト）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td></tr>
<tr class="note"><td colspan="5" style="padding:6px 8px;border:1px solid #cbd5e1;font-size:0.85em;color:#64748b;text-align:left">◎有利 ○やや有利 △五分 ▲やや不利 ×不利。相手の型によって勝敗が割れるため苦手/得意表に載せない相手のうち、自分の型で判定が変わる個体</td></tr>
</tbody>
</table>
</div>
<!-- gate:rows end id=arch_grid -->

---

## データ分析：M-8からの技・持ち物・特性・性格採用率の変化

<!-- gate:rows start id=adopt_compare facts=48f2cb9eb2e51f38efd026fdb6c9daf01c945397 -->
<div style="overflow-x:auto;margin:12px 0">
<table style="width:100%;border-collapse:collapse;font-size:0.9em;text-align:center">
<thead><tr><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">技</th><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">M-8採用率</th><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">M-9採用率</th><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">変化</th></tr></thead>
<tbody>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">オーバーヒート</td><td style="padding:6px 8px;border:1px solid #cbd5e1">96.3%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">97.2%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#059669">+0.9pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ボルトチェンジ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">84.2%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">91.6%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#059669">+7.4pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">おにび</td><td style="padding:6px 8px;border:1px solid #cbd5e1">75.6%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">71.7%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-3.9pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">いたみわけ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">54.6%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">53.6%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-1.0pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">10まんボルト</td><td style="padding:6px 8px;border:1px solid #cbd5e1">28.9%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">31.1%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#059669">+2.2pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">トリック</td><td style="padding:6px 8px;border:1px solid #cbd5e1">9.9%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">15.7%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#059669">+5.8pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">イカサマ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">9.5%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">10.8%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#059669">+1.3pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">わるだくみ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">13.8%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">6.0%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-7.8pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ほうでん</td><td style="padding:6px 8px;border:1px solid #cbd5e1">6.1%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">4.5%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-1.6pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">みがわり</td><td style="padding:6px 8px;border:1px solid #cbd5e1">6.0%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">上位圏外</td><td style="padding:6px 8px;border:1px solid #cbd5e1">—</td></tr>
<tr class="note"><td colspan="4" style="padding:6px 8px;border:1px solid #cbd5e1;font-size:0.85em;color:#64748b;text-align:left">「上位圏外」は、そのシーズンの採用率上位10件に入っていない項目です。</td></tr>
</tbody>
</table>
</div>

<div style="overflow-x:auto;margin:12px 0">
<table style="width:100%;border-collapse:collapse;font-size:0.9em;text-align:center">
<thead><tr><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">持ち物・特性・性格</th><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">M-8採用率</th><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">M-9採用率</th><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">変化</th></tr></thead>
<tbody>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ゴツゴツメット</td><td style="padding:6px 8px;border:1px solid #cbd5e1">27.6%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">27.5%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-0.1pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">たべのこし</td><td style="padding:6px 8px;border:1px solid #cbd5e1">28.8%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">24.1%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-4.7pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">オボンのみ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">22.1%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">21.2%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-0.9pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">こだわりメガネ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">上位圏外</td><td style="padding:6px 8px;border:1px solid #cbd5e1">10.4%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">—</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">こだわりスカーフ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">11.0%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">8.4%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-2.6pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ふゆう</td><td style="padding:6px 8px;border:1px solid #cbd5e1">100.0%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">100.0%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#64748b">+0.0pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ずぶとい</td><td style="padding:6px 8px;border:1px solid #cbd5e1">44.9%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">51.4%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#059669">+6.5pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ひかえめ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">23.9%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">24.4%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#059669">+0.5pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">おだやか</td><td style="padding:6px 8px;border:1px solid #cbd5e1">20.2%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">12.9%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-7.3pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">おくびょう</td><td style="padding:6px 8px;border:1px solid #cbd5e1">9.3%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">8.6%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-0.7pt</td></tr>
<tr class="note"><td colspan="4" style="padding:6px 8px;border:1px solid #cbd5e1;font-size:0.85em;color:#64748b;text-align:left">「上位圏外」は、そのシーズンの採用率上位10件に入っていない項目です。</td></tr>
</tbody>
</table>
</div>
<!-- gate:rows end id=adopt_compare -->

<!-- gate:rows start id=diff_movers facts=48f2cb9eb2e51f38efd026fdb6c9daf01c945397 -->
- こだわりメガネ：上位圏外→10.4%。こだわりメガネ型だけが持つため、この変化はその型の増減を示します。
- わるだくみ：13.8%→6.0%（-7.8pt）。記事に載せていない型の個体が採用しているもので、記事の型とは関係しません。
- ボルトチェンジ：84.2%→91.6%（+7.4pt）。記事のすべての型に共通のため、型の増減とは言えません。
- おだやか：20.2%→12.9%（-7.3pt）。いたみわけ型の一部の個体が選んでいるもので、型の増減とは言えません。
- ずぶとい：44.9%→51.4%（+6.5pt）。いたみわけ型、オボンのみ型が選んでいるほか、こだわりスカーフ型の一部の個体も選んでいるため、型の増減とは言い切れません。
- トリック：9.9%→15.7%（+5.8pt）。こだわりスカーフ型、こだわりメガネ型に共通のため、型の増減とは言えません。
- たべのこし：28.8%→24.1%（-4.7pt）。いたみわけ型の一部の個体が持つもので、型の増減とは言えません。
- おにび：75.6%→71.7%（-3.9pt）。いたみわけ型、オボンのみ型に共通のため、型の増減とは言えません。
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
<!-- gate:rows start id=weak facts=48f2cb9eb2e51f38efd026fdb6c9daf01c945397 -->
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0730-00.webp" alt="アシレーヌ" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">アシレーヌ
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">1位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">いたみわけ型のボルトチェンジは確定3発。アシレーヌのうたかたのアリア（採用率92.1%）は確定2発で、最後は優先度+1のアクアジェットで先に倒されます。</td>
</tr>
<tr style="background:#fafafa">
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0445-00.webp" alt="ガブリアス" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">ガブリアス<br><span style="font-size:0.8em;color:#64748b">メガガブリアスZで判定</span>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">2位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">こだわりメガネ型の10まんボルトは確定4発。メガガブリアスZのりゅうせいぐん（採用率23.2%）は確定2発で、S138対S223で後手のため、先に倒されます。</td>
</tr>
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0381-00.webp" alt="ラティオス" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">ラティオス
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">5位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">こだわりメガネ型の10まんボルトは乱数3発（94%）。ラティオスのりゅうせいぐん（採用率92.9%）は確定1発で、S138対S178で後手のため、先に倒されます。</td>
</tr>
<tr style="background:#fafafa">
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0380-00.webp" alt="ラティアス" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">ラティアス<br><span style="font-size:0.8em;color:#64748b">メガラティアスで判定</span>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">11位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">いたみわけ型のボルトチェンジは確定11発。メガラティアスのミストボール（採用率73.0%）は確定3発で、S106対S178で後手のため、先に倒されます。</td>
</tr>
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0006-00.webp" alt="メガリザードンX" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">メガリザードンX
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">15位（リザードナイトX36.8%）</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">いたみわけ型のボルトチェンジは確定4発。メガリザードンXのドラゴンクロー（採用率24.7%）は確定3発で、S106対S167で後手のため、先に倒されます。</td>
</tr>
<tr style="background:#fafafa">
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0902-00.webp" alt="イダイトウ(オス)" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">イダイトウ(オス)
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">16位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">いたみわけ型のボルトチェンジは確定1発。イダイトウ(オス)のウェーブタックル（採用率94.3%）は確定1発で、S106対S214（スカーフ込み）で後手のため、先に倒されます。</td>
</tr>
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0257-00.webp" alt="バシャーモ" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">バシャーモ<br><span style="font-size:0.8em;color:#64748b">メガバシャーモで判定</span>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">29位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">いたみわけ型のボルトチェンジは乱数2発（95%）。メガバシャーモのインファイト（採用率78.3%）は確定2発で、S106対S152で後手のため、先に倒されます。</td>
</tr>
<tr style="background:#fafafa">
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0479-02.webp" alt="ウォッシュロトム" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">ウォッシュロトム
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">34位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">こだわりメガネ型の10まんボルトは確定2発。ウォッシュロトムのハイドロポンプ（採用率98.2%）は乱数1発（81%）で、S138対S106で先手を取れますが確定数で下回り、先に倒されます。</td>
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
<!-- gate:rows start id=strong facts=48f2cb9eb2e51f38efd026fdb6c9daf01c945397 -->
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0768-00.webp" alt="グソクムシャ" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">グソクムシャ<br><span style="font-size:0.8em;color:#64748b">メガグソクムシャで判定</span>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">3位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">こだわりスカーフ型のオーバーヒートは確定1発。メガグソクムシャのふいうち（採用率67.4%）は乱数2発（78%）で、S207（スカーフ込み）対S60で先手を取り、先に倒せます。</td>
</tr>
<tr style="background:#fafafa">
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0812-00.webp" alt="ゴリランダー" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">ゴリランダー
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">7位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">こだわりスカーフ型のオーバーヒートは確定1発。ゴリランダーのドラムアタック（採用率62.2%）は確定2発で、S207（スカーフ込み）対S107で先手を取り、先に倒せます。</td>
</tr>
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0908-00.webp" alt="マスカーニャ" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">マスカーニャ
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">8位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">オボンのみ型の10まんボルトは乱数2発（75%）。マスカーニャのはたきおとす（採用率51.7%）は確定3発で、S106対S192で後手ですが確定数で上回り、先に倒せます。</td>
</tr>
<tr style="background:#fafafa">
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0823-00.webp" alt="アーマーガア" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">アーマーガア
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">14位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">こだわりスカーフ型のオーバーヒートは確定1発。アーマーガアのボディプレス（採用率69.5%）は乱数3発（98%）で、S207（スカーフ込み）対S87で先手を取り、先に倒せます。</td>
</tr>
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0472-00.webp" alt="グライオン" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">グライオン
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">18位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">いたみわけ型のオーバーヒートは確定3発。判定したわんぱく・どくどくだまのグライオンには有効な攻撃技が無く、S106対S115で後手ですが確定数で上回り、先に倒せます。</td>
</tr>
<tr style="background:#fafafa">
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0894-00.webp" alt="レジエレキ" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">レジエレキ
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">20位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">いたみわけ型のオーバーヒートは確定2発。レジエレキの10まんボルト（採用率67.5%）は確定3発で、S106対S252で後手ですが確定数で上回り、先に倒せます。</td>
</tr>
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-1000-00.webp" alt="サーフゴー" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">サーフゴー
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">21位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">いたみわけ型のオーバーヒートは確定1発。サーフゴーのシャドーボール（採用率99.1%）は確定2発で、S106対S149で後手ですが確定数で上回り、先に倒せます。</td>
</tr>
<tr style="background:#fafafa">
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0376-00.webp" alt="メタグロス" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">メタグロス<br><span style="font-size:0.8em;color:#64748b">メガメタグロスで判定</span>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">22位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">いたみわけ型のオーバーヒートは確定1発。メガメタグロスのサイコファング（採用率76.4%）は乱数2発（>99%）で、S106対S162で後手ですが確定数で上回り、先に倒せます。</td>
</tr>
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0681-00.webp" alt="ギルガルド" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">ギルガルド
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">27位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">こだわりスカーフ型のオーバーヒートは乱数1発（75%）。ギルガルドのポルターガイスト（採用率79.9%）は確定1発で、S207（スカーフ込み）対S80で先手を取り、先に倒せます。</td>
</tr>
<tr class="note"><td colspan="3" style="padding:6px 12px;border:1px solid #cbd5e1;font-size:0.85em;color:#64748b">※相手は型ごとに判定が最も僅差になる個体。技の採用率は種全体の値（メガ形態も同じ）。自分の技の採用率は「主要な技と採用率」の表を参照。</td></tr>
<!-- gate:rows end id=strong -->
</tbody>
</table>
</div>

---

## 同居率・パートナー

M-9でヒートロトムと同じパーティに入る頻度が高いポケモン（同居率1〜10位）は以下のとおりです。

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
    <img src="/images/pokemon/pokemon-0768-00.webp" alt="グソクムシャ" loading="lazy">
    <div class="name">グソクムシャ</div>
    <div class="rate">同居率3位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0373-00.webp" alt="ボーマンダ" loading="lazy">
    <div class="name">ボーマンダ</div>
    <div class="rate">同居率4位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0908-00.webp" alt="マスカーニャ" loading="lazy">
    <div class="name">マスカーニャ</div>
    <div class="rate">同居率5位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0381-00.webp" alt="ラティオス" loading="lazy">
    <div class="name">ラティオス</div>
    <div class="rate">同居率6位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0812-00.webp" alt="ゴリランダー" loading="lazy">
    <div class="name">ゴリランダー</div>
    <div class="rate">同居率7位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0376-00.webp" alt="メタグロス" loading="lazy">
    <div class="name">メタグロス</div>
    <div class="rate">同居率8位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0450-00.webp" alt="カバルドン" loading="lazy">
    <div class="name">カバルドン</div>
    <div class="rate">同居率9位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0448-00.webp" alt="ルカリオ" loading="lazy">
    <div class="name">ルカリオ</div>
    <div class="rate">同居率10位</div>
  </div>
</div>

<!-- gate:rows start id=partner_grid facts=48f2cb9eb2e51f38efd026fdb6c9daf01c945397 -->
<div style="overflow-x:auto;margin:12px 0">
<table style="width:100%;border-collapse:collapse;font-size:0.9em;text-align:center">
<thead>
<tr>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9;text-align:left">苦手な相手</th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">アシレーヌ<br><span style="font-weight:normal;font-size:0.85em">同居率1位</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">ガブリアス<br><span style="font-weight:normal;font-size:0.85em">同居率2位</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">グソクムシャ<br><span style="font-weight:normal;font-size:0.85em">同居率3位・メガグソクムシャで判定</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">ボーマンダ<br><span style="font-weight:normal;font-size:0.85em">同居率4位・メガボーマンダで判定</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">マスカーニャ<br><span style="font-weight:normal;font-size:0.85em">同居率5位</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">ラティオス<br><span style="font-weight:normal;font-size:0.85em">同居率6位</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">ゴリランダー<br><span style="font-weight:normal;font-size:0.85em">同居率7位</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">メタグロス<br><span style="font-weight:normal;font-size:0.85em">同居率8位・メガメタグロスで判定</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">カバルドン<br><span style="font-weight:normal;font-size:0.85em">同居率9位</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">ルカリオ<br><span style="font-weight:normal;font-size:0.85em">同居率10位・メガルカリオZで判定</span></th>
</tr>
</thead>
<tbody>
<tr style="background:#eff6ff"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ヒートロトムの弱点：いわ技</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td></tr>
<tr style="background:#eff6ff"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ヒートロトムの弱点：みず技</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">アシレーヌ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">—</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ガブリアス</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">—</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ラティオス</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">—</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ラティアス</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガリザードンX</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">イダイトウ(オス)</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">バシャーモ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ウォッシュロトム</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left"><strong>受けられる相手の数</strong></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎1・○5</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎0・○0</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎0・○4</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎0・○4</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎2・○2</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎3・○2</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎1・○2</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎0・○4</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎0・○0</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎0・○3</td></tr>
<tr class="note"><td colspan="11" style="padding:6px 8px;border:1px solid #cbd5e1;font-size:0.85em;color:#64748b;text-align:left">◎＝苦手表で負ける原因の技と主力技（採用率30%以上の攻撃技）をすべて半減以下で受けられる、○＝負ける原因の技（各相手の先頭の技）を半減以下で受けられる、空欄＝負ける原因の技が等倍以上で通る。青い行＝ヒートロトムの弱点タイプの技を、◎＝半減以下で受けられる／無効＝無効にできる。—＝相手と同じ種族。列はパートナーの同居率順。メガ石の採用率が50%以上の種はメガ形態で判定。メガ形態が複数ある種（メガリザードンX・Yなど）は、その形態の型が多く持つ攻撃技（採用率20%以上）を主力技とする。判定した技（先頭が負ける原因の技）：アシレーヌ＝アクアジェット・ムーンフォース・うたかたのアリア・クイックターン；ガブリアス＝りゅうせいぐん・じしん；ラティオス＝りゅうせいぐん・ラスターパージ・マジカルフレイム・10まんボルト・クイックターン；ラティアス＝ミストボール・マジカルフレイム；メガリザードンX＝ドラゴンクロー・フレアドライブ；イダイトウ(オス)＝ウェーブタックル・おはかまいり・アクアジェット・クイックターン；バシャーモ＝インファイト・フレアドライブ・かみなりパンチ；ウォッシュロトム＝ハイドロポンプ・ボルトチェンジ・10まんボルト</td></tr>
</tbody>
</table>
</div>
<!-- gate:rows end id=partner_grid -->

---

## まとめ

<!-- gate:rows start id=summary facts=48f2cb9eb2e51f38efd026fdb6c9daf01c945397 -->
**強み**

- 得意な相手は9体です。使用率上位では、グソクムシャ（3位・メガグソクムシャで判定）・ゴリランダー（7位）にこだわりスカーフ型のオーバーヒート、マスカーニャ（8位）にオボンのみ型の10まんボルトで勝てます。
- タイプ相性では、ほのお・でんき・くさ・こおり・ひこう・むし・はがね・フェアリーを半減以下、じめんを無効で受けられます。

**弱み**

- 苦手な相手は8体です。使用率上位では、アシレーヌ（1位）のうたかたのアリア（最後はアクアジェット）、ガブリアス（2位・メガガブリアスZで判定）・ラティオス（5位）のりゅうせいぐんで先に倒されます。
- 弱点はみず・いわ（じめんは特性ふゆうで無効）です。

**型の違い**

- 「いたみわけ型」：他の型に無い技はいたみわけです。
- 「オボンのみ型」：いたみわけ型のいたみわけの代わりに10まんボルトを持ちます。
- 「こだわりスカーフ型」：こだわりメガネ型との違いは4技は同じで、持ち物がこの型はこだわりスカーフ、こだわりメガネ型はこだわりメガネです。
- 「こだわりメガネ型」：こだわりスカーフ型との違いは4技は同じで、持ち物がこの型はこだわりメガネ、こだわりスカーフ型はこだわりスカーフです。
- 型によって勝敗が変わる相手は「型による有利不利の違い」の表にまとめています。

**M-8からの変化**

- 使用率は35位です（M-8: 26位）。
- 採用率の変化が大きいのはこだわりメガネ（上位圏外→10.4%）・わるだくみ（13.8%→6.0%、-7.8pt）・ボルトチェンジ（84.2%→91.6%、+7.4pt）です。
<!-- gate:rows end id=summary -->

---

*関連記事：[ヒートロトム考察 M-7](/blog/rotom-heat-analysis-m7/)*
