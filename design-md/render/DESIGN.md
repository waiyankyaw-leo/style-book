---
version: '1'
name: Render
description: Render uses a large headline and a compact black registration action. Smaller navigation leads directly to product
  documentation.
colors:
  primary: '#0d0d0d'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#000000'
  text-secondary: '#0d0d0d'
  surface: '#ffffff'
  line: '#581ccb'
  feature-ink: '#0d0d0d'
  navigation-ink: '#0d0d0d'
  detail-ink: '#4d4d4d'
  section-ink: '#0d0d0d'
  item-ink: '#0d0d0d'
  copy-ink: '#0d0d0d'
  link-ink: '#581ccb'
  control-ink: '#0d0d0d'
  caption-ink: '#0d0d0d'
  pointer-ink: '#0d0d0d'
  pointer-fill: '#ffffff'
  pointer-hover-ink: '#ffffff'
  pointer-hover-fill: '#ffffff'
  feature-mobile-ink: '#0d0d0d'
  action-mobile-ink: '#ffffff'
  action-mobile-fill: '#0d0d0d'
  detail-mobile-ink: '#4d4d4d'
  feature-base: '#ffffff'
  nav-base: '#ffffff'
  action-base: '#0d0d0d'
  detail-base: '#ffffff'
  feature-label: '#000000'
  canvas-dark: '#0d0d0d'
  ink-dark: '#ffffff'
  text-secondary-dark: '#ffffff'
  surface-dark: '#0d0d0d'
  line-dark: '#ffffff'
  feature-ink-dark: '#ffffff'
  feature-base-dark: '#0d0d0d'
  navigation-ink-dark: '#ffffff'
  nav-base-dark: '#0d0d0d'
  on-primary-dark: '#0d0d0d'
  primary-dark: '#ffffff'
  action-base-dark: '#ffffff'
  detail-ink-dark: '#c7c7c7'
  detail-base-dark: '#0d0d0d'
  section-ink-dark: '#ffffff'
  item-ink-dark: '#ffffff'
  copy-ink-dark: '#ffffff'
  link-ink-dark: '#b3b1fa'
  control-ink-dark: '#ffffff'
  caption-ink-dark: '#ffffff'
  pointer-ink-dark: '#ffffff'
  pointer-fill-dark: '#0d0d0d'
  action-mobile-ink-dark: '#0d0d0d'
  action-mobile-fill-dark: '#ffffff'
  detail-mobile-ink-dark: '#c7c7c7'
  feature-label-dark: '#ffffff'
typography:
  feature:
    fontFamily: PPNeueMontreal
    fontSize: 80px
    fontWeight: 500
    lineHeight: 80px
    letterSpacing: -2.4px
  navigation:
    fontFamily: PPNeueMontreal
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  action:
    fontFamily: PPNeueMontreal
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  detail:
    fontFamily: PPNeueMontreal
    fontSize: 18px
    fontWeight: 400
    lineHeight: 26px
    letterSpacing: 0.09px
  section:
    fontFamily: PPNeueMontreal
    fontSize: 64px
    fontWeight: 500
    lineHeight: 68px
    letterSpacing: -1.92px
  item:
    fontFamily: PPNeueMontreal
    fontSize: 32px
    fontWeight: 500
    lineHeight: 36px
    letterSpacing: -0.64px
  copy:
    fontFamily: PPNeueMontreal
    fontSize: 14px
    fontWeight: 500
    lineHeight: 19.25px
    letterSpacing: -0.14px
  link:
    fontFamily: PPNeueMontreal
    fontSize: 12px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: 0.24px
  control:
    fontFamily: PPNeueMontreal
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  caption:
    fontFamily: PPNeueMontreal
    fontSize: 80px
    fontWeight: 500
    lineHeight: 80px
    letterSpacing: -2.4px
  pointer:
    fontFamily: PPNeueMontreal
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  pointer-hover:
    fontFamily: PPNeueMontreal
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  feature-mobile:
    fontFamily: PPNeueMontreal
    fontSize: 44px
    fontWeight: 500
    lineHeight: 44px
    letterSpacing: -1.32px
  action-mobile:
    fontFamily: PPNeueMontreal
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  detail-mobile:
    fontFamily: PPNeueMontreal
    fontSize: 18px
    fontWeight: 400
    lineHeight: 26px
    letterSpacing: 0.09px
