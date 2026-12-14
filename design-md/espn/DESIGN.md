---
version: '1'
name: ESPN
description: ESPN uses short league labels above a dense news feed. Broadcast actions and story links share the available
  horizontal space.
colors:
  primary: '#ffffff'
  on-primary: '#101113'
  canvas: '#edeef0'
  ink: '#48494a'
  text-secondary: '#2b2c2d'
  surface: '#ffffff'
  line: '#3772df'
  feature-ink: '#1d1e1f'
  navigation-ink: '#ffffff'
  detail-ink: '#48494a'
  field-ink: '#2b2c2d'
  field-fill: '#ffffff'
  section-ink: '#48494a'
  item-ink: '#48494a'
  copy-ink: '#6c6d6f'
  link-ink: '#ffffff'
  control-ink: '#ffffff'
  control-fill: '#3772df'
  caption-ink: '#ffffff'
  group-ink: '#48494a'
  group-fill: '#000000'
  feature-mobile-ink: '#1d1e1f'
  feature-base: '#ffffff'
  nav-base: '#2b2c2d'
  action-base: '#ffffff'
  detail-base: '#f9f9fb'
  feature-label: '#000000'
typography:
  feature:
    fontFamily: -apple-system
    fontSize: 16px
    fontWeight: 600
    lineHeight: 21px
  navigation:
    fontFamily: BentonSans
    fontSize: 12px
    fontWeight: 500
    lineHeight: 43px
  action:
    fontFamily: -apple-system
    fontSize: 13px
    fontWeight: 600
    lineHeight: 16px
  detail:
    fontFamily: -apple-system
    fontSize: 12px
    fontWeight: 400
  field:
    fontFamily: -apple-system
    fontSize: 14px
    fontWeight: 400
  section:
    fontFamily: -apple-system
    fontSize: 16px
    fontWeight: 400
  item:
    fontFamily: -apple-system
    fontSize: 12px
    fontWeight: 600
  copy:
    fontFamily: -apple-system
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16px
  link:
    fontFamily: -apple-system
    fontSize: 16px
    fontWeight: 400
    lineHeight: 16px
  control:
    fontFamily: -apple-system
    fontSize: 12px
    fontWeight: 600
    lineHeight: 30px
  caption:
    fontFamily: BentonSans
    fontSize: 12px
    fontWeight: 500
    lineHeight: 43px
  group:
    fontFamily: -apple-system
    fontSize: 16px
    fontWeight: 400
  feature-mobile:
    fontFamily: -apple-system
    fontSize: 14px
    fontWeight: 600
    lineHeight: 19px
rounded:
  radius-0: 0px
  radius-100: 100px
  radius-40: 40px
  radius-10: 10px
  radius-9: 9px
spacing:
  space-1: 1px
  space-2: 4px
  space-3: 6px
  space-4: 7px
  space-5: 8px
  space-6: 10px
  space-7: 12px
  space-8: 15px
  space-9: 16px
  space-10: 18px
  space-11: 20px
  space-12: 28px
  space-13: 30px
  space-14: 33px
  space-15: 35px
  space-16: 44px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-0}'
    height: 43px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-100}'
    padding: 0px 16px
    height: 32px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    rounded: '{rounded.radius-0}'
    padding: 8px 12px
    height: 36px
  field:
    typography: '{typography.field}'
    textColor: '{colors.field-ink}'
    backgroundColor: '{colors.field-fill}'
    rounded: '{rounded.radius-0}'
    padding: 0px 12px 0px 35px
    height: 40px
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
    padding: 44px 0px 0px
    height: 44px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    backgroundColor: '{colors.control-fill}'
    rounded: '{rounded.radius-40}'
    padding: 0px 18px
    height: 32px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  group:
    typography: '{typography.group}'
    textColor: '{colors.group-ink}'
    backgroundColor: '{colors.group-fill}'
    rounded: '{rounded.radius-10}'
    padding: 33px 20px 28px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
---

## Overview

ESPN uses short league labels above a dense news feed. Broadcast actions and story links share the available horizontal space.

This guide covers news and broadcast discovery. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

## Colors

### Surfaces and labels

