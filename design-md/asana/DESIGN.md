---
version: '1'
name: Asana
description: Asana pairs oversized introductory type with a compact email field. Dark actions repeat in the header and registration
  form.
colors:
  primary: '#0d0d0d'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#646f79'
  text-secondary: '#0d0d0d'
  surface: '#fafafa'
  line: '#cfcfcf'
  feature-ink: '#0d0e10'
  navigation-ink: '#0d0d0d'
  detail-ink: '#3e3e3ecc'
  field-ink: '#0d0d0d'
  field-fill: '#ffffff'
  section-ink: '#0d0d0d'
  item-ink: '#ffffff'
  copy-ink: '#0d0d0d'
  link-ink: '#0d0d0d'
  link-fill: '#ffffff'
  control-ink: '#0d0d0d'
  caption-ink: '#0d0d0d'
  menu-ink: '#0d0d0d'
  menu-hover-ink: '#6e6e6e'
  pointer-ink: '#0d0d0d'
  pointer-fill: '#ffffff'
  pointer-hover-ink: '#0d0d0d'
  pointer-hover-fill: '#fafafa'
  feature-mobile-ink: '#0d0e10'
  navigation-mobile-ink: '#0d0d0d'
  action-mobile-ink: '#ffffff'
  action-mobile-fill: '#0d0d0d'
  detail-mobile-ink: '#3e3e3ecc'
  feature-base: '#ffffff'
  nav-base: '#ffffff'
  action-base: '#0d0d0d'
  detail-base: '#ffffff'
  feature-label: '#0d0d0d'
typography:
  feature:
    fontFamily: TWK Lausanne
    fontSize: 102px
    fontWeight: 300
    lineHeight: 91.8px
    letterSpacing: -2.55px
  navigation:
    fontFamily: TWK Lausanne
    fontSize: 14px
    fontWeight: 500
    lineHeight: 21px
  action:
    fontFamily: TWK Lausanne
    fontSize: 14px
    fontWeight: 500
    lineHeight: 21px
  detail:
    fontFamily: TWK Lausanne
    fontSize: 26px
    fontWeight: 300
    lineHeight: 33.8px
    letterSpacing: 0.52px
  field:
    fontFamily: TWK Lausanne
    fontSize: 16px
    fontWeight: 300
    lineHeight: 24px
    letterSpacing: 0.32px
  section:
    fontFamily: TWK Lausanne
    fontSize: 54px
    fontWeight: 300
    lineHeight: 54px
    letterSpacing: -1.08px
  item:
    fontFamily: TWK Lausanne
    fontSize: 20px
    fontWeight: 400
    lineHeight: 30px
  copy:
    fontFamily: TWK Lausanne
    fontSize: 13px
    fontWeight: 300
    lineHeight: 19.5px
    letterSpacing: 0.26px
  link:
    fontFamily: TWK Lausanne
    fontSize: 14px
    fontWeight: 500
    lineHeight: 21px
  control:
    fontFamily: TWK Lausanne
    fontSize: 14px
    fontWeight: 500
    lineHeight: 36px
  caption:
    fontFamily: TWK Lausanne
    fontSize: 14px
    fontWeight: 500
    lineHeight: 21px
  menu:
    fontFamily: TWK Lausanne
    fontSize: 14px
    fontWeight: 500
    lineHeight: 36px
  menu-hover:
    fontFamily: TWK Lausanne
    fontSize: 14px
    fontWeight: 500
    lineHeight: 36px
  pointer:
    fontFamily: TWK Lausanne
    fontSize: 14px
    fontWeight: 500
    lineHeight: 21px
  pointer-hover:
    fontFamily: TWK Lausanne
    fontSize: 14px
    fontWeight: 500
    lineHeight: 21px
  feature-mobile:
    fontFamily: TWK Lausanne
    fontSize: 48px
    fontWeight: 300
    lineHeight: 43.2px
    letterSpacing: -0.96px
  navigation-mobile:
    fontFamily: TWK Lausanne
    fontSize: 16px
    fontWeight: 500
    lineHeight: 20px
  action-mobile:
    fontFamily: TWK Lausanne
    fontSize: 12px
    fontWeight: 500
    lineHeight: 18px
  detail-mobile:
    fontFamily: TWK Lausanne
    fontSize: 18px
    fontWeight: 300
    lineHeight: 23.4px
    letterSpacing: 0.36px
