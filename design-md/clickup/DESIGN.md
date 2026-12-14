---
version: '1'
name: ClickUp
description: ClickUp uses a black primary action and a pale demo button. The headline has a much heavier visual presence than
  the navigation.
colors:
  primary: '#202020'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#292d34'
  text-secondary: '#000000'
  surface: '#f0f0f0'
  line: '#2a2a2a'
  feature-ink: '#202020'
  navigation-ink: '#646464'
  detail-ink: '#646464'
  section-ink: '#333333'
  item-ink: '#242449'
  copy-ink: '#838383'
  link-ink: '#292d34'
  control-ink: '#000000'
  caption-ink: '#646464'
  caption-fill: '#646464'
  pointer-ink: '#000000'
  pointer-fill: '#f0f0f0'
  pointer-hover-ink: '#000000'
  pointer-hover-fill: '#dedede'
  feature-mobile-ink: '#333333'
  detail-mobile-ink: '#646464'
  feature-base: '#ffffff'
  nav-base: '#ffffff'
  action-base: '#202020'
  detail-base: '#ffffff'
  feature-label: '#000000'
typography:
  feature:
    fontFamily: Plus Jakarta Sans
    fontSize: 60px
    fontWeight: 700
    lineHeight: 66px
    letterSpacing: -2.1px
  navigation:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
    letterSpacing: -0.15px
  action:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 650
    lineHeight: 24px
    letterSpacing: -0.36px
  detail:
    fontFamily: Inter
    fontSize: 22px
    fontWeight: 400
    lineHeight: 28px
    letterSpacing: -0.5px
  section:
    fontFamily: Plus Jakarta Sans
    fontSize: 48px
    fontWeight: 650
    lineHeight: 60px
    letterSpacing: -1.68px
  item:
    fontFamily: Plus Jakarta Sans
    fontSize: 26px
    fontWeight: 650
    lineHeight: 32.5px
    letterSpacing: -0.91px
  copy:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 500
    lineHeight: 24px
    letterSpacing: -0.36px
  link:
    fontFamily: Plus Jakarta Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  control:
    fontFamily: Plus Jakarta Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  caption:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
    letterSpacing: -0.15px
  pointer:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 600
    lineHeight: 16px
    letterSpacing: -0.15px
  pointer-hover:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 600
    lineHeight: 16px
    letterSpacing: -0.15px
  feature-mobile:
    fontFamily: Plus Jakarta Sans
    fontSize: 34px
    fontWeight: 650
    lineHeight: 40px
    letterSpacing: -1.6px
  detail-mobile:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 22px
    letterSpacing: -0.32px
rounded:
  radius-0: 0px
  radius-8: 8px
  radius-15: 15px
  radius-54: 54px
  radius-16: 16px
  radius-12: 12px
  radius-60: 60px
  radius-48: 48px
  radius-18: 18px
  radius-14: 14px
  radius-100: 100px
  radius-3: 3px
  radius-20: 20px
  radius-9: 9px
  radius-4: 4px
spacing:
  space-1: 1px
  space-2: 2px
  space-3: 4px
  space-4: 5px
  space-5: 5.5px
  space-6: 6px
  space-7: 7px
  space-8: 8px
  space-9: 9px
  space-10: 10px
  space-11: 11px
  space-12: 12px
  space-13: 13px
  space-14: 14px
  space-15: 15px
  space-16: 16px
  space-17: 18px
  space-18: 20px
  space-19: 22px
  space-20: 24px
  space-21: 26px
  space-22: 28px
  space-23: 30px
  space-24: 40px
  space-25: 56px
  space-26: 80px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-8}'
    padding: 8px 10px
    height: 32px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-15}'
    padding: 14px 20px
    height: 52px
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
    height: 30px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-8}'
    padding: 4px 10px
    height: 32px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    backgroundColor: '{colors.caption-fill}'
    rounded: '{rounded.radius-0}'
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    rounded: '{rounded.radius-8}'
    padding: 8px 12px
    height: 32px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    rounded: '{rounded.radius-8}'
    padding: 8px 12px
    height: 32px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 0px 10px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
---

## Overview

ClickUp uses a black primary action and a pale demo button. The headline has a much heavier visual presence than the navigation.

