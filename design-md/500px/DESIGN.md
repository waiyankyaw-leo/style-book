---
version: '1'
name: 500px
description: 500px centers the signed-out experience on choosing photography interests. A dark login control stands apart
  from category labels.
colors:
  primary: '#131313'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#131313'
  text-secondary: '#6a6a6a'
  surface: '#f9f9f9'
  line: '#6a6a6a'
  feature-ink: '#131313'
  navigation-ink: '#131313'
  detail-ink: '#6a6a6a'
  field-ink: '#131313'
  link-ink: '#131313'
  control-ink: '#131313'
  caption-ink: '#ffffffad'
  menu-ink: '#131313'
  menu-hover-ink: '#1498b3'
  pointer-ink: '#ffffff'
  pointer-fill: '#131313'
  pointer-hover-ink: '#ffffff'
  pointer-hover-fill: '#272727'
  feature-mobile-ink: '#131313'
  action-mobile-ink: '#ffffff'
  action-mobile-fill: '#131313'
  detail-mobile-ink: '#6a6a6a'
  feature-base: '#ffffff'
  nav-base: '#ffffff'
  action-base: '#131313'
  detail-base: '#ffffff'
  feature-label: '#131313'
  canvas-dark: '#0a0a0a'
  ink-dark: '#f9f9f9'
  text-secondary-dark: '#f9f9f9'
  surface-dark: '#0a0a0a'
  line-dark: '#f9f9f9'
  feature-ink-dark: '#f9f9f9'
  feature-base-dark: '#0a0a0a'
  navigation-ink-dark: '#f9f9f9'
  nav-base-dark: '#000000'
  on-primary-dark: '#000000'
  primary-dark: '#f9f9f9'
  action-base-dark: '#f9f9f9'
  detail-ink-dark: '#9b9b9b'
  detail-base-dark: '#0a0a0a'
  field-ink-dark: '#f9f9f9'
  link-ink-dark: '#f9f9f9'
  control-ink-dark: '#f9f9f9'
  menu-ink-dark: '#f9f9f9'
  pointer-ink-dark: '#000000'
  pointer-fill-dark: '#f9f9f9'
  feature-mobile-ink-dark: '#f9f9f9'
  action-mobile-ink-dark: '#000000'
  action-mobile-fill-dark: '#f9f9f9'
  detail-mobile-ink-dark: '#9b9b9b'
  feature-label-dark: '#ffffff'
typography:
  feature:
    fontFamily: Poppins
    fontSize: 24px
    fontWeight: 400
    lineHeight: 32px
  navigation:
    fontFamily: Arial
    fontSize: 13.3333px
    fontWeight: 400
  action:
    fontFamily: Poppins
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  detail:
    fontFamily: Poppins
    fontSize: 14px
    fontWeight: 400
    lineHeight: 22px
  field:
    fontFamily: Poppins
    fontSize: 14px
    fontWeight: 400
    lineHeight: 22px
  link:
    fontFamily: Poppins
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  control:
    fontFamily: Poppins
    fontSize: 14px
    fontWeight: 500
    lineHeight: 22px
  caption:
    fontFamily: Poppins
    fontSize: 11px
    fontWeight: 400
    lineHeight: 14.3px
    letterSpacing: 0.11px
  menu:
    fontFamily: Poppins
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  menu-hover:
    fontFamily: Poppins
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  pointer:
    fontFamily: Poppins
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  pointer-hover:
    fontFamily: Poppins
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  feature-mobile:
    fontFamily: Poppins
    fontSize: 24px
    fontWeight: 400
    lineHeight: 32px
  action-mobile:
    fontFamily: Poppins
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  detail-mobile:
    fontFamily: Poppins
    fontSize: 14px
    fontWeight: 400
    lineHeight: 22px
rounded:
  radius-0: 0px
  radius-10: 10px
  radius-12: 12px
  radius-4: 4px