rounded:
  radius-0: 0px
  radius-100: 100px
  radius-4: 4px
  radius-3: 3px
  radius-8: 8px
  radius-999: 999px
  radius-64: 64px
  radius-10: 10px
  radius-16: 16px
spacing:
  space-1: 4px
  space-2: 8px
  space-3: 12px
  space-4: 16px
  space-5: 24px
  space-6: 32px
  space-7: 40px
  space-8: 80px
  space-9: 120px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-100}'
    padding: 0px 12px
    height: 44px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-100}'
    padding: 0px 16px
    height: 44px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 0px 16px
  field:
    typography: '{typography.field}'
    textColor: '{colors.field-ink}'
    backgroundColor: '{colors.field-fill}'
    rounded: '{rounded.radius-4}'
    padding: 12px 16px
    height: 50px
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
    rounded: '{rounded.radius-100}'
    padding: 0px 16px
    height: 44px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-100}'
    padding: 8px 24px
    height: 44px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  menu:
    typography: '{typography.menu}'
    textColor: '{colors.menu-ink}'
    rounded: '{rounded.radius-100}'
    padding: 8px 24px
    height: 44px
  menu-hover:
    typography: '{typography.menu-hover}'
    textColor: '{colors.menu-hover-ink}'
    rounded: '{rounded.radius-100}'
    padding: 8px 24px
    height: 44px
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    rounded: '{rounded.radius-100}'
    padding: 0px 16px
    height: 44px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    rounded: '{rounded.radius-100}'
    padding: 0px 16px
    height: 44px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  navigation-mobile:
    typography: '{typography.navigation-mobile}'
    textColor: '{colors.navigation-mobile-ink}'
    rounded: '{rounded.radius-0}'
    padding: 20px
    height: 61px
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill}'
    rounded: '{rounded.radius-100}'
    padding: 0px 16px
    height: 40px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 0px 8px
---

## Overview

Asana pairs oversized introductory type with a compact email field. Dark actions repeat in the header and registration form.

This guide covers team onboarding and email entry. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Field Fill** (`{colors.field-fill}`): Field fill.
- **Section Ink** (`{colors.section-ink}`): Section text.
- **Item Ink** (`{colors.item-ink}`): Item text.
- **Copy Ink** (`{colors.copy-ink}`): Copy text.
- **Link Ink** (`{colors.link-ink}`): Link text.
- **Link Fill** (`{colors.link-fill}`): Link fill.
- **Control Ink** (`{colors.control-ink}`): Control text.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
- **Menu Ink** (`{colors.menu-ink}`): Menu text.
- **Menu Hover Ink** (`{colors.menu-hover-ink}`): Menu hover text.
- **Pointer Ink** (`{colors.pointer-ink}`): Pointer text.
- **Pointer Fill** (`{colors.pointer-fill}`): Pointer fill.
- **Pointer Hover Ink** (`{colors.pointer-hover-ink}`): Pointer hover text.
- **Pointer Hover Fill** (`{colors.pointer-hover-fill}`): Pointer hover fill.
- **Feature Mobile Ink** (`{colors.feature-mobile-ink}`): Feature mobile text.
- **Navigation Mobile Ink** (`{colors.navigation-mobile-ink}`): Navigation mobile text.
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

