---
version: '1'
name: Agoda
description: Agoda puts a bright destination headline over the search area. Small blue links separate travel categories from
  account controls.
colors:
  primary: '#ffffff'
  on-primary: '#2067da'
  canvas: '#ffffff'
  ink: '#000000'
  text-secondary: '#2a2a2e'
  surface: '#ffffff'
  line: '#5d6a8352'
  feature-ink: '#ffffff'
  navigation-ink: '#5392f9'
  detail-ink: '#2067da'
  copy-ink: '#2067da'
  link-ink: '#5392f9'
  control-ink: '#2a2a2e'
  caption-ink: '#252c38'
  menu-ink: '#5392f9'
  menu-hover-ink: '#75a8f9'
  detail-mobile-ink: '#2067da'
  feature-base: '#000000'
  nav-base: '#ffffff'
  action-base: '#ffffff'
  detail-base: '#ffffff'
  feature-label: '#ffffff'
typography:
  feature:
    fontFamily: Helvetica Neue
    fontSize: 24px
    fontWeight: 700
    lineHeight: 31.2px
  navigation:
    fontFamily: Helvetica Neue
    fontSize: 13px
    fontWeight: 400
    lineHeight: 18.5714px
  action:
    fontFamily: Helvetica Neue
    fontSize: 13px
    fontWeight: 400
    lineHeight: 18.5714px
  detail:
    fontFamily: Helvetica Neue
    fontSize: 13px
    fontWeight: 400
    lineHeight: 18.5714px
  copy:
    fontFamily: Helvetica Neue
    fontSize: 14px
    fontWeight: 600
    lineHeight: 18.19px
  link:
    fontFamily: Helvetica Neue
    fontSize: 13px
    fontWeight: 400
  control:
    fontFamily: Helvetica Neue
    fontSize: 13px
    fontWeight: 400
    lineHeight: 18.5714px
  caption:
    fontFamily: Helvetica Neue
    fontSize: 14px
    fontWeight: 600
    lineHeight: 18.19px
  menu:
    fontFamily: Helvetica Neue
    fontSize: 13px
    fontWeight: 400
  menu-hover:
    fontFamily: Helvetica Neue
    fontSize: 13px
    fontWeight: 400
  detail-mobile:
    fontFamily: Helvetica Neue
    fontSize: 12px
    fontWeight: 400
    lineHeight: 17.1428px
rounded:
  radius-0: 0px
  radius-2: 2px
  radius-999: 999px
  radius-24: 24px
  radius-4: 4px
  radius-16: 16px
spacing:
  space-1: 2px
  space-2: 4px
  space-3: 10px
  space-4: 12px
  space-5: 16px
  space-6: 24px
  space-7: 48px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-2}'
    padding: 0px 2px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-999}'
    padding: 12px 24px
    height: 44px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    rounded: '{rounded.radius-24}'
    padding: 4px 12px
    height: 24px
  copy:
    typography: '{typography.copy}'
    textColor: '{colors.copy-ink}'
    rounded: '{rounded.radius-0}'
  link:
    typography: '{typography.link}'
    textColor: '{colors.link-ink}'
    rounded: '{rounded.radius-0}'
    height: 37px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-2}'
    padding: 0px 2px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  menu:
    typography: '{typography.menu}'
    textColor: '{colors.menu-ink}'
    rounded: '{rounded.radius-0}'
    height: 37px
  menu-hover:
    typography: '{typography.menu-hover}'
    textColor: '{colors.menu-hover-ink}'
    rounded: '{rounded.radius-0}'
    height: 37px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-24}'
    padding: 4px 12px
    height: 24px
---

## Overview

Agoda puts a bright destination headline over the search area. Small blue links separate travel categories from account controls.

This guide covers destination search and travel categories. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Copy Ink** (`{colors.copy-ink}`): Copy text.
- **Link Ink** (`{colors.link-ink}`): Link text.
- **Control Ink** (`{colors.control-ink}`): Control text.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
- **Menu Ink** (`{colors.menu-ink}`): Menu text.
- **Menu Hover Ink** (`{colors.menu-hover-ink}`): Menu hover text.
- **Detail Mobile Ink** (`{colors.detail-mobile-ink}`): Detail mobile text.
- **Feature Base** (`{colors.feature-base}`): Example backdrop for the feature text.
- **Nav Base** (`{colors.nav-base}`): Example backdrop for navigation.
- **Action Base** (`{colors.action-base}`): Example backdrop for the action.
- **Detail Base** (`{colors.detail-base}`): Example backdrop for supporting text.
- **Feature Label** (`{colors.feature-label}`): Supporting text over the feature.

A transparent control inherits its surrounding surface. Example backdrops pair colors for legibility when campaign imagery is absent. The surface and divider roles describe the example composition.

## Typography

### Font Family

Helvetica Neue. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | Helvetica Neue | 24px | 700 | 31.2px | normal |
| navigation | Helvetica Neue | 13px | 400 | 18.5714px | normal |
| action | Helvetica Neue | 13px | 400 | 18.5714px | normal |
| detail | Helvetica Neue | 13px | 400 | 18.5714px | normal |
| copy | Helvetica Neue | 14px | 600 | 18.19px | normal |
| link | Helvetica Neue | 13px | 400 | normal | normal |
| control | Helvetica Neue | 13px | 400 | 18.5714px | normal |
| caption | Helvetica Neue | 14px | 600 | 18.19px | normal |
| menu | Helvetica Neue | 13px | 400 | normal | normal |
| menu-hover | Helvetica Neue | 13px | 400 | normal | normal |
| detail-mobile | Helvetica Neue | 12px | 400 | 17.1428px | normal |

## Layout

The desktop feature occupies 1124 × 31 CSS pixels. Its text uses 24px type with 31.2px leading. The navigation example uses 13px text and 0px 2px padding. The action occupies 166 × 44 CSS pixels including its 12px 24px padding.

### Spacing

Padding and gaps include 2px, 4px, 10px, 12px, 16px, 24px, 48px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, copy, link, caption, menu, menu-hover |
| 2px | navigation, control |
| 4px | Additional page element |
| 16px | Additional page element |
| 24px | detail, detail-mobile |
| 999px | action |

## Components

### Destination search and travel categories

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 1124 × 31 | 0px | 0px | 0px |
| navigation | a | 93 × 16 | 0px 2px | 2px | 0px |
| action | button | 166 × 44 | 12px 24px | 999px | 1px |
| detail | button | 87 × 24 | 4px 12px | 24px | 0px |
| copy | p | 43 × 18 | 0px | 0px | 0px |
| link | a | 219 × 37 | 0px | 0px | 0px |
| control | button | 89 × 16 | 0px 2px | 2px | 0px |
| caption | span | 89 × 18 | 0px | 0px | 0px |
| menu | a | 219 × 37 | 0px | 0px | 0px |
| menu-hover | a | 219 × 37 | 0px | 0px | 0px |
| detail-mobile | button | 87 × 24 | 4px 12px | 24px | 0px |

### Pointer states

On the desktop “Flight + Hotel” link, color changes from `rgb(42, 42, 46)` to `rgb(83, 146, 249)`.

Compare `menu` with `menu-hover` for the a element.

## Do's and Don'ts

- Preserve the contrast between the 24px feature and the 13px detail.
- Keep the action’s 999px radius and its 400 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| detail | 13px | 12px | 87 → 87 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the Helvetica Neue navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to destination search and travel categories in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
