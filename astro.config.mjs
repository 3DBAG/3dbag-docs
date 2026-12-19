// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';

// https://astro.build/config
export default defineConfig({
	site: process.env.ASTRO_SITE || 'https://docs.3dbag.nl/',
	base: process.env.ASTRO_BASE || '/',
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
						{ label: 'Data Layers', translations: { nl: 'Datalagen' }, slug: 'schema/layers' },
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
				{ label: 'Viewer', link: 'https://3dbag.nl/viewer', attrs: { target: '_blank', rel: 'noopener' } },
				{ label: 'Downloads', link: 'https://3dbag.nl/download', attrs: { target: '_blank', rel: 'noopener' } },
			],
		}),
	],
});
