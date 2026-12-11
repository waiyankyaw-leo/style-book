---
version: "1"
name: Gemini
description: A signed-out assistant workspace with a light greeting, rounded composer and a separate US subscription comparison.
colors:
  primary: '#9dd2ff'
  primary-dark: '#1f3b9b'
  on-primary: '#000000'
  on-primary-dark: '#e6e6e6'
  canvas: '#faf9f9'
  canvas-dark: '#0f0f0f'
  ink: '#1f1f1f'
  ink-dark: '#e3e3e3'
  text-secondary: '#444746'
  text-secondary-dark: '#c4c7c5'
  surface: '#ffffff'
  surface-dark: '#1e1f20'
  rail: '#ffffff'
  rail-dark: '#1f1f1f'
  quiet: '#f2f0f0'
  quiet-dark: '#171717'
  selected: '#ffffff'
  selected-dark: '#333537'
  line: '#0000000a'
  line-dark: '#ffffff1f'
  nav-hover: '#00000014'
  nav-hover-dark: '#e6e6e614'
  plan-bg: '#f0f4fa'
  plan-ink: '#1f1f1f'
  plan-muted: '#666666'
  plan-surface: '#ffffff'
  plan-border: '#808080'
  plan-black: '#000000'
  blue-start: '#3186ff'
  blue-mid: '#346bf0'
  blue-end: '#4ea0ff'
  capacity: '#f0f4f9'
  capacity-label: '#444746'
typography:
  heading:
    fontFamily: Google Sans Flex
    fontSize: 36px
    fontWeight: 320
    lineHeight: 44px
  heading-mobile:
    fontFamily: Google Sans Flex
    fontSize: 32px
    fontWeight: 360
    lineHeight: 38px
  body:
    fontFamily: Google Sans Flex
    fontSize: 15px
    fontWeight: 400
    lineHeight: 20px
  nav:
    fontFamily: Google Sans Flex
    fontSize: 13px
    fontWeight: 400
    lineHeight: 17px
  button:
    fontFamily: Google Sans Flex
    fontSize: 15px
    fontWeight: 400
    lineHeight: 20px
  model:
    fontFamily: Google Sans Flex
    fontSize: 14px
    fontWeight: 500
  active:
    fontFamily: Google Sans Flex
    fontSize: 13px
    fontWeight: 540
    lineHeight: 17px
  legal:
    fontFamily: Google Sans Flex
    fontSize: 13px
    fontWeight: 400
    lineHeight: 17px
  plan-title:
    fontFamily: Google Sans
    fontSize: 32px
    fontWeight: 500
    lineHeight: 38.4px
    letterSpacing: -0.32px
  plan-mobile:
    fontFamily: Google Sans
    fontSize: 28px
    fontWeight: 500
    lineHeight: 33.6px
    letterSpacing: -0.28px
  plan-description:
    fontFamily: Google Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 23.2px
  price:
    fontFamily: Google Sans
    fontSize: 36px
    fontWeight: 500
    lineHeight: 39.6px
    letterSpacing: -1px
  period:
    fontFamily: Google Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 21.6px
    letterSpacing: -0.28px
  feature:
    fontFamily: Google Sans
    fontSize: 16px
    fontWeight: 500
    lineHeight: 22.4px
  plan-action:
    fontFamily: Google Sans
    fontSize: 18px
    fontWeight: 500
    lineHeight: 27px
    letterSpacing: 0.2px
  plan-phone-action:
    fontFamily: Google Sans
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
    letterSpacing: 0.2px
  free-action:
    fontFamily: Google Sans
    fontSize: 18px
    fontWeight: 400
    lineHeight: 27px
  audience:
    fontFamily: Google Sans
    fontSize: 18px
    fontWeight: 500
    lineHeight: 25.2px
  allowance:
    fontFamily: Google Sans
    fontSize: 14px
    fontWeight: 500
    lineHeight: 16.8px
rounded:
  pill: 9999px
  composer: 32px
  composer-mobile: 40px
  plan: 24px
  plan-mobile: 20px
  paid: 60px
  free: 48px
  audience: 100px
  allowance: 999px
spacing:
  icon-gap: 8px
  modes: 12px
  gutter: 16px
  plan-mobile: 20px
  plan: 24px
  plan-top: 32px
  greeting: 40px
