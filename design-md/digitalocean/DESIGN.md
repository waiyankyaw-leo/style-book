---
version: '1'
name: DigitalOcean
description: DigitalOcean uses cyan actions against a black campaign area. Pale introductory copy leads into product choices.
colors:
  primary: '#6fe0ed'
  on-primary: '#000000'
  canvas: '#000000'
  ink: '#ffffff'
  text-secondary: '#f4f5f5'
  surface: '#000f0f'
  line: '#f4f5f5'
  feature-ink: '#f4f5f5'
  navigation-ink: '#e5eceb'
  detail-ink: '#e5eceb'
  section-ink: '#f4f5f5'
  item-ink: '#f4f5f5'
  copy-ink: '#f4f5f5'
  link-ink: '#f4f5f5'
  control-ink: '#e5eceb'
  caption-ink: '#f4f5f5'
  group-ink: '#ffffff'
  group-fill: '#000f0f'
  menu-ink: '#f4f5f5'
  menu-hover-ink: '#c9eef2'
  pointer-ink: '#000000'
  pointer-fill: '#6fe0ed'
  pointer-hover-ink: '#000000'
  pointer-hover-fill: '#1aafbf'
  feature-mobile-ink: '#f4f5f5'
  action-mobile-ink: '#000000'
  action-mobile-fill: '#6fe0ed'
  detail-mobile-ink: '#e5eceb'
  feature-base: '#000000'
  nav-base: '#000000'
  action-base: '#6fe0ed'
  detail-base: '#000000'
  feature-label: '#ffffff'
typography:
  feature:
    fontFamily: Plus Jakarta Sans
    fontSize: 48px
    fontWeight: 800
    lineHeight: 56px
    letterSpacing: -1px
  navigation:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 22.4px
  action:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  detail:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  section:
    fontFamily: Plus Jakarta Sans
    fontSize: 36px
    fontWeight: 800
    lineHeight: 48px
    letterSpacing: -1px
  item:
    fontFamily: Plus Jakarta Sans
    fontSize: 36px
    fontWeight: 800
    lineHeight: 48px
    letterSpacing: -1px
  copy:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  link:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 500
    lineHeight: 21px
  control:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 22.4px
  caption:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  group:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 22.4px
  menu:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 20px
  menu-hover:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 20px
  pointer:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  pointer-hover:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  feature-mobile:
    fontFamily: Plus Jakarta Sans
    fontSize: 28px
    fontWeight: 800
    lineHeight: 36px
    letterSpacing: -1px
  action-mobile:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  detail-mobile:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
rounded:
  radius-0: 0px
  radius-999: 999px
  radius-16: 16px
  radius-64: 64px
spacing:
  space-1: 2px
  space-2: 4px
  space-3: 6px
  space-4: 7px
  space-5: 8px
  space-6: 16px
  space-7: 24px
  space-8: 32px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-999}'
    padding: 8px 16px
    height: 40px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-999}'
    padding: 7px 24px
    height: 40px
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
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-999}'
    padding: 8px 16px
    height: 40px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  group:
    typography: '{typography.group}'
    textColor: '{colors.group-ink}'
    backgroundColor: '{colors.group-fill}'
    rounded: '{rounded.radius-16}'
  menu:
    typography: '{typography.menu}'
    textColor: '{colors.menu-ink}'
    rounded: '{rounded.radius-0}'
  menu-hover:
    typography: '{typography.menu-hover}'
    textColor: '{colors.menu-hover-ink}'
    rounded: '{rounded.radius-0}'
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    rounded: '{rounded.radius-999}'
    padding: 7px 24px
    height: 40px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    rounded: '{rounded.radius-999}'
    padding: 7px 24px
    height: 40px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill}'
    rounded: '{rounded.radius-999}'
    padding: 7px 24px
    height: 40px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
---

## Overview

DigitalOcean uses cyan actions against a black campaign area. Pale introductory copy leads into product choices.

This guide covers product discovery and setup. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Group Ink** (`{colors.group-ink}`): Group text.
- **Group Fill** (`{colors.group-fill}`): Group fill.
- **Menu Ink** (`{colors.menu-ink}`): Menu text.
- **Menu Hover Ink** (`{colors.menu-hover-ink}`): Menu hover text.
- **Pointer Ink** (`{colors.pointer-ink}`): Pointer text.
- **Pointer Fill** (`{colors.pointer-fill}`): Pointer fill.
- **Pointer Hover Ink** (`{colors.pointer-hover-ink}`): Pointer hover text.
- **Pointer Hover Fill** (`{colors.pointer-hover-fill}`): Pointer hover fill.
- **Feature Mobile Ink** (`{colors.feature-mobile-ink}`): Feature mobile text.
- **Action Mobile Ink** (`{colors.action-mobile-ink}`): Action mobile text.
- **Action Mobile Fill** (`{colors.action-mobile-fill}`): Action mobile fill.
- **Detail Mobile Ink** (`{colors.detail-mobile-ink}`): Detail mobile text.
- **Feature Base** (`{colors.feature-base}`): Example backdrop for the feature text.
- **Nav Base** (`{colors.nav-base}`): Example backdrop for navigation.
- **Action Base** (`{colors.action-base}`): Example backdrop for the action.
- **Detail Base** (`{colors.detail-base}`): Example backdrop for supporting text.
- **Feature Label** (`{colors.feature-label}`): Supporting text over the feature.

