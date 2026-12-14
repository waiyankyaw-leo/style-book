---
version: "1"
name: Phantom-design-analysis
description: The Phantom homepage pairs pale lavender with plum lettering. Rounded navigation floats above a centered headline, and the trading carousel uses broad pastel tiles with large, regular-weight captions.
colors:
  canvas: '#f5f2ff'
  ink: '#3c315b'
  primary: '#ab9ff2'
  on-primary: '#3c315b'
  card: '#fdfcfe'
  line: '#e2dffe'
  text-secondary: '#3c315b'
  cream: '#fffdf8'
  copy: '#1c1c1c'
typography:
  display:
    fontFamily: Phantom
    fontSize: 80px
    fontWeight: 400
    lineHeight: 88px
    letterSpacing: -2px
  display-mobile:
    fontFamily: Phantom
    fontSize: 29.25px
    fontWeight: 400
    lineHeight: 32.175px
    letterSpacing: -0.73125px
  section:
    fontFamily: Phantom
    fontSize: 96px
    fontWeight: 400
    lineHeight: 105.6px
    letterSpacing: -2.4px
  section-mobile:
    fontFamily: Phantom
    fontSize: 32px
    fontWeight: 400
    lineHeight: 35.2px
    letterSpacing: -0.8px
  body:
    fontFamily: Phantom
    fontSize: 30px
    fontWeight: 400
    lineHeight: 36px
  label:
    fontFamily: Phantom
    fontSize: 24px
    fontWeight: 400
    lineHeight: 32.4px
    letterSpacing: -0.6px
  nav:
    fontFamily: Phantom
    fontSize: 16px
    fontWeight: 400
  button:
    fontFamily: Phantom
    fontSize: 16px
    fontWeight: 400
    lineHeight: 20px
  button-mobile:
    fontFamily: Phantom
    fontSize: 14px
    fontWeight: 400
    lineHeight: 17.5px
  large:
    fontFamily: Phantom
    fontSize: 20px
    fontWeight: 400
    lineHeight: 25px
rounded:
  card: 24px
  action: 32px
  large: 96px
  rail: 100px
spacing:
  rail: 8px
  link: 12px
  inset: 16px
  compact: 24px
  action: 32px
  gutter: 48px
components:
  nav-link:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    padding: 12px 24px
  nav-action:
    backgroundColor: '{colors.primary}'
    textColor: '{colors.ink}'
    typography: '{typography.button}'
    rounded: '{rounded.action}'
    height: 52px
    padding: 16px 32px
  button-primary:
    backgroundColor: '{colors.line}'
    textColor: '{colors.ink}'
    typography: '{typography.large}'
    rounded: '{rounded.large}'
    height: 89px
    padding: 32px
  category:
    backgroundColor: '{colors.card}'
    textColor: '{colors.ink}'
    typography: '{typography.label}'
    rounded: '{rounded.rail}'
    height: 56px
    padding: 8px 16px
  feature:
    backgroundColor: '{colors.primary}'
    textColor: '{colors.copy}'
    typography: '{typography.body}'
    rounded: '{rounded.card}'
    padding: 48px 48px 0px
  headline:
    textColor: '{colors.cream}'
    typography: '{typography.display}'
---

## Overview

The Phantom homepage pairs pale lavender with plum lettering. Rounded navigation floats above a centered headline, and the trading carousel uses broad pastel tiles with large, regular-weight captions.

## Colors

### Surfaces

Start with `{colors.canvas}` and set reading text in `{colors.ink}`. Keep the tray and category labels near white in {colors.card}. Use {colors.cream} for light type over dark imagery.

### Actions

Use {colors.primary} for the compact action and {colors.line} for the hero action. Both use {colors.on-primary} lettering.

## Typography

Set the lead headline in Phantom at 80px with 88px leading and weight 400. Use Phantom at 30px with 36px leading and weight 400 for supporting copy. Keep the same regular weight even at 96px. The download page repeats the 96px section style with 105.6px leading.

## Layout

Allow 48px at the desktop edges. Center a 60px navigation tray with an 8px inset. Give the headline a 726px measure and leave 64px between its last line box and the large action.

## Values Outside the Token Schema

The feature tile has a soft 4px lilac glow and no stroke. The hero headline tracks at −2px.

## Elevation & Depth

| Level | Treatment | Use |
| --- | --- | --- |
| Base | Flat | Page background |
| Feature | 0 0 4px #e2dffe | Carousel tile |

## Shapes

| Token | Radius | Use |
| --- | --- | --- |
| `{rounded.card}` | 24px | Feature tile |
| `{rounded.action}` | 32px | Header action and link hover |
| `{rounded.large}` | 96px | Hero action |
| `{rounded.rail}` | 100px | Section label and navigation tray |

## Components

### Buttons

The large action uses 20px type and 32px padding. Hover switches its fill to lavender. Both download actions contract to 98.5% over 400ms.

### Navigation

The header is 92px tall. Links occupy 44px with 12px by 24px padding. Hover adds a 32px-radius layer in {colors.line}. The 52px download pill changes from lavender to pale lilac.

### Trading carousel

Set the category in a 56px capsule above the row. Start each 24px-radius tile with 48px of space above and beside a 30px caption. Leave the bottom open for artwork.

## Do's and Don'ts

- Separate titles from captions by size.
- Avoid boldening the headline to compensate for a long line.

## Responsive Behavior

### Breakpoints

| Width | Headline | Layout |
| --- | --- | --- |
| 1440px | 80px | 92px header and 48px tile insets |
| 390px | 29.25px | 82px header, 14px action label and 32px tile insets |

## Iteration Guide

Test the headline at 29.25px with 32.175px leading on a 390px screen. Trim the copy before shrinking the category label.

## Known Gaps

Carousel drag, search and installation states remain unverified. The public homepage kept its palette under light and dark system preferences. Intermediate breakpoints, keyboard focus, disabled states and signed-in screens remain unverified.
