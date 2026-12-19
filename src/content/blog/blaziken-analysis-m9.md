---
title: '【ポケモンチャンピオンズ】バシャーモ 考察 M-9 シーズン 使用率29位の5型解説'
description: 'M-9シーズン使用率29位（M-8: 24位）のバシャーモを考察。フレアドライブ89.0%・インファイト78.3%、持ち物バシャーモナイト69.1%を軸に、メガ・かみなりパンチ・みきり型、メガ・バシャーモナイト・つるぎのまい型など5型を比較し、苦手・得意なポケモンとM-8からの採用率の変化をデータで解説します。'
pubDate: '2026-12-19'
updatedDate: '2026-12-19'
heroImage: '../../assets/hero-blaziken-m9.png'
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
  <img src="/images/pokemon/pokemon-0257-00.webp" alt="バシャーモ" />
  <div>
    <h2 style="margin:0 0 8px">バシャーモ</h2>
    <div style="display:flex;align-items:center;gap:6px;margin-top:6px">
      <img src="/images/types/type-09-fire.png" alt="ほのお" style="width:44px;height:44px" />
      <img src="/images/types/type-01-fighting.png" alt="かくとう" style="width:44px;height:44px" />
    </div>
    <div style="margin-top:8px;font-size:0.9em;color:#555">
      使用率: <strong style="color:#e67e22">29位</strong>（M-8: 24位）　持ち物: <strong>バシャーモナイト 69.1%</strong>
    </div>
  </div>
</div>

※本記事の使用率・採用率データは2026-12-11時点のものです。

<!-- gate:rows start id=intro facts=a414ca85d861e92748d85d4a238dd3ca59328f39 -->
M-9シーズンのバシャーモは使用率29位です（M-8: 24位）。技はフレアドライブ（89.0%）・インファイト（78.3%）の採用率が高く、持ち物はバシャーモナイト（69.1%）が最多です。この記事では、採用率から推定した型を5つ取り上げます。
<!-- gate:rows end id=intro -->

---

## バシャーモの基本スペック

<!-- gate:rows start id=base_stats facts=a414ca85d861e92748d85d4a238dd3ca59328f39 -->
### 種族値（通常→メガバシャーモ）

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
      <div style="width:40%;background:linear-gradient(90deg,#f472b6,#db2777);height:12px;border-radius:4px"></div>
    </div>
    <span style="width:32px;text-align:right">80</span><span style="width:32px;text-align:right">80</span><span style="width:40px"></span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:5px 0;border-bottom:1px solid #e2e8f0">
    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">こうげき</span>
    <div style="flex:1;background:#eee;border-radius:4px;height:12px;overflow:hidden;display:flex">
      <div style="width:60%;background:linear-gradient(90deg,#fb923c,#ea580c);height:12px"></div>
      <div style="width:20%;background:linear-gradient(90deg,#fb923c,#ea580c);height:12px;opacity:0.35"></div>
    </div>
    <span style="width:32px;text-align:right">120</span><span style="width:32px;text-align:right"><strong style="color:#dc2626">160</strong></span><span style="width:40px;text-align:right;font-size:0.82em;font-weight:700;color:#059669">+40</span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:5px 0;border-bottom:1px solid #e2e8f0">
    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">ぼうぎょ</span>
    <div style="flex:1;background:#eee;border-radius:4px;height:12px;overflow:hidden;display:flex">
      <div style="width:35%;background:linear-gradient(90deg,#60a5fa,#2563eb);height:12px"></div>
      <div style="width:5%;background:linear-gradient(90deg,#60a5fa,#2563eb);height:12px;opacity:0.35"></div>
    </div>
    <span style="width:32px;text-align:right">70</span><span style="width:32px;text-align:right"><strong style="color:#dc2626">80</strong></span><span style="width:40px;text-align:right;font-size:0.82em;font-weight:700;color:#059669">+10</span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:5px 0;border-bottom:1px solid #e2e8f0">
    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">とくこう</span>
    <div style="flex:1;background:#eee;border-radius:4px;height:12px;overflow:hidden;display:flex">
      <div style="width:55%;background:linear-gradient(90deg,#c084fc,#7c3aed);height:12px"></div>
      <div style="width:10%;background:linear-gradient(90deg,#c084fc,#7c3aed);height:12px;opacity:0.35"></div>
    </div>
    <span style="width:32px;text-align:right">110</span><span style="width:32px;text-align:right"><strong style="color:#dc2626">130</strong></span><span style="width:40px;text-align:right;font-size:0.82em;font-weight:700;color:#059669">+20</span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:5px 0;border-bottom:1px solid #e2e8f0">
    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">とくぼう</span>
    <div style="flex:1;background:#eee;border-radius:4px;height:12px;overflow:hidden;display:flex">
      <div style="width:35%;background:linear-gradient(90deg,#34d399,#059669);height:12px"></div>
      <div style="width:5%;background:linear-gradient(90deg,#34d399,#059669);height:12px;opacity:0.35"></div>
    </div>
    <span style="width:32px;text-align:right">70</span><span style="width:32px;text-align:right"><strong style="color:#dc2626">80</strong></span><span style="width:40px;text-align:right;font-size:0.82em;font-weight:700;color:#059669">+10</span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:5px 0;border-bottom:1px solid #e2e8f0">
    <span style="width:72px;min-width:72px;color:#555;font-weight:600;white-space:nowrap">すばやさ</span>
    <div style="flex:1;background:#eee;border-radius:4px;height:12px;overflow:hidden;display:flex">
      <div style="width:40%;background:linear-gradient(90deg,#fbbf24,#d97706);height:12px"></div>
      <div style="width:10%;background:linear-gradient(90deg,#fbbf24,#d97706);height:12px;opacity:0.35"></div>
    </div>
    <span style="width:32px;text-align:right">80</span><span style="width:32px;text-align:right"><strong style="color:#dc2626">100</strong></span><span style="width:40px;text-align:right;font-size:0.82em;font-weight:700;color:#059669">+20</span>
  </div>
  <div style="display:flex;align-items:center;gap:4px;padding:8px 0;font-weight:700">
    <span style="width:72px;min-width:72px;color:#555;white-space:nowrap">合計</span>
    <div style="flex:1"></div>
    <span style="width:32px;text-align:right;color:#2563eb;white-space:nowrap">530</span><span style="width:32px;text-align:right;color:#2563eb;white-space:nowrap">630</span><span style="width:40px;text-align:right;font-size:0.82em;font-weight:700;color:#059669">+100</span>
  </div>