This guide covers workspace setup and plan discovery. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

## Colors

### Surfaces and labels

- **Primary** (`{colors.primary}`): Action fill.
- **On Primary** (`{colors.on-primary}`): Action label.
- **Canvas** (`{colors.canvas}`): White browser backing for a transparent page.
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
- **Caption Fill** (`{colors.caption-fill}`): Caption fill.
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

Plus Jakarta Sans, Inter. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | Plus Jakarta Sans | 60px | 700 | 66px | -2.1px |
| navigation | Inter | 14px | 500 | 20px | -0.15px |
| action | Inter | 18px | 650 | 24px | -0.36px |
| detail | Inter | 22px | 400 | 28px | -0.5px |
| section | Plus Jakarta Sans | 48px | 650 | 60px | -1.68px |
| item | Plus Jakarta Sans | 26px | 650 | 32.5px | -0.91px |
| copy | Inter | 18px | 500 | 24px | -0.36px |
| link | Plus Jakarta Sans | 16px | 400 | 24px | normal |
| control | Plus Jakarta Sans | 16px | 400 | 24px | normal |
| caption | Inter | 14px | 500 | 20px | -0.15px |
| pointer | Inter | 14px | 600 | 16px | -0.15px |
| pointer-hover | Inter | 14px | 600 | 16px | -0.15px |
| feature-mobile | Plus Jakarta Sans | 34px | 650 | 40px | -1.6px |
| detail-mobile | Inter | 16px | 400 | 22px | -0.32px |

## Layout

The desktop feature occupies 1045 × 66 CSS pixels. Its text uses 60px type with 66px leading. The navigation example uses 14px text and 8px 10px padding. The action occupies 216 × 52 CSS pixels including its 14px 20px padding.

### Spacing

Padding and gaps include 1px, 2px, 4px, 5px, 5.5px, 6px, 7px, 8px, 9px, 10px, 11px, 12px, 13px, 14px, 15px, 16px, 18px, 20px, 22px, 24px, 26px, 28px, 30px, 40px, 56px, 80px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, detail, section, item, copy, link, caption, feature-mobile, detail-mobile |
| 3px | Additional page element |
| 4px | Additional page element |
| 8px | navigation, control, pointer, pointer-hover |
| 9px | Additional page element |
| 12px | Additional page element |
| 14px | Additional page element |
| 15px | action |
| 16px | Additional page element |
| 18px | Additional page element |
| 20px | Additional page element |
| 48px | Additional page element |
| 54px | Additional page element |
| 60px | Additional page element |
| 100px | Additional page element |

## Components

### Workspace setup and plan discovery

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 1045 × 66 | 0px | 0px | 0px |
| navigation | a | 66 × 32 | 8px 10px | 8px | 0px |
| action | button | 216 × 52 | 14px 20px | 15px | 0px |
| detail | p | 1045 × 56 | 0px | 0px | 0px |
| section | h2 | 664 × 120 | 0px | 0px | 0px |
| item | h3 | 98 × 33 | 0px | 0px | 0px |
| copy | p | 469 × 24 | 0px | 0px | 0px |
| link | a | 100 × 30 | 0px | 0px | 0px |
| control | button | 114 × 32 | 4px 10px | 8px | 0px |
| caption | span | 76 × 20 | 0px | 0px | 0px |
| pointer | a | 61 × 32 | 8px 12px | 8px | 0px |
| pointer-hover | a | 61 × 32 | 8px 12px | 8px | 0px |
| feature-mobile | h1 | 332 × 90 | 0px 0px 10px | 0px | 0px |
| detail-mobile | p | 350 × 66 | 0px | 0px | 0px |

### Pointer states

On the desktop “Intelligence” link, background-color changes from `rgba(0, 0, 0, 0)` to `rgba(0, 0, 0, 0.06)`.

Compare `pointer` with `pointer-hover` for the a element.

## Do's and Don'ts

- Preserve the contrast between the 60px feature and the 22px detail.
- Keep the action’s 15px radius and its 650 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 60px | 34px | 1045 → 332 |
| detail | 22px | 16px | 1045 → 350 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the Inter navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to workspace setup and plan discovery in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
