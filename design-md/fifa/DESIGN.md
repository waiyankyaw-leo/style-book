---
version: '1'
name: FIFA
description: FIFA pairs a navy tournament surface with bright blue match actions. Team names and scores sit above smaller
  fixture details.
colors:
  primary: '#0a84ff'
  on-primary: '#ffffff'
  canvas: '#020f2a'
  ink: '#ffffff'
  text-secondary: '#ffffff'
  surface: '#03122b'
  line: '#326295'
  feature-ink: '#ffffff'
  navigation-ink: '#ffffff'
  detail-ink: '#ffffff'
  item-ink: '#ffffff'
  copy-ink: '#ffffff'
  link-ink: '#ffffffbf'
  control-ink: '#ffffff'
  caption-ink: '#ffffff'
  feature-mobile-ink: '#ffffff'
  detail-mobile-ink: '#ffffff'
  feature-base: '#020f2a'
  nav-base: '#045694'
  action-base: '#0a84ff'
  detail-base: '#020f2a'
  feature-label: '#ffffff'
typography:
  feature:
    fontFamily: FIFASans Regular
    fontSize: 30px
    fontWeight: 400
    lineHeight: 45px
  navigation:
    fontFamily: FIFASans Regular
    fontSize: 16px
    fontWeight: 400
    lineHeight: 16px
  action:
    fontFamily: FIFASans Medium
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  detail:
    fontFamily: FIFASans Regular
    fontSize: 16px
    fontWeight: 400
    lineHeight: 25.6px
  item:
    fontFamily: FIFASans Regular
    fontSize: 32px
    fontWeight: 400
    lineHeight: 40px
  copy:
    fontFamily: FIFASans Medium
    fontSize: 24px
    fontWeight: 400
    lineHeight: 32px
  link:
    fontFamily: FIFASans Regular
    fontSize: 16px
    fontWeight: 400
    lineHeight: 16px
  control:
    fontFamily: FIFASans Regular
    fontSize: 16px
    fontWeight: 400
    lineHeight: 18.4px
  caption:
    fontFamily: FIFASans Regular
    fontSize: 30px
    fontWeight: 400
    lineHeight: 45px
  feature-mobile:
    fontFamily: FIFASans Regular
    fontSize: 24px
    fontWeight: 400
    lineHeight: 36px
  detail-mobile:
    fontFamily: FIFASans Regular
    fontSize: 14px
    fontWeight: 400
    lineHeight: 22.4px
rounded:
  radius-0: 0px
  radius-4: 4px
  radius-48: 48px
  radius-5: 5px
  radius-100: 100px
  radius-2: 2px
spacing:
  space-1: 4px
  space-2: 8px
  space-3: 10px
  space-4: 12px
  space-5: 16px
  space-6: 20px
  space-7: 24px
  space-8: 32px
  space-9: 40px
  space-10: 48px
  space-11: 64px
  space-12: 80px
  space-13: 87.5px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-4}'
    padding: 0px 16px
    height: 41px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-48}'
    padding: 0px 24px
    height: 48px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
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
    rounded: '{rounded.radius-5}'
    height: 54px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-4}'
    padding: 4px 4px 4px 8px
    height: 36px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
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

FIFA pairs a navy tournament surface with bright blue match actions. Team names and scores sit above smaller fixture details.

This guide covers match coverage and news. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Item Ink** (`{colors.item-ink}`): Item text.
- **Copy Ink** (`{colors.copy-ink}`): Copy text.
- **Link Ink** (`{colors.link-ink}`): Link text.
- **Control Ink** (`{colors.control-ink}`): Control text.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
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

FIFASans Regular, FIFASans Medium. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | FIFASans Regular | 30px | 400 | 45px | normal |
| navigation | FIFASans Regular | 16px | 400 | 16px | normal |
| action | FIFASans Medium | 16px | 400 | 24px | normal |
| detail | FIFASans Regular | 16px | 400 | 25.6px | normal |
| item | FIFASans Regular | 32px | 400 | 40px | normal |
| copy | FIFASans Medium | 24px | 400 | 32px | normal |
| link | FIFASans Regular | 16px | 400 | 16px | normal |
| control | FIFASans Regular | 16px | 400 | 18.4px | normal |
| caption | FIFASans Regular | 30px | 400 | 45px | normal |
| feature-mobile | FIFASans Regular | 24px | 400 | 36px | normal |
| detail-mobile | FIFASans Regular | 14px | 400 | 22.4px | normal |

## Layout

The desktop feature occupies 528 × 45 CSS pixels. Its text uses 30px type with 45px leading. The navigation example uses 16px text and 0px 16px padding. The action occupies 155 × 48 CSS pixels including its 0px 24px padding.

### Spacing

Padding and gaps include 4px, 8px, 10px, 12px, 16px, 20px, 24px, 32px, 40px, 48px, 64px, 80px, 87.5px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, detail, item, copy, caption, feature-mobile, detail-mobile |
| 2px | Additional page element |
| 4px | navigation, control |
| 5px | link |
| 48px | action |
| 100px | Additional page element |

## Components

### Match coverage and news

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 528 × 45 | 0px | 0px | 0px |
| navigation | a | 73 × 41 | 0px 16px | 4px | 0px |
| action | a | 155 × 48 | 0px 24px | 48px | 0px |
| detail | span | 370 × 51 | 0px | 0px | 0px |
| item | h3 | 537 × 96 | 0px | 0px | 0px |
| copy | p | 435 × 32 | 0px | 0px | 0px |
| link | a | 167 × 54 | 0px | 5px | 0px |
| control | button | 130 × 36 | 4px 4px 4px 8px | 4px | 2px |
| caption | span | 528 × 45 | 0px | 0px | 0px |
| feature-mobile | h1 | 280 × 72 | 0px | 0px | 0px |
| detail-mobile | span | 280 × 45 | 0px | 0px | 0px |

### Pointer states

News keeps its white label and adds a 10% white fill with 4px corners on hover.

## Do's and Don'ts

- Preserve the contrast between the 30px feature and the 16px detail.
- Keep the action’s 48px radius and its 400 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 30px | 24px | 528 → 280 |
| detail | 16px | 14px | 370 → 280 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the FIFASans Regular navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to match coverage and news in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and other motion timing are outside this guide. The sample layout is illustrative.
