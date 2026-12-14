---
version: "1"
name: Uniswap
description: The public Uniswap swap screen centers a pair of amount fields beneath a broad headline. Pink identifies the next action. A faint border distinguishes the editable amount
  from the shaded output.
colors:
  canvas: "#ffffff"
  ink: "#131313"
  text-muted: "#6a6a6a"
  line: "#f2f2f2"
  surface: "#f9f9f9"
  primary: "#ff37c7"
  on-primary: "#ffffff"
  primary-hover: "#e500a5"
  canvas-dark: "#131313"
  ink-dark: "#ffffff"
  text-muted-dark: "#acacac"
  line-dark: "#393939"
  surface-dark: "#1f1f1f"
typography:
  heading:
    fontFamily: Basel
    fontSize: 64px
    fontWeight: 485
    lineHeight: 76px
  amount:
    fontFamily: Basel
    fontSize: 36px
    fontWeight: 485
    lineHeight: 43.2px
  nav:
    fontFamily: Basel
    fontSize: 18px
    fontWeight: 485
    lineHeight: 24px
  action:
    fontFamily: Basel
    fontSize: 18px
    fontWeight: 535
    lineHeight: 20.7px
  body:
    fontFamily: Basel
    fontSize: 16px
    fontWeight: 485
    lineHeight: 20px
  button:
    fontFamily: Basel
    fontSize: 14px
    fontWeight: 535
    lineHeight: 16.1px
  mobile-heading:
    fontFamily: Basel
    fontSize: 36px
    fontWeight: 485
    lineHeight: 40px
rounded:
  compact: 12px
  switch: 16px
  field: 20px
  card: 24px
  pill: 999999px
spacing:
  xs: 4px
  sm: 8px
  md: 12px
  base: 16px
  lg: 20px
  xl: 24px
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.compact}"
    padding: 8px 12px
  nav-link:
    textColor: "{colors.text-muted}"
    typography: "{typography.nav}"
  swap:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    rounded: "{rounded.card}"
    padding: 8px
  sell:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.amount}"
    rounded: "{rounded.field}"
    padding: 16px
  buy:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.ink}"
    typography: "{typography.amount}"
    rounded: "{rounded.field}"
    padding: 16px
  currency:
    backgroundColor: "{colors.canvas}"
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.pill}"
    height: 38px
  submit:
    textColor: "{colors.primary}"
    typography: "{typography.action}"
    rounded: "{rounded.field}"
    padding: 16px 20px
---

## Overview

The public Uniswap swap screen centers a pair of amount fields beneath a broad headline. Pink identifies the next action. A faint border distinguishes the editable amount from the shaded output.

## Colors

The white canvas becomes #131313 in dark mode. The output surface moves from #f9f9f9 to #1f1f1f. Pink stays constant across both themes.

### Reading surfaces

Use `{colors.ink}` on `{colors.canvas}` for the strongest contrast. Reserve `{colors.text-muted}` for supporting text.

### Actions

Reserve `{colors.primary}` for actions and the unselected currency prompt. Hover uses `{colors.primary-hover}`.

## Typography

Basel uses weight 485 for the 64/76px heading, 36/43.2px amount and 16/20px labels. Action labels step up to 535 even when their size drops to 14px.

| Role | Family | Size / leading | Weight | Tracking |
| --- | --- | --- | --- | --- |
| heading | Basel | 64px / 76px | 485 | normal |
| amount | Basel | 36px / 43.2px | 485 | normal |
| nav | Basel | 18px / 24px | 485 | normal |
| action | Basel | 18px / 20.7px | 535 | normal |
| body | Basel | 16px / 20px | 485 | normal |
| button | Basel | 14px / 16.1px | 535 | normal |
| mobile-heading | Basel | 36px / 40px | 485 | normal |

## Layout

The swap panel is 480px wide with an 8px inset. Stack two 464px fields with a 4px gap. Inside each field keep 16px around the content and 8px above and below the amount row.

## Values Outside the Token Schema

Muted text uses #131313 at 63% on white or white at 65% on charcoal. The muted hex values approximate those composites. The sell outline uses 8% ink in light mode and 12% white in dark mode.

## Elevation & Depth

| Level | Treatment | Use |
| --- | --- | --- |
| Base | none | The panel and amount fields sit flat. A 4px canvas-colored border separates the direction switch from the fields. |

## Shapes

Nest 20px fields inside a 24px panel. The 48px direction switch uses 16px corners, while currency selectors are full pills.

## Components

Place `{components.sell}` above `{components.buy}` inside `{components.swap}`. Center the switch over the seam. The bottom `{components.submit}` spans the panel interior.

### Navigation and actions

Hover brings Trade to full text opacity. The solid pink header action darkens to #e500a5. The wider form action uses that darker label over a pink tint that increases from 8% to 12%.

### Swap ticket

Place the amount on the left and the currency selector on the right. Keep a smaller value beneath the sell amount. Center the direction arrow over the gap.

## Do's and Don'ts

- Do keep the amount prominent at mobile widths.
- Don't give both sides of the swap the same fill.

## Responsive Behavior

### Breakpoints

| Viewport | Arrangement |
| --- | --- |
| 1440px | A 72px bar with 12px side padding sits above a 64/76px title and 480px panel. |
| 390px | The bar retains its height with 16px side padding. The heading drops to 36/40px and the panel narrows to 332px. |

## Iteration Guide

Test a long amount beside the selector. Let the amount column shrink before the selector and keep the action full width.

## Known Gaps

The example covers the disconnected swap screen. Wallet dialogs, quotes, transaction feedback and the separate blog layout are outside this guide. Intermediate widths and exact switch points are unconfirmed.
