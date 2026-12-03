//! simulator/abilities.py の移植（ダメージ計算内の判定は damage.rs 側に既存）。
use crate::damage::{effective_weather, is_contact_move, DMove, Field};
use crate::interner::Sym;
use crate::pack::{Cat, Pack, Ty};
use crate::poke::{apply_status, Poke, TransformBackup, ST_ATK, ST_DEF, ST_SPA, ST_SPD, ST_SPE};
use crate::rng::BRng;

/// さまようたましい で入れ替えられない特性（第9世代の実機の不可リスト。abilities.py WANDERING_SPIRIT_FAIL と同一）。
const WANDERING_SPIRIT_FAIL: [&str; 19] = ["ばけのかわ", "バトルスイッチ", "アイスフェイス", "きずなへんげ", "ぜったいねむり", "うのミサイル", "はらぺこスイッチ", "イリュージョン", "マルチタイプ", "かがくへんかガス", "スワームチェンジ", "ARシステム", "ぎょぐん", "リミットシールド", "ダルマモード", "マイティチェンジ", "ふしぎなまもり", "じんばいったい", "しれいとう"];


/// かたやぶり系
#[inline]
pub fn is_mold(pack: &Pack, p: &Poke) -> bool {
    let l = &pack.sy.l;
    p.ability == l.かたやぶり || p.ability == l.ターボブレイズ || p.ability == l.テラボルテージ
}

/// _apply_forme_type（てんきや/ぎたい）
pub fn apply_forme_type(pack: &Pack, p: &mut Poke, field: &Field) {
    let l = &pack.sy.l;
    let ab = p.ability;
    let new_t = if ab == l.てんきや {
        let w = effective_weather(pack, field, Some(p));
        let we = &pack.sy.we;
        match w {
            Some(x) if x == we.sunny => Some(pack.tc.ほのお),
            Some(x) if x == we.rain => Some(pack.tc.みず),
            Some(x) if x == we.hail => Some(pack.tc.こおり),
            _ => Some(p.base_type1),
        }
    } else if ab == l.ぎたい {
        if field.electric_terrain {
            Some(pack.tc.でんき)
        } else if field.grassy_terrain {
            Some(pack.tc.くさ)
        } else if field.psychic_terrain {
            Some(pack.tc.エスパー)
        } else if field.misty_terrain {
            Some(pack.tc.フェアリー)
        } else {
            Some(p.base_type1)
        }
    } else {
        None
    };
    if let Some(t) = new_t {
        if p.type1 != t || p.type2.is_some() {
            p.type1 = t;
            p.type2 = None;
        }
    }
}