</div>
<!-- gate:rows end id=base_stats -->

<!-- gate:rows start id=type_table facts=a414ca85d861e92748d85d4a238dd3ca59328f39 -->
### タイプ・弱点

<div class="type-row">
  <strong>タイプ（通常・メガバシャーモ）：</strong>
  <img src="/images/types/type-09-fire.png" alt="ほのお" style="width:44px;height:44px;vertical-align:middle;margin:2px" />
  <img src="/images/types/type-01-fighting.png" alt="かくとう" style="width:44px;height:44px;vertical-align:middle;margin:2px" />
</div>

<div style="overflow-x:auto;margin:12px 0">
<table style="width:100%;border-collapse:collapse;font-size:0.92em;text-align:center">
<thead>
<tr style="background:#f1f5f9">
  <th style="padding:8px 12px;border:1px solid #cbd5e1">弱点（×2）</th>
  <th style="padding:8px 12px;border:1px solid #cbd5e1">耐性（×0.5）</th>
  <th style="padding:8px 12px;border:1px solid #cbd5e1">耐性（×0.25）</th>
</tr>
</thead>
<tbody>
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <div style="display:flex;flex-wrap:wrap;justify-content:center;gap:6px">
      <span><img src="/images/types/type-10-water.png" alt="みず" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">みず</span>
      <span><img src="/images/types/type-04-ground.png" alt="じめん" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">じめん</span>
      <span><img src="/images/types/type-02-flying.png" alt="ひこう" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">ひこう</span>
      <span><img src="/images/types/type-13-psychic.png" alt="エスパー" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">エスパー</span>
    </div>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <div style="display:flex;flex-wrap:wrap;justify-content:center;gap:6px">
      <span><img src="/images/types/type-09-fire.png" alt="ほのお" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">ほのお</span>
      <span><img src="/images/types/type-11-grass.png" alt="くさ" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">くさ</span>
      <span><img src="/images/types/type-14-ice.png" alt="こおり" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">こおり</span>
      <span><img src="/images/types/type-16-dark.png" alt="あく" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">あく</span>
      <span><img src="/images/types/type-08-steel.png" alt="はがね" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">はがね</span>
    </div>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <div style="display:flex;flex-wrap:wrap;justify-content:center;gap:6px">
      <span><img src="/images/types/type-06-bug.png" alt="むし" style="width:26px;height:26px;vertical-align:middle;margin-right:3px">むし</span>
    </div>
  </td>
</tr>
</tbody>
</table>
</div>
<!-- gate:rows end id=type_table -->

<!-- gate:rows start id=abilities facts=a414ca85d861e92748d85d4a238dd3ca59328f39 -->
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
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left"><strong>かそく</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">98.3%</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left">ターン終わりに素早さが1段階上がる。</td>
</tr>
<tr>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left"><strong>かそく</strong><br><span style="font-size:0.8em;color:#64748b">メガバシャーモ（メガ進化後）</span></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">メガ後</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:left">ターン終わりに素早さが1段階上がる。</td>
</tr>
</tbody>
</table>
</div>

<p style="font-size:0.85em;color:#64748b">採用率5%未満の特性は省略しています。</p>
<!-- gate:rows end id=abilities -->

---

## 主要な技と採用率

