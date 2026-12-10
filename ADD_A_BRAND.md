# Adding a brand

1. **Scan the site** (real values only: stylesheets + computed styles in a browser). Write `designs/<slug>/DESIGN.md` in the same format as `designs/charleskeith/DESIGN.md`.
2. **Add `designs/<slug>/meta.json`** (take the next free accession number; never reuse or renumber one):
   ```json
   {"accession": "SB-0002", "title": "Brand Name", "category": "Fashion & Retail", "source": "https://...", "scanned": "YYYY-MM-DD", "summary": "<Brand> builds on … It works best for …", "verified": "what you checked"}
   ```
3. **Lint and check references:**
   ```
   node tools/lint.mjs <folder with node_modules/@google/design.md> designs/<slug>/DESIGN.md
   python tools/refs.py designs/<slug>/DESIGN.md
   ```
4. **Generate previews:** `python tools/make_preview.py designs/<slug>/DESIGN.md designs/<slug>`
5. **Verify against the live site:** copy `designs/charleskeith/checks/verify_live.py` to `designs/<slug>/checks/` and change its URLs, selectors and CHECKS list. Run it until every check passes.
6. **Build the site:** `python tools/build_site.py` (adds the brand to the gallery automatically).

Rules: every value measured, nothing guessed; list what you could not measure under Known Gaps; never click consent buttons on the scanned site.

## Preview headlines (optional)

Each preview section opens with a short headline and one or two sentences, like a design review. Add them to `meta.json` as `"preview"`, using only facts from your DESIGN.md. Write them in plain words: no colour codes, and no notes about sources or scanned pages (those stay in the DESIGN.md). Keys: `colors`, `typography`, `buttons`, `forms`, `sale`, `swatches`, `tile`, `header`, `spacing`, `radius`, `elevation`, `responsive`, `sample`.

```json
"preview": {
  "colors": ["One grey for every action, red only for sale", "Dark grey fills every primary button…"]
}
```

A section without an entry shows just its name.

## The preview in the brand's own look

Every preview is drawn in the brand's own look, built only from its DESIGN.md tokens. These rules apply automatically:

- **Top bar:** the section links use the brand's tabs when the file has `tab` and `tab-active` components, otherwise its `nav-link` component.
- **Intro:** a brand with no custom intro still opens with its largest type style, its primary button and its own surfaces.
- **Two themes:** if the site ships light and dark, scan both and add the second theme's colours with a `-light` (or `-dark`) suffix. A site that follows the device setting can be scanned in dark by opening it with the browser's colour scheme set to dark. The brand page then shows a sun/moon switch over the preview.

For a preview as close to the brand as Binance's or Charles & Keith's, add `tools/samples/<slug>.py` (copy one of those two):

| Name | What it does |
|---|---|
| `hero()` | The intro, laid out like the brand's own homepage or storefront, from its components, in our words |
| `parts()` | Component samples and the sample page |
| `FONT_LABEL`, `FONT_STACK` | The font name shown, and the stack used. Never bundle a commercial font: use the site's own fallback, or a free look-alike without naming it |
| `THEMES`, `DEFAULT_THEME` | Which token replaces which in the other theme |
| `WORDMARK` | The colour token for the brand name in the top bar (no logos) |
| `UPPER` | `True` if the brand sets navigation and buttons in capitals |
| `TAB_BAR` | Optional `(width, height, colour token)` for the bar under the active tab, when the brand's own bar is not the default short one |
| `hover_css()` | Optional measured hover and focus states, so the preview reacts like the site |

Never copy the brand's logo or artwork into the preview.