/// entry_ability
pub fn entry_ability(
    pack: &Pack,
    poke: &mut Poke,
    opponent: &mut Poke,
    field: &mut Field,
    mega: bool,
) {
    let l = &pack.sy.l;
    let we = &pack.sy.we;
    let ab = poke.ability;

    let wm = if ab == l.すなおこし {
        Some(we.sandstorm)
    } else if ab == l.ひでり {
        Some(we.sunny)
    } else if ab == l.あめふらし {
        Some(we.rain)
    } else if ab == l.ゆきふらし {
        Some(we.hail)
    } else {
        None
    };
    if let Some(w) = wm {
        if field.weather != Some(w) {
            let rock = if w == we.sandstorm { l.さらさらいわ } else if w == we.sunny { l.あついいわ } else if w == we.rain { l.しめったいわ } else { l.つめたいいわ };
            field.weather = Some(w);
            field.weather_count = if poke.item == Some(rock) { 8 } else { 5 };
        }
    }

    if ab == l.エレキメイカー && !field.electric_terrain {
        crate::items::set_terrain(field, 0, crate::items::terrain_turns(pack, poke.item));
        crate::items::try_terrain_seed(pack, poke, field);
        crate::items::try_terrain_seed(pack, opponent, field);
    }
    if ab == l.グラスメイカー && !field.grassy_terrain {
        crate::items::set_terrain(field, 1, crate::items::terrain_turns(pack, poke.item));
        crate::items::try_terrain_seed(pack, poke, field);
        crate::items::try_terrain_seed(pack, opponent, field);
    }
    if ab == l.サイコメイカー && !field.psychic_terrain {
        crate::items::set_terrain(field, 2, crate::items::terrain_turns(pack, poke.item));
        crate::items::try_terrain_seed(pack, poke, field);
        crate::items::try_terrain_seed(pack, opponent, field);
    }

    // 相手が倒れていて場が空のときは、相手に向く登場時の特性は何もしない（abilities.py と同じ。C01）
    let foe = opponent.is_alive;
    if ab == l.いかく && foe {
        let oab = opponent.ability;
        let atk0 = opponent.stage_attack;
        let mut applied = false;
        if oab == l.ばんけん {
            opponent.stage_attack = std::cmp::min(6, opponent.stage_attack + 1);
        } else if oab == l.びびり {
            opponent.stage_speed = std::cmp::min(6, opponent.stage_speed + 1);
        } else if oab == l.ミラーアーマー {
            reflect_stat_drop(pack, poke, 0, -1);
        } else if oab == l.クリアボディ
            || oab == l.しろいけむり
            || oab == l.かがくへんかガス
            || oab == l.かいりきバサミ
            || oab == l.マイペース
            || oab == l.どんかん
            || oab == l.きもったま
            || oab == l.せいしんりょく
        {
            // 効かない
        } else if oab == l.あまのじゃく {
            opponent.stage_attack = std::cmp::min(6, opponent.stage_attack + 1);
        } else {
            applied = true;
            let before = opponent.stage_attack;
            opponent.stage_attack = std::cmp::max(-6, opponent.stage_attack - 1);
            // まけんき・かちき: いかくで下げられても発動する（実際に下がったときだけ。battle.py と同じ）
            if opponent.stage_attack < before {
                on_stat_lowered(pack, opponent);
            }
        }
        // ビビリだま（abilities.py と同じ条件）
        if opponent.item == Some(l.ビビリだま)
            && opponent.ability != l.ぶきよう
            && opponent.stage_speed < 6
            && !(applied && atk0 <= -6)
        {
            opponent.stage_speed = std::cmp::min(6, opponent.stage_speed + 1);
            opponent.item = None;
            crate::items::on_item_consumed(pack, opponent);
        }
    }

    if ab == l.ダウンロード && foe {
        if opponent.eff_stat(1) < opponent.eff_stat(3) {
            poke.stage_attack = std::cmp::min(6, poke.stage_attack + 1);
        } else {
            poke.stage_sp_attack = std::cmp::min(6, poke.stage_sp_attack + 1);
        }
    }

    if ab == l.とくじょう && !mega {
        poke.stage_sp_attack = std::cmp::min(6, poke.stage_sp_attack + 1);
    }
    if ab == l.スロースタート && !mega {
        poke.slow_start = 5;
    }

    if ab == l.てんきや || ab == l.ぎたい {
        apply_forme_type(pack, poke, field);
    }

    if ab == l.トレース && foe {
        let o = opponent.ability;
        let uncopyable = o == l.トレース
            || o == l.かわりもの
            || o == l.イリュージョン
            || o == l.ばけのかわ
            || o == l.かがくへんかガス;
        // Python: `opponent.ability` が空文字でないこと（未設定は空文字）
        if !pack.intern.resolve(o).is_empty() && !uncopyable {
            poke.ability = o;
        }
    }

    if ab == l.かんろなミツ && foe && !poke.honey_used {
        poke.honey_used = true;
        let oab = opponent.ability;
        if !(oab == l.クリアボディ || oab == l.しろいけむり || oab == l.かいりきバサミ) {
            opponent.stage_evasion = std::cmp::max(-6, opponent.stage_evasion - 1);
        }
    }

    if ab == l.かわりもの && foe && !poke.transformed {
        poke.transform_backup = Some(Box::new(TransformBackup {
            attack: poke.attack,
            defense: poke.defense,
            sp_attack: poke.sp_attack,
            sp_defense: poke.sp_defense,
            speed: poke.speed,
            ability: poke.ability,
            moves: poke.moves.clone(),
            pp: poke.pp.clone(),
        }));
        poke.attack = opponent.attack;
        poke.defense = opponent.defense;
        poke.sp_attack = opponent.sp_attack;
        poke.sp_defense = opponent.sp_defense;
        poke.speed = opponent.speed;
        poke.ability = opponent.ability;
        poke.type1 = opponent.type1;
        poke.type2 = opponent.type2;
        poke.moves = opponent.moves.clone();
        poke.pp = opponent.moves.iter().map(|m| std::cmp::min(5, m.pp.unwrap_or(5))).collect();
        for i in 0..7u8 {
            poke.set_stage(i, opponent.stage(i));
        }
        poke.transformed = true;
    }
}