<!-- gate:rows start id=move_table facts=a414ca85d861e92748d85d4a238dd3ca59328f39 -->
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
<td style="padding:8px 12px;border:1px solid #cbd5e1"><strong>フレアドライブ</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-09-fire.png" alt="ほのお" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">120</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><strong style="color:#dc2626">89.0%</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">相手に与えたダメージの1/3を自分も受ける。10%の確率で相手をやけど状態にする。使うとこおり状態が治る。</td>
</tr>
<tr style="background:#fafafa">
<td style="padding:8px 12px;border:1px solid #cbd5e1"><strong>インファイト</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-01-fighting.png" alt="かくとう" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">120</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><strong style="color:#dc2626">78.3%</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">自分の防御と特防が1段階下がる。</td>
</tr>
<tr>
<td style="padding:8px 12px;border:1px solid #cbd5e1"><strong>かみなりパンチ</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-12-electric.png" alt="でんき" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">75</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><strong style="color:#dc2626">46.8%</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">10%の確率で相手をまひ状態にする。</td>
</tr>
<tr style="background:#fafafa">
<td style="padding:8px 12px;border:1px solid #cbd5e1"><strong>みきり</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-01-fighting.png" alt="かくとう" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">—</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><strong style="color:#dc2626">43.4%</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">優先度+4。使ったターン中、相手の技から身を守る。連続で使うと成功率が前に使った時の1/3になる。</td>
</tr>
<tr>
<td style="padding:8px 12px;border:1px solid #cbd5e1"><strong>まもる</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-00-normal.png" alt="ノーマル" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">—</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><strong style="color:#dc2626">31.7%</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">優先度+4。使ったターン中、相手の技から身を守る。連続で使うと成功率が前に使った時の1/3になる。</td>
</tr>
<tr style="background:#fafafa">
<td style="padding:8px 12px;border:1px solid #cbd5e1"><strong>つるぎのまい</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-00-normal.png" alt="ノーマル" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">—</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><strong style="color:#dc2626">30.4%</strong></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">自分の攻撃を2段階上げる。</td>
</tr>
<tr>
<td style="padding:8px 12px;border:1px solid #cbd5e1">はたきおとす</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-16-dark.png" alt="あく" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">65</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">17.0%</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">相手が道具を持っていると威力が1.5倍になる。相手の道具を失わせる。</td>
</tr>
<tr style="background:#fafafa">
<td style="padding:8px 12px;border:1px solid #cbd5e1">とびひざげり</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-01-fighting.png" alt="かくとう" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">130</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">13.2%</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">外れるか失敗すると自分の最大HPの1/2のダメージを受ける。</td>
</tr>
<tr>
<td style="padding:8px 12px;border:1px solid #cbd5e1">バトンタッチ</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-00-normal.png" alt="ノーマル" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">—</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">9.3%</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">手持ちの他のポケモンと交代する。能力変化、みがわり等をそのポケモンに引き継ぐ。</td>
</tr>
<tr style="background:#fafafa">
<td style="padding:8px 12px;border:1px solid #cbd5e1">ストーンエッジ</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-05-rock.png" alt="いわ" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">100</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">6.1%</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">きゅうしょアップ＋1で攻撃する。</td>
</tr>
<tr>
<td style="padding:8px 12px;border:1px solid #cbd5e1">いわなだれ</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center"><img src="/images/types/type-05-rock.png" alt="いわ" style="width:28px;height:28px;vertical-align:middle"></td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">75</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">上位圏外</td>
<td style="padding:8px 12px;border:1px solid #cbd5e1;font-size:0.95em">20%の確率で相手をひるませる。</td>
</tr>
</tbody>
</table>
</div>
<!-- gate:rows end id=move_table -->

---

## 主な型

### 型1：メガ・かみなりパンチ・みきり型

<div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;padding:16px;margin:16px 0">
<div class="build-header">
  <img src="/images/pokemon/pokemon-0257-00.webp" alt="バシャーモ" style="width:48px;height:48px">
  <strong style="font-size:1.05em">メガ・かみなりパンチ・みきり型</strong>
</div>

<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;font-size:0.92em">
<div>
<strong>特性:</strong> かそく（98.3%）<br>
<strong>性格:</strong> いじっぱり<br>
<strong>EV:</strong> H2-A32-S32<br>
<strong>持ち物:</strong> バシャーモナイト
</div>
<div>
<strong>技構成:</strong><br>
・フレアドライブ<br>
・インファイト<br>
・かみなりパンチ<br>
・みきり<br>
選択技：まもる

</div>
</div>
</div>

<!-- gate:rows start id=card:1 facts=a414ca85d861e92748d85d4a238dd3ca59328f39 -->
**他の型との違い:**

- メガ・バシャーモナイト・つるぎのまい型との技の違い：この型はかみなりパンチ・みきり、メガ・バシャーモナイト・つるぎのまい型はまもる・つるぎのまい
- 5つの型で最も高い実数値：こうげき233（同じ値の型あり）・ぼうぎょ100（同じ値の型あり）・とくぼう100（同じ値の型あり）・すばやさ152（同じ値の型あり）
<!-- gate:rows end id=card:1 -->

---

### 型2：メガ・バシャーモナイト・つるぎのまい型

