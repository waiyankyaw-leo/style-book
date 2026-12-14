---
version: "1"
name: TrustWallet-design-analysis
description: The Trust Wallet homepage centers navy headlines on a pale inset panel. Blue marks the main download action. Smaller feature cards pair bold display labels with regular text and generous padding.
colors:
  canvas: '#eeeef0'
  ink: '#262a3f'
  primary: '#0500ff'
  on-primary: '#ffffff'
  card: '#f7f7f7'
  line: '#cdd8dc'
  text-secondary: '#1c2030'
  copy: '#090d21'
  hover: '#5d58f5'
typography:
  display:
    fontFamily: wixMadeforDisplay
    fontSize: 56px
    fontWeight: 700
    lineHeight: 61.6px
    letterSpacing: -1.12px
  display-mobile:
    fontFamily: wixMadeforDisplay
    fontSize: 32px
    fontWeight: 700
    lineHeight: 36.8px
    letterSpacing: -0.64px
  section:
    fontFamily: wixMadeforDisplay
    fontSize: 40px
    fontWeight: 700
    lineHeight: 44px
    letterSpacing: -0.8px
  tile:
    fontFamily: wixMadeforDisplay
    fontSize: 24px
    fontWeight: 700
    lineHeight: 26.4px
    letterSpacing: -0.48px
  lead:
    fontFamily: wixMadeforText
    fontSize: 18px
    fontWeight: 400
    lineHeight: 27px
    letterSpacing: -0.16px
  body:
    fontFamily: wixMadeforText
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: -0.16px
  nav:
    fontFamily: wixMadeforText
    fontSize: 14px
    fontWeight: 400
    lineHeight: 16.8px
    letterSpacing: -0.16px
  compact:
    fontFamily: wixMadeforText
    fontSize: 14px
    fontWeight: 700
    lineHeight: 16.8px
    letterSpacing: -0.16px
  button:
    fontFamily: wixMadeforText
    fontSize: 16px
    fontWeight: 700
    lineHeight: 24px
    letterSpacing: -0.32px
  notice:
    fontFamily: wixMadeforText
    fontSize: 14px
    fontWeight: 400
    lineHeight: 18.2px
    letterSpacing: -0.28px
rounded:
  tile: 16px
  hero: 24px
  pill: 9999px
spacing:
  link: 12px
  compact: 16px
  gutter: 20px
  card: 24px
  top: 80px
components:
  nav-link:
    textColor: '{colors.text-secondary}'
    typography: '{typography.nav}'
    rounded: '{rounded.pill}'
    height: 32px
    padding: 0px 12px
  nav-action:
    textColor: '{colors.ink}'
    typography: '{typography.compact}'
    rounded: '{rounded.pill}'
    height: 32px
    padding: 0px 16px
  button-primary:
    backgroundColor: '{colors.primary}'
    textColor: '{colors.on-primary}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    height: 44px
    padding: 0px 24px
  feature:
    backgroundColor: '{colors.card}'
    textColor: '{colors.copy}'
    typography: '{typography.body}'
    rounded: '{rounded.tile}'
    padding: 24px
  headline:
    backgroundColor: '{colors.card}'
    textColor: '{colors.ink}'
    typography: '{typography.display}'
    rounded: '{rounded.hero}'
    padding: 80px 20px 0px
  comparison:
    backgroundColor: '{colors.on-primary}'
    textColor: '{colors.ink}'
    typography: '{typography.body}'
    rounded: '{rounded.hero}'
  notice:
    textColor: '{colors.text-secondary}'
    typography: '{typography.notice}'
    rounded: '{rounded.pill}'
    padding: 6px 6px 6px 16px
---

## Overview

The Trust Wallet homepage centers navy headlines on a pale inset panel. Blue marks the main download action. Smaller feature cards pair bold display labels with regular text and generous padding.

## Colors

### Surfaces

Start with `{colors.canvas}` and set reading text in `{colors.ink}`. Use {colors.card} for the hero and feature cards. The deeper {colors.copy} gives small descriptions more contrast.

### Actions

Pair {colors.primary} with {colors.on-primary}. Hover moves the main button toward violet in {colors.hover}.

## Typography

Set the lead headline in wixMadeforDisplay at 56px with 61.6px leading and weight 700. Use wixMadeforText at 16px with 24px leading and weight 400 for supporting copy. Wix Madefor Display handles bold headings. Wix Madefor Text carries labels and descriptions. The installation page uses the 40px section style for its title.

## Layout

Inset the hero by 20px and start the announcement 80px below its top. Keep the introduction within 540px. Center the feature row in 1080px with three 352px cards.

## Values Outside the Token Schema

The white comparison panel has a 1px border in rgba(160,161,173,.32). The announcement uses a 16% tint of the same gray.

## Elevation & Depth

| Level | Treatment | Use |
| --- | --- | --- |
| Base | Flat | Page background |
| Comparison | 1px gray edge | White comparison panel |

## Shapes

| Token | Radius | Use |
| --- | --- | --- |
| `{rounded.tile}` | 16px | Feature card |
| `{rounded.hero}` | 24px | Hero and comparison panel |
| `{rounded.pill}` | 9999px | Buttons and announcement |

## Components

### Buttons

Use a 44px primary pill with 24px side padding and a bold 16px label. The smaller 32px version takes 16px side padding and a 14px label.

### Navigation

The 80px header uses 32px controls. Links switch to white backgrounds on hover. The compact download starts with a 10% navy tint and changes to blue with white text in 150ms.

### Feature cards

Leave 24px inside a 16px corner. Separate the 24px title from the 16px description by 16px. Both lines share the same left edge.

## Do's and Don'ts

- Keep the hero centered and the feature descriptions left aligned.
- Avoid turning every header control blue.

## Responsive Behavior

### Breakpoints

| Width | Headline | Layout |
| --- | --- | --- |
| 1440px | 56px | 80px header and 80px hero top inset |
| 390px | 32px | 60px header, 40px hero top inset and 16px introduction |

## Iteration Guide

Check that the title fits at 32px with 36.8px leading. Keep the download pill at 44px and let supporting copy wrap.

## Known Gaps

Language selection and installation dialogs remain unverified. The public homepage kept its palette under light and dark system preferences. Intermediate breakpoints, keyboard focus, disabled states and signed-in screens remain unverified.