rounded:
  radius-0: 0px
  radius-2: 2px
spacing:
  space-1: 4px
  space-2: 6px
  space-3: 6.4px
  space-4: 8px
  space-5: 12px
  space-6: 16px
  space-7: 20px
  space-8: 20.8px
  space-9: 24px
  space-10: 32px
  space-11: 64px
  space-12: 97.0625px
  space-13: 128px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-2}'
    padding: 0px 8px
    height: 36px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-2}'
    padding: 0px 12px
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
  link:
    typography: '{typography.link}'
    textColor: '{colors.link-ink}'
    rounded: '{rounded.radius-2}'
    padding: 0px 6px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-2}'
    padding: 0px 8px
    height: 36px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    rounded: '{rounded.radius-2}'
    padding: 0px 12px
    height: 36px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    rounded: '{rounded.radius-2}'
    padding: 0px 12px
    height: 36px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill}'
    rounded: '{rounded.radius-2}'
    padding: 0px 12px
    height: 36px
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
    rounded: '{rounded.radius-2}'
    padding: 0px 8px
    height: 36px
  button-primary-dark:
    typography: '{typography.action}'
    textColor: '{colors.on-primary-dark}'
    backgroundColor: '{colors.primary-dark}'
    rounded: '{rounded.radius-2}'
    padding: 0px 12px
    height: 36px
  detail-dark:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink-dark}'
    rounded: '{rounded.radius-0}'
  section-dark:
    typography: '{typography.section}'
    textColor: '{colors.section-ink-dark}'
    rounded: '{rounded.radius-0}'
  item-dark:
    typography: '{typography.item}'
    textColor: '{colors.item-ink-dark}'
    rounded: '{rounded.radius-0}'
  copy-dark:
    typography: '{typography.copy}'
    textColor: '{colors.copy-ink-dark}'
    rounded: '{rounded.radius-0}'
  link-dark:
    typography: '{typography.link}'
    textColor: '{colors.link-ink-dark}'
    rounded: '{rounded.radius-2}'
    padding: 0px 6px
  control-dark:
    typography: '{typography.control}'
    textColor: '{colors.control-ink-dark}'
    rounded: '{rounded.radius-2}'
    padding: 0px 8px
    height: 36px
  caption-dark:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink-dark}'
    rounded: '{rounded.radius-0}'
  pointer-dark:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink-dark}'
    backgroundColor: '{colors.pointer-fill-dark}'
    rounded: '{rounded.radius-2}'
    padding: 0px 12px
    height: 36px
  action-mobile-dark:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink-dark}'
    backgroundColor: '{colors.action-mobile-fill-dark}'
    rounded: '{rounded.radius-2}'
    padding: 0px 12px
    height: 36px
  detail-mobile-dark:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink-dark}'
    rounded: '{rounded.radius-0}'
---

## Overview

Render uses a large headline and a compact black registration action. Smaller navigation leads directly to product documentation.

This guide covers deploying services and exploring documentation. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Action Mobile Ink** (`{colors.action-mobile-ink}`): Action mobile text.
- **Action Mobile Fill** (`{colors.action-mobile-fill}`): Action mobile fill.
- **Detail Mobile Ink** (`{colors.detail-mobile-ink}`): Detail mobile text.
- **Feature Base** (`{colors.feature-base}`): Example backdrop for the feature text.
- **Nav Base** (`{colors.nav-base}`): Example backdrop for navigation.
- **Action Base** (`{colors.action-base}`): Example backdrop for the action.
- **Detail Base** (`{colors.detail-base}`): Example backdrop for supporting text.
- **Feature Label** (`{colors.feature-label}`): Supporting text over the feature.

### Dark colors

- **Canvas Dark** (`{colors.canvas-dark}`): Page background in dark mode.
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
- **Copy Ink Dark** (`{colors.copy-ink-dark}`): Copy text in dark mode.
- **Link Ink Dark** (`{colors.link-ink-dark}`): Link text in dark mode.
- **Control Ink Dark** (`{colors.control-ink-dark}`): Control text in dark mode.
- **Caption Ink Dark** (`{colors.caption-ink-dark}`): Caption text in dark mode.
- **Pointer Ink Dark** (`{colors.pointer-ink-dark}`): Pointer text in dark mode.
- **Pointer Fill Dark** (`{colors.pointer-fill-dark}`): Pointer fill in dark mode.
- **Action Mobile Ink Dark** (`{colors.action-mobile-ink-dark}`): Action mobile text in dark mode.
- **Action Mobile Fill Dark** (`{colors.action-mobile-fill-dark}`): Action mobile fill in dark mode.
- **Detail Mobile Ink Dark** (`{colors.detail-mobile-ink-dark}`): Detail mobile text in dark mode.
- **Feature Label Dark** (`{colors.feature-label-dark}`): Supporting text over the feature in dark mode.

