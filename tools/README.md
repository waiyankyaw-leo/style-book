# Generic tools (run from the repo root)

| Command | What it does |
|---|---|
| `python tools/build_site.py` | Builds every brand page and the gallery home page |
| `python tools/make_preview.py designs/X/DESIGN.md designs/X` | Generates `preview.html` and `preview-dark.html` |
| `python tools/verify_previews.py designs/X/DESIGN.md designs/X shots` | Checks the previews draw every token at its value |
| `python tools/refs.py designs/X/DESIGN.md` | Finds `{token}` references that point to nothing |
| `node tools/lint.mjs <pkg folder> designs/X/DESIGN.md` | Runs Google's DESIGN.md linter (`npm i @google/design.md` first) |

Live-site checks are per brand, in `designs/X/checks/`.
