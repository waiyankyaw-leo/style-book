---
version: "1"
name: Ledger-design-analysis
description: The Ledger homepage puts bright orange actions against a black campaign panel. Square device cards use fine gray outlines, crisp Inter titles and small monospaced tags.
colors:
  canvas: '#000000'
  ink: '#ffffff'
  primary: '#ff5300'
  on-primary: '#ffffff'
  card: '#171717'
  line: '#525252'
  text-secondary: '#f1f1f1'
  hover: '#d64600'
  shop-hover: '#767676'
  notice: '#262626'
typography:
  display:
    fontFamily: Inter
    fontSize: 50px
    fontWeight: 600
    lineHeight: 56px
    letterSpacing: -2.25px
  display-mobile:
    fontFamily: Inter
    fontSize: 40px
    fontWeight: 600
    lineHeight: 48px
    letterSpacing: -2px
  label:
    fontFamily: HMAlphaMono
    fontSize: 14px
    fontWeight: 500
    lineHeight: 18px
    letterSpacing: 0.42px
  lead:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 500
    lineHeight: 26px
    letterSpacing: -0.5px
  lead-mobile:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 600
    lineHeight: 28px
  section-mobile:
    fontFamily: Inter
    fontSize: 28px
    fontWeight: 600
    lineHeight: 32px
    letterSpacing: -1.26px
  nav:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
  button:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  body:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 28px
  tile:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: 600
    lineHeight: 32px
    letterSpacing: -1.08px
  tag:
    fontFamily: HMAlphaMono
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
    letterSpacing: 0.36px
  small:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
rounded:
  square: 0px
  button: 100px
spacing:
  badge: 4px
  label: 8px
  button: 12px
  link: 16px
  tile: 24px
  grid: 32px
  header: 68px
components:
  nav-link:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    rounded: '{rounded.square}'
    padding: 0px 24px
  nav-action:
    backgroundColor: '{colors.ink}'
    textColor: '{colors.canvas}'
    typography: '{typography.small}'
    rounded: '{rounded.button}'
    height: 32px
    padding: 8px 16px
  button-primary:
    backgroundColor: '{colors.primary}'
    textColor: '{colors.ink}'
    typography: '{typography.button}'
    rounded: '{rounded.button}'
    height: 52px
    padding: 12px 24px
  button-secondary:
    textColor: '{colors.ink}'
    typography: '{typography.button}'
    rounded: '{rounded.button}'
    height: 52px
    padding: 12px 24px
  device:
    backgroundColor: '{colors.card}'
    textColor: '{colors.ink}'
    typography: '{typography.body}'
    rounded: '{rounded.square}'
    padding: 0px 24px 24px
  tag:
    backgroundColor: '{colors.text-secondary}'
    textColor: '{colors.canvas}'
    typography: '{typography.label}'
    rounded: '{rounded.square}'
    padding: 4px 8px
  headline:
    backgroundColor: '{colors.canvas}'
    textColor: '{colors.ink}'
    typography: '{typography.display}'
    rounded: '{rounded.square}'
---

## Overview

The Ledger homepage puts bright orange actions against a black campaign panel. Square device cards use fine gray outlines, crisp Inter titles and small monospaced tags.

## Colors

### Surfaces

Start with `{colors.canvas}` and set reading text in `{colors.ink}`. Place {colors.card} tiles on black and trace their edges in {colors.line}. The outer page also uses white beyond the dark campaign.

### Actions

Use {colors.primary} for the campaign action. Match the 1px border to the fill, then change both to {colors.hover} on hover.

## Typography

Set the lead headline in Inter at 50px with 56px leading and weight 600. Use Inter at 16px with 28px leading and weight 400 for supporting copy. Use HMAlphaMono with 0.42px tracking for the 14px campaign tag. The Academy headline uses the same family at 68px. Keep device names in Inter.

## Layout

The dark campaign begins below a 35px notice. Start the desktop content 111px from the left. Give the headline a 608px measure and leave 24px between the introduction and its actions.

## Values Outside the Token Schema

The header has an inset 1px white-gray line at 10% opacity. A secondary pill uses a 1px white stroke over white at 10%, rising to 20% on hover.

## Elevation & Depth

| Level | Treatment | Use |
| --- | --- | --- |
| Base | Flat | Page background |
| Device | 1px solid #525252 | Product frame |

## Shapes

| Token | Radius | Use |
| --- | --- | --- |
| `{rounded.square}` | 0px | Device cards and labels |
| `{rounded.button}` | 100px | Shop and campaign actions |

## Components

### Buttons

Use 52px campaign controls with 12px by 24px padding. The Shop action stays at 32px with 12px type. Keep the campaign hover transition at 300ms.

### Navigation

The transparent 86px header has 68px side padding. Hover turns a white link black and reveals an orange indicator in 200ms. The white Shop pill turns gray in 150ms.

### Device comparison

Give each device a square frame and 24px side insets for the copy. Set the title at 24px with 32px leading. Place the mono tag and description below with 8px gaps.

## Do's and Don'ts

- Keep the campaign tag small above the headline.
- Avoid rounding product frames to match the buttons.

## Responsive Behavior

### Breakpoints

| Width | Headline | Layout |
| --- | --- | --- |
| 1440px | 50px | Three 385px tiles with 32px gaps |
| 390px | 40px | 76px header, centered title and stacked 330px actions with a 16px gap |

## Iteration Guide

Compare two product names of different lengths. Let the title wrap before the tag and keep the description aligned with the title.

## Known Gaps

The dark campaign is one region of a mixed page. Checkout, device setup and the exact geometry of the navigation indicator remain unverified. The public homepage kept its palette under light and dark system preferences. Intermediate breakpoints, keyboard focus, disabled states and signed-in screens remain unverified.