A transparent control inherits its surrounding surface. Example backdrops pair colors for legibility when campaign imagery is absent. The surface and divider roles describe the example composition.

## Typography

### Font Family

PPNeueMontreal. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | PPNeueMontreal | 80px | 500 | 80px | -2.4px |
| navigation | PPNeueMontreal | 14px | 500 | 20px | normal |
| action | PPNeueMontreal | 14px | 500 | 20px | normal |
| detail | PPNeueMontreal | 18px | 400 | 26px | 0.09px |
| section | PPNeueMontreal | 64px | 500 | 68px | -1.92px |
| item | PPNeueMontreal | 32px | 500 | 36px | -0.64px |
| copy | PPNeueMontreal | 14px | 500 | 19.25px | -0.14px |
| link | PPNeueMontreal | 12px | 400 | 20px | 0.24px |
| control | PPNeueMontreal | 14px | 500 | 20px | normal |
| caption | PPNeueMontreal | 80px | 500 | 80px | -2.4px |
| pointer | PPNeueMontreal | 14px | 500 | 20px | normal |
| pointer-hover | PPNeueMontreal | 14px | 500 | 20px | normal |
| feature-mobile | PPNeueMontreal | 44px | 500 | 44px | -1.32px |
| action-mobile | PPNeueMontreal | 14px | 500 | 20px | normal |
| detail-mobile | PPNeueMontreal | 18px | 400 | 26px | 0.09px |

## Layout

The desktop feature occupies 1361 × 160 CSS pixels. Its text uses 80px type with 80px leading. The navigation example uses 14px text and 0px 8px padding. The action occupies 92 × 36 CSS pixels including its 0px 12px padding.

### Spacing

Padding and gaps include 4px, 6px, 6.4px, 8px, 12px, 16px, 20px, 20.8px, 24px, 32px, 64px, 97.0625px, 128px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, detail, section, item, copy, caption, feature-mobile, detail-mobile |
| 2px | navigation, action, link, control, pointer, pointer-hover, action-mobile |

## Components

### Deploying services and exploring documentation

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 1361 × 160 | 0px | 0px | 0px |
| navigation | a | 48 × 36 | 0px 8px | 2px | 0px |
| action | a | 92 × 36 | 0px 12px | 2px | 0px |
| detail | p | 1361 × 26 | 0px | 0px | 0px |
| section | h2 | 1361 × 68 | 0px | 0px | 0px |
| item | h3 | 360 × 36 | 0px | 0px | 0px |
| copy | p | 352 × 19 | 0px | 0px | 0px |
| link | a | 75 × 22 | 0px 6px | 2px | 1px |
| control | button | 76 × 36 | 0px 8px | 2px | 0px |
| caption | span | 1005 × 176 | 0px | 0px | 0px |
| pointer | a | 67 × 36 | 0px 12px | 2px | 1px |
| pointer-hover | a | 67 × 36 | 0px 12px | 2px | 1px |
| feature-mobile | h1 | 343 × 132 | 0px | 0px | 0px |
| action-mobile | a | 92 × 36 | 0px 12px | 2px | 0px |
| detail-mobile | p | 343 × 52 | 0px | 0px | 0px |

### Pointer states

On the desktop “Product” link, background-color changes from `rgba(0, 0, 0, 0)` to `rgba(17, 17, 17, 0.06)`.

Compare `pointer` with `pointer-hover` for the a element.

## Do's and Don'ts

- Preserve the contrast between the 80px feature and the 18px detail.
- Keep the action’s 2px radius and its 500 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 80px | 44px | 1361 → 343 |
| action | 14px | 14px | 92 → 92 |
| detail | 18px | 18px | 1361 → 343 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the PPNeueMontreal navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to deploying services and exploring documentation in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