/// on_after_hit
pub fn on_after_hit(
    pack: &Pack,
    attacker: &mut Poke,
    defender: &mut Poke,
    mv: &DMove,
    field: &Field,
    rng: &mut dyn BRng,
    hp_before: Option<i64>,
) {
    let l = &pack.sy.l;
    let st = &pack.sy.st;
    let ab = defender.ability;
    // 持ち主が倒れても、接触で攻撃側に起きる反応は起きる（abilities.py と同じ。C23）
    let alive = defender.is_alive;

    if alive && ab == l.くだけるよろい && mv.category == Cat::Physical {
        defender.stage_defense = std::cmp::max(-6, defender.stage_defense - 1);
        defender.stage_speed = std::cmp::min(6, defender.stage_speed + 2);
    }

    if ab == l.せいでんき && is_contact_move(pack, mv) && attacker.ability != l.えんかく {
        if rng.random() < 0.30 && apply_status(pack, attacker, st.paralysis, false, Some(field)) {
            synchronize(pack, attacker, defender, st.paralysis, field);
            crate::items::try_cure_berry(pack, attacker);
        }
    }

    if ab == l.ほうし
        && is_contact_move(pack, mv)
        && attacker.ability != l.えんかく
        && attacker.ability != l.ぼうじん
        && !attacker.has_type(pack.tc.くさ)
        && attacker.item != Some(l.ぼうじんゴーグル)
    {
        let r = rng.random();
        let pick = if r < 0.11 {
            Some(st.sleep)
        } else if r < 0.21 {
            Some(st.paralysis)
        } else if r < 0.30 {
            Some(st.poison)
        } else {
            None
        };
        if let Some(s) = pick {
            let ok = !(s == st.sleep && crate::damage::terrain_blocks_sleep(pack, attacker, field))
                && apply_status(pack, attacker, s, false, Some(field));
            if ok && s == st.sleep {
                attacker.sleep_count = rng.randint(2, 4);
                attacker.sleep_acts = 0;
                attacker.sleep_rest = false;
            }
            if ok {
                synchronize(pack, attacker, defender, s, field);
                crate::items::try_cure_berry(pack, attacker);
            }
        }
    }

    if alive && ab == l.でんきにかえる {
        defender.electromorphosis_charged = true;
    }

    let n = mv.name;
    let is_wind = n == l.こごえるかぜ || n == l.ぼうふう || n == l.ふぶき || n == l.ねっぷう
        || n == l.ふきとばし || n == l.おいかぜ || n == l.すなあらし || n == l.はなふぶき
        || n == l.エアカッター;
    if alive && ab == l.ふうりょく && is_wind {
        defender.charged = true;
    }

    // ぎゃくじょう（攻撃でHPが半分以下になった時: 攻撃・特攻・素早さ+1、防御・特防-1。Showdown Anger Shell）
    if alive && ab == l.ぎゃくじょう {
        if let Some(h0) = hp_before {
            if defender.hp <= defender.max_hp / 2 && h0 > defender.max_hp / 2 {
                for (stx, d) in [(ST_ATK, 1), (ST_SPA, 1), (ST_SPE, 1), (ST_DEF, -1), (ST_SPD, -1)] {
                    let v = (defender.stage(stx) + d).clamp(-6, 6);
                    defender.set_stage(stx, v);
                }
            }
        }
    }

    if (ab == l.ねばりかわ || ab == l.ながいしっぽ)
        && is_contact_move(pack, mv)
        && attacker.ability != l.えんかく
    {
        attacker.stage_speed = std::cmp::max(-6, attacker.stage_speed - 1);
    }

    if alive && ab == l.じきゅうりょく {
        defender.stage_defense = std::cmp::min(6, defender.stage_defense + 1);
    }

    let contact = is_contact_move(pack, mv) && attacker.ability != l.えんかく;

    if alive && ab == l.せいぎのこころ && mv.ty == pack.tc.あく {
        defender.stage_attack = std::cmp::min(6, defender.stage_attack + 1);
    }

    // びびり（あく・ゴースト・むし技のダメージで素早さ+1。いかくは entry_ability 側）
    if alive
        && ab == l.びびり
        && (mv.ty == pack.tc.あく || mv.ty == pack.tc.ゴースト || mv.ty == pack.tc.むし)
    {
        defender.stage_speed = std::cmp::min(6, defender.stage_speed + 1);
    }

    // ねつこうかん（ほのお技を受けると攻撃+1。やけど免疫は poke.rs: apply_status 側）
    if alive && ab == l.ねつこうかん && mv.ty == pack.tc.ほのお {
        defender.stage_attack = std::cmp::min(6, defender.stage_attack + 1);
    }

    // みずがため（みず技のダメージで防御+2）
    if alive && ab == l.みずがため && mv.ty == pack.tc.みず {
        defender.stage_defense = std::cmp::min(6, defender.stage_defense + 2);
    }

    // へんしょく（受けた技のタイプに変わる）
    if alive && ab == l.へんしょく && mv.category != Cat::Status && !defender.has_type(mv.ty) {
        defender.type1 = mv.ty;
        defender.type2 = None;
    }

    if contact && attacker.is_alive {
        if ab == l.ほのおのからだ && rng.random() < 0.30 && apply_status(pack, attacker, st.burn, false, Some(field)) {
            synchronize(pack, attacker, defender, st.burn, field);
            crate::items::try_cure_berry(pack, attacker);
        }
        if ab == l.どくのトゲ && rng.random() < 0.30 && apply_status(pack, attacker, st.poison, false, Some(field)) {
            synchronize(pack, attacker, defender, st.poison, field);
            crate::items::try_cure_berry(pack, attacker);
        }
        if ab == l.ぬめぬめ {
            attacker.stage_speed = std::cmp::max(-6, attacker.stage_speed - 1);
        }
        if alive && ab == l.ミイラ && attacker.ability != l.ミイラ && attacker.ability != l.かがくへんかガス {
            attacker.ability = l.ミイラ;
        } else if alive
            && ab == l.さまようたましい
            && !WANDERING_SPIRIT_FAIL.contains(&pack.intern.resolve(attacker.ability))
            && !WANDERING_SPIRIT_FAIL.contains(&pack.intern.resolve(defender.ability))
        {
            std::mem::swap(&mut attacker.ability, &mut defender.ability);
        }
    }

    if attacker.ability == l.どくしゅ
        && contact
        && defender.is_alive
        && rng.random() < 0.30
        && apply_status(pack, defender, st.poison, false, Some(field))
    {
        synchronize(pack, defender, attacker, st.poison, field);
    }

    if attacker.ability == l.あくしゅう
        && defender.is_alive
        && mv.category != Cat::Status
        && rng.random() < 0.10
    {
        defender.flinched = true;
    }

    if attacker.item == Some(l.おうじゃのしるし)
        && defender.is_alive
        && mv.category != Cat::Status
        && defender.ability != l.せいしんりょく
        && defender.ability != l.どんかん
        && rng.random() < 0.10
    {
        defender.flinched = true;
    }
}

