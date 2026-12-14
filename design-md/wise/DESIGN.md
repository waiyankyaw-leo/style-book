---
version: '1'
name: Wise
description: Wise reverses lime and forest green between the account action and converter. The headline is much larger than
  the monetary controls.
colors:
  primary: '#163300'
  on-primary: '#9fe870'
  canvas: '#ffffff'
  ink: '#454745'
  text-secondary: '#163300'
  surface: '#9fe870'
  line: '#163300'
  feature-ink: '#163300'
  navigation-ink: '#163300'
  detail-ink: '#163300'
  field-ink: '#163300'
  section-ink: '#0e0f0c'
  item-ink: '#9fe870'
  copy-ink: '#454745'
  link-ink: '#163300'
  control-ink: '#163300'
  label-ink: '#0e0f0c'
  caption-ink: '#163300'
  pointer-ink: '#9fe870'
  pointer-fill: '#163300'
  pointer-hover-ink: '#bbef9a'
  pointer-hover-fill: '#0d1f00'
  feature-mobile-ink: '#163300'
  action-mobile-ink: '#9fe870'
  action-mobile-fill: '#163300'
  detail-mobile-ink: '#163300'
  feature-base: '#9fe870'
  nav-base: '#9fe870'
  action-base: '#163300'
  detail-base: '#9fe870'
  feature-label: '#0e0f0c'
typography:
  feature:
    fontFamily: Wise Sans
    fontSize: 88.5px
    fontWeight: 800
    lineHeight: 77.4375px
  navigation:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 600
    lineHeight: 26px
    letterSpacing: -0.108px
  action:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 600
    lineHeight: 26px
    letterSpacing: -0.108px
  detail:
    fontFamily: Inter
    fontSize: 20px
    fontWeight: 600
    lineHeight: 28px
    letterSpacing: -0.1px
  field:
    fontFamily: Wise Sans
    fontSize: 52px
    fontWeight: 400
    lineHeight: 78px
  section:
    fontFamily: Wise Sans
    fontSize: 58px
    fontWeight: 800
    lineHeight: 54.404px
  item:
    fontFamily: Wise Sans
    fontSize: 40px
    fontWeight: 800
    lineHeight: 34px
  copy:
    fontFamily: Inter
    fontSize: 20px
    fontWeight: 400
    lineHeight: 28px
    letterSpacing: -0.1px
  link:
    fontFamily: Inter
    fontSize: 20px
    fontWeight: 600
    lineHeight: 28px
    letterSpacing: -0.1px
  control:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
    letterSpacing: 0.16px
  label:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 600
    lineHeight: 21.7px
    letterSpacing: -0.084px
  caption:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: 0.16px
  pointer:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 600
    lineHeight: 26px
    letterSpacing: -0.108px
  pointer-hover:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 600
    lineHeight: 26px
    letterSpacing: -0.108px
  feature-mobile:
    fontFamily: Wise Sans
    fontSize: 44.9092px
    fontWeight: 800
    lineHeight: 39.5201px
  action-mobile:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 600
    lineHeight: 26px
    letterSpacing: -0.108px
  detail-mobile:
    fontFamily: Inter
    fontSize: 17.2727px
    fontWeight: 600
    lineHeight: 24.9417px
    letterSpacing: -0.0863633px
rounded:
  radius-0: 0px
  radius-9999: 9999px
  radius-2: 2px
  radius-37-5385: 37.5385px
  radius-16: 16px
spacing:
  space-1: 5px
  space-2: 8px
  space-3: 9.38462px
  space-4: 11px
  space-5: 12px
  space-6: 16px
  space-7: 22px
  space-8: 24px
  space-9: 28.1539px
  space-10: 37.5385px
  space-11: 48px
  space-12: 56.3076px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-9999}'
    padding: 8px 12px
    height: 32px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-9999}'
    padding: 8px 12px
    height: 32px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    rounded: '{rounded.radius-0}'
  field:
    typography: '{typography.field}'
    textColor: '{colors.field-ink}'
    rounded: '{rounded.radius-0}'
    height: 47px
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
    rounded: '{rounded.radius-2}'
    height: 24px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-9999}'
    height: 24px
  label:
    typography: '{typography.label}'
    textColor: '{colors.label-ink}'
    rounded: '{rounded.radius-0}'
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    rounded: '{rounded.radius-9999}'
    padding: 8px 12px
    height: 32px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    rounded: '{rounded.radius-9999}'
    padding: 8px 12px
    height: 32px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill}'
    rounded: '{rounded.radius-9999}'
    padding: 5px 12px
    height: 32px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
