---
version: '1'
name: Proton
description: Proton contrasts a violet serif headline with compact sans-serif controls. A brighter purple marks account creation.
colors:
  primary: '#6d4aff'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#4a5565'
  text-secondary: '#372580'
  surface: '#ffffff'
  line: '#372580'
  feature-ink: '#372580'
  navigation-ink: '#372580'
  detail-ink: '#372580'
  section-ink: '#372580'
  item-ink: '#372580'
  copy-ink: '#4a5565'
  link-ink: '#ffffff'
  link-fill: '#6d4aff'
  control-ink: '#372580'
  caption-ink: '#372580'
  menu-ink: '#372580'
  menu-hover-ink: '#5c3be7'
  menu-hover-fill: '#6c45ff1a'
  pointer-ink: '#ffffff'
  pointer-fill: '#6d4aff'
  pointer-hover-ink: '#ffffff'
  pointer-hover-fill: '#4a2dc5'
  feature-mobile-ink: '#372580'
  action-mobile-ink: '#ffffff'
  action-mobile-fill: '#6d4aff'
  detail-mobile-ink: '#372580'
  feature-base: '#ffffff'
  nav-base: '#ffffff'
  action-base: '#6d4aff'
  detail-base: '#ffffff'
  feature-label: '#372580'
typography:
  feature:
    fontFamily: ProtonSerif
    fontSize: 60px
    fontWeight: 400
    lineHeight: 63.6px
    letterSpacing: -2.4px
  navigation:
    fontFamily: ProtonSans
    fontSize: 14px
    fontWeight: 600
    lineHeight: 21.98px
  action:
    fontFamily: ProtonSans
    fontSize: 16px
    fontWeight: 600
    lineHeight: 26px
  detail:
    fontFamily: ProtonSans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 26px
  section:
    fontFamily: ProtonSerif
    fontSize: 36px
    fontWeight: 400
    lineHeight: 41.76px
    letterSpacing: -1.44px
  item:
    fontFamily: ProtonSans
    fontSize: 16px
    fontWeight: 600
    lineHeight: 26px
  copy:
    fontFamily: ProtonSans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  link:
    fontFamily: ProtonSans
    fontSize: 14px
    fontWeight: 600
    lineHeight: 21.98px
  control:
    fontFamily: ProtonSans
    fontSize: 14px
    fontWeight: 600
    lineHeight: 21.98px
  caption:
    fontFamily: ProtonSans
    fontSize: 14px
    fontWeight: 600
    lineHeight: 21.98px
  menu:
    fontFamily: ProtonSans
    fontSize: 14px
    fontWeight: 600
    lineHeight: 21.98px
  menu-hover:
    fontFamily: ProtonSans
    fontSize: 14px
    fontWeight: 600
    lineHeight: 21.98px
  pointer:
    fontFamily: ProtonSans
    fontSize: 14px
    fontWeight: 600
    lineHeight: 21.98px
  pointer-hover:
    fontFamily: ProtonSans
    fontSize: 14px
    fontWeight: 600
    lineHeight: 21.98px
  feature-mobile:
    fontFamily: ProtonSerif
    fontSize: 36px
    fontWeight: 400
    lineHeight: 39.96px
    letterSpacing: -1.44px
  action-mobile:
    fontFamily: ProtonSans
    fontSize: 16px
    fontWeight: 600
    lineHeight: 26px
  detail-mobile:
    fontFamily: ProtonSans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 26px
rounded:
  radius-0: 0px
spacing:
  space-1: 4px
  space-2: 6px
  space-3: 8px
  space-4: 12px
  space-5: 16px
  space-6: 20px
  space-7: 24px
  space-8: 48px
  space-9: 64px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    padding: 6px 16px
    height: 34px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    padding: 12px 20px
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
  copy:
    typography: '{typography.copy}'
    textColor: '{colors.copy-ink}'
    rounded: '{rounded.radius-0}'
  link:
    typography: '{typography.link}'
    textColor: '{colors.link-ink}'
    backgroundColor: '{colors.link-fill}'
    padding: 4px 12px
    height: 30px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    padding: 6px 16px
    height: 34px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  menu:
    typography: '{typography.menu}'
    textColor: '{colors.menu-ink}'
    padding: 6px 16px
    height: 34px
  menu-hover:
    typography: '{typography.menu-hover}'
    textColor: '{colors.menu-hover-ink}'
    backgroundColor: '{colors.menu-hover-fill}'
    padding: 6px 16px
    height: 34px
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    padding: 4px 12px
    height: 30px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    padding: 4px 12px
    height: 30px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill}'
    padding: 12px 20px
    height: 50px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
---

## Overview

Proton contrasts a violet serif headline with compact sans-serif controls. A brighter purple marks account creation.

This guide covers account registration and private services. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Link Fill** (`{colors.link-fill}`): Link fill.
- **Control Ink** (`{colors.control-ink}`): Control text.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
- **Menu Ink** (`{colors.menu-ink}`): Menu text.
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

