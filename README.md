<img width="1500" alt="Style Book: real design systems, cut from live websites" src=".github/readme/banner.svg" />

<div align="center">

# Style Book

<strong>Real design systems as DESIGN.md files, measured from live websites.</strong>
<br /><br />

![DESIGN.md count](https://img.shields.io/badge/DESIGN.md%20count-13-c9a877?style=classic)
[![Last update](https://img.shields.io/github/last-commit/waiyankyaw-leo/style-book?label=Last%20update&style=classic)](https://github.com/waiyankyaw-leo/style-book/commits/main)
![Free](https://img.shields.io/badge/price-free-2f7d4f?style=classic)
[![License: MIT](https://img.shields.io/badge/license-MIT-2f5d8a?style=classic)](LICENSE)

</div>

Copy a `DESIGN.md` into your project, tell your AI agent *"build this page using DESIGN.md"*, and get UI that looks and behaves like the real thing: same colours, type, spacing, buttons and states.

Every value is measured from the live site, not guessed. Free for AI agents to build with, and for anyone who wants to understand in depth how a frontend design system works.


## What is DESIGN.md?

A plain-text design system that AI agents read to build consistent UI. It is just a markdown file in the [Google Stitch DESIGN.md format](https://stitch.withgoogle.com/docs/design-md/specification/): tokens at the top, plain-language rules below. No Figma export, no special tooling.

| File | Who reads it | What it defines |
|------|-------------|-----------------|
| `AGENTS.md` | Coding agents | How to build the project |
| `DESIGN.md` | Design agents | How the project should look and feel |

## How to use

1. Pick a style from the [collection](#collection).
2. Copy its `DESIGN.md` into your project root.
3. Ask your AI tool:

   > Build this using DESIGN.md. Use the tokens by name and follow the Do's and Don'ts.

## Collection

### AI & Machine Learning

- [**Anthropic**](design-md/anthropic/DESIGN.md) · AI research lab. Warm surfaces, mixed serif and sans headings, editorial cards.
- [**Claude**](design-md/claude/DESIGN.md) · AI assistant. Serif headlines, compact prompts, terracotta send buttons.
- [**OpenAI Developers**](design-md/openai/DESIGN.md) · AI developer platform. Dark release banners, pill buttons, resource grids.
- [**ChatGPT Learn**](design-md/chatgpt/DESIGN.md) · AI learning hub. Search fields, suggestion chips, expandable examples.
- [**Mistral AI**](design-md/mistral/DESIGN.md) · AI model provider. Oversized headlines, square controls, product indexes.
- [**ElevenLabs**](design-md/elevenlabs/DESIGN.md) · AI voice platform. Light typography, audio controls, voice selectors.
- [**Cursor**](design-md/cursor/DESIGN.md) · AI coding tool. Muted panels, pill buttons, orange links.
- [**Hugging Face**](design-md/huggingface/DESIGN.md) · Machine learning community. Dense model lists, monospace names, compact search.

### Finance & Crypto

- [**Binance**](design-md/binance/DESIGN.md) · Crypto exchange. Yellow actions, compact market tables, light and dark themes.

### Retail & E-commerce

- [**Nike**](design-md/nike/DESIGN.md) · Sportswear brand. Oversized headlines, pill buttons, photo-led product grids.

- [**Charles & Keith**](design-md/charleskeith/DESIGN.md) · Fashion accessories retailer. Tight product grids, fine borders, red sale prices.

### Media & Consumer Tech

- [**TikTok**](design-md/tiktok/DESIGN.md) · Short-form video platform. Video-first grids, quiet controls, pink-red actions.

### Gaming & Entertainment

- [**Nintendo**](design-md/nintendo/DESIGN.md) · Game and console maker. Red buttons, illustrated game cards, compact filters.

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

Each brand folder contains its DESIGN.md.

## Contributing

- **Fix a value:** open an issue with the page URL, the element and the value you measured.
- **Ask for a brand:** open an issue with the site you want.
- **Add a brand:** see [CONTRIBUTING.md](CONTRIBUTING.md).

The full guide is in [CONTRIBUTING.md](CONTRIBUTING.md).

## License

[MIT](LICENSE).