---

## Overview

Wise reverses lime and forest green between the account action and converter. The headline is much larger than the monetary controls.

This guide covers account registration and conversion. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Field Ink** (`{colors.field-ink}`): Field text.
- **Section Ink** (`{colors.section-ink}`): Section text.
- **Item Ink** (`{colors.item-ink}`): Item text.
- **Copy Ink** (`{colors.copy-ink}`): Copy text.
- **Link Ink** (`{colors.link-ink}`): Link text.
- **Control Ink** (`{colors.control-ink}`): Control text.
- **Label Ink** (`{colors.label-ink}`): Label text.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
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

Wise Sans, Inter. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | Wise Sans | 88.5px | 800 | 77.4375px | normal |
| navigation | Inter | 18px | 600 | 26px | -0.108px |
| action | Inter | 18px | 600 | 26px | -0.108px |
| detail | Inter | 20px | 600 | 28px | -0.1px |
| field | Wise Sans | 52px | 400 | 78px | normal |
| section | Wise Sans | 58px | 800 | 54.404px | normal |
| item | Wise Sans | 40px | 800 | 34px | normal |
| copy | Inter | 20px | 400 | 28px | -0.1px |
| link | Inter | 20px | 600 | 28px | -0.1px |
| control | Inter | 16px | 600 | 24px | 0.16px |
| label | Inter | 14px | 600 | 21.7px | -0.084px |
| caption | Inter | 16px | 400 | 24px | 0.16px |
| pointer | Inter | 18px | 600 | 26px | -0.108px |
| pointer-hover | Inter | 18px | 600 | 26px | -0.108px |
| feature-mobile | Wise Sans | 44.9092px | 800 | 39.5201px | normal |
| action-mobile | Inter | 18px | 600 | 26px | -0.108px |
| detail-mobile | Inter | 17.2727px | 600 | 24.9417px | -0.0863633px |

## Layout

The desktop feature occupies 1252 × 155 CSS pixels. Its text uses 88.5px type with 77.4375px leading. The navigation example uses 18px text and 8px 12px padding. The action occupies 81 × 32 CSS pixels including its 8px 12px padding.

### Spacing

Padding and gaps include 5px, 8px, 9.38462px, 11px, 12px, 16px, 22px, 24px, 28.1539px, 37.5385px, 48px, 56.3076px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, detail, field, section, item, copy, label, caption, feature-mobile, detail-mobile |
| 2px | link |
| 16px | Additional page element |
| 37.5385px | Additional page element |
| 9999px | navigation, action, control, pointer, pointer-hover, action-mobile |

## Components

### Account registration and conversion

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 1252 × 155 | 0px | 0px | 0px |
| navigation | a | 90 × 32 | 8px 12px | 9999px | 0px |
| action | a | 81 × 32 | 8px 12px | 9999px | 0px |
| detail | p | 604 × 84 | 0px | 0px | 0px |
| field | input | 242 × 47 | 0px | 0px | 0px |
| section | h2 | 604 × 109 | 0px | 0px | 0px |
| item | h3 | 459 × 68 | 0px | 0px | 0px |
| copy | p | 604 × 56 | 0px | 0px | 0px |
| link | a | 6 × 24 | 0px | 2px | 0px |
| control | button | 492 × 24 | 0px | 9999px | 0px |
| label | label | 459 × 22 | 0px | 0px | 0px |
| caption | span | 280 × 24 | 0px | 0px | 0px |
| pointer | a | 81 × 32 | 8px 12px | 9999px | 0px |
| pointer-hover | a | 81 × 32 | 8px 12px | 9999px | 0px |
| feature-mobile | h1 | 358 × 119 | 0px | 0px | 0px |
| action-mobile | a | 74 × 32 | 5px 12px | 9999px | 0px |
| detail-mobile | p | 358 × 100 | 0px | 0px | 0px |

### Pointer states

On the desktop “Business” link, color changes from `rgb(22, 51, 0)` to `rgb(13, 31, 0)`, and background-color changes from `rgba(0, 0, 0, 0)` to `rgb(226, 246, 213)`.

Compare `pointer` with `pointer-hover` for the a element.

## Do's and Don'ts

- Preserve the contrast between the 88.5px feature and the 20px detail.
- Keep the action’s 9999px radius and its 600 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 88.5px | 44.9092px | 1252 → 358 |
| action | 18px | 18px | 81 → 74 |
| detail | 20px | 17.2727px | 604 → 358 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the Inter navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to account registration and conversion in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
