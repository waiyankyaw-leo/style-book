---
version: "1"
name: Dune
description: Dune’s public data catalog pairs large serif headings with a ruled grid of datasets. Short descriptions use a neutral sans serif, while uppercase monospace labels distinguish
  actions from dataset names.
colors:
  canvas: "#fafaf9"
  ink: "#0f0f0e"
  text-muted: "#60605f"
  line: "#d7d7d6"
  surface: "#fafaf9"
  primary: "#ffffff"
  on-primary: "#000000"
  backdrop: "#0f0f0e"
  inverse: "#fafaf9"
  canvas-dark: "#0f0f0e"
  ink-dark: "#fafaf9"
  text-muted-dark: "#9d9d9c"
  line-dark: "#60605f"
  surface-dark: "#0f0f0e"
typography:
  heading:
    fontFamily: tiemposHeadlineLight
    fontSize: 60px
    fontWeight: 400
    lineHeight: 60px
  intro:
    fontFamily: neueHaasGroteskDisplay55Roman
    fontSize: 38px
    fontWeight: 400
    lineHeight: 49.4px
    letterSpacing: 0.38px
  item:
    fontFamily: neueHaasGroteskText55Roman
    fontSize: 20px
    fontWeight: 400
    lineHeight: 28px
  body:
    fontFamily: neueHaasGroteskText55Roman
    fontSize: 18px
    fontWeight: 400
    lineHeight: 24px
  button:
    fontFamily: neueHaasGroteskTextMono55Roman
    fontSize: 18px
    fontWeight: 400
    lineHeight: 24px
  label:
    fontFamily: neueHaasGroteskText55Roman
    fontSize: 16px
    fontWeight: 400
    lineHeight: 20px
  nav:
    fontFamily: neueHaasGroteskDisplay55Roman
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  contact:
    fontFamily: neueHaasGroteskTextMono55Roman
    fontSize: 15px
    fontWeight: 400
    lineHeight: 22.5px
  mobile-heading:
    fontFamily: tiemposHeadlineLight
    fontSize: 30px
    fontWeight: 400
    lineHeight: 30px
  mobile-button:
    fontFamily: neueHaasGroteskTextMono55Roman
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
rounded:
  square: 0px
  bar: 30px
  button: 52px
  pill: 9999px
spacing:
  xs: 4px
  sm: 8px
  md: 12px
  base: 16px
  lg: 20px
  xl: 24px
  gutter: 80px
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.button}"
    height: 48px
    padding: 10px 24px
  button-header:
    backgroundColor: "{colors.backdrop}"
    textColor: "{colors.inverse}"
    typography: "{typography.contact}"
    rounded: "{rounded.bar}"
    height: 59px
    padding: 0px 32px
  nav-link:
    textColor: "{colors.inverse}"
    typography: "{typography.nav}"
  dataset:
    textColor: "{colors.ink}"
    typography: "{typography.item}"
    rounded: "{rounded.square}"
    padding: 20px 24px 24px
  category:
    textColor: "{colors.ink}"
    typography: "{typography.label}"
    rounded: "{rounded.pill}"
    padding: 2px 8px 3px
  description:
    textColor: "{colors.text-muted}"
    typography: "{typography.body}"
---

## Overview

Dune’s public data catalog pairs large serif headings with a ruled grid of datasets. Short descriptions use a neutral sans serif, while uppercase monospace labels distinguish actions from dataset names.

## Colors

Warm off-white and charcoal trade places in dark mode. Grid lines move from #d7d7d6 to #60605f. The hero keeps its white controls.

### Reading surfaces

Use `{colors.ink}` on `{colors.canvas}` for the strongest contrast. Reserve `{colors.text-muted}` for supporting text.

### Actions

Pair `{colors.primary}` with `{colors.on-primary}` for the hero. Use `{colors.inverse}` on the dark banner.

## Typography

Tiempos Headline Light sets section titles at 60px with matching leading. Neue Haas Grotesk Text separates 20px names from 18px descriptions. Its mono cut carries the actions.

| Role | Family | Size / leading | Weight | Tracking |
| --- | --- | --- | --- | --- |
| heading | tiemposHeadlineLight | 60px / 60px | 400 | normal |
| intro | neueHaasGroteskDisplay55Roman | 38px / 49.4px | 400 | 0.38px |
| item | neueHaasGroteskText55Roman | 20px / 28px | 400 | normal |
| body | neueHaasGroteskText55Roman | 18px / 24px | 400 | normal |
| button | neueHaasGroteskTextMono55Roman | 18px / 24px | 400 | normal |
| label | neueHaasGroteskText55Roman | 16px / 20px | 400 | normal |
| nav | neueHaasGroteskDisplay55Roman | 16px / 24px | 400 | normal |
| contact | neueHaasGroteskTextMono55Roman | 15px / 22.5px | 400 | normal |
| mobile-heading | tiemposHeadlineLight | 30px / 30px | 400 | normal |
| mobile-button | neueHaasGroteskTextMono55Roman | 16px / 24px | 400 | normal |

## Layout

Center a 1280px grid between 80px gutters at desktop width. Inside each cell allow 20px above the title, 24px at the sides and bottom, and 12px between title and description.

## Values Outside the Token Schema

The header uses a translucent rgba(8,8,7,.04) layer above imagery. A 1px outline frames it. The hero action transitions its corners and fill over 150ms. The solid charcoal preview background keeps the inverse controls legible without imagery.

## Elevation & Depth

| Level | Treatment | Use |
| --- | --- | --- |
| Base | none | The heading, dataset cells and hero controls have no drop shadow. |

## Shapes

A dashed 1px pill labels the section. Keep the dataset grid square. The hero action starts at a 52px radius and becomes square on hover.

## Components

Put `{components.category}` above the heading. Separate the `{components.dataset}` cells with `{colors.line}` and use `{components.description}` beneath each name.

### Navigation and actions

Hover adds light 1px side rules to Pricing over 75ms. Contact sales fills off-white and switches to charcoal text. Explore data keeps black text while its white fill drops to 92% opacity.

### Dataset directory

Give each dataset one short name and one sentence describing the records. Join adjacent cells with a single 1px rule.

## Do's and Don'ts

- Do keep dataset titles at regular weight.
- Don't apply the rounded hero treatment to the data grid.

## Responsive Behavior

### Breakpoints

| Viewport | Arrangement |
| --- | --- |
| 1440px | The 59px navigation sits 16px from each side. Three dataset cells share a row. |
| 390px | The 62px navigation spans the viewport. Section titles fall to 30/30px and 16px mono actions stack with a 12px gap. |

## Iteration Guide

Start with the ruled grid. Check that the longest description fits before adjusting the title size. Preserve the 48px action height on narrow screens.

## Known Gaps

The signed-in query editor, pricing plans and expanded menus are outside this catalog guide. Intermediate widths and exact switch points are unconfirmed.
