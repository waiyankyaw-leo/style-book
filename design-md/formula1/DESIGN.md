---
version: '1'
name: Formula 1
description: Formula 1 uses its distinctive display lettering for racing coverage. A red subscription control sits alongside
  dark account actions.
colors:
  primary: '#e10600'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#1c1c25'
  text-secondary: '#000000'
  surface: '#ffd100'
  line: '#000000'
  feature-ink: '#ffffff'
  navigation-ink: '#ffffff'
  detail-ink: '#ffffff'
  section-ink: '#ffffff'
  item-ink: '#1c1c25'
  copy-ink: '#1c1c25'
  link-ink: '#1c1c25'
  control-ink: '#000000'
  caption-ink: '#1c1c25'
  feature-mobile-ink: '#ffffff'
  detail-mobile-ink: '#ffffff'
  feature-base: '#000000'
  nav-base: '#15151e'
  action-base: '#e10600'
  detail-base: '#000000'
  feature-label: '#ffffff'
typography:
  feature:
    fontFamily: Formula1
    fontSize: 24px
    fontWeight: 400
    lineHeight: 28px
  navigation:
    fontFamily: Formula1
    fontSize: 16px
    fontWeight: 400
    lineHeight: 16px
  action:
    fontFamily: Titillium Web
    fontSize: 14px
    fontWeight: 700
    lineHeight: 16px
  detail:
    fontFamily: Titillium Web
    fontSize: 16px
    fontWeight: 600
    lineHeight: 20px
  section:
    fontFamily: Formula1
    fontSize: 32px
    fontWeight: 900
    lineHeight: 38px
  item:
    fontFamily: Formula1
    fontSize: 32px
    fontWeight: 900
    lineHeight: 38px
  copy:
    fontFamily: Titillium Web
    fontSize: 14px
    fontWeight: 600
    lineHeight: 16px
  link:
    fontFamily: Titillium Web
    fontSize: 16px
    fontWeight: 400
    lineHeight: 16px
  control:
    fontFamily: Titillium Web
    fontSize: 14px
    fontWeight: 700
    lineHeight: 16px
  caption:
    fontFamily: Titillium Web
    fontSize: 16px
    fontWeight: 400
    lineHeight: 16px
  feature-mobile:
    fontFamily: Formula1
    fontSize: 16px
    fontWeight: 400
    lineHeight: 22px
  detail-mobile:
    fontFamily: Titillium Web
    fontSize: 14px
    fontWeight: 600
    lineHeight: 16px
rounded:
  radius-0: 0px
  radius-1000: 1000px
  radius-8: 8px
  radius-2: 2px
  radius-4: 4px
spacing:
  space-1: 1px
  space-2: 2px
  space-3: 4px
  space-4: 6px
  space-5: 8px
  space-6: 10px
  space-7: 12px
  space-8: 16px
  space-9: 32px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
    height: 56px
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-0}'
    height: 54px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-1000}'
    padding: 6px 16px
    height: 28px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    rounded: '{rounded.radius-0}'
    height: 60px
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
    height: 29px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-1000}'
    padding: 8px 16px
    height: 32px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
    height: 66px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
    height: 48px
---

## Overview

Formula 1 uses its distinctive display lettering for racing coverage. A red subscription control sits alongside dark account actions.

This guide covers race reports and subscriptions. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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

Formula1, Titillium Web. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | Formula1 | 24px | 400 | 28px | normal |
| navigation | Formula1 | 16px | 400 | 16px | normal |
| action | Titillium Web | 14px | 700 | 16px | normal |
| detail | Titillium Web | 16px | 600 | 20px | normal |
| section | Formula1 | 32px | 900 | 38px | normal |
| item | Formula1 | 32px | 900 | 38px | normal |
| copy | Titillium Web | 14px | 600 | 16px | normal |
| link | Titillium Web | 16px | 400 | 16px | normal |
| control | Titillium Web | 14px | 700 | 16px | normal |
| caption | Titillium Web | 16px | 400 | 16px | normal |
| feature-mobile | Formula1 | 16px | 400 | 22px | normal |
| detail-mobile | Titillium Web | 14px | 600 | 16px | normal |

## Layout

The desktop feature occupies 610 × 56 CSS pixels. Its text uses 24px type with 28px leading. The navigation example uses 16px text and 0px padding. The action occupies 91 × 28 CSS pixels including its 6px 16px padding.

### Spacing

Padding and gaps include 1px, 2px, 4px, 6px, 8px, 10px, 12px, 16px, 32px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, navigation, detail, section, item, copy, link, caption, feature-mobile, detail-mobile |
| 2px | Additional page element |
| 4px | Additional page element |
| 8px | Additional page element |
| 1000px | action, control |

## Components

### Race reports and subscriptions

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | a | 610 × 56 | 0px | 0px | 0px |
| navigation | a | 84 × 54 | 0px | 0px | 0px |
| action | a | 91 × 28 | 6px 16px | 1000px | 0px |
| detail | a | 181 × 60 | 0px | 0px | 0px |
| section | h2 | 248 × 38 | 0px | 0px | 0px |
| item | h3 | 322 × 76 | 0px | 0px | 0px |
| copy | p | 89 × 16 | 0px | 0px | 0px |
| link | a | 101 × 29 | 0px | 0px | 0px |
| control | button | 120 × 32 | 8px 16px | 1000px | 0px |
| caption | span | 120 × 32 | 0px | 0px | 0px |
| feature-mobile | a | 295 × 66 | 0px | 0px | 0px |
| detail-mobile | a | 160 × 48 | 0px | 0px | 0px |

### Pointer states

Schedule has a transparent 2px bottom border that turns white on hover without shifting the label.

## Do's and Don'ts

- Preserve the contrast between the 24px feature and the 16px detail.
- Keep the action’s 1000px radius and its 700 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 24px | 16px | 610 → 295 |
| detail | 16px | 14px | 181 → 160 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the Formula1 navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to race reports and subscriptions in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and other motion timing are outside this guide. The sample layout is illustrative.