components:
  workspace:
    padding: 0px
    typography: '{typography.body}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
  workspace-dark:
    padding: 0px
    typography: '{typography.body}'
    textColor: '{colors.ink-dark}'
    backgroundColor: '{colors.canvas-dark}'
  rail:
    padding: 0px
    typography: '{typography.nav}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.rail}'
  rail-dark:
    padding: 0px
    typography: '{typography.nav}'
    textColor: '{colors.ink-dark}'
    backgroundColor: '{colors.rail-dark}'
  nav-link-hover-dark:
    padding: 0px 8px 0px 6px
    typography: '{typography.nav}'
    backgroundColor: '{colors.nav-hover-dark}'
    rounded: '{rounded.pill}'
    height: 32px
  button-primary-dark:
    padding: 0px 12px
    typography: '{typography.button}'
    textColor: '{colors.on-primary-dark}'
    backgroundColor: '{colors.primary-dark}'
    rounded: '{rounded.pill}'
    height: 36px
  button-secondary-dark:
    padding: 0px 12px 0px 8px
    typography: '{typography.button}'
    textColor: '{colors.on-primary-dark}'
    backgroundColor: '{colors.quiet-dark}'
    rounded: '{rounded.pill}'
    height: 36px
  composer-dark:
    padding: 0px
    typography: '{typography.body}'
    textColor: '{colors.ink-dark}'
    backgroundColor: '{colors.surface-dark}'
    rounded: '{rounded.composer}'
    height: 64px
  model-dark:
    padding: 0px 16px
    typography: '{typography.model}'
    textColor: '{colors.text-secondary-dark}'
    rounded: '{rounded.pill}'
    height: 40px
  mode-selection-dark:
    padding: 0px
    backgroundColor: '{colors.selected-dark}'
    rounded: '{rounded.pill}'
  plan-grid:
    padding: 0px 32px 48px
    textColor: '{colors.plan-black}'
    backgroundColor: '{colors.plan-bg}'
  plan-description:
    padding: 0px
    typography: '{typography.plan-description}'
    textColor: '{colors.plan-muted}'
  allowance-track:
    padding: 3px
    backgroundColor: '{colors.capacity}'
    rounded: '{rounded.allowance}'
  nav-link:
    padding: 0px 8px 0px 6px
    typography: '{typography.nav}'
    textColor: '{colors.on-primary}'
    rounded: '{rounded.pill}'
    height: 32px
  nav-link-hover:
    padding: 0px 8px 0px 6px
    typography: '{typography.nav}'
    backgroundColor: '{colors.nav-hover}'
    rounded: '{rounded.pill}'
    height: 32px
  nav-current:
    padding: 0px 8px 0px 6px
    typography: '{typography.active}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.quiet}'
    rounded: '{rounded.pill}'
    height: 32px
  button-primary:
    padding: 0px 12px
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    height: 36px
  button-primary-hover:
    padding: 0px 12px
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    height: 36px
  button-secondary:
    padding: 0px 12px 0px 8px
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.quiet}'
    rounded: '{rounded.pill}'
    height: 36px
  composer:
    padding: 0px
    typography: '{typography.body}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.composer}'
    height: 64px
  composer-mobile:
    padding: 0px
    typography: '{typography.body}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.composer-mobile}'
    height: 80px
  model:
    padding: 0px 16px
    typography: '{typography.model}'
    textColor: '{colors.text-secondary}'
    rounded: '{rounded.pill}'
    height: 40px
  mode:
    padding: 0px 12px
    typography: '{typography.body}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.selected}'
    rounded: '{rounded.pill}'
    height: 36px
  mode-mobile:
    padding: 0px 16px
    typography: '{typography.body}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.selected}'
    rounded: '{rounded.pill}'
    height: 48px
  plan:
    padding: 32px 24px 24px
    typography: '{typography.plan-title}'
    textColor: '{colors.plan-ink}'
    backgroundColor: '{colors.plan-surface}'
    rounded: '{rounded.plan}'
  plan-mobile:
    padding: 24px 20px 20px
    typography: '{typography.plan-mobile}'
    textColor: '{colors.plan-ink}'
    backgroundColor: '{colors.plan-surface}'
    rounded: '{rounded.plan-mobile}'
  free-action:
    padding: 12px 24px
    typography: '{typography.free-action}'
    textColor: '{colors.plan-black}'
    backgroundColor: '{colors.plan-surface}'
    rounded: '{rounded.free}'
    height: 44px
  paid-action:
    padding: 0px 32px
    typography: '{typography.plan-action}'
    textColor: '{colors.plan-surface}'
    rounded: '{rounded.paid}'
    height: 48px
  paid-action-mobile:
    padding: 0px 24px
    typography: '{typography.plan-phone-action}'
    textColor: '{colors.plan-surface}'
    rounded: '{rounded.paid}'
    height: 48px
  audience:
    padding: 0px
    typography: '{typography.audience}'
    textColor: '{colors.plan-surface}'
    rounded: '{rounded.audience}'
    height: 49px
  allowance:
    padding: 5px 14px
    typography: '{typography.allowance}'
    textColor: '{colors.plan-surface}'
    rounded: '{rounded.allowance}'
    height: 27px
  allowance-rest:
    padding: 5px 14px
    typography: '{typography.allowance}'
    textColor: '{colors.capacity-label}'
    rounded: '{rounded.allowance}'
    height: 27px
  mode-glow:
    backgroundColor: '{colors.line}'
  mode-ring-dark:
    backgroundColor: '{colors.line-dark}'
  free-action-outline:
    backgroundColor: '{colors.plan-border}'
  paid-gradient-start:
    backgroundColor: '{colors.blue-start}'
  paid-gradient-middle:
    backgroundColor: '{colors.blue-mid}'
  paid-gradient-end:
    backgroundColor: '{colors.blue-end}'
