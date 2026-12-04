import { readFileSync } from 'node:fs';
import { getCollection } from 'astro:content';

/** party-suggest/[slug].astro が実際に作るスラッグ。手書きの一覧だと
 * シーズンが変わるたびにずれ、ポケモン情報ページの「軸から構築」が
 * 404 を指したり新規ポケモンで出なかったりしたので、ページと同じ
 * 入力（species.json）から導く。 */
export function partySuggestSlugs(spToSlug: Record<string, string>) {
	const species: { label: string; sp: string; mega: string; rank: number }[] = JSON.parse(
		readFileSync('public/suggest-data/species.json', 'utf-8'),
	);

	const megaCountBySp: Record<string, number> = {};
	for (const s of species) {
		if (s.mega) megaCountBySp[s.sp] = (megaCountBySp[s.sp] ?? 0) + 1;
	}

	const out: { slug: string; s: (typeof species)[number]; baseSlug: string }[] = [];
	const usedSlugs = new Set<string>();
	for (const s of species) {
		const baseSlug = spToSlug[s.sp];
		if (!baseSlug) continue;

		let slug: string;
		if (s.mega) {
			const variant =
				(megaCountBySp[s.sp] ?? 0) > 1 ? /([XYZ])$/.exec(s.label)?.[1]?.toLowerCase() : undefined;
			slug = variant ? `mega-${baseSlug}-${variant}` : `mega-${baseSlug}`;
		} else {
			slug = baseSlug;
		}
		if (usedSlugs.has(slug)) {
			let n = 2;
			while (usedSlugs.has(`${slug}-${n}`)) n++;
			slug = `${slug}-${n}`;
		}
		usedSlugs.add(slug);
		out.push({ slug, s, baseSlug });
	}
	return out;
}

/** 「軸から構築」へのリンクを出してよいスラッグ一式。 */
export async function partySuggestSlugSet(): Promise<Set<string>> {
	const pokemonPages = await getCollection('pokemon');
	const spToSlug: Record<string, string> = {};
	for (const p of pokemonPages) {
		if (!p.data.draft) spToSlug[p.data.pokemonName] = p.id;
	}
	return new Set(partySuggestSlugs(spToSlug).map((e) => e.slug));
}
