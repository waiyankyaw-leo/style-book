---
version: '1'
name: Walmart
description: Walmart puts the search field in a blue header. A deeper blue search control separates the action from the white
  field.
colors:
  primary: '#002e99'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#000000'
  text-secondary: '#0000ee'
  surface: '#ffffff'
  line: '#c9dcfd'
  feature-ink: '#ffffff'
  navigation-ink: '#ffffff'
  detail-ink: '#000000'
  detail-fill: '#ffffff'
  copy-ink: '#ffffff'
  link-ink: '#0000ee'
  control-ink: '#ffffff'
  control-fill: '#0053e2'
  caption-ink: '#ffffff'
  menu-ink: '#0000ee'
  menu-hover-ink: '#0000ee'
  menu-hover-fill: '#001e60'
  pointer-ink: '#ffffff'
  pointer-fill: '#002e99'
  pointer-hover-ink: '#ffffff'
  pointer-hover-fill: '#001e60'
  action-mobile-ink: '#ffffff'
  action-mobile-fill: '#002e99'
  feature-base: '#000000'
  nav-base: '#0053e2'
  action-base: '#002e99'
  detail-base: '#ffffff'
  feature-label: '#ffffff'
typography:
  feature:
    fontFamily: EverydaySans
    fontSize: 14px
    fontWeight: 700
    lineHeight: 14.7px
  navigation:
    fontFamily: EverydaySans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 20px
  action:
    fontFamily: EverydaySans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 18.4px
  detail:
    fontFamily: EverydaySans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 16px
  copy:
    fontFamily: EverydaySans
    fontSize: 32px
    fontWeight: 700
    lineHeight: 33.6px
  link:
    fontFamily: EverydaySans
    fontSize: 16px
    fontWeight: 400
  control:
    fontFamily: EverydaySans
    fontSize: 16px
    fontWeight: 700
    lineHeight: 18.4px
  caption:
    fontFamily: EverydaySans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 16.1px
  menu:
    fontFamily: EverydaySans
    fontSize: 16px
    fontWeight: 400
  menu-hover:
    fontFamily: EverydaySans
    fontSize: 16px
    fontWeight: 400
  pointer:
    fontFamily: EverydaySans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 18.4px
  pointer-hover:
    fontFamily: EverydaySans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 18.4px
  action-mobile:
    fontFamily: EverydaySans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 18.4px
rounded:
  radius-0: 0px
  radius-32: 32px
  radius-9999: 9999px
  radius-37: 37px
  radius-1000: 1000px
  radius-100: 100px
  radius-8: 8px
spacing:
  space-1: 1px
  space-2: 1.8px
  space-3: 2px
  space-4: 4px
  space-5: 6px
  space-6: 8px
  space-7: 10px
  space-8: 12px
  space-9: 16px
  space-10: 24px
  space-11: 40px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-32}'
    padding: 4px 16px 4px 12px
    height: 52px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    padding: 1px 6px
    height: 32px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    backgroundColor: '{colors.detail-fill}'
    rounded: '{rounded.radius-9999}'
    padding: 1px 40px 1px 24px
    height: 52px
  copy:
    typography: '{typography.copy}'
    textColor: '{colors.copy-ink}'
    rounded: '{rounded.radius-0}'
  link:
    typography: '{typography.link}'
    textColor: '{colors.link-ink}'
    rounded: '{rounded.radius-37}'
    padding: 8px
    height: 52px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    backgroundColor: '{colors.control-fill}'
    rounded: '{rounded.radius-1000}'
    padding: 0px 16px
    height: 52px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  menu:
    typography: '{typography.menu}'
    textColor: '{colors.menu-ink}'
    rounded: '{rounded.radius-37}'
    padding: 8px
    height: 52px
  menu-hover:
    typography: '{typography.menu-hover}'
    textColor: '{colors.menu-hover-ink}'
    backgroundColor: '{colors.menu-hover-fill}'
    rounded: '{rounded.radius-37}'
    padding: 8px
    height: 52px
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    padding: 1px 6px
    height: 32px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    padding: 1px 6px
    height: 32px
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill}'
    padding: 1px 6px
    height: 32px
---

## Overview

Walmart puts the search field in a blue header. A deeper blue search control separates the action from the white field.

