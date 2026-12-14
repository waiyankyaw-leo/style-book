---
version: '1'
name: PlayStation
description: PlayStation uses light SST lettering over feature imagery. The store navigation switches to dark text on white.
colors:
  primary: '#000000'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#000000'
  text-secondary: '#1f1f1f'
  surface: '#ffffff'
  line: '#1f1f1f'
  feature-ink: '#ffffff'
  navigation-ink: '#1f1f1f'
  detail-ink: '#ffffff'
  section-ink: '#000000'
  item-ink: '#ffffff'
  copy-ink: '#ffffff'
  link-ink: '#000000'
  control-ink: '#000000'
  caption-ink: '#000000'
  footer-ink: '#ffffff'
  feature-mobile-ink: '#ffffff'
  action-mobile-ink: '#ffffff'
  detail-mobile-ink: '#ffffff'
  feature-base: '#000000'
  nav-base: '#ffffff'
  action-base: '#000000'
  detail-base: '#000000'
  feature-label: '#ffffff'
typography:
  feature:
    fontFamily: SST
    fontSize: 39px
    fontWeight: 300
    lineHeight: 48.8px
    letterSpacing: -0.2px
  navigation:
    fontFamily: SST
    fontSize: 13px
    fontWeight: 500
    lineHeight: 21px
    letterSpacing: -0.2px
  action:
    fontFamily: SST
    fontSize: 16px
    fontWeight: 400
    letterSpacing: -0.2px
  detail:
    fontFamily: SST
    fontSize: 20px
    fontWeight: 400
    lineHeight: 30px
    letterSpacing: -0.2px
  section:
    fontFamily: SST
    fontSize: 39px
    fontWeight: 300
    lineHeight: 48.8px
    letterSpacing: -0.2px
  item:
    fontFamily: SST
    fontSize: 16px
    fontWeight: 400
    letterSpacing: -0.2px
  copy:
    fontFamily: SST
    fontSize: 31px
    fontWeight: 300
    lineHeight: 38.75px
    letterSpacing: -0.2px
  link:
    fontFamily: SST
    fontSize: 16px
    fontWeight: 500
    letterSpacing: -0.2px
  control:
    fontFamily: SST
    fontSize: 16px
    fontWeight: 500
    letterSpacing: -0.2px
  caption:
    fontFamily: SST
    fontSize: 16px
    fontWeight: 400
    letterSpacing: -0.2px
  footer:
    fontFamily: SST
    fontSize: 16px
    fontWeight: 400
    letterSpacing: -0.2px
  feature-mobile:
    fontFamily: SST
    fontSize: 24px
    fontWeight: 300
    lineHeight: 30px
    letterSpacing: -0.2px
  action-mobile:
    fontFamily: SST
    fontSize: 14px
    fontWeight: 400
    letterSpacing: -0.2px
  detail-mobile:
    fontFamily: SST
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
    letterSpacing: -0.2px
rounded:
  radius-0: 0px
  radius-10000: 10000px
  radius-16: 16px
  radius-8: 8px
  radius-32: 32px
  radius-4: 4px
  radius-2: 2px
spacing:
  space-1: 2px
  space-2: 4px
  space-3: 5px
  space-4: 8px
  space-5: 12px
  space-6: 16px
  space-7: 20px
  space-8: 24px
  space-9: 32px
  space-10: 36px
  space-11: 40px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 20px 0px 5px
    height: 64px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    rounded: '{rounded.radius-10000}'
    height: 38px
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
    height: 50px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-0}'
    height: 59px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  footer:
    typography: '{typography.footer}'
    textColor: '{colors.footer-ink}'
    rounded: '{rounded.radius-0}'
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    rounded: '{rounded.radius-10000}'
    height: 32px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
---

## Overview

PlayStation uses light SST lettering over feature imagery. The store navigation switches to dark text on white.

This guide covers game launches and editorial features. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

## Colors

### Surfaces and labels