/// _rough_skin_recoil
pub fn rough_skin_recoil(pack: &Pack, attacker: &mut Poke, defender: &mut Poke, mv: &DMove, field: &Field) {
    let l = &pack.sy.l;
    let st = &pack.sy.st;
    let ab = defender.ability;
    let enkaku = attacker.ability == l.えんかく;
    let mg = attacker.ability == l.マジックガード;
    if (ab == l.さめはだ || ab == l.てつのとげ) && is_contact_move(pack, mv) && !enkaku && !mg {
        let recoil = std::cmp::max(1, attacker.max_hp / 8);
        attacker.take_damage(recoil);
    }

    // ゴツゴツメット（アイテムなので かたやぶり では無効化されない。削りは1/6）
    if defender.item == Some(pack.sy.it.ゴツゴツメット) && is_contact_move(pack, mv) && !enkaku && !mg {
        let recoil = std::cmp::max(1, attacker.max_hp / 6);
        attacker.take_damage(recoil);
    }
    if ab == l.ゆうばく
        && is_contact_move(pack, mv)
        && !enkaku
        && !mg
        && !defender.is_alive
        && attacker.is_alive
    {
        let recoil = std::cmp::max(1, attacker.max_hp / 4);
        attacker.take_damage(recoil);
    }
    if ab == l.とびだすハバネロ
        && mv.category != Cat::Status
        && apply_status(pack, attacker, st.burn, false, Some(field))
    {
        synchronize(pack, attacker, defender, st.burn, field);
    }
}

