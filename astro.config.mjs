// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import { satteri } from '@astrojs/markdown-satteri';

const base = process.env.ASTRO_BASE || '/';
const basePrefix = base.replace(/\/$/, '');

// Prefix root-absolute URLs with the configured base path. Astro does this for
// URLs it generates itself, but not for hand-written ones such as
// <img src="/images_common/...">, which break when the site is deployed under a
// sub-path (e.g. ASTRO_BASE=/3dbag-docs).
const withBase = (url) => {
	if (!basePrefix || !url.startsWith('/') || url.startsWith('//')) {
		return url;
	}
	if (url === basePrefix || url.startsWith(`${basePrefix}/`)) {
		return url;
	}
	return basePrefix + url;
};

const prefixBaseUrls = {
	name: 'prefix-base-urls',
	element: {
		filter: ['a', 'img', 'source', 'video', 'audio'],
		visit(node, ctx) {
			for (const name of ['src', 'href', 'poster']) {
				const value = node.properties?.[name];
				if (typeof value === 'string') {
					ctx.setProperty(node, name, withBase(value));
				}
			}
		},
	},
	raw(node, ctx) {
		const value = node.value.replace(
			/\b(src|href|poster)=("|')(\/(?!\/)[^"']*)\2/gi,
			(match, attribute, quote, url) =>
				`${attribute}=${quote}${withBase(url)}${quote}`,
		);
		if (value !== node.value) {
			ctx.replaceNode(node, { type: 'raw', value });
		}
	},
};

// https://astro.build/config
export default defineConfig({
	site: process.env.ASTRO_SITE || 'https://docs.3dbag.nl/',
	base,
	markdown: {
		processor: satteri({ hastPlugins: [prefixBaseUrls] }),
	},
	integrations: [
		starlight({
			title: '3DBAG',
			description: '3DBAG documentation',
			// English is the default language; pages live under /en/ and /nl/.
			defaultLocale: 'en',
			locales: {
				en: { label: 'English', lang: 'en' },
				nl: { label: 'Nederlands', lang: 'nl' },
			},
			social: [
				{ icon: 'twitter', label: 'Twitter', href: 'https://twitter.com/3D_BAG' },
				{ icon: 'github', label: 'GitHub', href: 'https://github.com/tudelft3d' },
			],
			customCss: ['./src/styles/custom.css'],
			components: {
				SiteTitle: './src/components/SiteTitle.astro',
				ThemeProvider: './src/components/ThemeProvider.astro',
			},
			sidebar: [
				{
					label: 'Introduction',
					translations: { nl: 'Introductie' },
					items: [
						{ label: 'Overview', translations: { nl: 'Overzicht' }, slug: 'index' },
						{ label: 'Data Sources', translations: { nl: 'Databronnen' }, slug: 'overview/sources' },
						{ label: 'About Us', translations: { nl: 'Over ons' }, slug: 'overview/group' },
						{ label: 'In the media', translations: { nl: 'In de media' }, slug: 'overview/media' },
						{ label: 'Release Notes', translations: { nl: 'Release-opmerkingen' }, slug: 'overview/release_notes' },
					],
				},
				{
					label: 'Data Schema',
					translations: { nl: 'Dataschema' },
					items: [
						{ label: 'General Concepts', translations: { nl: 'Algemene concepten' }, slug: 'schema/concepts' },
						{ label: 'Data Modelling', translations: { nl: 'Datamodellering' }, slug: 'schema/layers' },
						{ label: 'Data Attributes', translations: { nl: 'Data-attributen' }, slug: 'schema/attributes' },
					],
				},
				{
					label: 'Data Formats',
					translations: { nl: 'Dataformaten' },
					items: [
						{ label: 'Webservices', slug: 'delivery/webservices' },
						{ label: 'GeoPackage', slug: 'delivery/gpkg' },
						{ label: 'FlatGeobuf', slug: 'delivery/fgb' },
						{ label: 'CityJSON', slug: 'delivery/cityjson' },
						{ label: 'Wavefront OBJ', slug: 'delivery/obj' },
						{ label: 'IFC', slug: 'delivery/ifc' },
					],
				},
				{ label: 'Copyright', translations: { nl: 'Gebruiksvoorwaarden' }, slug: 'copyright' },
				{ label: 'Contact', slug: 'contact' },
				{
					label: '3DBAG viewer',
					link: 'https://3dbag.nl/viewer',
					attrs: { target: '_blank', rel: 'external noopener' },
				},
				{
					label: '3DBAG downloads',
					link: 'https://3dbag.nl/download',
					attrs: { target: '_blank', rel: 'external noopener' },
				},
			],
		}),
	],
});
