---
version: '1'
name: Bitwarden
description: Bitwarden pairs a compact uppercase lead-in with a large product headline. The blue registration action repeats
  in the navigation.
colors:
  primary: '#175ddc'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#000000'
  text-secondary: '#175ddc'
  surface: '#ffffff'
  line: '#175ddc'
  feature-ink: '#000000'
  navigation-ink: '#175ddc'
  detail-ink: '#000000'
  section-ink: '#0a171f'
  item-ink: '#000000'
  copy-ink: '#ffffff'
  link-ink: '#2cdde9'
  control-ink: '#175ddc'
  caption-ink: '#175ddc'
  pointer-ink: '#ffffff'
  pointer-fill: '#175ddc'
  pointer-hover-ink: '#000000'
  pointer-hover-fill: '#a2f4fd'
  feature-mobile-ink: '#000000'
  action-mobile-ink: '#ffffff'
  action-mobile-fill: '#175ddc'
  detail-mobile-ink: '#000000'
  feature-base: '#ffffff'
  nav-base: '#ffffff'
  action-base: '#175ddc'
  detail-base: '#ffffff'
  feature-label: '#000000'
  canvas-dark: '#0a171f'
  ink-dark: '#ffffff'
  text-secondary-dark: '#ffffff'
  surface-dark: '#0a171f'
  line-dark: '#ffffff'
  feature-ink-dark: '#ffffff'
  feature-base-dark: '#0a171f'
  navigation-ink-dark: '#ffffff'
  nav-base-dark: '#0a171f'
  on-primary-dark: '#000000'
  primary-dark: '#ffffff'
  action-base-dark: '#ffffff'
  detail-ink-dark: '#ffffff'
  detail-base-dark: '#0a171f'
  section-ink-dark: '#ffffff'
  item-ink-dark: '#ffffff'
  control-ink-dark: '#f3f6f9'
  caption-ink-dark: '#f3f6f9'
  pointer-ink-dark: '#000000'
  pointer-fill-dark: '#ffffff'
  action-mobile-ink-dark: '#000000'
  action-mobile-fill-dark: '#ffffff'
  feature-label-dark: '#ffffff'
typography:
  feature:
    fontFamily: Inter Variable
    fontSize: 60px
    fontWeight: 600
    lineHeight: 69px
    letterSpacing: -2.4px
  navigation:
    fontFamily: Inter Variable
    fontSize: 16px
    fontWeight: 300
    lineHeight: 24px
  action:
    fontFamily: Inter Variable
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  detail:
    fontFamily: Inter Variable
    fontSize: 18px
    fontWeight: 300
    lineHeight: 28px
  section:
    fontFamily: Inter Variable
    fontSize: 28px
    fontWeight: 500
    lineHeight: 30.8px
    letterSpacing: -0.68px
  item:
    fontFamily: Inter Variable
    fontSize: 47.3291px
    fontWeight: 600
    lineHeight: 52.062px
    letterSpacing: -0.68px
  copy:
    fontFamily: Inter Variable
    fontSize: 14px
    fontWeight: 300
    lineHeight: 20px
    letterSpacing: 0.4px
  link:
    fontFamily: Inter Variable
    fontSize: 14px
    fontWeight: 300
    lineHeight: 16px
    letterSpacing: 0.4px
  control:
    fontFamily: Inter Variable
    fontSize: 18px
    fontWeight: 300
    lineHeight: 28px
  caption:
    fontFamily: Inter Variable
    fontSize: 16px
    fontWeight: 300
    lineHeight: 24px
  pointer:
    fontFamily: Inter Variable
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  pointer-hover:
    fontFamily: Inter Variable
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  feature-mobile:
    fontFamily: Inter Variable
    fontSize: 32.547px
    fontWeight: 600
    lineHeight: 37.4291px
    letterSpacing: -1px
  action-mobile:
    fontFamily: Inter Variable
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  detail-mobile:
    fontFamily: Inter Variable
    fontSize: 16px
    fontWeight: 300
    lineHeight: 20.8px
rounded:
  radius-0: 0px
  radius-20: 20px
  radius-8: 8px