pub fn synchronize(pack: &Pack, holder: &Poke, source: &mut Poke, status: Sym, field: &Field) {
    let st = &pack.sy.st;
    if holder.ability != pack.sy.l.シンクロ
        || !(status == st.poison || status == st.badpoison || status == st.paralysis || status == st.burn)
    {
        return;
    }
    if source.is_alive && apply_status(pack, source, status, false, Some(field)) {
        crate::items::try_cure_berry(pack, source);
    }
}

/// 特性で技を無効にしたときの効果（ひらいしん・ちょすい 等）。技の最終タイプで判定（abilities.py on_absorb と同じ）
pub fn on_absorb(pack: &Pack, defender: &mut Poke, mty: Ty) {
    let l = &pack.sy.l;
    let ab = defender.ability;
    if ab == l.ひらいしん && mty == pack.tc.でんき {
        defender.stage_sp_attack = std::cmp::min(6, defender.stage_sp_attack + 1);
    }
    let absorb = if ab == l.ちくでん {
        Some(pack.tc.でんき)
    } else if ab == l.ちょすい || ab == l.かんそうはだ {
        Some(pack.tc.みず)
    } else if ab == l.どしょく {
        Some(pack.tc.じめん)
    } else {
        None
    };
    if let Some(t) = absorb {
        if mty == t && defender.hp < defender.max_hp {
            let heal = std::cmp::max(1, defender.max_hp / 4);
            defender.hp = std::cmp::min(defender.max_hp, defender.hp + heal);
        }
    }
    if ab == l.もらいび && mty == pack.tc.ほのお && !defender.flash_fire_active {
        defender.flash_fire_active = true;
    }
    if ab == l.よびみず && mty == pack.tc.みず {
        defender.stage_sp_attack = std::cmp::min(6, defender.stage_sp_attack + 1);
    }
    if ab == l.でんきエンジン && mty == pack.tc.でんき {
        defender.stage_speed = std::cmp::min(6, defender.stage_speed + 1);
    }
    if ab == l.そうしょく && mty == pack.tc.くさ {
        defender.stage_attack = std::cmp::min(6, defender.stage_attack + 1);
    }
}

pub fn on_defender_ko(pack: &Pack, attacker: &mut Poke, defender: &Poke, damage: i64) {
    if defender.ability == pack.sy.l.とびだすなかみ && damage > 0 && attacker.is_alive {
        attacker.take_damage(damage);
    }
}