TWK Lausanne. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | TWK Lausanne | 102px | 300 | 91.8px | -2.55px |
| navigation | TWK Lausanne | 14px | 500 | 21px | normal |
| action | TWK Lausanne | 14px | 500 | 21px | normal |
| detail | TWK Lausanne | 26px | 300 | 33.8px | 0.52px |
| field | TWK Lausanne | 16px | 300 | 24px | 0.32px |
| section | TWK Lausanne | 54px | 300 | 54px | -1.08px |
| item | TWK Lausanne | 20px | 400 | 30px | normal |
| copy | TWK Lausanne | 13px | 300 | 19.5px | 0.26px |
| link | TWK Lausanne | 14px | 500 | 21px | normal |
| control | TWK Lausanne | 14px | 500 | 36px | normal |
| caption | TWK Lausanne | 14px | 500 | 21px | normal |
| menu | TWK Lausanne | 14px | 500 | 36px | normal |
| menu-hover | TWK Lausanne | 14px | 500 | 36px | normal |
| pointer | TWK Lausanne | 14px | 500 | 21px | normal |
| pointer-hover | TWK Lausanne | 14px | 500 | 21px | normal |
| feature-mobile | TWK Lausanne | 48px | 300 | 43.2px | -0.96px |
| navigation-mobile | TWK Lausanne | 16px | 500 | 20px | normal |
| action-mobile | TWK Lausanne | 12px | 500 | 18px | normal |
| detail-mobile | TWK Lausanne | 18px | 300 | 23.4px | 0.36px |

## Layout

The desktop feature occupies 776 × 184 CSS pixels. Its text uses 102px type with 91.8px leading. The navigation example uses 14px text and 0px 12px padding. The action occupies 105 × 44 CSS pixels including its 0px 16px padding.

### Spacing

Padding and gaps include 4px, 8px, 12px, 16px, 24px, 32px, 40px, 80px, 120px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

| Level | Treatment | Radius |
|---|---|---|
| link | rgb(13, 13, 13) 0px 0px 0px 1px inset | 100px |
| pointer | rgb(13, 13, 13) 0px 0px 0px 1px inset | 100px |
| pointer-hover | rgb(13, 13, 13) 0px 0px 0px 1px inset | 100px |

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, detail, section, item, copy, caption, feature-mobile, navigation-mobile, detail-mobile |
| 3px | Additional page element |
| 4px | field |
| 8px | Additional page element |
| 10px | Additional page element |
| 16px | Additional page element |
| 64px | Additional page element |
| 100px | navigation, action, link, control, menu, menu-hover, pointer, pointer-hover, action-mobile |
| 999px | Additional page element |

## Components

### Team onboarding and email entry

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 776 × 184 | 0px | 0px | 0px |
| navigation | a | 69 × 44 | 0px 12px | 100px | 0px |
| action | a | 105 × 44 | 0px 16px | 100px | 0px |
| detail | p | 760 × 84 | 0px 0px 16px | 0px | 0px |
| field | input | 388 × 50 | 12px 16px | 4px | 1px |
| section | h2 | 628 × 108 | 0px | 0px | 0px |
| item | h3 | 520 × 30 | 0px | 0px | 0px |
| copy | p | 537 × 20 | 0px | 0px | 0px |
| link | a | 120 × 44 | 0px 16px | 100px | 0px |
| control | button | 120 × 44 | 8px 24px | 100px | 0px |
| caption | span | 39 × 16 | 0px | 0px | 0px |
| menu | button | 120 × 44 | 8px 24px | 100px | 0px |
| menu-hover | button | 120 × 44 | 8px 24px | 100px | 0px |
| pointer | a | 120 × 44 | 0px 16px | 100px | 0px |
| pointer-hover | a | 120 × 44 | 0px 16px | 100px | 0px |
| feature-mobile | h1 | 342 × 130 | 0px | 0px | 0px |
| navigation-mobile | a | 374 × 61 | 20px | 0px | 0px |
| action-mobile | a | 94 × 40 | 0px 16px | 100px | 0px |
| detail-mobile | p | 342 × 78 | 0px 0px 8px | 0px | 0px |

### Pointer states

On the desktop “Products” link, color changes from `rgb(13, 13, 13)` to `rgb(110, 110, 110)`.

Compare `menu` with `menu-hover` for the button element. Compare `pointer` with `pointer-hover` for the a element.

## Do's and Don'ts

- Preserve the contrast between the 102px feature and the 26px detail.
- Keep the action’s 100px radius and its 500 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 102px | 48px | 776 → 342 |
| navigation | 14px | 16px | 69 → 374 |
| action | 14px | 12px | 105 → 94 |
| detail | 26px | 18px | 760 → 342 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the TWK Lausanne navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to team onboarding and email entry in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
