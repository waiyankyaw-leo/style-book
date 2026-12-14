---
version: '1'
name: Cloudflare
description: Cloudflare pairs a bright orange feature surface with a white action. The product links sit in a separate navigation
  row.
colors:
  primary: '#ffffff'
  on-primary: '#1f1f1f'
  canvas: '#ffffff'
  ink: '#262626'
  text-secondary: '#b52831'
  surface: '#f9f7f6'
  line: '#f0f0f0'
  feature-ink: '#ffffff'
  navigation-ink: '#262626'
  detail-ink: '#ffffff'
  section-ink: '#262626'
  item-ink: '#262626'
  copy-ink: '#262626b3'
  link-ink: '#262626'
  control-ink: '#262626'
  caption-ink: '#b52831'
  pointer-ink: '#1f1f1f'
  pointer-fill: '#ffffff'
  pointer-hover-ink: '#ffffff'
  feature-mobile-ink: '#ffffff'
  action-mobile-ink: '#1f1f1f'
  action-mobile-fill: '#ffffff'
  detail-mobile-ink: '#ffffff'
  feature-base: '#ff5e1f'
  nav-base: '#ffffff'
  action-base: '#ffffff'
  detail-base: '#ff5e1f'
  feature-label: '#1f1f1f'
  canvas-dark: '#151414'
  ink-dark: '#f0e3de'
  text-secondary-dark: '#f0e3de'
  surface-dark: '#151414'
  line-dark: '#f0e3de'
  feature-ink-dark: '#fffbf5'
  feature-base-dark: '#151414'
  navigation-ink-dark: '#fffbf5'
  nav-base-dark: '#151414'
  primary-dark: '#fffbf5'
  action-base-dark: '#fffbf5'
  detail-ink-dark: '#fffbf5'
  detail-base-dark: '#151414'
  section-ink-dark: '#f0e3de'
  item-ink-dark: '#f0e3de'
  copy-ink-dark: '#efe3deb3'
  link-ink-dark: '#f0e3de'
  control-ink-dark: '#f0e3de'
  caption-ink-dark: '#ff5b66'
  pointer-fill-dark: '#fffbf5'
  action-mobile-fill-dark: '#fffbf5'
  feature-label-dark: '#ffffff'
typography:
  feature:
    fontFamily: STK Bureau Sans
    fontSize: 56px
    fontWeight: 500
    lineHeight: 55.44px
    letterSpacing: -1.4px
  navigation:
    fontFamily: STK Bureau Sans
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  action:
    fontFamily: STK Bureau Sans
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  detail:
    fontFamily: STK Bureau Sans
    fontSize: 19.2px
    fontWeight: 400
    lineHeight: 23.04px
    letterSpacing: -0.48px
  section:
    fontFamily: STK Bureau Sans
    fontSize: 48px
    fontWeight: 500
    lineHeight: 48px
    letterSpacing: -1.2px
  item:
    fontFamily: STK Bureau Sans
    fontSize: 18px
    fontWeight: 500
    lineHeight: 21.6px
    letterSpacing: -0.45px
  copy:
    fontFamily: STK Bureau Sans
    fontSize: 19.2px
    fontWeight: 400
    lineHeight: 23.04px
    letterSpacing: -0.48px
  link:
    fontFamily: STK Bureau Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  control:
    fontFamily: STK Bureau Sans
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  caption:
    fontFamily: STK Bureau Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  pointer:
    fontFamily: STK Bureau Sans
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  pointer-hover:
    fontFamily: STK Bureau Sans
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  feature-mobile:
    fontFamily: STK Bureau Sans
    fontSize: 40px
    fontWeight: 600
    lineHeight: 39.6px
    letterSpacing: -1px
  action-mobile:
    fontFamily: STK Bureau Sans
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  detail-mobile:
    fontFamily: STK Bureau Sans
    fontSize: 20.8px
    fontWeight: 400
    lineHeight: 24.96px
    letterSpacing: -0.52px
rounded:
  radius-0: 0px
  radius-6: 6px
  radius-12: 12px
  radius-8: 8px
  radius-999: 999px
spacing:
  space-1: 1px
  space-2: 1.92px
  space-3: 2px
  space-4: 4px
  space-5: 4.224px
  space-6: 5.6px
  space-7: 6px
  space-8: 8px
  space-9: 10px
  space-10: 12px
  space-11: 12.32px
  space-12: 16px
  space-13: 24px
  space-14: 32px
  space-15: 72px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-6}'
    padding: 6px 12px
    height: 36px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    padding: 12px 24px
    height: 50px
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
    padding: 8px 0px 4px
  copy:
    typography: '{typography.copy}'
    textColor: '{colors.copy-ink}'
    rounded: '{rounded.radius-0}'
  link:
    typography: '{typography.link}'
    textColor: '{colors.link-ink}'
    rounded: '{rounded.radius-6}'
    padding: 16px
    height: 58px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    padding: 10px
    height: 38px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    padding: 12px 24px
    height: 50px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    padding: 12px 24px
    height: 50px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill}'
    rounded: '{rounded.radius-12}'
    padding: 20px 24px
    height: 66px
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
    rounded: '{rounded.radius-6}'
    padding: 6px 12px
    height: 36px
  button-primary-dark:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-dark}'
    padding: 12px 24px
    height: 50px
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
    padding: 8px 0px 4px
  copy-dark:
    typography: '{typography.copy}'
    textColor: '{colors.copy-ink-dark}'
    rounded: '{rounded.radius-0}'
  link-dark:
    typography: '{typography.link}'
    textColor: '{colors.link-ink-dark}'
    rounded: '{rounded.radius-6}'
    padding: 16px
    height: 58px
  control-dark:
    typography: '{typography.control}'
    textColor: '{colors.control-ink-dark}'
    padding: 10px
    height: 38px
  caption-dark:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink-dark}'
    rounded: '{rounded.radius-0}'
  pointer-dark:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill-dark}'
    padding: 12px 24px
    height: 50px
  action-mobile-dark:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill-dark}'
    rounded: '{rounded.radius-12}'
    padding: 20px 24px
    height: 66px