pub fn on_ko(pack: &Pack, attacker: &mut Poke) {
    let l = &pack.sy.l;
    let ab = attacker.ability;
    if ab == l.じしんかじょう {
        attacker.stage_attack = std::cmp::min(6, attacker.stage_attack + 1);
    }
    if ab == l.うなぎのぼり {
        // Python: dict の挿入順で max（同値なら先勝ち）＝ A,B,C,D,S の順
        let cand = [
            (ST_ATK, attacker.attack),
            (ST_DEF, attacker.defense),
            (ST_SPA, attacker.sp_attack),
            (ST_SPD, attacker.sp_defense),
            (ST_SPE, attacker.speed),
        ];
        let mut best = cand[0];
        for c in cand.iter().skip(1) {
            if c.1 > best.1 {
                best = *c;
            }
        }
        attacker.set_stage(best.0, std::cmp::min(6, attacker.stage(best.0) + 1));
    }
    if ab == l.きずなへんげ && attacker.is_alive && !attacker.bond_used {
        attacker.bond_used = true;
        for sx in [ST_ATK, ST_SPA, ST_SPE] {
            attacker.set_stage(sx, std::cmp::min(6, attacker.stage(sx) + 1));
        }
    }
}

/// ミラーアーマー で跳ね返された能力低下を受ける（受ける側の特性で防げる。跳ね返しは1回だけ。abilities.py と同じ）
pub fn reflect_stat_drop(pack: &Pack, target: &mut Poke, stat: u8, delta: i32) {
    let l = &pack.sy.l;
    let ab = target.ability;
    if ab == l.クリアボディ || ab == l.しろいけむり {
        return;
    }
    if stat == 0 && ab == l.かいりきバサミ {
        return;
    }
    if stat == 1 && ab == l.はとむね {
        return;
    }
    let d = if ab == l.あまのじゃく { -delta } else { delta };
    let old = target.stage(stat);
    target.set_stage(stat, (old + d).clamp(-6, 6));
    if target.stage(stat) < old {
        on_stat_lowered(pack, target);
    }
}

/// end_of_turn_ability
pub fn end_of_turn_ability(pack: &Pack, p: &mut Poke, field: &Field, rng: &mut dyn BRng) {
    eot_weather_ability(pack, p, field);
    eot_cure_ability(pack, p, field, rng);
    eot_late_ability(pack, p, field, rng);
}

/// abilities.py `eot_weather_ability`（天候の段）
pub fn eot_weather_ability(pack: &Pack, p: &mut Poke, field: &Field) {
    let l = &pack.sy.l;
    let we = &pack.sy.we;
    let ab = p.ability;
    let w = effective_weather(pack, field, Some(p));
    if (ab == l.アイスボディ && w == Some(we.hail)) || (ab == l.あめうけざら && w == Some(we.rain)) {
        let heal = std::cmp::max(1, p.max_hp / 16);
        p.hp = std::cmp::min(p.max_hp, p.hp + heal);
    }
    if ab == l.サンパワー && w == Some(we.sunny) {
        let dmg = std::cmp::max(1, p.max_hp / 8);
        p.take_damage(dmg);
    }
    if ab == l.かんそうはだ {
        if w == Some(we.sunny) {
            let d = std::cmp::max(1, p.max_hp / 8);
            p.take_damage(d);
        } else if w == Some(we.rain) {
            let heal = std::cmp::max(1, p.max_hp / 8);
            p.hp = std::cmp::min(p.max_hp, p.hp + heal);
        }
    }
}

/// abilities.py `eot_cure_ability`（うるおいボディ・だっぴ）
pub fn eot_cure_ability(pack: &Pack, p: &mut Poke, field: &Field, rng: &mut dyn BRng) {
    let l = &pack.sy.l;
    let we = &pack.sy.we;
    let ab = p.ability;
    if ab == l.うるおいボディ
        && effective_weather(pack, field, Some(p)) == Some(we.rain)
        && p.status.is_some()
    {
        p.status = None;
        p.bad_poison_count = 0;
    }
    if ab == l.だっぴ && p.status.is_some() && rng.random() < 0.30 {
        p.status = None;
        p.bad_poison_count = 0;
    }
}