A transparent control inherits its surrounding surface. Example backdrops pair colors for legibility when campaign imagery is absent. The surface and divider roles describe the example composition.

## Typography

### Font Family

Plus Jakarta Sans, Inter. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | Plus Jakarta Sans | 48px | 800 | 56px | -1px |
| navigation | Inter | 16px | 400 | 22.4px | normal |
| action | Inter | 16px | 500 | 24px | normal |
| detail | Inter | 16px | 400 | 24px | normal |
| section | Plus Jakarta Sans | 36px | 800 | 48px | -1px |
| item | Plus Jakarta Sans | 36px | 800 | 48px | -1px |
| copy | Inter | 14px | 500 | 20px | normal |
| link | Inter | 14px | 500 | 21px | normal |
| control | Inter | 16px | 400 | 22.4px | normal |
| caption | Inter | 14px | 400 | 20px | normal |
| group | Inter | 16px | 400 | 22.4px | normal |
| menu | Inter | 16px | 400 | 20px | normal |
| menu-hover | Inter | 16px | 400 | 20px | normal |
| pointer | Inter | 16px | 500 | 24px | normal |
| pointer-hover | Inter | 16px | 500 | 24px | normal |
| feature-mobile | Plus Jakarta Sans | 28px | 800 | 36px | -1px |
| action-mobile | Inter | 16px | 500 | 24px | normal |
| detail-mobile | Inter | 16px | 400 | 24px | normal |

## Layout

The desktop feature occupies 367 × 56 CSS pixels. Its text uses 48px type with 56px leading. The navigation example uses 16px text and 8px 16px padding. The action occupies 135 × 40 CSS pixels including its 7px 24px padding.

### Spacing

Padding and gaps include 2px, 4px, 6px, 7px, 8px, 16px, 24px, 32px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, detail, section, item, copy, link, caption, menu, menu-hover, feature-mobile, detail-mobile |
| 16px | group |
| 64px | Additional page element |
| 999px | navigation, action, control, pointer, pointer-hover, action-mobile |

## Components

### Product discovery and setup

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 367 × 56 | 0px | 0px | 0px |
| navigation | a | 85 × 40 | 8px 16px | 999px | 0px |
| action | a | 135 × 40 | 7px 24px | 999px | 1px |
| detail | p | 633 × 24 | 0px | 0px | 0px |
| section | h2 | 864 × 48 | 0px | 0px | 0px |
| item | h3 | 283 × 48 | 0px | 0px | 0px |
| copy | p | 961 × 21 | 0px | 0px | 0px |
| link | a | 454 × 21 | 0px | 0px | 0px |
| control | button | 122 × 40 | 8px 16px | 999px | 0px |
| caption | span | 30 × 17 | 0px | 0px | 0px |
| group | article | 347 × 424 | 0px | 16px | 0px |
| menu | a | 30 × 21 | 0px | 0px | 0px |
| menu-hover | a | 30 × 21 | 0px | 0px | 0px |
| pointer | a | 108 × 40 | 7px 24px | 999px | 1px |
| pointer-hover | a | 108 × 40 | 7px 24px | 999px | 1px |
| feature-mobile | h1 | 208 × 36 | 0px | 0px | 0px |
| action-mobile | a | 342 × 40 | 7px 24px | 999px | 1px |
| detail-mobile | p | 342 × 48 | 0px | 0px | 0px |

### Pointer states

On the desktop “Blog” link, color changes from `rgb(244, 245, 245)` to `rgb(201, 238, 242)`.

Compare `menu` with `menu-hover` for the a element. Compare `pointer` with `pointer-hover` for the a element.

## Do's and Don'ts

- Preserve the contrast between the 48px feature and the 16px detail.
- Keep the action’s 999px radius and its 500 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 48px | 28px | 367 → 208 |
| action | 16px | 16px | 135 → 342 |
| detail | 16px | 16px | 633 → 342 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the Inter navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to product discovery and setup in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
