---
version: "1"
name: Solana-design-analysis
description: Solana sets broad, tightly spaced headlines above short introductions. White pill buttons and a dark charcoal ground give event artwork room to carry the colour.
colors:
  canvas: "#121212"
  text: "#FFFFFF"
  text-muted: "#ABABBA"
  line: "#848895"
  primary: "#FFFFFF"
  on-primary: "#000000"
  nav: "#FFFFFF"
  surface: "#121212"
typography:
  body:
    fontFamily: Diatype
    fontSize: 21px
    fontWeight: 400
    lineHeight: 29.4px
  nav:
    fontFamily: Diatype
    fontSize: 15px
    fontWeight: 400
    lineHeight: 22.5px
  button:
    fontFamily: Diatype
    fontSize: 18px
    fontWeight: 500
    lineHeight: 23.94px
    letterSpacing: -0.18px
  display:
    fontFamily: Diatype
    fontSize: 88px
    fontWeight: 500
    lineHeight: 88px
    letterSpacing: -2.64px
  lead:
    fontFamily: Diatype
    fontSize: 24px
    fontWeight: 500
    lineHeight: 31.92px
    letterSpacing: -0.48px
  display-mobile:
    fontFamily: Diatype
    fontSize: 40px
    fontWeight: 500
    lineHeight: 44px
    letterSpacing: -1.2px
  title:
    fontFamily: Diatype
    fontSize: 24px
    fontWeight: 500
    lineHeight: 31.992px
    letterSpacing: -0.48px
  section:
    fontFamily: Diatype
    fontSize: 64px
    fontWeight: 500
    lineHeight: 72px
    letterSpacing: -2.56px
  compact:
    fontFamily: Diatype
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: -0.16px
  button-mobile:
    fontFamily: Diatype
    fontSize: 16px
    fontWeight: 500
    lineHeight: 20px
    letterSpacing: -0.16px
  developer:
    fontFamily: ABC Diatype
    fontSize: 56px
    fontWeight: 500
    lineHeight: 58.24px
    letterSpacing: -1.96px
  lead-mobile:
    fontFamily: Diatype
    fontSize: 18px
    fontWeight: 500
    lineHeight: 23.94px
    letterSpacing: -0.36px
rounded:
  search: 8px
  pill: 9999px
spacing:
  space-4: 4px
  space-6: 6px
  space-8: 8px
  space-10: 10px
  space-12: 12px
  space-14: 14px
  space-16: 16px
  space-20: 20px
  space-24: 24px
components:
  button-primary:
    textColor: '{colors.on-primary}'
    typography: '{typography.button}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    padding: 12px 20px
    height: 48px
  secondary:
    textColor: '{colors.text}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 0px 24px
    height: 48px
  compact:
    textColor: '{colors.text}'
    typography: '{typography.compact}'
    backgroundColor: '{colors.on-primary}'
    rounded: '{rounded.pill}'
    padding: 6px 16px
    height: 32px
  event:
    textColor: '{colors.text}'
    typography: '{typography.title}'
    padding: 0px 4px
  nav-link:
    textColor: '{colors.nav}'
    typography: '{typography.nav}'
    rounded: '{rounded.pill}'
    padding: 4px 14px
    height: 36px
---

## Overview

Solana sets broad, tightly spaced headlines above short introductions. White pill buttons and a dark charcoal ground give event artwork room to carry the colour.

## Colors

### Surfaces and controls

Use white for the first action, #ABABBA for introductory text and #848895 for language controls.

| Token | Value | Use |
| --- | --- | --- |
| `{colors.canvas}` | #121212 | Page background |
| `{colors.text}` | #FFFFFF | Main lettering |
| `{colors.text-muted}` | #ABABBA | Introduction |
| `{colors.line}` | #848895 | Language control text |
| `{colors.primary}` | #FFFFFF | Action fill |
| `{colors.on-primary}` | #000000 | Action lettering |
| `{colors.nav}` | #FFFFFF | Navigation lettering at full opacity |
| `{colors.surface}` | #121212 | Page surface |

## Typography

### Font Family

Diatype, Helvetica, Arial, sans-serif

### Hierarchy

| Role | Size / line height | Weight |
| --- | --- | --- |
| body | 21px / 29.4px | 400 |
| nav | 15px / 22.5px | 400 |
| button | 18px / 23.94px | 500 |
| display | 88px / 88px | 500 |
| lead | 24px / 31.92px | 500 |
| display-mobile | 40px / 44px | 500 |
| title | 24px / 31.992px | 500 |
| section | 64px / 72px | 500 |
| compact | 16px / 24px | 400 |
| button-mobile | 16px / 20px | 500 |
| developer | 56px / 58.24px | 500 |
| lead-mobile | 18px / 23.94px | 500 |

### Principles

Set the main heading at weight 500 with −2.64px tracking. Relax tracking to −1.2px on small screens and reduce the introduction to 18px/23.94px.

## Layout

### Spacing System

Use 4px, 6px, 8px, 10px, 12px, 14px, 16px, 20px, 24px across gaps, insets and control padding.

### Grid & Container

Set the desktop headline in a 1024px measure. Limit its supporting paragraph to 440px so the two blocks have different silhouettes. A developer introduction uses a separate white surface with #18181B type at 56px/58.24px.

## Values Outside the Token Schema

The shortcut control is 36px high with 10px sides, 8px corners and a 1px white line at 15%. Its contents sit 8px apart.

## Elevation & Depth

| Level | Treatment | Use |
| --- | --- | --- |
| Resting action | none | Use the white pill silhouette |

## Shapes

### Border Radius Scale

| Token | Value | Use |
| --- | --- | --- |
| `{rounded.search}` | 8px | Shortcut |
| `{rounded.pill}` | 9999px | Primary action, secondary, compact, nav-link |

## Components

### Buttons

Get started uses black type on white with 12px by 20px padding and an 8px internal gap. Hover reduces the white fill to 90% in 150ms. View all keeps a 1px outline of #ECE4FD at 20%.

### Cards & Containers

Event links use square corners and 4px horizontal padding. Place a 24px medium heading below the art. Keep the action pill distinct from the image frame.

### Navigation

The bar has an 80% black background. Menu text rises from 64% white to solid white over an 8% white pill in 200ms.

## Do's and Don'ts

### Do

Give the heading enough width for a two-line statement.

### Don't

Avoid carrying the white developer canvas into the dark event list.

## Responsive Behavior

### Breakpoints

| Viewport | Layout |
| --- | --- |
| 1440px | 56px bar, 88px/88px heading |
| 390px | 56px bar, 40px/44px heading, 44px action |

## Iteration Guide

Set the display measure first. Check the mobile line breaks before placing the event pair.

## Known Gaps

The developer page uses its own palette. Its full component set and open search dialog are outside this study. Exact transition widths between layouts remain unverified.
