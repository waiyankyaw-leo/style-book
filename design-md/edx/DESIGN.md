---
version: '1'
name: edX
description: edX uses a deep green menu and a warm orange discovery action. Course filters sit beneath the introductory copy.
colors:
  primary: '#d64000'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#00262b'
  text-secondary: '#454545'
  surface: '#f9f8f6'
  line: '#00262b'
  feature-ink: '#00262b'
  navigation-ink: '#454545'
  detail-ink: '#00262b'
  section-ink: '#00262b'
  item-ink: '#ffffff'
  copy-ink: '#00262b'
  link-ink: '#00262b'
  control-ink: '#ffffff'
  control-fill: '#00262b'
  caption-ink: '#ffffff'
  group-ink: '#00262b'
  group-fill: '#ffffff'
  menu-ink: '#ffffff'
  menu-fill: '#00262b'
  menu-hover-ink: '#00262b'
  menu-hover-fill: '#ffffff'
  pointer-ink: '#ffffff'
  pointer-fill: '#00262b'
  pointer-hover-ink: '#00262b'
  pointer-hover-fill: '#ffffff'
  feature-mobile-ink: '#00262b'
  action-mobile-ink: '#ffffff'
  action-mobile-fill: '#d64000'
  detail-mobile-ink: '#00262b'
  feature-base: '#ffffff'
  nav-base: '#ffffff'
  action-base: '#d64000'
  detail-base: '#ffffff'
  feature-label: '#000000'
typography:
  feature:
    fontFamily: odysseyInter
    fontSize: 48px
    fontWeight: 900
    lineHeight: 60px
  navigation:
    fontFamily: odysseyInter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 22.4px
  action:
    fontFamily: odysseyInter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 25.6px
  detail:
    fontFamily: odysseyInter
    fontSize: 18px
    fontWeight: 400
    lineHeight: 29.25px
  section:
    fontFamily: odysseyInter
    fontSize: 24px
    fontWeight: 700
    lineHeight: 33.6px
  item:
    fontFamily: odysseyInter
    fontSize: 44px
    fontWeight: 900
    lineHeight: 55px
  copy:
    fontFamily: odysseyInter
    fontSize: 18px
    fontWeight: 400
    lineHeight: 28.8px
  link:
    fontFamily: odysseyInter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 25.6px
  control:
    fontFamily: odysseyInter
    fontSize: 16px
    fontWeight: 700
    lineHeight: 25.6px
  caption:
    fontFamily: odysseyInter
    fontSize: 14px
    fontWeight: 600
    lineHeight: 22.4px
  group:
    fontFamily: odysseyInter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 25.6px
  menu:
    fontFamily: odysseyInter
    fontSize: 16px
    fontWeight: 700
    lineHeight: 25.6px
  menu-hover:
    fontFamily: odysseyInter
    fontSize: 16px
    fontWeight: 700
    lineHeight: 25.6px
  pointer:
    fontFamily: odysseyInter
    fontSize: 16px
    fontWeight: 700
    lineHeight: 25.6px
  pointer-hover:
    fontFamily: odysseyInter
    fontSize: 16px
    fontWeight: 700
    lineHeight: 25.6px
  feature-mobile:
    fontFamily: odysseyInter
    fontSize: 32.5px
    fontWeight: 900
    lineHeight: 40.625px
  action-mobile:
    fontFamily: odysseyInter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 25.6px
  detail-mobile:
    fontFamily: odysseyInter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 26px
rounded:
  radius-0: 0px
  radius-9999: 9999px
  radius-12: 12px
  radius-4: 4px
  radius-6: 6px
spacing:
  space-1: 2.4px
  space-2: 4px
  space-3: 4.96px
  space-4: 6px
  space-5: 8px
  space-6: 12px
  space-7: 16px
  space-8: 20px
  space-9: 24px
  space-10: 40px
  space-11: 58px
  space-12: 80px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-9999}'
    padding: 6px 12px
    height: 34px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-9999}'
    padding: 8px 16px
    height: 46px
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
    backgroundColor: '{colors.control-fill}'
    rounded: '{rounded.radius-9999}'
    padding: 4px 24px
    height: 38px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  group:
    typography: '{typography.group}'
    textColor: '{colors.group-ink}'
    backgroundColor: '{colors.group-fill}'
    rounded: '{rounded.radius-12}'
    padding: 20px
  menu:
    typography: '{typography.menu}'
    textColor: '{colors.menu-ink}'
    backgroundColor: '{colors.menu-fill}'
    rounded: '{rounded.radius-9999}'
    padding: 4px 24px
    height: 38px
  menu-hover:
    typography: '{typography.menu-hover}'
    textColor: '{colors.menu-hover-ink}'
    backgroundColor: '{colors.menu-hover-fill}'
    rounded: '{rounded.radius-9999}'
    padding: 4px 24px
    height: 38px
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    rounded: '{rounded.radius-9999}'
    padding: 4px 24px
    height: 38px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    rounded: '{rounded.radius-9999}'
    padding: 4px 24px
    height: 38px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill}'
    rounded: '{rounded.radius-9999}'
    padding: 8px 16px
    height: 46px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
