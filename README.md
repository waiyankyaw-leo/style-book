<a href="https://waiyankyaw-leo.github.io/style-book/">
  <img width="1500" alt="Style Book: real design systems, cut from live websites" src="assets/readme/banner.svg" />
</a>

<div align="center">

# Style Book

<strong>Real design systems as DESIGN.md files, measured from live websites.</strong>
<br /><br />

![DESIGN.md count](https://img.shields.io/badge/DESIGN.md%20count-4-c9a877?style=classic)
[![Last update](https://img.shields.io/github/last-commit/waiyankyaw-leo/style-book?label=Last%20update&style=classic)](https://github.com/waiyankyaw-leo/style-book/commits/main)
[![Website](https://img.shields.io/badge/Website-style--book-1f1a14?style=classic)](https://waiyankyaw-leo.github.io/style-book/)
![Free](https://img.shields.io/badge/price-free-2f7d4f?style=classic)

</div>

Copy a `DESIGN.md` into your project, tell your AI agent *"build this page using DESIGN.md"*, and get UI that looks and behaves like the real thing: same colours, type, spacing, buttons and states.

Every value is measured from the live site, not guessed. Free for AI agents to build with, and for anyone who wants to understand in depth how a frontend design system works.

**Browse it:** https://waiyankyaw-leo.github.io/style-book/

## What is DESIGN.md?

A plain-text design system that AI agents read to build consistent UI. It is just a markdown file in the [Google Stitch DESIGN.md format](https://stitch.withgoogle.com/docs/design-md/specification/): tokens at the top, plain-language rules below. No Figma export, no special tooling.

| File | Who reads it | What it defines |
|------|-------------|-----------------|
| `AGENTS.md` | Coding agents | How to build the project |
| `DESIGN.md` | Design agents | How the project should look and feel |

## How to use

1. Pick a style from the [collection](#collection) or the [website](https://waiyankyaw-leo.github.io/style-book/).
2. Copy its `DESIGN.md` into your project root.
3. Ask your AI tool:

   > Build this using DESIGN.md. Use the tokens by name and follow the Do's and Don'ts.

## Collection

### Finance & Crypto

<a href="https://waiyankyaw-leo.github.io/style-book/designs/binance/"><img src="assets/readme/binance.png" alt="Binance preview" width="100%" /></a>

- [**Binance**](designs/binance/DESIGN.md) · [preview](https://waiyankyaw-leo.github.io/style-book/designs/binance/preview.html) - Dark trading screen. Near-black page, cards one shade lighter, one yellow for every action, green and red for price direction. Light theme included.

### Retail & E-commerce

<a href="https://waiyankyaw-leo.github.io/style-book/designs/nike/"><img src="assets/readme/nike.png" alt="Nike preview" width="100%" /></a>

- [**Nike**](designs/nike/DESIGN.md) · [preview](https://waiyankyaw-leo.github.io/style-book/designs/nike/preview.html) - White store where the product photo is the colour. Near-black ink, two greys, full-pill buttons, one medium weight, two oranges for badges and offers.

<a href="https://waiyankyaw-leo.github.io/style-book/designs/charleskeith/"><img src="assets/readme/charleskeith.png" alt="Charles & Keith preview" width="100%" /></a>

- [**Charles & Keith**](designs/charleskeith/DESIGN.md) · [preview](https://waiyankyaw-leo.github.io/style-book/designs/charleskeith/preview.html) - Quiet fashion storefront. Near-black type on white, square photos on flat grey tiles, one red kept for sale prices.

### Media & Consumer Tech

<a href="https://waiyankyaw-leo.github.io/style-book/designs/tiktok/"><img src="assets/readme/tiktok.png" alt="TikTok preview" width="100%" /></a>

- [**TikTok**](designs/tiktok/DESIGN.md) · [preview](https://waiyankyaw-leo.github.io/style-book/designs/tiktok/preview.html) - White page that hands the screen to the videos. See-through greys, soft grey pills behind quiet controls, one pink-red for Log in and Follow. Dark theme included.

## What's inside each DESIGN.md

| # | Section | What it captures |
|---|---------|-----------------|
| 1 | Overview | Mood, density, what the design is for |
| 2 | Colors | Name, hex and where each colour is used |
| 3 | Typography | Font families and the full type scale |
| 4 | Layout | Spacing scale, grid, page widths |
| 5 | Elevation & Depth | Shadows and how surfaces stack |
| 6 | Shapes | Corner radius scale |
| 7 | Components | Buttons, inputs, cards, navigation, with hover and disabled states |
| 8 | Do's and Don'ts | Guardrails that keep the look right |
| 9 | Responsive Behavior | Breakpoints and what changes at each |
| 10 | Iteration Guide | How to extend it without drifting |
| 11 | Known Gaps | What could not be measured, said plainly |

Each brand folder holds:

| File | Purpose |
|------|---------|
| `DESIGN.md` | The design system (what agents read) |
| `preview.html` | Visual catalogue: colours, type, buttons, cards and a sample page, drawn in the brand's own style |
| `preview-<theme>.html` | The same catalogue in the brand's other theme, where it has one |
| `checks/verify_live.py` | Script that compares the file with the live site |

## Contributing

- **Fix a value:** open an issue with the page URL, the element and the value you measured.
- **Ask for a brand:** open an issue with the site you want.
- **Add a brand:** see [ADD_A_BRAND.md](ADD_A_BRAND.md).

## Build the site locally

```bash
pip install markdown pyyaml
python tools/build_site.py
```

## License

Not chosen yet.