<div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;padding:16px;margin:16px 0">
<div class="build-header">
  <img src="/images/pokemon/pokemon-0257-00.webp" alt="バシャーモ" style="width:48px;height:48px">
  <strong style="font-size:1.05em">メガ・バシャーモナイト・つるぎのまい型</strong>
</div>

<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;font-size:0.92em">
<div>
<strong>特性:</strong> かそく（98.3%）<br>
<strong>性格:</strong> いじっぱり<br>
<strong>EV:</strong> H2-A32-S32<br>
<strong>持ち物:</strong> バシャーモナイト
</div>
<div>
<strong>技構成:</strong><br>
・フレアドライブ<br>
・インファイト<br>
・まもる<br>
・つるぎのまい<br>
選択技：かみなりパンチ

</div>
</div>
</div>

<!-- gate:rows start id=card:2 facts=a414ca85d861e92748d85d4a238dd3ca59328f39 -->
**他の型との違い:**

- まもる：この型は4技に入れ、メガ・かみなりパンチ・みきり型、いのちのたま・つるぎのまい型、きあいのタスキ・はたきおとす型では選択技
- 5つの型で最も高い実数値：こうげき233（同じ値の型あり）・ぼうぎょ100（同じ値の型あり）・とくぼう100（同じ値の型あり）・すばやさ152（同じ値の型あり）
<!-- gate:rows end id=card:2 -->

---

### 型3：いのちのたま・つるぎのまい型

<div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;padding:16px;margin:16px 0">
<div class="build-header">
  <img src="/images/pokemon/pokemon-0257-00.webp" alt="バシャーモ" style="width:48px;height:48px">
  <strong style="font-size:1.05em">いのちのたま・つるぎのまい型</strong>
</div>

<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;font-size:0.92em">
<div>
<strong>特性:</strong> かそく（98.3%）<br>
<strong>性格:</strong> いじっぱり<br>
<strong>EV:</strong> H2-A32-S32<br>
<strong>持ち物:</strong> いのちのたま
</div>
<div>
<strong>技構成:</strong><br>
・フレアドライブ<br>
・インファイト<br>
・かみなりパンチ<br>
・つるぎのまい<br>
選択技：はたきおとす・まもる

</div>
</div>
</div>

<!-- gate:rows start id=card:3 facts=a414ca85d861e92748d85d4a238dd3ca59328f39 -->
**他の型との違い:**

- バトンタッチ型との技の違い：この型はインファイト・かみなりパンチ・つるぎのまい、バトンタッチ型はとびひざげり・みきり・バトンタッチ
<!-- gate:rows end id=card:3 -->

---

### 型4：バトンタッチ型

<div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;padding:16px;margin:16px 0">
<div class="build-header">
  <img src="/images/pokemon/pokemon-0257-00.webp" alt="バシャーモ" style="width:48px;height:48px">
  <strong style="font-size:1.05em">バトンタッチ型</strong>
</div>

<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;font-size:0.92em">
<div>
<strong>特性:</strong> かそく（98.3%）<br>
<strong>性格:</strong> いじっぱり<br>
<strong>EV:</strong> H2-A32-S32<br>
<strong>持ち物:</strong> いのちのたま
</div>
<div>
<strong>技構成:</strong><br>
・フレアドライブ<br>
・とびひざげり<br>
・みきり<br>
・バトンタッチ<br>
選択技：はたきおとす

</div>
</div>
</div>

<!-- gate:rows start id=card:4 facts=a414ca85d861e92748d85d4a238dd3ca59328f39 -->
**他の型との違い:**

- 他の型に無い技：とびひざげり・バトンタッチ
<!-- gate:rows end id=card:4 -->

---

### 型5：きあいのタスキ・はたきおとす型

<div style="background:#f8fafc;border:1px solid #e2e8f0;border-radius:8px;padding:16px;margin:16px 0">
<div class="build-header">
  <img src="/images/pokemon/pokemon-0257-00.webp" alt="バシャーモ" style="width:48px;height:48px">
  <strong style="font-size:1.05em">きあいのタスキ・はたきおとす型</strong>
</div>

<div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;font-size:0.92em">
<div>
<strong>特性:</strong> かそく（98.3%）<br>
<strong>性格:</strong> いじっぱり<br>
<strong>EV:</strong> H2-A32-S32<br>
<strong>持ち物:</strong> きあいのタスキ
</div>
<div>
<strong>技構成:</strong><br>
・インファイト<br>
・はたきおとす<br>
・フレアドライブ<br>
・いわなだれ<br>
選択技：じしん・まもる

</div>
</div>
</div>

<!-- gate:rows start id=card:5 facts=a414ca85d861e92748d85d4a238dd3ca59328f39 -->
**他の型との違い:**

- 他の型に無い技：いわなだれ
- はたきおとす：この型は4技に入れ、いのちのたま・つるぎのまい型、バトンタッチ型では選択技
- 持ち物：きあいのタスキ（HPが満タンの時、一撃でひんしになる技のダメージを受けてもHPを1残して耐える。1度使うと無くなる）
<!-- gate:rows end id=card:5 -->