- **Primary** (`{colors.primary}`): Action surface or link accent.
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
- **Field Fill** (`{colors.field-fill}`): Field fill.
- **Section Ink** (`{colors.section-ink}`): Section text.
- **Item Ink** (`{colors.item-ink}`): Item text.
- **Copy Ink** (`{colors.copy-ink}`): Copy text.
- **Link Ink** (`{colors.link-ink}`): Link text.
- **Control Ink** (`{colors.control-ink}`): Control text.
- **Control Fill** (`{colors.control-fill}`): Control fill.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
- **Group Ink** (`{colors.group-ink}`): Group text.
- **Group Fill** (`{colors.group-fill}`): Group fill.
- **Feature Mobile Ink** (`{colors.feature-mobile-ink}`): Feature mobile text.
- **Feature Base** (`{colors.feature-base}`): Example backdrop for the feature text.
- **Nav Base** (`{colors.nav-base}`): Example backdrop for navigation.
- **Action Base** (`{colors.action-base}`): Example backdrop for the action.
- **Detail Base** (`{colors.detail-base}`): Example backdrop for supporting text.
- **Feature Label** (`{colors.feature-label}`): Supporting text over the feature.

A transparent control inherits its surrounding surface. Example backdrops pair colors for legibility when campaign imagery is absent. The surface and divider roles describe the example composition.

## Typography

### Font Family

-apple-system, BentonSans. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | -apple-system | 16px | 600 | 21px | normal |
| navigation | BentonSans | 12px | 500 | 43px | normal |
| action | -apple-system | 13px | 600 | 16px | normal |
| detail | -apple-system | 12px | 400 | normal | normal |
| field | -apple-system | 14px | 400 | normal | normal |
| section | -apple-system | 16px | 400 | normal | normal |
| item | -apple-system | 12px | 600 | normal | normal |
| copy | -apple-system | 12px | 400 | 16px | normal |
| link | -apple-system | 16px | 400 | 16px | normal |
| control | -apple-system | 12px | 600 | 30px | normal |
| caption | BentonSans | 12px | 500 | 43px | normal |
| group | -apple-system | 16px | 400 | normal | normal |
| feature-mobile | -apple-system | 14px | 600 | 19px | normal |

## Layout

The desktop feature occupies 592 × 21 CSS pixels. Its text uses 16px type with 21px leading. The navigation example uses 12px text and 0px padding. The action occupies 180 × 32 CSS pixels including its 0px 16px padding.

### Spacing

Padding and gaps include 1px, 4px, 6px, 7px, 8px, 10px, 12px, 15px, 16px, 18px, 20px, 28px, 30px, 33px, 35px, 44px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

| Level | Treatment | Radius |
|---|---|---|
| control | rgba(21, 22, 23, 0) 0px 0px 0px 0px inset | 40px |

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, navigation, detail, field, section, item, copy, link, caption, feature-mobile |
| 9px | Additional page element |
| 10px | group |
| 40px | control |
| 100px | action |

## Components

### News and broadcast discovery

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h2 | 592 × 21 | 0px | 0px | 0px |
| navigation | a | 23 × 43 | 0px | 0px | 0px |
| action | a | 180 × 32 | 0px 16px | 100px | 0px |
| detail | a | 220 × 36 | 8px 12px | 0px | 0px |
| field | input | 47 × 40 | 0px 12px 0px 35px | 0px | 0px |
| section | h2 | 93 × 44 | 0px | 0px | 0px |
| item | h3 | 246 × 28 | 0px | 0px | 0px |
| copy | p | 276 × 48 | 0px | 0px | 0px |
| link | a | 16 × 44 | 44px 0px 0px | 0px | 0px |
| control | button | 196 × 32 | 0px 18px | 40px | 1px |
| caption | span | 23 × 14 | 0px | 0px | 0px |
| group | article | 220 × 167 | 33px 20px 28px | 10px | 0px |
| feature-mobile | h2 | 322 × 38 | 0px | 0px | 0px |

### Pointer states

Hovering NFL opens its menu and keeps the label white. Adjacent league labels such as NBA fade to #8d8e90.

## Do's and Don'ts

- Preserve the contrast between the 16px feature and the 12px detail.
- Keep the action’s 100px radius and its 600 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 16px | 14px | 592 → 322 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the BentonSans navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to news and broadcast discovery in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and other motion timing are outside this guide. The sample layout is illustrative.
