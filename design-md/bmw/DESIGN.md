---
version: '1'
name: BMW
description: BMW uses uppercase model headlines and rectangular blue discovery links. The regional showroom gives feature
  imagery the largest area.
colors:
  primary: '#1c69d4'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#262626'
  text-secondary: '#262626'
  surface: '#ffffff'
  line: '#262626'
  feature-ink: '#ffffff'
  navigation-ink: '#ffffff'
  detail-ink: '#ffffff'
  section-ink: '#262626'
  item-ink: '#262626'
  copy-ink: '#ffffff'
  link-ink: '#ffffff'
  control-ink: '#ffffff'
  caption-ink: '#ffffff'
  pointer-ink: '#ffffff'
  pointer-fill: '#1c69d4'
  pointer-hover-ink: '#ffffff'
  pointer-hover-fill: '#0653b6'
  feature-mobile-ink: '#ffffff'
  action-mobile-ink: '#ffffff'
  action-mobile-fill: '#1c69d4'
  detail-mobile-ink: '#ffffff'
  feature-base: '#000000'
  nav-base: '#000000'
  action-base: '#1c69d4'
  detail-base: '#000000'
  feature-label: '#ffffff'
typography:
  feature:
    fontFamily: bmwTypeNextWeb
    fontSize: 48px
    fontWeight: 500
    lineHeight: 50px
  navigation:
    fontFamily: bmwTypeNextWeb
    fontSize: 15px
    fontWeight: 500
    lineHeight: 24px
  action:
    fontFamily: bmwTypeNextWeb
    fontSize: 15px
    fontWeight: 500
    lineHeight: 24px
  detail:
    fontFamily: bmwTypeNextWeb
    fontSize: 20px
    fontWeight: 500
    lineHeight: 24px
  section:
    fontFamily: bmwTypeNextWeb
    fontSize: 35px
    fontWeight: 300
    lineHeight: 50px
  item:
    fontFamily: bmwTypeNextWeb
    fontSize: 23px
    fontWeight: 300
    lineHeight: 36px
  copy:
    fontFamily: bmwTypeNextWeb
    fontSize: 18px
    fontWeight: 300
    lineHeight: 28px
  link:
    fontFamily: bmwTypeNextWeb
    fontSize: 20px
    fontWeight: 300
    lineHeight: 30px
  control:
    fontFamily: bmwTypeNextWeb
    fontSize: 15px
    fontWeight: 500
    lineHeight: 24px
  caption:
    fontFamily: bmwTypeNextWeb
    fontSize: 15px
    fontWeight: 500
    lineHeight: 24px
  pointer:
    fontFamily: bmwTypeNextWeb
    fontSize: 15px
    fontWeight: 500
    lineHeight: 24px
  pointer-hover:
    fontFamily: bmwTypeNextWeb
    fontSize: 15px
    fontWeight: 500
    lineHeight: 24px
  feature-mobile:
    fontFamily: bmwTypeNextWeb
    fontSize: 35px
    fontWeight: 500
    lineHeight: 37px
  action-mobile:
    fontFamily: bmwTypeNextWeb
    fontSize: 14px
    fontWeight: 500
    lineHeight: 22px
  detail-mobile:
    fontFamily: bmwTypeNextWeb
    fontSize: 17px
    fontWeight: 500
    lineHeight: 19px
rounded:
  radius-0: 0px
  radius-3: 3px
spacing:
  space-1: 4px
  space-2: 12px
  space-3: 24px
  space-4: 96px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 12px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-3}'
    padding: 4px 24px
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
    padding: 0px 12px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 12px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    rounded: '{rounded.radius-3}'
    padding: 4px 24px
    height: 52px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    rounded: '{rounded.radius-3}'
    padding: 4px 24px
    height: 52px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill}'
    rounded: '{rounded.radius-3}'
    padding: 4px
    height: 52px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
---

## Overview

BMW uses uppercase model headlines and rectangular blue discovery links. The regional showroom gives feature imagery the largest area.

This guide covers model discovery in the Middle East. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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

A transparent control inherits its surrounding surface. Example backdrops pair colors for legibility when campaign imagery is absent. The surface and divider roles describe the example composition.

## Typography

### Font Family

bmwTypeNextWeb. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | bmwTypeNextWeb | 48px | 500 | 50px | normal |
| navigation | bmwTypeNextWeb | 15px | 500 | 24px | normal |
| action | bmwTypeNextWeb | 15px | 500 | 24px | normal |
| detail | bmwTypeNextWeb | 20px | 500 | 24px | normal |
| section | bmwTypeNextWeb | 35px | 300 | 50px | normal |
| item | bmwTypeNextWeb | 23px | 300 | 36px | normal |
| copy | bmwTypeNextWeb | 18px | 300 | 28px | normal |
| link | bmwTypeNextWeb | 20px | 300 | 30px | normal |
| control | bmwTypeNextWeb | 15px | 500 | 24px | normal |
| caption | bmwTypeNextWeb | 15px | 500 | 24px | normal |
| pointer | bmwTypeNextWeb | 15px | 500 | 24px | normal |
| pointer-hover | bmwTypeNextWeb | 15px | 500 | 24px | normal |
| feature-mobile | bmwTypeNextWeb | 35px | 500 | 37px | normal |
| action-mobile | bmwTypeNextWeb | 14px | 500 | 22px | normal |
| detail-mobile | bmwTypeNextWeb | 17px | 500 | 19px | normal |

## Layout

The desktop feature occupies 525 × 115 CSS pixels. Its text uses 48px type with 50px leading. The navigation example uses 15px text and 0px 12px padding. The action occupies 143 × 52 CSS pixels including its 4px 24px padding.

### Spacing

Padding and gaps include 4px, 12px, 24px, 96px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, navigation, detail, section, item, copy, link, control, caption, feature-mobile, detail-mobile |
| 3px | action, pointer, pointer-hover, action-mobile |

## Components

### Model discovery in the Middle East

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 525 × 115 | 0px | 0px | 0px |
| navigation | a | 76 × 84 | 0px 12px | 0px | 0px |
| action | a | 143 × 52 | 4px 24px | 3px | 0px |
| detail | p | 538 × 24 | 0px | 0px | 0px |
| section | h2 | 252 × 48 | 0px | 0px | 0px |
| item | h3 | 151 × 31 | 0px | 0px | 0px |
| copy | p | 496 × 28 | 0px | 0px | 0px |
| link | a | 48 × 84 | 0px 12px | 0px | 0px |
| control | button | 80 × 84 | 0px 12px | 0px | 0px |
| caption | span | 52 × 24 | 0px | 0px | 0px |
| pointer | a | 143 × 52 | 4px 24px | 3px | 0px |
| pointer-hover | a | 143 × 52 | 4px 24px | 3px | 0px |
| feature-mobile | h1 | 252 × 122 | 0px | 0px | 0px |
| action-mobile | a | 342 × 52 | 4px | 3px | 0px |
| detail-mobile | p | 342 × 19 | 0px | 0px | 0px |

### Pointer states

On the desktop “Models” link, a 4px solid bottom border appears in `rgb(28, 105, 212)`.

Compare `pointer` with `pointer-hover` for the a element.

## Do's and Don'ts

- Preserve the contrast between the 48px feature and the 20px detail.
- Keep the action’s 3px radius and its 500 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 48px | 35px | 525 → 252 |
| action | 15px | 14px | 143 → 342 |
| detail | 20px | 17px | 538 → 342 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the bmwTypeNextWeb navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to model discovery in the Middle East in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