spacing:
  space-1: 4px
  space-2: 5px
  space-3: 8px
  space-4: 10px
  space-5: 12px
  space-6: 14px
  space-7: 16px
  space-8: 20px
  space-9: 24px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-10}'
    height: 36px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-12}'
    padding: 8px 16px
    height: 40px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    rounded: '{rounded.radius-0}'
  field:
    typography: '{typography.field}'
    textColor: '{colors.field-ink}'
    rounded: '{rounded.radius-0}'
    padding: 4px 8px 5px
    height: 29px
  link:
    typography: '{typography.link}'
    textColor: '{colors.link-ink}'
    rounded: '{rounded.radius-10}'
    padding: 0px 4px 0px 16px
    height: 36px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-4}'
    padding: 5px 10px
    height: 32px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  menu:
    typography: '{typography.menu}'
    textColor: '{colors.menu-ink}'
    rounded: '{rounded.radius-10}'
    padding: 0px 4px 0px 16px
    height: 36px
  menu-hover:
    typography: '{typography.menu-hover}'
    textColor: '{colors.menu-hover-ink}'
    rounded: '{rounded.radius-10}'
    padding: 0px 4px 0px 16px
    height: 36px
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    rounded: '{rounded.radius-12}'
    padding: 8px 16px
    height: 40px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    rounded: '{rounded.radius-12}'
    padding: 8px 16px
    height: 40px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill}'
    rounded: '{rounded.radius-12}'
    padding: 8px 16px
    height: 40px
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
    rounded: '{rounded.radius-10}'
    height: 36px
  button-primary-dark:
    typography: '{typography.action}'
    textColor: '{colors.on-primary-dark}'
    backgroundColor: '{colors.primary-dark}'
    rounded: '{rounded.radius-12}'
    padding: 8px 16px
    height: 40px
  detail-dark:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink-dark}'
    rounded: '{rounded.radius-0}'
  field-dark:
    typography: '{typography.field}'
    textColor: '{colors.field-ink-dark}'
    rounded: '{rounded.radius-0}'
    padding: 4px 8px 5px
    height: 29px
  link-dark:
    typography: '{typography.link}'
    textColor: '{colors.link-ink-dark}'
    rounded: '{rounded.radius-10}'
    padding: 0px 4px 0px 16px
    height: 36px
  control-dark:
    typography: '{typography.control}'
    textColor: '{colors.control-ink-dark}'
    rounded: '{rounded.radius-4}'
    padding: 5px 10px
    height: 32px
  menu-dark:
    typography: '{typography.menu}'
    textColor: '{colors.menu-ink-dark}'
    rounded: '{rounded.radius-10}'
    padding: 0px 4px 0px 16px
    height: 36px
  pointer-dark:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink-dark}'
    backgroundColor: '{colors.pointer-fill-dark}'
    rounded: '{rounded.radius-12}'
    padding: 8px 16px
    height: 40px
  feature-mobile-dark:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink-dark}'
    rounded: '{rounded.radius-0}'
  action-mobile-dark:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink-dark}'
    backgroundColor: '{colors.action-mobile-fill-dark}'
    rounded: '{rounded.radius-12}'
    padding: 8px 16px
    height: 40px
  detail-mobile-dark:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink-dark}'
    rounded: '{rounded.radius-0}'
---

## Overview

500px centers the signed-out experience on choosing photography interests. A dark login control stands apart from category labels.

This guide covers interest selection and sign-in. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Field Ink** (`{colors.field-ink}`): Field text.
- **Link Ink** (`{colors.link-ink}`): Link text.
- **Control Ink** (`{colors.control-ink}`): Control text.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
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
- **Field Ink Dark** (`{colors.field-ink-dark}`): Field text in dark mode.
- **Link Ink Dark** (`{colors.link-ink-dark}`): Link text in dark mode.
- **Control Ink Dark** (`{colors.control-ink-dark}`): Control text in dark mode.
- **Menu Ink Dark** (`{colors.menu-ink-dark}`): Menu text in dark mode.
- **Pointer Ink Dark** (`{colors.pointer-ink-dark}`): Pointer text in dark mode.
- **Pointer Fill Dark** (`{colors.pointer-fill-dark}`): Pointer fill in dark mode.
- **Feature Mobile Ink Dark** (`{colors.feature-mobile-ink-dark}`): Feature mobile text in dark mode.
- **Action Mobile Ink Dark** (`{colors.action-mobile-ink-dark}`): Action mobile text in dark mode.
- **Action Mobile Fill Dark** (`{colors.action-mobile-fill-dark}`): Action mobile fill in dark mode.
- **Detail Mobile Ink Dark** (`{colors.detail-mobile-ink-dark}`): Detail mobile text in dark mode.
- **Feature Label Dark** (`{colors.feature-label-dark}`): Supporting text over the feature in dark mode.

