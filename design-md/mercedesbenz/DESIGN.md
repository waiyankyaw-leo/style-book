---
version: '1'
name: Mercedes-Benz
description: Mercedes-Benz contrasts a light display face with small utility links. Language choices stay compact against
  the dark navigation.
colors:
  primary: '#000000'
  on-primary: '#ffffff'
  canvas: '#000000'
  ink: '#ffffff'
  text-secondary: '#9f9f9f'
  surface: '#000000'
  line: '#9f9f9f'
  feature-ink: '#ffffff'
  navigation-ink: '#ffffff'
  detail-ink: '#0000ee'
  section-ink: '#000000'
  item-ink: '#ffffff'
  copy-ink: '#919191'
  link-ink: '#9f9f9f'
  control-ink: '#ffffff'
  caption-ink: '#919191'
  feature-mobile-ink: '#ffffff'
  action-mobile-ink: '#ffffff'
  detail-mobile-ink: '#0000ee'
  feature-base: '#000000'
  nav-base: '#000000'
  action-base: '#000000'
  detail-base: '#ffffff'
  feature-label: '#ffffff'
typography:
  feature:
    fontFamily: MBCorpo Title
    fontSize: 48px
    fontWeight: 400
    lineHeight: 60px
  navigation:
    fontFamily: MBCorpo Text
    fontSize: 18px
    fontWeight: 400
    lineHeight: 28px
  action:
    fontFamily: MBCorpo Text
    fontSize: 14px
    fontWeight: 400
    lineHeight: 22px
  detail:
    fontFamily: MBCorpo Text
    fontSize: 14px
    fontWeight: 400
    lineHeight: 22px
  section:
    fontFamily: MBCorpo Title
    fontSize: 64px
    fontWeight: 400
    lineHeight: 72px
  item:
    fontFamily: MBCorpo Text
    fontSize: 18px
    fontWeight: 700
    lineHeight: 18px
  copy:
    fontFamily: MBCorpo Text
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
  link:
    fontFamily: MBCorpo Text
    fontSize: 14px
    fontWeight: 400
    lineHeight: 22px
  control:
    fontFamily: MBCorpo Text
    fontSize: 13.3333px
    fontWeight: 400
  caption:
    fontFamily: MBCorpo Text
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
  feature-mobile:
    fontFamily: MBCorpo Title
    fontSize: 39px
    fontWeight: 400
    lineHeight: 46.8px
  action-mobile:
    fontFamily: MBCorpo Text
    fontSize: 14px
    fontWeight: 400
    lineHeight: 22px
  detail-mobile:
    fontFamily: MBCorpo Text
    fontSize: 14px
    fontWeight: 400
    lineHeight: 22px
rounded:
  radius-0: 0px
spacing:
  space-1: 1px
  space-2: 3px
  space-3: 50px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-0}'
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    rounded: '{rounded.radius-0}'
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
  link:
    typography: '{typography.link}'
    textColor: '{colors.link-ink}'
    rounded: '{rounded.radius-0}'
    height: 41px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-0}'
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    rounded: '{rounded.radius-0}'
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
---

## Overview

Mercedes-Benz contrasts a light display face with small utility links. Language choices stay compact against the dark navigation.

This guide covers vehicle features and regional links. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

## Colors

### Surfaces and labels

- **Primary** (`{colors.primary}`): Example background for the transparent action.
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
- **Feature Mobile Ink** (`{colors.feature-mobile-ink}`): Feature mobile text.
- **Action Mobile Ink** (`{colors.action-mobile-ink}`): Action mobile text.
- **Detail Mobile Ink** (`{colors.detail-mobile-ink}`): Detail mobile text.
- **Feature Base** (`{colors.feature-base}`): Example backdrop for the feature text.
- **Nav Base** (`{colors.nav-base}`): Example backdrop for navigation.
- **Action Base** (`{colors.action-base}`): Example backdrop for the action.
- **Detail Base** (`{colors.detail-base}`): Example backdrop for supporting text.
- **Feature Label** (`{colors.feature-label}`): Supporting text over the feature.

A transparent control inherits its surrounding surface. Example backdrops pair colors for legibility when campaign imagery is absent. The surface and divider roles describe the example composition.

## Typography

### Font Family

MBCorpo Title, MBCorpo Text. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | MBCorpo Title | 48px | 400 | 60px | normal |
| navigation | MBCorpo Text | 18px | 400 | 28px | normal |
| action | MBCorpo Text | 14px | 400 | 22px | normal |
| detail | MBCorpo Text | 14px | 400 | 22px | normal |
| section | MBCorpo Title | 64px | 400 | 72px | normal |
| item | MBCorpo Text | 18px | 700 | 18px | normal |
| copy | MBCorpo Text | 14px | 400 | 21px | normal |
| link | MBCorpo Text | 14px | 400 | 22px | normal |
| control | MBCorpo Text | 13.3333px | 400 | normal | normal |
| caption | MBCorpo Text | 14px | 400 | 21px | normal |
| feature-mobile | MBCorpo Title | 39px | 400 | 46.8px | normal |
| action-mobile | MBCorpo Text | 14px | 400 | 22px | normal |
| detail-mobile | MBCorpo Text | 14px | 400 | 22px | normal |

## Layout

The desktop feature occupies 455 × 48 CSS pixels. Its text uses 48px type with 60px leading. The navigation example uses 18px text and 0px padding. The action occupies 61 × 19 CSS pixels including its 0px padding.

### Spacing

Padding and gaps include 1px, 3px, 50px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, navigation, action, detail, section, item, copy, link, control, caption, feature-mobile, action-mobile, detail-mobile |

## Components

### Vehicle features and regional links

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 455 × 48 | 0px | 0px | 0px |
| navigation | span | 79 × 28 | 0px | 0px | 0px |
| action | span | 61 × 19 | 0px | 0px | 0px |
| detail | a | 376 × 395 | 0px | 0px | 0px |
| section | h2 | 1152 × 64 | 0px | 0px | 0px |
| item | h3 | 71 × 18 | 0px | 0px | 0px |
| copy | p | 1208 × 63 | 0px | 0px | 0px |
| link | a | 95 × 41 | 0px | 0px | 0px |
| control | button | 40 × 17 | 0px | 0px | 0px |
| caption | span | 1183 × 63 | 0px | 0px | 0px |
| feature-mobile | h1 | 330 × 78 | 0px | 0px | 0px |
| action-mobile | span | 61 × 19 | 0px | 0px | 0px |
| detail-mobile | a | 296 × 309 | 0px | 0px | 0px |

### Pointer states

Vehicles displays a thin white line under its uppercase label on hover. Other category labels stay white.

## Do's and Don'ts

- Preserve the contrast between the 48px feature and the 14px detail.
- Keep the action’s 0px radius and its 400 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 48px | 39px | 455 → 330 |
| action | 14px | 14px | 61 → 61 |
| detail | 14px | 14px | 376 → 296 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the MBCorpo Text navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to vehicle features and regional links in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and other motion timing are outside this guide. The sample layout is illustrative.
