---
version: "1"
name: CoinMarketCap
description: CoinMarketCap pairs compact market rankings with raised summary cards. Blue marks actions and links while a quieter
  grey separates symbols from asset names.
colors:
  canvas: '#ffffff'
  ink: '#0d1421'
  text-muted: '#616e85'
  line: '#eff2f5'
  surface-soft: '#eff2f5'
  nav: '#0d1421'
  nav-hover: '#3861fb'
  primary: '#3861fb'
  on-primary: '#ffffff'
  card: '#ffffff'
  canvas-dark: '#0d1421'
  ink-dark: '#ffffff'
  text-muted-dark: '#a1a7bb'
  line-dark: '#323546'
  surface-soft-dark: '#323546'
  nav-dark: '#ffffff'
  nav-hover-dark: '#6188ff'
  card-dark: '#222531'
typography:
  heading:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: 700
    lineHeight: 22.5px
  body:
    fontFamily: Inter
    fontSize: 15px
    fontWeight: 400
    lineHeight: 22.5px
  nav:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 600
    lineHeight: 22.5px
  button:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: 600
    lineHeight: 18px
  row:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 500
    lineHeight: 22.5px
  muted:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 24px
  soft:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: 600
    lineHeight: 18px
  detail:
    fontFamily: Inter
    fontSize: 30px
    fontWeight: 700
  mobile-row:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: 500
    lineHeight: 22.5px
rounded:
  none: 0px
  control: 7.92px
  card: 16px
spacing:
  cell: 4px
  gap: 8px
  column: 10px
  inset: 12px
  card: 16px
  nav: 24px
components:
  nav-link:
    textColor: '{colors.nav}'
    typography: '{typography.nav}'
  nav-link-hover:
    textColor: '{colors.nav-hover}'
    typography: '{typography.nav}'
  nav-current:
    textColor: '{colors.nav-hover}'
    typography: '{typography.nav}'
  button-primary:
    textColor: '{colors.on-primary}'
    typography: '{typography.button}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.control}'
    padding: 3.96px 15.96px
    height: 32px
  heading:
    textColor: '{colors.ink}'
    typography: '{typography.heading}'
  utility:
    textColor: '{colors.ink}'
    typography: '{typography.soft}'
    backgroundColor: '{colors.surface-soft}'
    rounded: '{rounded.control}'
    padding: 3.96px 15.96px
    height: 32px
  card:
    textColor: '{colors.ink}'
    typography: '{typography.body}'
    backgroundColor: '{colors.card}'
    rounded: '{rounded.card}'
    padding: 12px 16px
  row:
    textColor: '{colors.ink}'
    typography: '{typography.row}'
    backgroundColor: '{colors.canvas}'
    padding: 4px 10px
---

## Overview

CoinMarketCap pairs compact market rankings with raised summary cards. Blue marks actions and links while a quieter grey separates symbols from asset names.

## Colors

Use `{colors.ink}` on `{colors.canvas}` for the main hierarchy. Reserve `{colors.text-muted}` for symbols. Pair `{colors.primary}` with `{colors.on-primary}` on Log In.

### Theme changes

| Role | Light | Dark |
| --- | --- | --- |
| `{colors.canvas}` | #ffffff | #0d1421 |
| `{colors.ink}` | #0d1421 | #ffffff |
| `{colors.text-muted}` | #616e85 | #a1a7bb |
| `{colors.line}` | #eff2f5 | #323546 |
| `{colors.surface-soft}` | #eff2f5 | #323546 |
| `{colors.nav}` | #0d1421 | #ffffff |
| `{colors.nav-hover}` | #3861fb | #6188ff |
| `{colors.card}` | #ffffff | #222531 |

## Typography

Set column labels at 12px bold and values at 14px medium. Keep both on a 22.5px line. Set ticker symbols in regular 14px with 24px leading. The Bitcoin detail heading uses 30px bold.

## Layout

Start with a 64px navigation row. Give the market summary 12px vertical and 16px horizontal padding. Below it, align the ranking header and body on 10px side insets. Keep the asset name left aligned and give the prices a common right edge.

## Values Outside the Token Schema

The white hover layer covers the button fill while the white label stays opaque. In dark mode, use the lighter blue for links and keep the original blue on buttons.

## Elevation & Depth

The summary card combines a tight 1px offset and 2px blur with a second layer at 4px and 24px. Both use blue-grey at 12% and 8% opacity. Keep the ranking rows flat with a 1px bottom rule.

## Shapes

| Token | Radius | Use |
| --- | --- | --- |
| `{rounded.none}` | 0px | Square content edges |
| `{rounded.control}` | 7.92px | Log In |
| `{rounded.card}` | 16px | Market summary |

## Components

### Navigation

The navigation text turns blue on hover.

### Log In

Use `{components.button-primary}` at 32px high with corners rounded to 7.92px. The 32px login control keeps its blue fill and adds an 8% white overlay. Match its 3.96px by 15.96px padding on the neutral filter control.

### Market rankings

Use the summary card above the table. Set the name in medium weight and follow it with a muted symbol. A single bottom rule separates each pair of rows.

## Do's and Don'ts

- Pair each price with its asset symbol.
- Keep card shadows off individual quotes.

## Responsive Behavior

### Breakpoints

| Viewport | Treatment |
| --- | --- |
| 1440px | 14px ranking values |
| 390px | Rank labels keep their 12px size. The second header cell changes from 11px by 10px padding to 10px by 3px. Body values drop from 14px to 12px. |

## Iteration Guide

Build the market rankings example first. Check long labels at 390px, then compare the navigation and action states at desktop width.

## Known Gaps

Account flows, portfolio editing, live price flash timing and chart tools are outside this guide. Exact transition widths, keyboard focus and pressed states remain unverified.