A transparent control inherits its surrounding surface. Example backdrops pair colors for legibility when campaign imagery is absent. The surface and divider roles describe the example composition.

## Typography

### Font Family

Poppins, Arial. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | Poppins | 24px | 400 | 32px | normal |
| navigation | Arial | 13.3333px | 400 | normal | normal |
| action | Poppins | 16px | 500 | 24px | normal |
| detail | Poppins | 14px | 400 | 22px | normal |
| field | Poppins | 14px | 400 | 22px | normal |
| link | Poppins | 16px | 500 | 24px | normal |
| control | Poppins | 14px | 500 | 22px | normal |
| caption | Poppins | 11px | 400 | 14.3px | 0.11px |
| menu | Poppins | 16px | 500 | 24px | normal |
| menu-hover | Poppins | 16px | 500 | 24px | normal |
| pointer | Poppins | 16px | 500 | 24px | normal |
| pointer-hover | Poppins | 16px | 500 | 24px | normal |
| feature-mobile | Poppins | 24px | 400 | 32px | normal |
| action-mobile | Poppins | 16px | 500 | 24px | normal |
| detail-mobile | Poppins | 14px | 400 | 22px | normal |

## Layout

The desktop feature occupies 1360 × 32 CSS pixels. Its text uses 24px type with 32px leading. The navigation example uses 13.3333px text and 0px padding. The action occupies 79 × 40 CSS pixels including its 8px 16px padding.

### Spacing

Padding and gaps include 4px, 5px, 8px, 10px, 12px, 14px, 16px, 20px, 24px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, detail, field, caption, feature-mobile, detail-mobile |
| 4px | control |
| 10px | navigation, link, menu, menu-hover |
| 12px | action, pointer, pointer-hover, action-mobile |

## Components

### Interest selection and sign-in

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 1360 × 32 | 0px | 0px | 0px |
| navigation | button | 36 × 36 | 0px | 10px | 0px |
| action | button | 79 × 40 | 8px 16px | 12px | 0px |
| detail | p | 1360 × 22 | 0px | 0px | 0px |
| field | input | 226 × 29 | 4px 8px 5px | 0px | 0px |
| link | a | 106 × 36 | 0px 4px 0px 16px | 10px | 0px |
| control | button | 90 × 32 | 5px 10px | 4px | 0px |
| caption | span | 156 × 14 | 0px | 0px | 0px |
| menu | a | 106 × 36 | 0px 4px 0px 16px | 10px | 0px |
| menu-hover | a | 106 × 36 | 0px 4px 0px 16px | 10px | 0px |
| pointer | button | 79 × 40 | 8px 16px | 12px | 0px |
| pointer-hover | button | 79 × 40 | 8px 16px | 12px | 0px |
| feature-mobile | h1 | 358 × 32 | 0px | 0px | 0px |
| action-mobile | button | 79 × 40 | 8px 16px | 12px | 0px |
| detail-mobile | p | 358 × 44 | 0px | 0px | 0px |

### Pointer states

On the desktop “Inspiration” link, color changes from `rgb(19, 19, 19)` to `rgb(20, 152, 179)`.

Compare `menu` with `menu-hover` for the a element. Compare `pointer` with `pointer-hover` for the button element.

## Do's and Don'ts

- Preserve the contrast between the 24px feature and the 14px detail.
- Keep the action’s 12px radius and its 500 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 24px | 24px | 1360 → 358 |
| action | 16px | 16px | 79 → 79 |
| detail | 14px | 14px | 1360 → 358 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the Arial navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to interest selection and sign-in in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
