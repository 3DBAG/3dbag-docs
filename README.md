# 3DBAG documentation

## Building with Nix

With flakes enabled, run `nix build` from the repository root to generate the static site in `result/`. This includes the generated documentation and search index. No separate setup is needed.

## Contributing

The documentation is built with [Starlight](https://starlight.astro.build/) (the documentation theme for [Astro](https://astro.build/)), with full-text search powered by [Pagefind](https://pagefind.app/). Read their documentation for the details.

1) Clone the repo.
2) With Nix flakes enabled, run `nix develop` from the repository root. Otherwise, install GNU Make, [uv](https://docs.astral.sh/uv/) and [Node.js](https://nodejs.org/) 24.
3) Set up the project

    `make setup`

4) Edit the pages in `src/content/docs/`.

5) Build the pages locally to generate the attribute and layer pages and the static site.

   `make build`

6) Serve the pages locally (live-reloaded) to see your changes. Both the Dutch and English versions are served from a single server. Go to http://localhost:4321/en/ or http://localhost:4321/nl/.

   `make serve`

   Note: search only works on a built site. Use `make preview` to build and serve the site with working search.

### Theme

The documentation uses the [Starlight](https://starlight.astro.build/) theme. Site configuration (locales, sidebar, branding) lives in `astro.config.mjs`; custom styling in `src/styles/custom.css`; and the header branding in `src/components/SiteTitle.astro`.

### Project layout

```
    astro.config.mjs       # Starlight configuration (locales, sidebar, search)
    src/
      content/
        docs/              # Documentation content per language
             en/
                index.md
                ...
             nl/
                index.md
                ...
      components/          # Component overrides, e.g. the header branding
      styles/              # Custom CSS
    public/                # Static assets copied verbatim to the site root
         images_common/    # Images shared by both languages
         CNAME             # Custom domain
    scripts/               # Utility scripts that generate the attribute/layer pages
```

### Documenting the data attributes

The attribute catalogue is loaded from the [3dbag-specs](https://github.com/3DBAG/3dbag-specs) package. The attribute documentation that is displayed on the website is auto-generated from that catalogue, thus the attribute markdown files are completely overwritten. **Do not edit directly the attribute markdown files!**

The attribute pages are generated with the `generate_attribute_doc.py` script:

`uv run scripts/generate_attribute_doc.py --lang <language id> --root .`

The generated files are written to `src/content/docs/<language id>/schema/attributes.md` and are not tracked in git.

### Documenting data layers

Works the same way as the attributes, but with a different Python script and a JSON catalogue (`layers.json`). The script only replaces the text between the `<!-- start layers ... -->` and `<!-- end layers ... -->` markers in `src/content/docs/<language id>/schema/layers.md`.

## 3DBAG organisation

This software is part of the 3DBAG project. For more information visit the [3DBAG organisation](https://github.com/3DBAG).