---

## Overview

Cloudflare pairs a bright orange feature surface with a white action. The product links sit in a separate navigation row.

This guide covers platform services and developer onboarding. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Pointer Fill Dark** (`{colors.pointer-fill-dark}`): Pointer fill in dark mode.
- **Action Mobile Fill Dark** (`{colors.action-mobile-fill-dark}`): Action mobile fill in dark mode.
- **Feature Label Dark** (`{colors.feature-label-dark}`): Supporting text over the feature in dark mode.

A transparent control inherits its surrounding surface. Example backdrops pair colors for legibility when campaign imagery is absent. The surface and divider roles describe the example composition.

## Typography

### Font Family

STK Bureau Sans. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | STK Bureau Sans | 56px | 500 | 55.44px | -1.4px |
| navigation | STK Bureau Sans | 16px | 500 | 24px | normal |
| action | STK Bureau Sans | 16px | 500 | 24px | normal |
| detail | STK Bureau Sans | 19.2px | 400 | 23.04px | -0.48px |
| section | STK Bureau Sans | 48px | 500 | 48px | -1.2px |
| item | STK Bureau Sans | 18px | 500 | 21.6px | -0.45px |
| copy | STK Bureau Sans | 19.2px | 400 | 23.04px | -0.48px |
| link | STK Bureau Sans | 16px | 400 | 24px | normal |
| control | STK Bureau Sans | 16px | 500 | 24px | normal |
| caption | STK Bureau Sans | 16px | 400 | 24px | normal |
| pointer | STK Bureau Sans | 16px | 500 | 24px | normal |
| pointer-hover | STK Bureau Sans | 16px | 500 | 24px | normal |
| feature-mobile | STK Bureau Sans | 40px | 600 | 39.6px | -1px |
| action-mobile | STK Bureau Sans | 16px | 500 | 24px | normal |
| detail-mobile | STK Bureau Sans | 20.8px | 400 | 24.96px | -0.52px |

## Layout

The desktop feature occupies 1080 × 111 CSS pixels. Its text uses 56px type with 55.44px leading. The navigation example uses 16px text and 6px 12px padding. The action occupies 202 × 50 CSS pixels including its 12px 24px padding.

### Spacing

Padding and gaps include 1px, 1.92px, 2px, 4px, 4.224px, 5.6px, 6px, 8px, 10px, 12px, 12.32px, 16px, 24px, 32px, 72px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, detail, section, item, copy, caption, feature-mobile, detail-mobile |
| 6px | navigation, link |
| 8px | Additional page element |
| 12px | action-mobile |
| 999px | Additional page element |

## Components

### Platform services and developer onboarding

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 1080 × 111 | 0px | 0px | 0px |
| navigation | a | 108 × 36 | 6px 12px | 6px | 0px |
| action | a | 202 × 50 | 12px 24px | 3.35544e+07px | 1px |
| detail | p | 458 × 46 | 0px | 0px | 0px |
| section | h2 | 288 × 72 | 0px | 0px | 0px |
| item | h3 | 125 × 34 | 8px 0px 4px | 0px | 0px |
| copy | p | 605 × 23 | 0px | 0px | 0px |
| link | a | 247 × 58 | 16px | 6px | 0px |
| control | button | 38 × 38 | 10px | 3.35544e+07px | 1px |
| caption | span | 100 × 24 | 0px | 0px | 0px |
| pointer | a | 202 × 50 | 12px 24px | 3.35544e+07px | 1px |
| pointer-hover | a | 202 × 50 | 12px 24px | 3.35544e+07px | 1px |
| feature-mobile | h1 | 334 × 198 | 0px | 0px | 0px |
| action-mobile | a | 334 × 66 | 20px 24px | 12px | 1px |
| detail-mobile | p | 334 × 100 | 0px | 0px | 0px |

### Pointer states

Products and Pricing share a rounded highlight behind the link. The label keeps its color, and the link itself stays transparent. The highlight has 6px corners and a 1px border. The layer transitions over 300ms with `cubic-bezier(0.19, 1, 0.22, 1)`.

| Theme | Highlight fill | Border |
|---|---|---|
| Light | `oklab(0.955134 0.000043571 0.0000191331 / 0.1)` | `{colors.line}` |
| Dark | `oklab(0.924768 0.0117092 0.0106639 / 0.0627451)` | `rgba(240, 227, 222, 0.125)` |

Products opens a menu and its chevron opacity rises from 0.3 to 1 over 200ms. Pricing is a direct link.

Compare `pointer` with `pointer-hover` for the a element.

## Do's and Don'ts

- Preserve the contrast between the 56px feature and the 19.2px detail.
- Keep the action’s 3.35544e+07px radius and its 500 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 56px | 40px | 1080 → 334 |
| action | 16px | 16px | 202 → 334 |
| detail | 19.2px | 20.8px | 458 → 334 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the STK Bureau Sans navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to platform services and developer onboarding in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and other motion timing are outside this guide. The sample layout is illustrative.