This guide covers product search and department browsing. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Detail Fill** (`{colors.detail-fill}`): Detail fill.
- **Copy Ink** (`{colors.copy-ink}`): Copy text.
- **Link Ink** (`{colors.link-ink}`): Link text.
- **Control Ink** (`{colors.control-ink}`): Control text.
- **Control Fill** (`{colors.control-fill}`): Control fill.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
- **Menu Ink** (`{colors.menu-ink}`): Menu text.
- **Menu Hover Ink** (`{colors.menu-hover-ink}`): Menu hover text.
- **Menu Hover Fill** (`{colors.menu-hover-fill}`): Menu hover fill.
- **Pointer Ink** (`{colors.pointer-ink}`): Pointer text.
- **Pointer Fill** (`{colors.pointer-fill}`): Pointer fill.
- **Pointer Hover Ink** (`{colors.pointer-hover-ink}`): Pointer hover text.
- **Pointer Hover Fill** (`{colors.pointer-hover-fill}`): Pointer hover fill.
- **Action Mobile Ink** (`{colors.action-mobile-ink}`): Action mobile text.
- **Action Mobile Fill** (`{colors.action-mobile-fill}`): Action mobile fill.
- **Feature Base** (`{colors.feature-base}`): Example backdrop for the feature text.
- **Nav Base** (`{colors.nav-base}`): Example backdrop for navigation.
- **Action Base** (`{colors.action-base}`): Example backdrop for the action.
- **Detail Base** (`{colors.detail-base}`): Example backdrop for supporting text.
- **Feature Label** (`{colors.feature-label}`): Supporting text over the feature.

A transparent control inherits its surrounding surface. Example backdrops pair colors for legibility when campaign imagery is absent. The surface and divider roles describe the example composition.

## Typography

### Font Family

EverydaySans. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | EverydaySans | 14px | 700 | 14.7px | normal |
| navigation | EverydaySans | 16px | 400 | 20px | normal |
| action | EverydaySans | 16px | 400 | 18.4px | normal |
| detail | EverydaySans | 16px | 400 | 16px | normal |
| copy | EverydaySans | 32px | 700 | 33.6px | normal |
| link | EverydaySans | 16px | 400 | normal | normal |
| control | EverydaySans | 16px | 700 | 18.4px | normal |
| caption | EverydaySans | 14px | 400 | 16.1px | normal |
| menu | EverydaySans | 16px | 400 | normal | normal |
| menu-hover | EverydaySans | 16px | 400 | normal | normal |
| pointer | EverydaySans | 16px | 400 | 18.4px | normal |
| pointer-hover | EverydaySans | 16px | 400 | 18.4px | normal |
| action-mobile | EverydaySans | 16px | 400 | 18.4px | normal |

## Layout

The desktop feature occupies 246 × 15 CSS pixels. Its text uses 14px type with 14.7px leading. The navigation example uses 16px text and 4px 16px 4px 12px padding. The action occupies 32 × 32 CSS pixels including its 1px 6px padding.

### Spacing

Padding and gaps include 1px, 1.8px, 2px, 4px, 6px, 8px, 10px, 12px, 16px, 24px, 40px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, copy, caption |
| 8px | Additional page element |
| 32px | navigation |
| 37px | link, menu, menu-hover |
| 100px | Additional page element |
| 1000px | control |
| 9999px | detail |

## Components

### Product search and department browsing

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | p | 246 × 15 | 0px | 0px | 0px |
| navigation | a | 116 × 52 | 4px 16px 4px 12px | 32px | 0px |
| action | button | 32 × 32 | 1px 6px | 100% | 0px |
| detail | input | 567 × 52 | 1px 40px 1px 24px | 9999px | 0px |
| copy | p | 246 × 67 | 0px | 0px | 0px |
| link | a | 52 × 52 | 8px | 37px | 0px |
| control | button | 84 × 52 | 0px 16px | 1000px | 0px |
| caption | span | 35 × 10 | 0px | 0px | 0px |
| menu | a | 52 × 52 | 8px | 37px | 0px |
| menu-hover | a | 52 × 52 | 8px | 37px | 0px |
| pointer | button | 32 × 32 | 1px 6px | 100% | 0px |
| pointer-hover | button | 32 × 32 | 1px 6px | 100% | 0px |
| action-mobile | button | 32 × 32 | 1px 6px | 100% | 0px |

### Pointer states

On the desktop “Reorder” link, background-color changes from `rgba(0, 0, 0, 0)` to `rgb(0, 30, 96)`.

Compare `menu` with `menu-hover` for the a element. Compare `pointer` with `pointer-hover` for the button element.

## Do's and Don'ts

- Preserve the contrast between the 14px feature and the 16px detail.
- Keep the action’s 100% radius and its 400 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| action | 16px | 16px | 32 → 32 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the EverydaySans navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to product search and department browsing in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