---

### 型による有利不利の違い

<!-- gate:rows start id=arch_grid facts=a414ca85d861e92748d85d4a238dd3ca59328f39 -->
<div style="overflow-x:auto;margin:12px 0">
<table style="width:100%;border-collapse:collapse;font-size:0.9em;text-align:center">
<thead>
<tr>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9;text-align:left">相手（性格・持ち物個体）</th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">メガ・かみなりパンチ・みきり型</th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">メガ・バシャーモナイト・つるぎのまい型</th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">いのちのたま・つるぎのまい型</th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">バトンタッチ型</th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">きあいのタスキ・はたきおとす型</th>
</tr>
</thead>
<tbody>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガガブリアスZ（おくびょう・ガブリアスナイトZ）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">▲</td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ラティオス（おくびょう・こだわりメガネ ほか1個体）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×※</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×※</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ブリジュラス（ひかえめ・レッドカード ほか1個体）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ブリジュラス（おだやか・オボンのみ）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">アーマーガア（わんぱく・ゴツゴツメット）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">△</td><td style="padding:6px 8px;border:1px solid #cbd5e1">△</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">△</td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">イダイトウ(オス)（ようき・こだわりスカーフ）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×※</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×※</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×※</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガルカリオ（ようき・ルカリオナイト）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガギャラドス（いじっぱり・ギャラドスナイト）</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">×</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td></tr>
<tr class="note"><td colspan="6" style="padding:6px 8px;border:1px solid #cbd5e1;font-size:0.85em;color:#64748b;text-align:left">◎有利 ○やや有利 △五分 ▲やや不利 ×不利。相手の型によって勝敗が割れるため苦手/得意表に載せない相手のうち、自分の型で判定が変わる個体。※＝上の型の技構成に無い選択技での判定。採用率10%未満の技が決め手になる個体7件は除く。ミミッキュは相手の型で勝敗が割れ、こちらの型では判定が変わらない</td></tr>
</tbody>
</table>
</div>
<!-- gate:rows end id=arch_grid -->

---

## データ分析：M-8からの技・持ち物・特性・性格採用率の変化

<!-- gate:rows start id=adopt_compare facts=a414ca85d861e92748d85d4a238dd3ca59328f39 -->
<div style="overflow-x:auto;margin:12px 0">
<table style="width:100%;border-collapse:collapse;font-size:0.9em;text-align:center">
<thead><tr><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">技</th><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">M-8採用率</th><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">M-9採用率</th><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">変化</th></tr></thead>
<tbody>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">フレアドライブ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">86.4%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">89.0%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#059669">+2.6pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">インファイト</td><td style="padding:6px 8px;border:1px solid #cbd5e1">75.6%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">78.3%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#059669">+2.7pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">かみなりパンチ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">47.0%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">46.8%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-0.2pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">みきり</td><td style="padding:6px 8px;border:1px solid #cbd5e1">43.1%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">43.4%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#059669">+0.3pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">まもる</td><td style="padding:6px 8px;border:1px solid #cbd5e1">31.8%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">31.7%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-0.1pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">つるぎのまい</td><td style="padding:6px 8px;border:1px solid #cbd5e1">34.4%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">30.4%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-4.0pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">はたきおとす</td><td style="padding:6px 8px;border:1px solid #cbd5e1">上位圏外</td><td style="padding:6px 8px;border:1px solid #cbd5e1">17.0%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">—</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">とびひざげり</td><td style="padding:6px 8px;border:1px solid #cbd5e1">14.2%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">13.2%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-1.0pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">バトンタッチ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">9.9%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">9.3%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-0.6pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ストーンエッジ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">19.1%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">6.1%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-13.0pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">いわなだれ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">6.2%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">上位圏外</td><td style="padding:6px 8px;border:1px solid #cbd5e1">—</td></tr>
<tr class="note"><td colspan="4" style="padding:6px 8px;border:1px solid #cbd5e1;font-size:0.85em;color:#64748b;text-align:left">「上位圏外」は、そのシーズンの採用率上位10件に入っていない項目です。</td></tr>
</tbody>
</table>
</div>

<div style="overflow-x:auto;margin:12px 0">
<table style="width:100%;border-collapse:collapse;font-size:0.9em;text-align:center">
<thead><tr><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">持ち物・特性・性格</th><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">M-8採用率</th><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">M-9採用率</th><th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">変化</th></tr></thead>
<tbody>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">バシャーモナイト</td><td style="padding:6px 8px;border:1px solid #cbd5e1">68.0%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">69.1%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#059669">+1.1pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">いのちのたま</td><td style="padding:6px 8px;border:1px solid #cbd5e1">12.8%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">14.0%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#059669">+1.2pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">きあいのタスキ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">12.4%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">10.5%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-1.9pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">かそく</td><td style="padding:6px 8px;border:1px solid #cbd5e1">98.6%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">98.3%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-0.3pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">いじっぱり</td><td style="padding:6px 8px;border:1px solid #cbd5e1">74.5%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">78.0%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#059669">+3.5pt</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ようき</td><td style="padding:6px 8px;border:1px solid #cbd5e1">16.4%</td><td style="padding:6px 8px;border:1px solid #cbd5e1">14.8%</td><td style="padding:6px 8px;border:1px solid #cbd5e1;color:#dc2626">-1.6pt</td></tr>
</tbody>
</table>
</div>
<!-- gate:rows end id=adopt_compare -->

