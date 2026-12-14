---
version: "1"
name: MetaMask-design-analysis
description: The MetaMask homepage uses tightly stacked condensed headlines on cool gray. Inter carries the smaller text and black pill actions. Peach marks the current navigation item, while saturated orange draws attention to a promotion.
colors:
  canvas: '#ffffff'
  ink: '#0a0a0a'
  primary: '#0a0a0a'
  on-primary: '#ffffff'
  card: '#f5f5f5'
  line: '#e9edf6'
  text-secondary: '#0a0a0a'
  active: '#ffc0a5'
  accent: '#fa4b00'
  panel: '#f7f9fc'
typography:
  display:
    fontFamily: GrotzecCondensedLatin
    fontSize: 180px
    fontWeight: 400
    lineHeight: 147.6px
    letterSpacing: -3.6px
  display-mobile:
    fontFamily: GrotzecCondensedLatin
    fontSize: 74px
    fontWeight: 400
    lineHeight: 57.72px
    letterSpacing: -1.48px
  section:
    fontFamily: GrotzecCondensedLatin
    fontSize: 72px
    fontWeight: 400
    lineHeight: 67.68px
  subheading:
    fontFamily: GrotzecCondensedLatin
    fontSize: 56px
    fontWeight: 400
    lineHeight: 56px
    letterSpacing: -0.56px
  lead:
    fontFamily: Inter
    fontSize: 26px
    fontWeight: 600
    lineHeight: 31.2px
  body:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 20.8px
    letterSpacing: -0.32px
  nav:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 600
    lineHeight: 21px
  button:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 500
    lineHeight: 14px
  large:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: 500
    lineHeight: 24px
    letterSpacing: -0.48px
rounded:
  link: 4px
  panel: 11px
  promo: 16px
  button: 100px
spacing:
  gap: 8px
  top: 10px
  panel: 12px
  link: 20px
  gutter: 24px
  section: 56px
components:
  nav-link:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    rounded: '{rounded.link}'
    padding: 10px 20px 12px
  nav-action:
    backgroundColor: '{colors.primary}'
    textColor: '{colors.on-primary}'
    typography: '{typography.button}'
    rounded: '{rounded.button}'
    height: 42px
    padding: 0px 24px
  button-primary:
    backgroundColor: '{colors.primary}'
    textColor: '{colors.on-primary}'
    typography: '{typography.large}'
    rounded: '{rounded.button}'
    height: 64px
    padding: 0px 34px
  promo:
    backgroundColor: '{colors.accent}'
    textColor: '{colors.on-primary}'
    rounded: '{rounded.promo}'
    padding: 11px 19px 11px 11px
  start:
    backgroundColor: '{colors.panel}'
    textColor: '{colors.ink}'
    rounded: '{rounded.panel}'
    padding: 12px
  headline:
    backgroundColor: '{colors.card}'
    textColor: '{colors.ink}'
    typography: '{typography.display}'
  description:
    textColor: '{colors.ink}'
    typography: '{typography.body}'
---

## Overview

The MetaMask homepage uses tightly stacked condensed headlines on cool gray. Inter carries the smaller text and black pill actions. Peach marks the current navigation item, while saturated orange draws attention to a promotion.

## Colors

### Surfaces

Start with `{colors.canvas}` and set reading text in `{colors.ink}`. Put the hero on {colors.card}. A pale {colors.line} rule divides the header from the page.

### Actions

Keep {colors.primary} under {colors.on-primary} labels. Reserve {colors.active} for navigation and {colors.accent} for promotional blocks.

## Typography

Set the lead headline in GrotzecCondensedLatin at 180px with 147.6px leading and weight 400. Use Inter at 16px with 20.8px leading and weight 400 for supporting copy. Use condensed capitals for short lines. The Rewards page repeats the 72px section heading with 67.68px leading.

## Layout

Use a 24px left gutter for the opening statement. The 26px supporting line spans about 655px. In the market section, separate major groups by 56px and leave 80px above them.

## Values Outside the Token Schema

The compact start panel uses a 1px near-black border at 10% opacity. The hero tracks at −3.6px.

## Elevation & Depth

| Level | Treatment | Use |
| --- | --- | --- |
| Base | Flat | Page background |
| Start panel | 1px translucent edge | Separate a compact panel from gray |

## Shapes

| Token | Radius | Use |
| --- | --- | --- |
| `{rounded.link}` | 4px | Navigation highlight |
| `{rounded.panel}` | 11px | Compact start panel |
| `{rounded.promo}` | 16px | Orange promotion |
| `{rounded.button}` | 100px | Pill actions |

## Components

### Buttons

Center a 14px label in a 42px header action. The hero uses 24px lettering in a 64px pill. On hover a black layer expands to 103% while a second label rises into place.

### Navigation

The desktop navigation uses Inter at 16px and weight 600. A link has 10px above, 20px on each side and 12px below. Active and hover treatments share a peach fill and a 4px radius.

### Start panel and promotion

Frame the start panel with 12px padding and 11px corners. Give the orange promotion 16px corners and leave a 13px gap between its contents.

## Do's and Don'ts

- Use the condensed face for the largest statements.
- Avoid filling the main action with promotional orange.

## Responsive Behavior

### Breakpoints

| Width | Headline | Layout |
| --- | --- | --- |
| 1440px | 180px | 98px header, 24px hero gutter |
| 390px | 74px | 67px header, 16px hero gutter and 57.72px headline leading |

## Iteration Guide

Check uppercase line breaks at both widths. Give Inter copy its own line box so it clears the tight display lines.

## Known Gaps

The peach navigation hover shares the active style. The active state was visible on Rewards, but the desktop link could not receive a pointer directly. The label animation is simplified. The public homepage kept its palette under light and dark system preferences. Intermediate breakpoints, keyboard focus, disabled states and signed-in screens remain unverified.
