---
version: "1"
name: Ethereum-design-analysis
description: Ethereum pairs heavy Inter headlines with regular-weight explanations. Violet actions gain a crisp offset shadow on hover. The same reading hierarchy works on white and black.
colors:
  canvas: "#FFFFFF"
  text: "#121212"
  text-muted: "#616161"
  line: "#CFCFCF"
  primary: "#6C24E0"
  on-primary: "#FFFFFF"
  nav: "#121212"
  link: "#6C24E0"
  hover: "#9357F4"
  offset: "#ECE0FF"
  outline: "#8C8C8C"
  canvas-dark: "#000000"
  text-dark: "#EDEDED"
  nav-dark: "#EDEDED"
  text-muted-dark: "#8C8C8C"
  line-dark: "#333333"
  link-dark: "#B48EF0"
  offset-dark: "#1F0547"
  outline-dark: "#616161"
  surface: "#FFFFFF"
typography:
  body:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 25.6px
  nav:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 25.6px
  button:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 400
    lineHeight: 28.8px
  display:
    fontFamily: Inter
    fontSize: 64px
    fontWeight: 900
    lineHeight: 57.6px
  lead:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: 400
    lineHeight: 39px
    letterSpacing: 0.07px
  display-mobile:
    fontFamily: Inter
    fontSize: 48px
    fontWeight: 900
    lineHeight: 52.8px
  stat:
    fontFamily: Inter
    fontSize: 36px
    fontWeight: 700
    lineHeight: 43.2px
  label:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 600
    lineHeight: 22.4px
    letterSpacing: 0.7px
  section:
    fontFamily: Inter
    fontSize: 60px
    fontWeight: 900
    lineHeight: 72px
  lead-mobile:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 400
    lineHeight: 29.25px
    letterSpacing: 0.07px
rounded:
  control: 4px
  action: 8px
spacing:
  space-4: 4px
  space-8: 8px
  space-12: 12px
  space-16: 16px
  space-24: 24px
  space-32: 32px
components:
  button-primary:
    textColor: '{colors.on-primary}'
    typography: '{typography.button}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.action}'
    padding: 12px 32px
    height: 54.8px
  secondary:
    textColor: '{colors.link}'
    typography: '{typography.nav}'
    rounded: '{rounded.control}'
    padding: 8px 16px
    height: 43.6px
  nav-link:
    textColor: '{colors.nav}'
    typography: '{typography.nav}'
    rounded: '{rounded.control}'
    padding: 8px 16px
    height: 43.6px
  metric:
    textColor: '{colors.text}'
    typography: '{typography.stat}'
  caption:
    textColor: '{colors.text-muted}'
    typography: '{typography.body}'
---

## Overview

Ethereum pairs heavy Inter headlines with regular-weight explanations. Violet actions gain a crisp offset shadow on hover. The same reading hierarchy works on white and black.

## Colors

### Surfaces and controls

Keep the primary action violet in both modes. Change inline links to pale violet against black.

| Token | Value | Use |
| --- | --- | --- |
| `{colors.canvas}` | #FFFFFF | Page background |
| `{colors.text}` | #121212 | Main lettering |
| `{colors.text-muted}` | #616161 | Supporting copy |
| `{colors.line}` | #CFCFCF | Neutral edge |
| `{colors.primary}` | #6C24E0 | Action fill |
| `{colors.on-primary}` | #FFFFFF | Action lettering |
| `{colors.nav}` | #121212 | Navigation lettering at full opacity |
| `{colors.link}` | #6C24E0 | Inline link |
| `{colors.hover}` | #9357F4 | Action hover |
| `{colors.offset}` | #ECE0FF | Action shadow |
| `{colors.outline}` | #8C8C8C | Search edge |
| `{colors.canvas-dark}` | #000000 | Page background in dark mode |
| `{colors.text-dark}` | #EDEDED | Main lettering in dark mode |
| `{colors.nav-dark}` | #EDEDED | Navigation lettering at full opacity in dark mode |
| `{colors.text-muted-dark}` | #8C8C8C | Supporting copy in dark mode |
| `{colors.line-dark}` | #333333 | Neutral edge in dark mode |
| `{colors.link-dark}` | #B48EF0 | Inline link in dark mode |
| `{colors.offset-dark}` | #1F0547 | Action shadow in dark mode |
| `{colors.outline-dark}` | #616161 | Search edge in dark mode |
| `{colors.surface}` | #FFFFFF | Page surface |

## Typography

### Font Family

Inter, Arial, sans-serif

### Hierarchy

| Role | Size / line height | Weight |
| --- | --- | --- |
| body | 16px / 25.6px | 400 |
| nav | 16px / 25.6px | 400 |
| button | 18px / 28.8px | 400 |
| display | 64px / 57.6px | 900 |
| lead | 24px / 39px | 400 |
| display-mobile | 48px / 52.8px | 900 |
| stat | 36px / 43.2px | 700 |
| label | 14px / 22.4px | 600 |
| section | 60px / 72px | 900 |
| lead-mobile | 18px / 29.25px | 400 |

### Principles

Use 900 for the shortest headlines and 400 for the introduction. Allow the 24px lead a full 39px line. Reduce the introduction to 18px/29.25px on phones.

## Layout

### Spacing System

Use 4px, 8px, 12px, 16px, 24px, 32px across gaps, insets and control padding.

### Grid & Container

Give the main heading about 893px and its supporting paragraph 741px on a wide screen. The explainer page uses a 688px title block with a more relaxed 60px/72px heading.

## Values Outside the Token Schema

Frame the search trigger with a 1px grey outline and 4px corners. Separate the violet text and shortcut by 8px.

## Elevation & Depth

| Level | Treatment | Use |
| --- | --- | --- |
| Action hover | 4px 4px 0 #ECE0FF | Use #1F0547 on black |

## Shapes

### Border Radius Scale

| Token | Value | Use |
| --- | --- | --- |
| `{rounded.control}` | 4px | secondary, nav-link |
| `{rounded.action}` | 8px | Primary action |

## Components

### Buttons

Start here uses a transparent 1px border, 12px by 32px padding and an 8px radius. On hover shift the fill to #9357F4 and add a sharp 4px offset shadow over 200ms.

### Cards & Containers

Build a metric from a 36px bold value and a 16px muted caption. A comparison heading uses 14px capitals with 0.7px tracking.

### Navigation

Use 16px regular text and 8px by 16px insets. When the Learn menu opens on hover, its visible label takes the link color, #6C24E0 in light mode and #B48EF0 in dark mode. The surrounding control computes to #9357F4 and #CDB0FD respectively. Apply the label color directly to the inner text.

## Do's and Don'ts

### Do

Keep room below and to the right of the action for the hover shadow.

### Don't

Avoid applying the heavy headline weight to reading text.

## Responsive Behavior

### Breakpoints

| Viewport | Layout |
| --- | --- |
| 1440px | 76px bar, 64px/57.6px heading |
| 390px | 76px bar, 48px/52.8px heading in 358px |

## Iteration Guide

Test a two-line title above a short lead, then check the action shadow on both backgrounds.

## Known Gaps

Wallet connections and the expanded search results are outside this study. Exact transition widths between layouts remain unverified.
