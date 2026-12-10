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

Each preview section opens with a short headline and one or two sentences, like a design review. Add them to `meta.json` as `"preview"`, using only facts from your DESIGN.md. Keys: `colors`, `typography`, `buttons`, `forms`, `sale`, `swatches`, `tile`, `header`, `spacing`, `radius`, `elevation`, `responsive`, `sample`.

```json
"preview": {
  "colors": ["One grey for every action, red only for sale", "Dark grey #333333 fills every primary button…"]
}
```

A section without an entry shows just its name.
