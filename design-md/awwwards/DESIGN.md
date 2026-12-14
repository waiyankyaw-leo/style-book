---
version: '1'
name: Awwwards
description: Awwwards gives the featured site name a full display line. Small directory links and a dark membership control
  stay above it.
colors:
  primary: '#222222'
  on-primary: '#ffffff'
  canvas: '#f8f8f8'
  ink: '#222222'
  text-secondary: '#000000'
  surface: '#ffffff'
  line: '#222222'
  feature-ink: '#222222'
  navigation-ink: '#222222'
  detail-ink: '#222222'
  field-ink: '#222222'
  section-ink: '#ffffff'
  item-ink: '#222222'
  copy-ink: '#ffffff'
  link-ink: '#222222'
  control-ink: '#000000'
  caption-ink: '#222222'
  footer-ink: '#222222'
  pointer-ink: '#ffffff'
  pointer-fill: '#222222'
  pointer-hover-ink: '#ffffff'
  pointer-hover-fill: '#383838'
  feature-mobile-ink: '#222222'
  detail-mobile-ink: '#222222'
  feature-base: '#e9e9e9'
  nav-base: '#e9e9e9'
  action-base: '#222222'
  detail-base: '#e9e9e9'
  feature-label: '#000000'
typography:
  feature:
    fontFamily: Inter Tight
    fontSize: 126.732px
    fontWeight: 600
    lineHeight: 126.732px
  navigation:
    fontFamily: Inter Tight
    fontSize: 14px
    fontWeight: 500
    lineHeight: 28px
  action:
    fontFamily: Inter Tight
    fontSize: 14px
    fontWeight: 500
    lineHeight: 42px
  detail:
    fontFamily: Inter Tight
    fontSize: 14px
    fontWeight: 400
    lineHeight: 28px
  field:
    fontFamily: Inter Tight
    fontSize: 13.3px
    fontWeight: 400
  section:
    fontFamily: Inter Tight
    fontSize: 41.8873px
    fontWeight: 600
    lineHeight: 46.0761px
  item:
    fontFamily: Inter Tight
    fontSize: 20.6479px
    fontWeight: 600
    lineHeight: 28px
  copy:
    fontFamily: Inter Tight
    fontSize: 15px
    fontWeight: 300
    lineHeight: 28px
  link:
    fontFamily: Inter Tight
    fontSize: 14px
    fontWeight: 400
    lineHeight: 28px
  control:
    fontFamily: Inter Tight
    fontSize: 14px
    fontWeight: 400
  caption:
    fontFamily: Inter Tight
    fontSize: 14px
    fontWeight: 500
    lineHeight: 28px
  footer:
    fontFamily: Inter Tight
    fontSize: 14px
    fontWeight: 300
    lineHeight: 28px
  pointer:
    fontFamily: Inter Tight
    fontSize: 14px
    fontWeight: 500
    lineHeight: 42px
  pointer-hover:
    fontFamily: Inter Tight
    fontSize: 14px
    fontWeight: 500
    lineHeight: 42px
  feature-mobile:
    fontFamily: Inter Tight
    fontSize: 42px
    fontWeight: 600
    lineHeight: 42px
  detail-mobile:
    fontFamily: Inter Tight
    fontSize: 14px
    fontWeight: 400
    lineHeight: 28px
rounded:
  radius-0: 0px
  radius-8: 8px
  radius-4: 4px
  radius-14: 14px
spacing:
  space-1: 4px
  space-2: 8px
  space-3: 9px
  space-4: 9.66197px
  space-5: 10px
  space-6: 12px
  space-7: 15.6px
  space-8: 20px
  space-9: 24px
  space-10: 28.8px
  space-11: 30px
  space-12: 32px
  space-13: 38px
  space-14: 43.2px
  space-15: 57.6px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-0}'
    height: 54px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-8}'
    padding: 0px 20px
    height: 42px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    rounded: '{rounded.radius-0}'
  field:
    typography: '{typography.field}'
    textColor: '{colors.field-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 0px 0px 38px
    height: 42px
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
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-0}'
    height: 42px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  footer:
    typography: '{typography.footer}'
    textColor: '{colors.footer-ink}'
    rounded: '{rounded.radius-0}'
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    rounded: '{rounded.radius-8}'
    padding: 0px 20px
    height: 42px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    rounded: '{rounded.radius-8}'
    padding: 0px 20px
    height: 42px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
---

## Overview

Awwwards gives the featured site name a full display line. Small directory links and a dark membership control stay above it.