<!-- gate:rows start id=diff_movers facts=a414ca85d861e92748d85d4a238dd3ca59328f39 -->
- ストーンエッジ：19.1%→6.1%（-13.0pt）。この記事の型の技構成には含まれません。
- はたきおとす：上位圏外→17.0%。きあいのタスキ・はたきおとす型が持ち、いのちのたま・つるぎのまい型、バトンタッチ型でも選択技のため、型の増減とは言えません。
- つるぎのまい：34.4%→30.4%（-4.0pt）。いのちのたま・つるぎのまい型、メガ・バシャーモナイト・つるぎのまい型に共通のため、型の増減とは言えません。
- いじっぱり：74.5%→78.0%（+3.5pt）。記事のすべての型が選んでいるため、型の増減とは言えません。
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
<!-- gate:rows start id=weak facts=a414ca85d861e92748d85d4a238dd3ca59328f39 -->
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0730-00.webp" alt="アシレーヌ" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">アシレーヌ
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">1位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">メガ・かみなりパンチ・みきり型のかみなりパンチは確定2発。アシレーヌのうたかたのアリア（採用率92.1%）は確定1発で、S152対S80で先手を取れますが確定数で下回り、先に倒されます。</td>
</tr>
<tr style="background:#fafafa">
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0373-00.webp" alt="ボーマンダ" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">ボーマンダ<br><span style="font-size:0.8em;color:#64748b">メガボーマンダで判定</span>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">6位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">きあいのタスキ・はたきおとす型のいわなだれは確定4発。メガボーマンダのじしん（採用率82.1%）は確定2発で、S198（上昇後）対S172で先手を取れますが確定数で下回り、先に倒されます。</td>
</tr>
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0149-00.webp" alt="カイリュー" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">カイリュー<br><span style="font-size:0.8em;color:#64748b">メガカイリューで判定</span>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">9位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">きあいのタスキ・はたきおとす型のいわなだれは確定3発。メガカイリューの10まんボルト（採用率21.1%）は確定2発で、S198（上昇後）対S152で先手を取れますが確定数で下回り、先に倒されます。</td>
</tr>
<tr style="background:#fafafa">
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0450-00.webp" alt="カバルドン" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">カバルドン
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">10位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">メガ・かみなりパンチ・みきり型のフレアドライブは確定3発。カバルドンのじしん（採用率97.6%）は確定1発で、S152対S67で先手を取れますが確定数で下回り、先に倒されます。</td>
</tr>
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0380-00.webp" alt="ラティアス" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">ラティアス<br><span style="font-size:0.8em;color:#64748b">メガラティアスで判定</span>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">11位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">いのちのたま・つるぎのまい型の選択技はたきおとすは乱数2発（63%）。メガラティアスのミストボール（採用率73.0%）は確定1発で、S132対S178で後手のため、先に倒されます。</td>
</tr>
<tr style="background:#fafafa">
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0472-00.webp" alt="グライオン" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">グライオン
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">18位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">メガ・バシャーモナイト・つるぎのまい型のフレアドライブは確定3発。グライオンのじしん（採用率92.5%）は確定2発で、S152対S115で先手を取れますが確定数で下回り、先に倒されます。</td>
</tr>
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0376-00.webp" alt="メタグロス" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">メタグロス<br><span style="font-size:0.8em;color:#64748b">メガメタグロスで判定</span>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">22位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">メガ・かみなりパンチ・みきり型のフレアドライブは確定1発。メガメタグロスのじしん（採用率54.0%）は確定1発で、S152対S162で後手のため、先に倒されます。</td>
</tr>
<tr style="background:#fafafa">
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0658-01.webp" alt="ゲッコウガ(きずな)" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">ゲッコウガ(きずな)<br><span style="font-size:0.8em;color:#64748b">メガゲッコウガで判定</span>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">24位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">メガ・かみなりパンチ・みきり型のインファイトは確定2発。メガゲッコウガのヘドロウェーブ（採用率76.8%）は確定2発で、最後は優先度+1のみずしゅりけんで先に倒されます。</td>
</tr>
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0977-00.webp" alt="ヘイラッシャ" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">ヘイラッシャ
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">30位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">バトンタッチ型のとびひざげりは確定2発。ヘイラッシャのウェーブタックル（採用率73.0%）は確定1発で、S132対S55で先手を取れますが確定数で下回り、先に倒されます。</td>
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
<!-- gate:rows start id=strong facts=a414ca85d861e92748d85d4a238dd3ca59328f39 -->
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0768-00.webp" alt="グソクムシャ" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">グソクムシャ<br><span style="font-size:0.8em;color:#64748b">メガグソクムシャで判定</span>
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">3位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">メガ・かみなりパンチ・みきり型のフレアドライブは確定1発。メガグソクムシャのアイアンヘッド（採用率56.7%）は確定2発で、S152対S60で先手を取り、先に倒せます。</td>
</tr>
<tr style="background:#fafafa">
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0485-00.webp" alt="ヒードラン" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">ヒードラン
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">4位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">メガ・かみなりパンチ・みきり型のインファイトは確定1発。ヒードランのだいちのちから（採用率88.2%）は確定1発で、S152対S99で先手を取り、先に倒せます。</td>
</tr>
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0812-00.webp" alt="ゴリランダー" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">ゴリランダー
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">7位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">メガ・かみなりパンチ・みきり型のフレアドライブは確定1発。ゴリランダーの10まんばりき（採用率76.7%）は確定1発で、S152対S107で先手を取り、先に倒せます。</td>
</tr>
<tr style="background:#fafafa">
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0908-00.webp" alt="マスカーニャ" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">マスカーニャ
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">8位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">メガ・バシャーモナイト・つるぎのまい型のフレアドライブは確定2発。マスカーニャのトリプルアクセル（採用率90.4%）は確定2発で、S228（上昇後）対S192で先手を取り、先に倒せます。</td>
</tr>
<tr>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">
    <img src="/images/pokemon/pokemon-0681-00.webp" alt="ギルガルド" style="width:36px;height:36px;vertical-align:middle;margin-right:6px">ギルガルド
  </td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1;text-align:center">27位</td>
  <td style="padding:8px 12px;border:1px solid #cbd5e1">メガ・かみなりパンチ・みきり型のフレアドライブは確定1発。ギルガルドのポルターガイスト（採用率79.9%）は確定1発で、S152対S80で先手を取り、先に倒せます。</td>