---

## Overview

The signed-out workspace gives the first prompt most of the available space. A short greeting sits above one raised composer. The Images route keeps the rail and marks the current destination. The public US subscription page shifts attention to side-by-side plan comparisons.

## Colors

Set a white rail and composer against a warm off-white field with a pale blue wash. In dark appearance, separate the nearly black canvas from charcoal surfaces. The primary pill moves from pale blue with black text to deep blue with a light label. Keep the US plan page light in either appearance. Its blue gradient connects paid amounts, actions and selected allowances.

## Typography

In Google Sans Flex the desktop greeting uses weight 320 at 36px with 44px leading. Move to weight 360 at 32px with 38px leading on smaller screens. Use 15px for actions and 13px for rail links and legal copy. Switch to Google Sans for the plan comparison. Tighten the 36px medium price by 1px and leave the billing period at 16px.

## Layout

Deduct the 288px desktop rail before centering the prompt area. Use 40px between greeting and composer. Leave 12px between the composer and the mode row, with 1px between options and keep the legal line near the bottom edge. On the plans page, use 32px outer margins and 16px channels between equal cards at 1440px.

## Elevation & Depth

The input is the main raised object. Its light desktop shadow uses a 2px vertical offset, 8px blur, negative 2px spread and 16% black. The light phone composer uses a diffuse 20px glow at 4%. Separate plan cards with the pale page background.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.pill}` | 9999px | Pill |
| `{rounded.composer}` | 32px | Composer |
| `{rounded.composer-mobile}` | 40px | Composer mobile |
| `{rounded.plan}` | 24px | Plan |
| `{rounded.plan-mobile}` | 20px | Plan mobile |
| `{rounded.paid}` | 60px | Paid |
| `{rounded.free}` | 48px | Free |
| `{rounded.audience}` | 100px | Audience |
| `{rounded.allowance}` | 999px | Allowance |

Use half the composer height as the radius. Keep plan corners visibly tighter than the full curves on the actions inside.

## Components

### Workspace

The 64px top region holds a 36px primary pill with 12px horizontal padding. Add an 8% ink overlay on hover without changing dimensions. Rail links measure 272 × 32px. Their 13px labels move from weight 400 to 540 on the current Images route, with a persistent quiet fill. A temporary 8% overlay marks pointer hover.

Inset the desktop composer contents by 12px and separate tools by 8px. Reserve a 40px pill for the model label. Use a contrasting surface for the selected 36px mode. Keep the 13px legal line readable below the open work area.

### Pricing on the US Gemini subscription page

The audience selector switches individual and team offerings. Within the individual comparison, the 5× and 20× controls change allowance and price. Move the audience indicator by transitioning its width and transform over 500ms. Use 14px medium labels with 5px by 14px padding. The selected allowance has white text over a blue gradient.

Use a 32px top inset and 24px sides for each desktop card. Pair a 32px medium title with a 16px muted description. Keep 4px between the amount and billing period. Apply the same 89.58 degree gradient to paid figures and actions, with blue stops at 0.28%, 44.45% and 99.55%. On action hover the first stop shifts to 50.14%. The paid pill is 48px tall with an 18px medium label. The free action uses a 44px white pill with a gray outline. Align benefit text 34px from the row start beside a 20px icon.

## Do's and Don'ts

- Do center the greeting within the space left by the rail.
- Do keep the billing period adjacent to its amount.
- Don't use the plan gradient on ordinary workspace actions.
- Don't treat a usage multiplier as a billing interval.

## Responsive Behavior

| Viewport | Composer | US plan layout |
|---|---|---|
| 1440px | 660 × 64 | Four 328 × 814 cards |
| 768px | 628 × 72 | Single 500px column |
| 390px | 358 × 80 | Single 343px column |

Collapse the rail below 960px. At 768px and 390px, move the modes above the bottom composer, raise their height to 48px and use a 16px inner inset. The composer measures 628 × 72px at 768px and 358 × 80px at 390px. Reduce plan corners to 20px, headings to 28px and paid action labels to 16px.

## Iteration Guide

Check the empty prompt first. Replace the hint with a longer line and verify that the model and voice tools remain visible. Then compare the selected rail state against hover in both themes. Test the longest benefit and a multi-digit amount in a single phone column.

## Known Gaps

The in-app subscription destination requires sign-in. Pricing covers the public US comparison only. No monthly versus annual switch appeared there. Other markets, generated responses, account history, checkout and billing management remain outside this scope.