This guide covers featured work and nominations. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Section Ink** (`{colors.section-ink}`): Section text.
- **Item Ink** (`{colors.item-ink}`): Item text.
- **Copy Ink** (`{colors.copy-ink}`): Copy text.
- **Link Ink** (`{colors.link-ink}`): Link text.
- **Control Ink** (`{colors.control-ink}`): Control text.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
- **Footer Ink** (`{colors.footer-ink}`): Footer text.
- **Pointer Ink** (`{colors.pointer-ink}`): Pointer text.
- **Pointer Fill** (`{colors.pointer-fill}`): Pointer fill.
- **Pointer Hover Ink** (`{colors.pointer-hover-ink}`): Pointer hover text.
- **Pointer Hover Fill** (`{colors.pointer-hover-fill}`): Pointer hover fill.
- **Feature Mobile Ink** (`{colors.feature-mobile-ink}`): Feature mobile text.
- **Detail Mobile Ink** (`{colors.detail-mobile-ink}`): Detail mobile text.
- **Feature Base** (`{colors.feature-base}`): Example backdrop for the feature text.
- **Nav Base** (`{colors.nav-base}`): Example backdrop for navigation.
- **Action Base** (`{colors.action-base}`): Example backdrop for the action.
- **Detail Base** (`{colors.detail-base}`): Example backdrop for supporting text.
- **Feature Label** (`{colors.feature-label}`): Supporting text over the feature.

A transparent control inherits its surrounding surface. Example backdrops pair colors for legibility when campaign imagery is absent. The surface and divider roles describe the example composition.

## Typography

### Font Family

Inter Tight. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | Inter Tight | 126.732px | 600 | 126.732px | normal |
| navigation | Inter Tight | 14px | 500 | 28px | normal |
| action | Inter Tight | 14px | 500 | 42px | normal |
| detail | Inter Tight | 14px | 400 | 28px | normal |
| field | Inter Tight | 13.3px | 400 | normal | normal |
| section | Inter Tight | 41.8873px | 600 | 46.0761px | normal |
| item | Inter Tight | 20.6479px | 600 | 28px | normal |
| copy | Inter Tight | 15px | 300 | 28px | normal |
| link | Inter Tight | 14px | 400 | 28px | normal |
| control | Inter Tight | 14px | 400 | normal | normal |
| caption | Inter Tight | 14px | 500 | 28px | normal |
| footer | Inter Tight | 14px | 300 | 28px | normal |
| pointer | Inter Tight | 14px | 500 | 42px | normal |
| pointer-hover | Inter Tight | 14px | 500 | 42px | normal |
| feature-mobile | Inter Tight | 42px | 600 | 42px | normal |
| detail-mobile | Inter Tight | 14px | 400 | 28px | normal |

## Layout

The desktop feature occupies 1336 × 253 CSS pixels. Its text uses 126.732px type with 126.732px leading. The navigation example uses 14px text and 0px padding. The action occupies 80 × 42 CSS pixels including its 0px 20px padding.

### Spacing

Padding and gaps include 4px, 8px, 9px, 9.66197px, 10px, 12px, 15.6px, 20px, 24px, 28.8px, 30px, 32px, 38px, 43.2px, 57.6px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, navigation, detail, field, section, item, copy, link, control, caption, footer, feature-mobile, detail-mobile |
| 4px | Additional page element |
| 8px | action, pointer, pointer-hover |
| 14px | Additional page element |

## Components

### Featured work and nominations

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 1336 × 253 | 0px | 0px | 0px |
| navigation | a | 57 × 54 | 0px | 0px | 0px |
| action | a | 80 × 42 | 0px 20px | 8px | 0px |
| detail | h2 | 1336 × 29 | 0px | 0px | 0px |
| field | input | 448 × 42 | 0px 0px 0px 38px | 0px | 0px |
| section | h2 | 492 × 46 | 0px | 0px | 0px |
| item | h3 | 74 × 28 | 0px | 0px | 0px |
| copy | p | 492 × 28 | 0px | 0px | 0px |
| link | a | 30 × 16 | 0px | 0px | 0px |
| control | button | 14 × 42 | 0px | 0px | 0px |
| caption | span | 60 × 54 | 0px | 0px | 0px |
| footer | footer | 1440 × 407 | 0px | 0px | 0px |
| pointer | a | 80 × 42 | 0px 20px | 8px | 0px |
| pointer-hover | a | 80 × 42 | 0px 20px | 8px | 0px |
| feature-mobile | h1 | 358 × 84 | 0px | 0px | 0px |
| detail-mobile | h2 | 358 × 29 | 0px | 0px | 0px |

### Pointer states

On the desktop “Directory” link, opacity changes from `1` to `0.7`.

Compare `pointer` with `pointer-hover` for the a element.

## Do's and Don'ts

- Preserve the contrast between the 126.732px feature and the 14px detail.
- Keep the action’s 8px radius and its 500 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 126.732px | 42px | 1336 → 358 |
| detail | 14px | 14px | 1336 → 358 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the Inter Tight navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to featured work and nominations in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
