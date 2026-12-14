---
version: '1'
name: Docker
description: Docker gives the sales action a bright blue fill. A pale headline sits on a nearly black feature area.
colors:
  primary: '#475bff'
  on-primary: '#ffffff'
  canvas: '#fffdfa'
  ink: '#3f4348'
  text-secondary: '#101010'
  surface: '#f5f2ee'
  line: '#fffcf95c'
  feature-ink: '#fffdfa'
  navigation-ink: '#fffdfa'
  detail-ink: '#fffdfa'
  section-ink: '#101010'
  item-ink: '#101010'
  copy-ink: '#3f4348'
  link-ink: '#adb6ff'
  control-ink: '#00000000'
  caption-ink: '#fffdfa'
  pointer-ink: '#fffdfa'
  pointer-fill: '#111111b8'
  pointer-hover-ink: '#fffdfa'
  pointer-hover-fill: '#272726'
  feature-mobile-ink: '#fffdfa'
  detail-mobile-ink: '#fffdfa'
  feature-base: '#101010'
  nav-base: '#101010'
  action-base: '#475bff'
  detail-base: '#101010'
  feature-label: '#ffffff'
typography:
  feature:
    fontFamily: GT Planar
    fontSize: 72px
    fontWeight: 400
    lineHeight: 74.88px
    letterSpacing: -2.16px
  navigation:
    fontFamily: GT Standard
    fontSize: 14px
    fontWeight: 400
    lineHeight: 14px
  action:
    fontFamily: GT Standard
    fontSize: 14px
    fontWeight: 400
    lineHeight: 14px
  detail:
    fontFamily: GT Planar
    fontSize: 22px
    fontWeight: 300
    lineHeight: 33px
    letterSpacing: -0.22px
  section:
    fontFamily: GT Planar
    fontSize: 44px
    fontWeight: 400
    lineHeight: 49.28px
    letterSpacing: -1.1px
  item:
    fontFamily: GT Planar
    fontSize: 24px
    fontWeight: 400
    lineHeight: 28.8px
    letterSpacing: -0.48px
  copy:
    fontFamily: GT Standard
    fontSize: 21.6px
    fontWeight: 400
    lineHeight: 31.32px
  link:
    fontFamily: GT Standard
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  control:
    fontFamily: GT Standard
    fontSize: 16px
    fontWeight: 400
    lineHeight: 0px
  caption:
    fontFamily: GT Standard
    fontSize: 14px
    fontWeight: 400
    lineHeight: 14px
  pointer:
    fontFamily: GT Standard
    fontSize: 14px
    fontWeight: 400
    lineHeight: 14px
  pointer-hover:
    fontFamily: GT Standard
    fontSize: 14px
    fontWeight: 400
    lineHeight: 14px
  feature-mobile:
    fontFamily: GT Planar
    fontSize: 36px
    fontWeight: 400
    lineHeight: 37.44px
    letterSpacing: -1.08px
  detail-mobile:
    fontFamily: GT Planar
    fontSize: 17px
    fontWeight: 300
    lineHeight: 25.5px
    letterSpacing: -0.17px
rounded:
  radius-0: 0px
  radius-3: 3px
  radius-6: 6px
  radius-20: 20px
  radius-9-78469: 9.78469px
  radius-2: 2px
spacing:
  space-1: 1px
  space-2: 2px
  space-3: 3.5px
  space-4: 5px
  space-5: 6px
  space-6: 6.29016px
  space-7: 6.48px
  space-8: 7px
  space-9: 7.2px
  space-10: 8px
  space-11: 10px
  space-12: 11px
  space-13: 12px
  space-14: 13.9781px
  space-15: 16px
  space-16: 18px
  space-17: 31.68px
  space-18: 34.56px
  space-19: 48px
  space-20: 55.296px
  space-21: 64px
  space-22: 96px
  space-23: 112px
  space-24: 128px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 0px 7.2px
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 18px
    height: 54px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-3}'
    padding: 10px 12px
    height: 36px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    rounded: '{rounded.radius-0}'
  section:
    typography: '{typography.section}'
    textColor: '{colors.section-ink}'
    rounded: '{rounded.radius-0}'
  item:
    typography: '{typography.item}'
    textColor: '{colors.item-ink}'
    rounded: '{rounded.radius-0}'
  copy:
    typography: '{typography.copy}'
    textColor: '{colors.copy-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 0px 6.48px
  link:
    typography: '{typography.link}'
    textColor: '{colors.link-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 16px 0px 8px
    height: 54px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-3}'
    height: 36px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    rounded: '{rounded.radius-3}'
    padding: 10px 12px
    height: 36px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    rounded: '{rounded.radius-3}'
    padding: 10px 12px
    height: 36px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 0px 3.6px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
---

## Overview

Docker gives the sales action a bright blue fill. A pale headline sits on a nearly black feature area.

This guide covers developer tools and product information. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

## Colors

### Surfaces and labels

