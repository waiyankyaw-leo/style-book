---
version: "1"
name: TradingView
description: TradingView gives the crypto screener a black tab selection, rounded search field and tightly aligned instrument
  rows. The landing page uses a separate display face.
colors:
  canvas: '#ffffff'
  ink: '#000000'
  text-muted: '#707070'
  line: '#f2f2f2'
  surface-soft: '#f2f2f2'
  nav: '#000000'
  nav-hover: '#000000'
  primary: '#222222'
  on-primary: '#ffffff'
  current: '#2962ff'
  hover: '#f2f2f2'
  actionhover: '#464646'
  hint: '#464646'
typography:
  heading:
    fontFamily: -apple-system
    fontSize: 28px
    fontWeight: 600
    lineHeight: 36px
  body:
    fontFamily: -apple-system
    fontSize: 14px
    fontWeight: 400
  nav:
    fontFamily: -apple-system
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
    letterSpacing: 0.3px
  button:
    fontFamily: -apple-system
    fontSize: 14px
    fontWeight: 400
  row:
    fontFamily: -apple-system
    fontSize: 14px
    fontWeight: 400
  muted:
    fontFamily: -apple-system
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
    letterSpacing: 0.3px
  tab:
    fontFamily: -apple-system
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  crumb:
    fontFamily: -apple-system
    fontSize: 14px
    fontWeight: 400
    lineHeight: 18px
  label:
    fontFamily: -apple-system
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  soft:
    fontFamily: -apple-system
    fontSize: 14px
    fontWeight: 400
  mobile-heading:
    fontFamily: -apple-system
    fontSize: 24px
    fontWeight: 600
    lineHeight: 32px
  display:
    fontFamily: EuclidCircularSemibold
    fontSize: 80px
    fontWeight: 600
    lineHeight: 80px
    letterSpacing: -1.6px
rounded:
  none: 0px
  control: 8px
  tab: 17px
  nav: 36px
  search: 40px
spacing:
  search: 6px
  nav: 8px
  cell: 12px
  tab: 15px
  link: 16px
  mobile: 20px
  desktop: 40px
components:
  nav-link:
    textColor: '{colors.nav}'
    typography: '{typography.nav}'
  nav-link-hover:
    textColor: '{colors.nav-hover}'
    typography: '{typography.nav}'
    backgroundColor: '{colors.hover}'
    rounded: '{rounded.nav}'
  nav-current:
    textColor: '{colors.current}'
    typography: '{typography.nav}'
  button-primary:
    textColor: '{colors.on-primary}'
    typography: '{typography.label}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.control}'
    padding: 0px 22.6px 0px 16px
    height: 40px
  heading:
    textColor: '{colors.ink}'
    typography: '{typography.heading}'
  utility:
    textColor: '{colors.hint}'
    typography: '{typography.soft}'
    backgroundColor: '{colors.surface-soft}'
    rounded: '{rounded.search}'
    padding: 6px
    height: 40px
  tab:
    textColor: '{colors.on-primary}'
    typography: '{typography.tab}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.tab}'
    padding: 0px 15px
    height: 34px
  row:
    textColor: '{colors.ink}'
    typography: '{typography.row}'
    backgroundColor: '{colors.canvas}'
    padding: 0px 12px 0px 20px
---

## Overview

TradingView gives the crypto screener a black tab selection, rounded search field and tightly aligned instrument rows. The landing page uses a separate display face.

## Colors

Use `{colors.ink}` on `{colors.canvas}` for the main hierarchy. Reserve `{colors.text-muted}` for breadcrumbs. Pair `{colors.primary}` with `{colors.on-primary}` on Get started.



## Typography

Use the system stack with Trebuchet MS as a fallback. The screener heading is 28px on 36px at weight 600. Set navigation at 16px medium with 0.3px tracking. Reserve the 80px Euclid Circular display style for the landing page. The example uses a local sans-serif fallback when that face is unavailable.

## Layout

Use a 64px header with 40px side insets. Place the market heading below the breadcrumb. Keep the instrument column on a 20px leading inset with 12px on the other side. The 49px cells leave space for the full instrument name beside the ticker.

## Values Outside the Token Schema

The selected market tab has a 1px edge in the same charcoal as its fill. The header action has an angled trailing edge.

## Elevation & Depth

Use a 1px rule under each instrument row. The selected tab has a matching 1px edge. The search control and navigation have no shadow.

## Shapes

| Token | Radius | Use |
| --- | --- | --- |
| `{rounded.none}` | 0px | Square content edges |
| `{rounded.control}` | 8px | Get started |
| `{rounded.tab}` | 17px | Selected market |
| `{rounded.nav}` | 36px | Menu hover |
| `{rounded.search}` | 40px | Search field |

## Components

### Navigation

Hover fills the navigation pill with pale grey.

### Get started

Use `{components.button-primary}` at 40px high with corners rounded to 8px. The action background moves from charcoal to a lighter grey. Keep the market link blue when selected. The action label sits inside an asymmetric wrapper with 16px at the start and 22.6px at the end.

### Crypto screener

Set the selected tab at 34px high with 15px horizontal padding. Use a 40px search control and reserve the compact breadcrumb style for the path above the heading.

## Do's and Don'ts

- Use signed values for changes and align them by column.
- Avoid using the landing page display size in a screener.

## Responsive Behavior

### Breakpoints

| Viewport | Treatment |
| --- | --- |
| 1440px | 40px header insets |
| 390px | The header inset halves to 20px. The heading becomes 24px on 32px. Preserve the 14px instrument type and let extra columns scroll horizontally. |

## Iteration Guide

Build the crypto screener example first. Check long labels at 390px, then compare the navigation and action states at desktop width.

## Known Gaps

The public theme switch was disabled and a dark preference left the screener light. Dark mode, interactive charts and signed-in tools remain unmeasured. The example simplifies the angled action edge. Exact transition widths, keyboard focus and pressed states remain unverified.