---

## Overview

edX uses a deep green menu and a warm orange discovery action. Course filters sit beneath the introductory copy.

This guide covers courses and qualifications. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Control Fill** (`{colors.control-fill}`): Control fill.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
- **Group Ink** (`{colors.group-ink}`): Group text.
- **Group Fill** (`{colors.group-fill}`): Group fill.
- **Menu Ink** (`{colors.menu-ink}`): Menu text.
- **Menu Fill** (`{colors.menu-fill}`): Menu fill.
- **Menu Hover Ink** (`{colors.menu-hover-ink}`): Menu hover text.
- **Menu Hover Fill** (`{colors.menu-hover-fill}`): Menu hover fill.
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

odysseyInter. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | odysseyInter | 48px | 900 | 60px | normal |
| navigation | odysseyInter | 14px | 400 | 22.4px | normal |
| action | odysseyInter | 16px | 400 | 25.6px | normal |
| detail | odysseyInter | 18px | 400 | 29.25px | normal |
| section | odysseyInter | 24px | 700 | 33.6px | normal |
| item | odysseyInter | 44px | 900 | 55px | normal |
| copy | odysseyInter | 18px | 400 | 28.8px | normal |
| link | odysseyInter | 16px | 400 | 25.6px | normal |
| control | odysseyInter | 16px | 700 | 25.6px | normal |
| caption | odysseyInter | 14px | 600 | 22.4px | normal |
| group | odysseyInter | 16px | 400 | 25.6px | normal |
| menu | odysseyInter | 16px | 700 | 25.6px | normal |
| menu-hover | odysseyInter | 16px | 700 | 25.6px | normal |
| pointer | odysseyInter | 16px | 700 | 25.6px | normal |
| pointer-hover | odysseyInter | 16px | 700 | 25.6px | normal |
| feature-mobile | odysseyInter | 32.5px | 900 | 40.625px | normal |
| action-mobile | odysseyInter | 16px | 400 | 25.6px | normal |
| detail-mobile | odysseyInter | 16px | 400 | 26px | normal |

## Layout

The desktop feature occupies 576 × 120 CSS pixels. Its text uses 48px type with 60px leading. The navigation example uses 14px text and 6px 12px padding. The action occupies 187 × 46 CSS pixels including its 8px 16px padding.

### Spacing

Padding and gaps include 2.4px, 4px, 4.96px, 6px, 8px, 12px, 16px, 20px, 24px, 40px, 58px, 80px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, detail, section, item, copy, link, caption, feature-mobile, detail-mobile |
| 4px | Additional page element |
| 6px | Additional page element |
| 12px | group |
| 9999px | navigation, action, control, menu, menu-hover, pointer, pointer-hover, action-mobile |

## Components

### Courses and qualifications

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 576 × 120 | 0px | 0px | 0px |
| navigation | a | 139 × 34 | 6px 12px | 9999px | 0px |
| action | a | 187 × 46 | 8px 16px | 9999px | 2px |
| detail | p | 576 × 117 | 0px | 0px | 0px |
| section | h2 | 1425 × 34 | 0px | 0px | 0px |
| item | h3 | 510 × 55 | 0px | 0px | 0px |
| copy | p | 274 × 58 | 0px | 0px | 0px |
| link | a | 300 × 402 | 0px | 0px | 0px |
| control | button | 117 × 38 | 4px 24px | 9999px | 2px |
| caption | span | 19 × 17 | 0px | 0px | 0px |
| group | article | 401 × 273 | 20px | 12px | 1px |
| menu | button | 117 × 38 | 4px 24px | 9999px | 2px |
| menu-hover | button | 117 × 38 | 4px 24px | 9999px | 2px |
| pointer | button | 117 × 38 | 4px 24px | 9999px | 2px |
| pointer-hover | button | 117 × 38 | 4px 24px | 9999px | 2px |
| feature-mobile | h1 | 343 × 81 | 0px | 0px | 0px |
| action-mobile | a | 343 × 46 | 8px 16px | 9999px | 2px |
| detail-mobile | p | 343 × 156 | 0px | 0px | 0px |

### Pointer states

On the desktop “Learn” link, color changes from `rgb(255, 255, 255)` to `rgb(0, 38, 43)`, and background-color changes from `rgb(0, 38, 43)` to `rgb(255, 255, 255)`.

Compare `menu` with `menu-hover` for the button element. Compare `pointer` with `pointer-hover` for the button element.

## Do's and Don'ts

- Preserve the contrast between the 48px feature and the 18px detail.
- Keep the action’s 9999px radius and its 400 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 48px | 32.5px | 576 → 343 |
| action | 16px | 16px | 187 → 343 |
| detail | 18px | 16px | 576 → 343 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the odysseyInter navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to courses and qualifications in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