ProtonSerif, ProtonSans. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | ProtonSerif | 60px | 400 | 63.6px | -2.4px |
| navigation | ProtonSans | 14px | 600 | 21.98px | normal |
| action | ProtonSans | 16px | 600 | 26px | normal |
| detail | ProtonSans | 16px | 400 | 26px | normal |
| section | ProtonSerif | 36px | 400 | 41.76px | -1.44px |
| item | ProtonSans | 16px | 600 | 26px | normal |
| copy | ProtonSans | 16px | 400 | 24px | normal |
| link | ProtonSans | 14px | 600 | 21.98px | normal |
| control | ProtonSans | 14px | 600 | 21.98px | normal |
| caption | ProtonSans | 14px | 600 | 21.98px | normal |
| menu | ProtonSans | 14px | 600 | 21.98px | normal |
| menu-hover | ProtonSans | 14px | 600 | 21.98px | normal |
| pointer | ProtonSans | 14px | 600 | 21.98px | normal |
| pointer-hover | ProtonSans | 14px | 600 | 21.98px | normal |
| feature-mobile | ProtonSerif | 36px | 400 | 39.96px | -1.44px |
| action-mobile | ProtonSans | 16px | 600 | 26px | normal |
| detail-mobile | ProtonSans | 16px | 400 | 26px | normal |

## Layout

The desktop feature occupies 768 × 127 CSS pixels. Its text uses 60px type with 63.6px leading. The navigation example uses 14px text and 6px 16px padding. The action occupies 206 × 50 CSS pixels including its 12px 20px padding.

### Spacing

Padding and gaps include 4px, 6px, 8px, 12px, 16px, 20px, 24px, 48px, 64px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

| Level | Treatment | Radius |
|---|---|---|
| navigation | rgba(0, 0, 0, 0) 0px 0px 0px 0px, rgba(0, 0, 0, 0) 0px 0px 0px 0px, rgba(0, 0, 0, 0) 0px 0px 0px 0px, rgba(0, 0, 0, 0) 0px 0px 0px 1px, rgba(0, 0, 0, 0) 0px 0px 0px 0px | 3.35544e+07px |
| control | rgba(0, 0, 0, 0) 0px 0px 0px 0px, rgba(0, 0, 0, 0) 0px 0px 0px 0px, rgba(0, 0, 0, 0) 0px 0px 0px 0px, rgba(0, 0, 0, 0) 0px 0px 0px 1px, rgba(0, 0, 0, 0) 0px 0px 0px 0px | 3.35544e+07px |
| menu | rgba(0, 0, 0, 0) 0px 0px 0px 0px, rgba(0, 0, 0, 0) 0px 0px 0px 0px, rgba(0, 0, 0, 0) 0px 0px 0px 0px, rgba(0, 0, 0, 0) 0px 0px 0px 1px, rgba(0, 0, 0, 0) 0px 0px 0px 0px | 3.35544e+07px |
| menu-hover | rgba(0, 0, 0, 0) 0px 0px 0px 0px, rgba(0, 0, 0, 0) 0px 0px 0px 0px, rgba(0, 0, 0, 0) 0px 0px 0px 0px, rgba(0, 0, 0, 0) 0px 0px 0px 1px, rgba(0, 0, 0, 0) 0px 0px 0px 0px | 3.35544e+07px |

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, detail, section, item, copy, caption, feature-mobile, detail-mobile |

## Components

### Account registration and private services

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 768 × 127 | 0px | 0px | 0px |
| navigation | a | 79 × 34 | 6px 16px | 3.35544e+07px | 0px |
| action | a | 206 × 50 | 12px 20px | 3.35544e+07px | 0px |
| detail | p | 768 × 26 | 0px | 0px | 0px |
| section | h2 | 592 × 42 | 0px | 0px | 0px |
| item | h3 | 193 × 26 | 0px | 0px | 0px |
| copy | p | 592 × 24 | 0px | 0px | 0px |
| link | a | 170 × 30 | 4px 12px | 3.35544e+07px | 0px |
| control | button | 93 × 34 | 6px 16px | 3.35544e+07px | 0px |
| caption | span | 182 × 22 | 0px | 0px | 0px |
| menu | button | 93 × 34 | 6px 16px | 3.35544e+07px | 0px |
| menu-hover | button | 93 × 34 | 6px 16px | 3.35544e+07px | 0px |
| pointer | a | 170 × 30 | 4px 12px | 3.35544e+07px | 0px |
| pointer-hover | a | 170 × 30 | 4px 12px | 3.35544e+07px | 0px |
| feature-mobile | h1 | 358 × 120 | 0px | 0px | 0px |
| action-mobile | a | 358 × 50 | 12px 20px | 3.35544e+07px | 0px |
| detail-mobile | p | 358 × 52 | 0px | 0px | 0px |

### Pointer states

On the desktop “Products” link, color changes from `rgb(55, 37, 128)` to `rgb(92, 59, 231)`, and background-color changes from `rgba(0, 0, 0, 0)` to `oklab(0.561926 0.0593179 -0.244106 / 0.1)`.

Compare `menu` with `menu-hover` for the button element. Compare `pointer` with `pointer-hover` for the a element.

## Do's and Don'ts

- Preserve the contrast between the 60px feature and the 16px detail.
- Keep the action’s 3.35544e+07px radius and its 600 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 60px | 36px | 768 → 358 |
| action | 16px | 16px | 206 → 358 |
| detail | 16px | 16px | 768 → 358 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the ProtonSans navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to account registration and private services in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