</tr>
<tr class="note"><td colspan="3" style="padding:6px 12px;border:1px solid #cbd5e1;font-size:0.85em;color:#64748b">※相手は型ごとに判定が最も僅差になる個体。技の採用率は種全体の値（メガ形態も同じ）。自分の技の採用率は「主要な技と採用率」の表を参照。</td></tr>
<!-- gate:rows end id=strong -->
</tbody>
</table>
</div>

---

## 同居率・パートナー

M-9でバシャーモと同じパーティに入る頻度が高いポケモン（同居率1〜10位）は以下のとおりです。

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
    <img src="/images/pokemon/pokemon-0381-00.webp" alt="ラティオス" loading="lazy">
    <div class="name">ラティオス</div>
    <div class="rate">同居率4位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0908-00.webp" alt="マスカーニャ" loading="lazy">
    <div class="name">マスカーニャ</div>
    <div class="rate">同居率5位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0812-00.webp" alt="ゴリランダー" loading="lazy">
    <div class="name">ゴリランダー</div>
    <div class="rate">同居率6位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0149-00.webp" alt="カイリュー" loading="lazy">
    <div class="name">カイリュー</div>
    <div class="rate">同居率7位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0380-00.webp" alt="ラティアス" loading="lazy">
    <div class="name">ラティアス</div>
    <div class="rate">同居率8位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-1018-00.webp" alt="ブリジュラス" loading="lazy">
    <div class="name">ブリジュラス</div>
    <div class="rate">同居率9位</div>
  </div>
  <div class="partner-card">
    <img src="/images/pokemon/pokemon-0130-00.webp" alt="ギャラドス" loading="lazy">
    <div class="name">ギャラドス</div>
    <div class="rate">同居率10位</div>
  </div>
</div>