- **Primary** (`{colors.primary}`): Action fill.
- **On Primary** (`{colors.on-primary}`): Action label.
- **Canvas** (`{colors.canvas}`): Page background.
- **Ink** (`{colors.ink}`): High contrast type on the page.
- **Text Secondary** (`{colors.text-secondary}`): Supporting type in the example.
- **Surface** (`{colors.surface}`): Supporting surface in the example.
- **Line** (`{colors.line}`): Divider color in the example.
- **Feature Ink** (`{colors.feature-ink}`): Feature text.
- **Navigation Ink** (`{colors.navigation-ink}`): Navigation text.
- **Detail Ink** (`{colors.detail-ink}`): Detail text.
- **Section Ink** (`{colors.section-ink}`): Section text.
- **Item Ink** (`{colors.item-ink}`): Item text.
- **Copy Ink** (`{colors.copy-ink}`): Copy text.
- **Link Ink** (`{colors.link-ink}`): Link text.
- **Control Ink** (`{colors.control-ink}`): Control text.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
- **Pointer Ink** (`{colors.pointer-ink}`): Pointer text.
- **Pointer Fill** (`{colors.pointer-fill}`): Pointer fill.
- **Pointer Hover Ink** (`{colors.pointer-hover-ink}`): Pointer hover text.
- **Pointer Hover Fill** (`{colors.pointer-hover-fill}`): Pointer hover fill.
- **Feature Mobile Ink** (`{colors.feature-mobile-ink}`): Feature mobile text.
- **Detail Mobile Ink** (`{colors.detail-mobile-ink}`): Detail mobile text.
- **Feature Base** (`{colors.feature-base}`): Example backdrop for the feature text.
- **Nav Base** (`{colors.nav-base}`): Example backdrop for navigation.
- **Action Base** (`{colors.action-base}`): Example backdrop for the action.
- **Detail Base** (`{colors.detail-base}`): Example backdrop for supporting text.
- **Feature Label** (`{colors.feature-label}`): Supporting text over the feature.

A transparent control inherits its surrounding surface. Example backdrops pair colors for legibility when campaign imagery is absent. The surface and divider roles describe the example composition.

## Typography

### Font Family

GT Planar, GT Standard. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | GT Planar | 72px | 400 | 74.88px | -2.16px |
| navigation | GT Standard | 14px | 400 | 14px | normal |
| action | GT Standard | 14px | 400 | 14px | normal |
| detail | GT Planar | 22px | 300 | 33px | -0.22px |
| section | GT Planar | 44px | 400 | 49.28px | -1.1px |
| item | GT Planar | 24px | 400 | 28.8px | -0.48px |
| copy | GT Standard | 21.6px | 400 | 31.32px | normal |
| link | GT Standard | 16px | 400 | 24px | normal |
| control | GT Standard | 16px | 400 | 0px | normal |
| caption | GT Standard | 14px | 400 | 14px | normal |
| pointer | GT Standard | 14px | 400 | 14px | normal |
| pointer-hover | GT Standard | 14px | 400 | 14px | normal |
| feature-mobile | GT Planar | 36px | 400 | 37.44px | -1.08px |
| detail-mobile | GT Planar | 17px | 300 | 25.5px | -0.17px |

## Layout

The desktop feature occupies 771 × 157 CSS pixels. Its text uses 72px type with 74.88px leading. The navigation example uses 14px text and 0px 18px padding. The action occupies 112 × 36 CSS pixels including its 10px 12px padding.

### Spacing

Padding and gaps include 1px, 2px, 3.5px, 5px, 6px, 6.29016px, 6.48px, 7px, 7.2px, 8px, 10px, 11px, 12px, 13.9781px, 16px, 18px, 31.68px, 34.56px, 48px, 55.296px, 64px, 96px, 112px, 128px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, navigation, detail, section, item, copy, link, caption, feature-mobile, detail-mobile |
| 2px | Additional page element |
| 3px | action, control, pointer, pointer-hover |
| 6px | Additional page element |
| 9.78469px | Additional page element |
| 20px | Additional page element |

## Components

### Developer tools and product information

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 771 × 157 | 0px 0px 7.2px | 0px | 0px |
| navigation | a | 92 × 54 | 0px 18px | 0px | 0px |
| action | a | 112 × 36 | 10px 12px | 3px | 1px |
| detail | p | 499 × 66 | 0px | 0px | 0px |
| section | h2 | 879 × 99 | 0px | 0px | 0px |
| item | h3 | 520 × 28 | 0px | 0px | 0px |
| copy | p | 433 × 69 | 0px 0px 6.48px | 0px | 0px |
| link | a | 115 × 54 | 0px 16px 0px 8px | 0px | 0px |
| control | button | 36 × 36 | 0px | 3px | 0px |
| caption | span | 56 × 14 | 0px | 0px | 0px |
| pointer | a | 67 × 36 | 10px 12px | 3px | 1px |
| pointer-hover | a | 67 × 36 | 10px 12px | 3px | 1px |
| feature-mobile | h1 | 358 × 116 | 0px 0px 3.6px | 0px | 0px |
| detail-mobile | p | 358 × 77 | 0px | 0px | 0px |

### Pointer states

On the desktop “Products” link, color changes from `rgb(255, 253, 250)` to `rgb(173, 182, 255)`.

Compare `pointer` with `pointer-hover` for the a element.

## Do's and Don'ts

- Preserve the contrast between the 72px feature and the 22px detail.
- Keep the action’s 3px radius and its 400 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 72px | 36px | 771 → 358 |
| detail | 22px | 17px | 499 → 358 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the GT Standard navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to developer tools and product information in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
