---
version: '1'
name: Steam
description: Steam fits a search field and store links into a dark blue header. The cool blue links carry more color than
  the game labels.
colors:
  primary: '#a5b9d233'
  on-primary: '#f7f8f8'
  canvas: '#0f1924'
  ink: '#c6d4df'
  text-secondary: '#ffffff'
  surface: '#0f1924'
  line: '#ffffff24'
  feature-ink: '#ffffff'
  navigation-ink: '#1a9fff'
  detail-ink: '#ffffff'
  copy-ink: '#8f98a0'
  link-ink: '#ffffff'
  control-ink: '#ffffff'
  caption-ink: '#b8b6b4'
  feature-mobile-ink: '#ffffff'
  action-mobile-ink: '#f7f8f8'
  action-mobile-fill: '#a5b9d233'
  feature-base: '#0f1924'
  nav-base: '#171d25'
  action-base: '#0f1924'
  detail-base: '#0f1924'
  feature-label: '#ffffff'
typography:
  feature:
    fontFamily: Motiva Sans
    fontSize: 12px
    fontWeight: 400
  navigation:
    fontFamily: Motiva Sans
    fontSize: 16px
    fontWeight: 500
    lineHeight: 16px
  action:
    fontFamily: Motiva Sans
    fontSize: 13px
    fontWeight: 400
  detail:
    fontFamily: Motiva Sans
    fontSize: 13.3333px
    fontWeight: 400
  copy:
    fontFamily: Motiva Sans
    fontSize: 15px
    fontWeight: 400
  link:
    fontFamily: Motiva Sans
    fontSize: 14px
    fontWeight: 400
  control:
    fontFamily: Motiva Sans
    fontSize: 13px
    fontWeight: 400
  caption:
    fontFamily: Motiva Sans
    fontSize: 11px
    fontWeight: 400
    lineHeight: 24px
  feature-mobile:
    fontFamily: Motiva Sans
    fontSize: 12px
    fontWeight: 400
  action-mobile:
    fontFamily: Motiva Sans
    fontSize: 13px
    fontWeight: 400
rounded:
  radius-0: 0px
  radius-2: 2px
  radius-3: 3px
  radius-10: 10px
  radius-4: 4px
spacing:
  space-1: 1px
  space-2: 2px
  space-3: 3px
  space-4: 4px
  space-5: 5px
  space-6: 6px
  space-7: 7px
  space-8: 8px
  space-9: 10px
  space-10: 12px
  space-11: 15px
  space-12: 18px
  space-13: 45px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-0}'
    padding: 45px 7px 7px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-2}'
    padding: 6px
    height: 31px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    padding: 0px 10px
    height: 34px
  copy:
    typography: '{typography.copy}'
    textColor: '{colors.copy-ink}'
    rounded: '{rounded.radius-0}'
  link:
    typography: '{typography.link}'
    textColor: '{colors.link-ink}'
    rounded: '{rounded.radius-0}'
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 10px
    height: 46px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 18px 0px 5px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill}'
    rounded: '{rounded.radius-2}'
    padding: 6px
    height: 31px
---

## Overview

Steam fits a search field and store links into a dark blue header. The cool blue links carry more color than the game labels.

This guide covers store navigation and gift cards. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Copy Ink** (`{colors.copy-ink}`): Copy text.
- **Link Ink** (`{colors.link-ink}`): Link text.
- **Control Ink** (`{colors.control-ink}`): Control text.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
- **Feature Mobile Ink** (`{colors.feature-mobile-ink}`): Feature mobile text.
- **Action Mobile Ink** (`{colors.action-mobile-ink}`): Action mobile text.
- **Action Mobile Fill** (`{colors.action-mobile-fill}`): Action mobile fill.
- **Feature Base** (`{colors.feature-base}`): Example backdrop for the feature text.
- **Nav Base** (`{colors.nav-base}`): Example backdrop for navigation.
- **Action Base** (`{colors.action-base}`): Example backdrop for the action.
- **Detail Base** (`{colors.detail-base}`): Example backdrop for supporting text.
- **Feature Label** (`{colors.feature-label}`): Supporting text over the feature.

A transparent control inherits its surrounding surface. Example backdrops pair colors for legibility when campaign imagery is absent. The surface and divider roles describe the example composition.

## Typography

### Font Family

Motiva Sans. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | Motiva Sans | 12px | 400 | normal | normal |
| navigation | Motiva Sans | 16px | 500 | 16px | normal |
| action | Motiva Sans | 13px | 400 | normal | normal |
| detail | Motiva Sans | 13.3333px | 400 | normal | normal |
| copy | Motiva Sans | 15px | 400 | normal | normal |
| link | Motiva Sans | 14px | 400 | normal | normal |
| control | Motiva Sans | 13px | 400 | normal | normal |
| caption | Motiva Sans | 11px | 400 | 24px | normal |
| feature-mobile | Motiva Sans | 12px | 400 | normal | normal |
| action-mobile | Motiva Sans | 13px | 400 | normal | normal |

## Layout

The desktop feature occupies 1200 × 190 CSS pixels. Its text uses 12px type with normal leading. The navigation example uses 16px text and 45px 7px 7px padding. The action occupies 582 × 31 CSS pixels including its 6px padding.

### Spacing

Padding and gaps include 1px, 2px, 3px, 4px, 5px, 6px, 7px, 8px, 10px, 12px, 15px, 18px, 45px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, navigation, copy, link, control, caption, feature-mobile |
| 2px | action, action-mobile |
| 3px | Additional page element |
| 4px | Additional page element |
| 10px | Additional page element |

## Components

### Store navigation and gift cards

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | a | 1200 × 190 | 0px | 0px | 0px |
| navigation | a | 65 × 73 | 45px 7px 7px | 0px | 0px |
| action | a | 582 × 31 | 6px | 2px | 0px |
| detail | input | 446 × 34 | 0px 10px | 2px 0px 0px 2px | 1px |
| copy | p | 325 × 22 | 0px | 0px | 0px |
| link | a | 176 × 17 | 0px | 0px | 0px |
| control | button | 83 × 46 | 0px 10px | 0px | 0px |
| caption | span | 70 × 14 | 0px 18px 0px 5px | 0px | 0px |
| feature-mobile | a | 374 × 121 | 0px | 0px | 0px |
| action-mobile | a | 370 × 31 | 6px | 2px | 0px |

### Pointer states

On the desktop “COMMUNITY” link, color changes from `rgb(220, 222, 223)` to `rgb(255, 255, 255)`.

## Do's and Don'ts

- Preserve the contrast between the 12px feature and the 13.3333px detail.
- Keep the action’s 2px radius and its 400 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 12px | 12px | 1200 → 374 |
| action | 13px | 13px | 582 → 370 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the Motiva Sans navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to store navigation and gift cards in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