<!-- gate:rows start id=partner_grid facts=a414ca85d861e92748d85d4a238dd3ca59328f39 -->
<div style="overflow-x:auto;margin:12px 0">
<table style="width:100%;border-collapse:collapse;font-size:0.9em;text-align:center">
<thead>
<tr>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9;text-align:left">苦手な相手</th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">アシレーヌ<br><span style="font-weight:normal;font-size:0.85em">同居率1位</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">ガブリアス<br><span style="font-weight:normal;font-size:0.85em">同居率2位</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">グソクムシャ<br><span style="font-weight:normal;font-size:0.85em">同居率3位・メガグソクムシャで判定</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">ラティオス<br><span style="font-weight:normal;font-size:0.85em">同居率4位</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">マスカーニャ<br><span style="font-weight:normal;font-size:0.85em">同居率5位</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">ゴリランダー<br><span style="font-weight:normal;font-size:0.85em">同居率6位</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">カイリュー<br><span style="font-weight:normal;font-size:0.85em">同居率7位</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">ラティアス<br><span style="font-weight:normal;font-size:0.85em">同居率8位・メガラティアスで判定</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">ブリジュラス<br><span style="font-weight:normal;font-size:0.85em">同居率9位</span></th>
<th style="padding:6px 8px;border:1px solid #cbd5e1;background:#f1f5f9">ギャラドス<br><span style="font-weight:normal;font-size:0.85em">同居率10位</span></th>
</tr>
</thead>
<tbody>
<tr style="background:#eff6ff"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガバシャーモの弱点：じめん技</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">無効</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">無効</td></tr>
<tr style="background:#eff6ff"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガバシャーモの弱点：ひこう技</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td></tr>
<tr style="background:#eff6ff"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガバシャーモの弱点：みず技</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td></tr>
<tr style="background:#eff6ff"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メガバシャーモの弱点：エスパー技</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">無効</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">アシレーヌ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">—</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ボーマンダ</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">カイリュー</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">—</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">カバルドン</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ラティアス</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">—</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">グライオン</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">メタグロス</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td></tr>
<tr style="background:#fafafa"><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ゲッコウガ(きずな)</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left">ヘイラッシャ</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1"></td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td><td style="padding:6px 8px;border:1px solid #cbd5e1">○</td></tr>
<tr><td style="padding:6px 8px;border:1px solid #cbd5e1;text-align:left"><strong>受けられる相手の数</strong></td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎0・○2</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎0・○1</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎0・○1</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎1・○4</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎2・○7</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎2・○6</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎2・○5</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎0・○4</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎0・○5</td><td style="padding:6px 8px;border:1px solid #cbd5e1">◎2・○5</td></tr>
<tr class="note"><td colspan="11" style="padding:6px 8px;border:1px solid #cbd5e1;font-size:0.85em;color:#64748b;text-align:left">◎＝苦手表で負ける原因の技と主力技（採用率30%以上の攻撃技）をすべて半減以下で受けられる、○＝負ける原因の技（各相手の先頭の技）を半減以下で受けられる、空欄＝負ける原因の技が等倍以上で通る。青い行＝メガバシャーモの弱点タイプの技を、◎＝半減以下で受けられる／無効＝無効にできる。—＝相手と同じ種族。列はパートナーの同居率順。メガ石の採用率が50%以上の種はメガ形態で判定。判定した技（先頭が負ける原因の技）：アシレーヌ＝うたかたのアリア・ムーンフォース・アクアジェット・クイックターン；ボーマンダ＝じしん・すてみタックル・だいもんじ；カイリュー＝10まんボルト・しんそく・じしん・ほのおのパンチ；カバルドン＝じしん；ラティアス＝ミストボール・マジカルフレイム；グライオン＝じしん；メタグロス＝じしん・バレットパンチ・サイコファング・れいとうパンチ；ゲッコウガ(きずな)＝みずしゅりけん・あくのはどう・れいとうビーム・ヘドロウェーブ・なみのり；ヘイラッシャ＝ウェーブタックル・ゆきなだれ・じしん</td></tr>
</tbody>
</table>
</div>
<!-- gate:rows end id=partner_grid -->

---

## まとめ

<!-- gate:rows start id=summary facts=a414ca85d861e92748d85d4a238dd3ca59328f39 -->
**強み**

- 得意な相手は5体です。使用率上位では、グソクムシャ（3位・メガグソクムシャで判定）・ゴリランダー（7位）にメガ・かみなりパンチ・みきり型のフレアドライブ、ヒードラン（4位）にメガ・かみなりパンチ・みきり型のインファイトで勝てます。
- タイプ相性では、ほのお・くさ・こおり・むし・あく・はがねを半減以下で受けられます。

**弱み**

- 苦手な相手は9体です。使用率上位では、アシレーヌ（1位）のうたかたのアリア、ボーマンダ（6位・メガボーマンダで判定）のじしん、カイリュー（9位・メガカイリューで判定）の10まんボルトで先に倒されます。
- 弱点はみず・じめん・ひこう・エスパーです。

**型の違い**

- 「メガ・かみなりパンチ・みきり型」：メガ・バシャーモナイト・つるぎのまい型のまもる・つるぎのまいの代わりにかみなりパンチ・みきりを持ちます。
- 「メガ・バシャーモナイト・つるぎのまい型」：まもるを4技に入れます（メガ・かみなりパンチ・みきり型、いのちのたま・つるぎのまい型、きあいのタスキ・はたきおとす型では選択技）。
- 「いのちのたま・つるぎのまい型」：バトンタッチ型のとびひざげり・みきり・バトンタッチの代わりにインファイト・かみなりパンチ・つるぎのまいを持ちます。
- 「バトンタッチ型」：他の型に無い技はとびひざげり・バトンタッチです。
- 「きあいのタスキ・はたきおとす型」：他の型に無い技はいわなだれです。
- 型によって勝敗が変わる相手は「型による有利不利の違い」の表にまとめています。

**M-8からの変化**

- 使用率は29位です（M-8: 24位）。
- 採用率の変化が大きいのはストーンエッジ（19.1%→6.1%、-13.0pt）・はたきおとす（上位圏外→17.0%）・つるぎのまい（34.4%→30.4%、-4.0pt）です。
<!-- gate:rows end id=summary -->

---

*関連記事：[バシャーモ考察 M-7](/blog/blaziken-analysis-m7/)*