/// abilities.py `eot_late_ability`（かそく・てんきや・しゅうかく・はんすう・ムラっけ・はらぺこスイッチ）
pub fn eot_late_ability(pack: &Pack, p: &mut Poke, field: &Field, rng: &mut dyn BRng) {
    let l = &pack.sy.l;
    let we = &pack.sy.we;
    let ab = p.ability;

    if ab == l.かそく && !p.switched_this_turn {
        p.stage_speed = std::cmp::min(6, p.stage_speed + 1);
    }
    if p.slow_start > 0 {
        p.slow_start -= 1;
    }
    if ab == l.てんきや || ab == l.ぎたい {
        apply_forme_type(pack, p, field);
    }
    if ab == l.しゅうかく && p.item.is_none() && p.last_berry.is_some() {
        if effective_weather(pack, field, Some(p)) == Some(we.sunny) || rng.random() < 0.50 {
            p.item = p.last_berry;
        }
    }
    if p.ruminate_count > 0 {
        p.ruminate_count -= 1;
        if p.ruminate_count == 0 {
            let berry = p.ruminate_berry;
            p.ruminate_berry = None;
            if berry == Some(l.オボンのみ) {
                let h = std::cmp::max(1, p.max_hp / 4);
                p.hp = std::cmp::min(p.max_hp, p.hp + h);
            } else if let Some(b) = berry {
                let stat = if b == l.カムラのみ {
                    Some(ST_SPE)
                } else if b == l.サルのみ {
                    Some(ST_SPA)
                } else if b == l.リュガのみ {
                    Some(ST_DEF)
                } else if b == l.タラプのみ {
                    Some(ST_SPD)
                } else {
                    None
                };
                if let Some(sx) = stat {
                    p.set_stage(sx, std::cmp::min(6, p.stage(sx) + 1));
                }
            }
        }
    }
    if ab == l.ムラっけ {
        // 攻撃・防御・特攻・特防・素早さ（命中・回避は対象外）。abilities.py と同じ乱数の引き方
        let ups: Vec<u8> = (0..5u8).filter(|&i| p.stage(i) < 6).collect();
        let up = if ups.is_empty() { None } else { Some(ups[rng.choice(ups.len())]) };
        let downs: Vec<u8> = (0..5u8).filter(|&i| p.stage(i) > -6 && Some(i) != up).collect();
        let down = if downs.is_empty() { None } else { Some(downs[rng.choice(downs.len())]) };
        if let Some(u) = up {
            p.set_stage(u, std::cmp::min(6, p.stage(u) + 2));
        }
        if let Some(d) = down {
            p.set_stage(d, std::cmp::max(-6, p.stage(d) - 1));
        }
    }
    if ab == l.はらぺこスイッチ {
        p.hangry = !p.hangry;
    }
}

/// on_switch_out
pub fn on_switch_out(pack: &Pack, p: &mut Poke) {
    let l = &pack.sy.l;
    let ab = p.ability;
    if ab == l.マイティチェンジ && !p.hero_forme {
        let nature = p.nature;
        let nat = |k: u8| -> f64 {
            match pack.nature_mods.get(&nature) {
                Some(&(up, dn)) => {
                    if up == k {
                        1.1
                    } else if dn == k {
                        0.9
                    } else {
                        1.0
                    }
                }
                None => 1.0,
            }
        };
        use crate::poke::calc_stat;
        p.attack = calc_stat(160, p.evs[1], 31, nat(0));
        p.defense = calc_stat(97, p.evs[2], 31, nat(1));
        p.sp_attack = calc_stat(106, p.evs[3], 31, nat(2));
        p.sp_defense = calc_stat(87, p.evs[4], 31, nat(3));
        p.speed = calc_stat(100, p.evs[5], 31, nat(4));
        p.hero_forme = true;
    }
    if ab == l.さいせいりょく {
        let heal = p.max_hp / 3;
        p.hp = std::cmp::min(p.max_hp, p.hp + heal);
    }
    if ab == l.しぜんかいふく && p.status.is_some() {
        p.status = None;
        p.bad_poison_count = 0;
    }
}

pub fn on_stat_lowered(pack: &Pack, p: &mut Poke) {
    let l = &pack.sy.l;
    if p.ability == l.かちき {
        p.stage_sp_attack = std::cmp::min(6, p.stage_sp_attack + 2);
    }
    if p.ability == l.まけんき {
        p.stage_attack = std::cmp::min(6, p.stage_attack + 2);
    }
}