- **Primary** (`{colors.primary}`): Example background for the transparent action.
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
- **Footer Ink** (`{colors.footer-ink}`): Footer text.
- **Feature Mobile Ink** (`{colors.feature-mobile-ink}`): Feature mobile text.
- **Action Mobile Ink** (`{colors.action-mobile-ink}`): Action mobile text.
- **Detail Mobile Ink** (`{colors.detail-mobile-ink}`): Detail mobile text.
- **Feature Base** (`{colors.feature-base}`): Example backdrop for the feature text.
- **Nav Base** (`{colors.nav-base}`): Example backdrop for navigation.
- **Action Base** (`{colors.action-base}`): Example backdrop for the action.
- **Detail Base** (`{colors.detail-base}`): Example backdrop for supporting text.
- **Feature Label** (`{colors.feature-label}`): Supporting text over the feature.

A transparent control inherits its surrounding surface. Example backdrops pair colors for legibility when campaign imagery is absent. The surface and divider roles describe the example composition.

## Typography

### Font Family

SST. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | SST | 39px | 300 | 48.8px | -0.2px |
| navigation | SST | 13px | 500 | 21px | -0.2px |
| action | SST | 16px | 400 | normal | -0.2px |
| detail | SST | 20px | 400 | 30px | -0.2px |
| section | SST | 39px | 300 | 48.8px | -0.2px |
| item | SST | 16px | 400 | normal | -0.2px |
| copy | SST | 31px | 300 | 38.75px | -0.2px |
| link | SST | 16px | 500 | normal | -0.2px |
| control | SST | 16px | 500 | normal | -0.2px |
| caption | SST | 16px | 400 | normal | -0.2px |
| footer | SST | 16px | 400 | normal | -0.2px |
| feature-mobile | SST | 24px | 300 | 30px | -0.2px |
| action-mobile | SST | 14px | 400 | normal | -0.2px |
| detail-mobile | SST | 14px | 400 | 21px | -0.2px |

## Layout

The desktop feature occupies 578 × 49 CSS pixels. Its text uses 39px type with 48.8px leading. The navigation example uses 13px text and 0px 20px 0px 5px padding. The action occupies 156 × 38 CSS pixels including its 0px padding.

### Spacing

Padding and gaps include 2px, 4px, 5px, 8px, 12px, 16px, 20px, 24px, 32px, 36px, 40px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, navigation, detail, section, item, copy, link, control, caption, footer, feature-mobile, detail-mobile |
| 2px | Additional page element |
| 4px | Additional page element |
| 8px | Additional page element |
| 16px | Additional page element |
| 32px | Additional page element |
| 10000px | action, action-mobile |

## Components

### Game launches and editorial features

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 578 × 49 | 0px | 0px | 0px |
| navigation | button | 56 × 64 | 0px 20px 0px 5px | 0px | 0px |
| action | a | 156 × 38 | 0px | 10000px | 0px |
| detail | p | 578 × 60 | 0px | 0px | 0px |
| section | h2 | 740 × 83 | 0px | 0px | 0px |
| item | h3 | 200 × 20 | 0px | 0px | 0px |
| copy | p | 576 × 39 | 0px | 0px | 0px |
| link | a | 50 × 50 | 0px | 0px | 0px |
| control | button | 21 × 59 | 0px | 0px | 0px |
| caption | span | 34 × 59 | 0px | 0px | 0px |
| footer | footer | 576 × 137 | 0px | 0px | 0px |
| feature-mobile | h1 | 334 × 30 | 0px | 0px | 0px |
| action-mobile | a | 134 × 32 | 0px | 10000px | 0px |
| detail-mobile | p | 334 × 42 | 0px | 0px | 0px |

### Pointer states

On the desktop “Store” link, color changes from `rgb(31, 31, 31)` to `rgb(0, 112, 209)`.

## Do's and Don'ts

- Preserve the contrast between the 39px feature and the 20px detail.
- Keep the action’s 10000px radius and its 400 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 39px | 24px | 578 → 334 |
| action | 16px | 14px | 156 → 134 |
| detail | 20px | 14px | 578 → 334 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the SST navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to game launches and editorial features in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