spacing:
  space-1: 4px
  space-2: 8px
  space-3: 12px
  space-4: 16px
  space-5: 20px
  space-6: 24px
  space-7: 32px
  space-8: 36px
  space-9: 40px
  space-10: 48px
  space-11: 64px
  space-12: 80px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-0}'
    padding: 12px 0px
    height: 44px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    padding: 12px 20px
    height: 52px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    rounded: '{rounded.radius-0}'
  section:
    typography: '{typography.section}'
    textColor: '{colors.section-ink}'
    rounded: '{rounded.radius-0}'
    padding: 12px 0px
  item:
    typography: '{typography.item}'
    textColor: '{colors.item-ink}'
    rounded: '{rounded.radius-0}'
    padding: 12px 0px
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
    padding: 12px 4px 12px 0px
    height: 48px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    padding: 12px 20px
    height: 52px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    padding: 12px 20px
    height: 52px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill}'
    padding: 12px 20px
    height: 52px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
  feature-dark:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink-dark}'
    rounded: '{rounded.radius-0}'
  nav-link-dark:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink-dark}'
    rounded: '{rounded.radius-0}'
    padding: 12px 0px
    height: 44px
  button-primary-dark:
    typography: '{typography.action}'
    textColor: '{colors.on-primary-dark}'
    backgroundColor: '{colors.primary-dark}'
    padding: 12px 20px
    height: 52px
  detail-dark:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink-dark}'
    rounded: '{rounded.radius-0}'
  section-dark:
    typography: '{typography.section}'
    textColor: '{colors.section-ink-dark}'
    rounded: '{rounded.radius-0}'
    padding: 12px 0px
  item-dark:
    typography: '{typography.item}'
    textColor: '{colors.item-ink-dark}'
    rounded: '{rounded.radius-0}'
    padding: 12px 0px
  control-dark:
    typography: '{typography.control}'
    textColor: '{colors.control-ink-dark}'
    rounded: '{rounded.radius-0}'
    padding: 12px 4px 12px 0px
    height: 48px
  caption-dark:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink-dark}'
    rounded: '{rounded.radius-0}'
  pointer-dark:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink-dark}'
    backgroundColor: '{colors.pointer-fill-dark}'
    padding: 12px 20px
    height: 52px
  action-mobile-dark:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink-dark}'
    backgroundColor: '{colors.action-mobile-fill-dark}'
    padding: 12px 20px
    height: 52px
---

## Overview

Bitwarden pairs a compact uppercase lead-in with a large product headline. The blue registration action repeats in the navigation.

This guide covers account setup and plan selection. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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

### Dark colors

- **Canvas Dark** (`{colors.canvas-dark}`): White browser backing for a transparent page in dark mode.
- **Ink Dark** (`{colors.ink-dark}`): High contrast type on the page in dark mode.
- **Text Secondary Dark** (`{colors.text-secondary-dark}`): Supporting type in the example in dark mode.
- **Surface Dark** (`{colors.surface-dark}`): Supporting surface in the example in dark mode.
- **Line Dark** (`{colors.line-dark}`): Divider color in the example in dark mode.
- **Feature Ink Dark** (`{colors.feature-ink-dark}`): Feature text in dark mode.
- **Feature Base Dark** (`{colors.feature-base-dark}`): Example backdrop for the feature text in dark mode.
- **Navigation Ink Dark** (`{colors.navigation-ink-dark}`): Navigation text in dark mode.
- **Nav Base Dark** (`{colors.nav-base-dark}`): Example backdrop for navigation in dark mode.
- **On Primary Dark** (`{colors.on-primary-dark}`): Action label in dark mode.
- **Primary Dark** (`{colors.primary-dark}`): Action fill in dark mode.
- **Action Base Dark** (`{colors.action-base-dark}`): Example backdrop for the action in dark mode.
- **Detail Ink Dark** (`{colors.detail-ink-dark}`): Detail text in dark mode.
- **Detail Base Dark** (`{colors.detail-base-dark}`): Example backdrop for supporting text in dark mode.
- **Section Ink Dark** (`{colors.section-ink-dark}`): Section text in dark mode.
- **Item Ink Dark** (`{colors.item-ink-dark}`): Item text in dark mode.
- **Control Ink Dark** (`{colors.control-ink-dark}`): Control text in dark mode.
- **Caption Ink Dark** (`{colors.caption-ink-dark}`): Caption text in dark mode.
- **Pointer Ink Dark** (`{colors.pointer-ink-dark}`): Pointer text in dark mode.
- **Pointer Fill Dark** (`{colors.pointer-fill-dark}`): Pointer fill in dark mode.
- **Action Mobile Ink Dark** (`{colors.action-mobile-ink-dark}`): Action mobile text in dark mode.
- **Action Mobile Fill Dark** (`{colors.action-mobile-fill-dark}`): Action mobile fill in dark mode.
- **Feature Label Dark** (`{colors.feature-label-dark}`): Supporting text over the feature in dark mode.

