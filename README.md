# Stylebook · DESIGN.md library

**Website:** https://waiyankyaw-leo.github.io/style-book/ (after GitHub Pages is turned on)

Design systems extracted from real websites as `DESIGN.md` files (Google Stitch format) that AI coding tools can follow. Every value is measured from the live site, not guessed.

> Third-party analyses. Not affiliated with or endorsed by the brands. Names, logos, fonts and photography belong to their owners.

## Layout

| Path | What it is |
|---|---|
| `designs/<brand>/DESIGN.md` | The design system for one brand |
| `designs/<brand>/preview*.html` | Visual catalogs generated from the tokens |
| `designs/<brand>/meta.json` | Title, category, source URL, scan date, verification note |
| `designs/<brand>/checks/` | Brand-specific scripts that compare the file to the live site |
| `tools/` | Generic tools: linter wrapper, reference check, preview and site builders |
| `site.json` | Your brand name, tagline and GitHub repo (used by the site) |
| `index.html` | Generated gallery home page |

## Designs

- [Charles & Keith](designs/charleskeith/DESIGN.md): Fashion & Retail, scanned 2026-12-10, 82 of 82 live checks passed, lint 0 errors

## Use a design

Copy a brand's `DESIGN.md` into your project root and ask your AI tool: *"Build this using DESIGN.md. Use the tokens by name and follow the Do's and Don'ts."*

## Add or fix a design

See [ADD_A_BRAND.md](ADD_A_BRAND.md). Corrections must include the page URL, selector and measured value.

## Build the site

`pip install markdown pyyaml`, then `python tools/build_site.py`.

## License

Not chosen yet. Add a `LICENSE` file before publishing.

## Launch the website (GitHub Pages, free)

1. Push this repo to GitHub.
2. Run `python tools/build_site.py` and commit the generated `index.html` files.
3. On GitHub: **Settings → Pages → Build and deployment → Deploy from a branch → `main` / root**.
4. The site appears at `https://waiyankyaw-leo.github.io/style-book/`. For your own domain, add it under the same Pages settings.

`.nojekyll` tells Pages to serve the files as they are.