A transparent control inherits its surrounding surface. Example backdrops pair colors for legibility when campaign imagery is absent. The surface and divider roles describe the example composition.

## Typography

### Font Family

Inter Variable. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | Inter Variable | 60px | 600 | 69px | -2.4px |
| navigation | Inter Variable | 16px | 300 | 24px | normal |
| action | Inter Variable | 16px | 500 | 24px | normal |
| detail | Inter Variable | 18px | 300 | 28px | normal |
| section | Inter Variable | 28px | 500 | 30.8px | -0.68px |
| item | Inter Variable | 47.3291px | 600 | 52.062px | -0.68px |
| copy | Inter Variable | 14px | 300 | 20px | 0.4px |
| link | Inter Variable | 14px | 300 | 16px | 0.4px |
| control | Inter Variable | 18px | 300 | 28px | normal |
| caption | Inter Variable | 16px | 300 | 24px | normal |
| pointer | Inter Variable | 16px | 500 | 24px | normal |
| pointer-hover | Inter Variable | 16px | 500 | 24px | normal |
| feature-mobile | Inter Variable | 32.547px | 600 | 37.4291px | -1px |
| action-mobile | Inter Variable | 16px | 500 | 24px | normal |
| detail-mobile | Inter Variable | 16px | 300 | 20.8px | normal |

## Layout

The desktop feature occupies 1320 × 138 CSS pixels. Its text uses 60px type with 69px leading. The navigation example uses 16px text and 12px 0px padding. The action occupies 169 × 52 CSS pixels including its 12px 20px padding.

### Spacing

Padding and gaps include 4px, 8px, 12px, 16px, 20px, 24px, 32px, 36px, 40px, 48px, 64px, 80px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, navigation, detail, section, item, copy, link, control, caption, feature-mobile, detail-mobile |
| 8px | Additional page element |
| 20px | Additional page element |

## Components

### Account setup and plan selection

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | div | 1320 × 138 | 0px | 0px | 0px |
| navigation | a | 51 × 44 | 12px 0px | 0px | 0px |
| action | a | 169 × 52 | 12px 20px | 3.35544e+07px | 2px |
| detail | p | 880 × 84 | 0px | 0px | 0px |
| section | h2 | 637 × 55 | 12px 0px | 0px | 0px |
| item | h3 | 636 × 128 | 12px 0px | 0px | 0px |
| copy | p | 815 × 20 | 0px | 0px | 0px |
| link | a | 70 × 17 | 0px | 0px | 0px |
| control | button | 95 × 48 | 12px 4px 12px 0px | 0px | 0px |
| caption | span | 67 × 24 | 0px | 0px | 0px |
| pointer | a | 169 × 52 | 12px 20px | 3.35544e+07px | 2px |
| pointer-hover | a | 169 × 52 | 12px 20px | 3.35544e+07px | 2px |
| feature-mobile | div | 302 × 112 | 0px | 0px | 0px |
| action-mobile | a | 169 × 52 | 12px 20px | 3.35544e+07px | 2px |
| detail-mobile | p | 302 × 166 | 0px | 0px | 0px |

### Pointer states

On the desktop “Business” link, color changes from `rgb(23, 93, 220)` to `rgb(12, 50, 118)`.

Compare `pointer` with `pointer-hover` for the a element.

## Do's and Don'ts

- Preserve the contrast between the 60px feature and the 18px detail.
- Keep the action’s 3.35544e+07px radius and its 500 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 60px | 32.547px | 1320 → 302 |
| action | 16px | 16px | 169 → 169 |
| detail | 18px | 16px | 880 → 302 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the Inter Variable navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to account setup and plan selection in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
