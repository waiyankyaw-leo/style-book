---
version: '1'
name: Hermès
description: Hermès sets collection titles in a serif face on warm ivory. Small uppercase links keep attention on product
  features.
colors:
  primary: '#000000'
  on-primary: '#ffffff'
  canvas: '#fcf7f1'
  ink: '#000000'
  text-secondary: '#000000'
  surface: '#ffffff'
  line: '#f6f1eb'
  feature-ink: '#000000'
  header-rule: '#696969'
  navigation-ink: '#ffffff'
  detail-ink: '#ffffff'
  field-ink: '#ffffff'
  section-ink: '#000000'
  item-ink: '#000000'
  copy-ink: '#000000'
  link-ink: '#000000'
  control-ink: '#000000'
  caption-ink: '#ffffff'
  feature-mobile-ink: '#000000'
  action-mobile-ink: '#ffffff'
  detail-mobile-ink: '#ffffff'
  feature-base: '#fcf7f1'
  nav-base: '#000000'
  action-base: '#000000'
  detail-base: '#000000'
  feature-label: '#000000'
typography:
  feature:
    fontFamily: EBGaramond
    fontSize: 34px
    fontWeight: 440
  navigation:
    fontFamily: Manrope
    fontSize: 10px
    fontWeight: 700
    lineHeight: 14px
    letterSpacing: 1px
  action:
    fontFamily: Overpass Mono
    fontSize: 11px
    fontWeight: 400
    lineHeight: 16px
  detail:
    fontFamily: EBGaramond
    fontSize: 20px
    fontWeight: 400
  field:
    fontFamily: Manrope
    fontSize: 12px
    fontWeight: 400
  section:
    fontFamily: EBGaramond
    fontSize: 30px
    fontWeight: 400
  item:
    fontFamily: Overpass Mono
    fontSize: 16px
    fontWeight: 300
    lineHeight: 24px
  copy:
    fontFamily: Manrope
    fontSize: 11px
    fontWeight: 400
    lineHeight: 18px
  link:
    fontFamily: Manrope
    fontSize: 12px
    fontWeight: 400
    lineHeight: 13.8px
  control:
    fontFamily: Manrope
    fontSize: 12px
    fontWeight: 400
    lineHeight: 13.8px
  caption:
    fontFamily: Manrope
    fontSize: 10px
    fontWeight: 700
    lineHeight: 14px
    letterSpacing: 1px
  feature-mobile:
    fontFamily: EBGaramond
    fontSize: 34px
    fontWeight: 440
  action-mobile:
    fontFamily: Overpass Mono
    fontSize: 11px
    fontWeight: 400
    lineHeight: 16px
  detail-mobile:
    fontFamily: EBGaramond
    fontSize: 20px
    fontWeight: 400
rounded:
  radius-0: 0px
  radius-2: 2px
spacing:
  space-1: 4px
  space-2: 8px
  space-3: 12px
  space-4: 16px
  space-5: 32px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  header-open:
    backgroundColor: '{colors.surface}'
    textColor: '{colors.ink}'
  nav-link-hover:
    typography: '{typography.navigation}'
    textColor: '{colors.ink}'
    padding: 0px 12px
    height: 46px
  nav-link-rule:
    backgroundColor: '{colors.header-rule}'
    height: 1px
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 12px
    height: 46px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    rounded: '{rounded.radius-0}'
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    rounded: '{rounded.radius-0}'
  field-open:
    textColor: '{colors.ink}'
    typography: '{typography.field}'
    width: 129px
    height: 18px
  field:
    width: 129px
    height: 18px
    typography: '{typography.field}'
    textColor: '{colors.field-ink}'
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
    height: 48px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-0}'
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    rounded: '{rounded.radius-0}'
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
---

## Overview

Hermès sets collection titles in a serif face on warm ivory. Small uppercase links keep attention on product features.

This guide covers collection features and shopping links. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Header Rule** (`{colors.header-rule}`) — Underline beneath the hovered desktop category.
- **Navigation Ink** (`{colors.navigation-ink}`): Navigation text.
- **Detail Ink** (`{colors.detail-ink}`): Detail text.
- **Field Ink** (`{colors.field-ink}`): Field text.
- **Section Ink** (`{colors.section-ink}`): Section text.
- **Item Ink** (`{colors.item-ink}`): Item text.
- **Copy Ink** (`{colors.copy-ink}`): Copy text.
- **Link Ink** (`{colors.link-ink}`): Link text.
- **Control Ink** (`{colors.control-ink}`): Control text.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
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

EBGaramond, Manrope, Overpass Mono. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | EBGaramond | 34px | 440 | normal | normal |
| navigation | Manrope | 10px | 700 | 14px | 1px |
| action | Overpass Mono | 11px | 400 | 16px | normal |
| detail | EBGaramond | 20px | 400 | normal | normal |
| field | Manrope | 12px | 400 | normal | normal |
| section | EBGaramond | 30px | 400 | normal | normal |
| item | Overpass Mono | 16px | 300 | 24px | normal |
| copy | Manrope | 11px | 400 | 18px | normal |
| link | Manrope | 12px | 400 | 13.8px | normal |
| control | Manrope | 12px | 400 | 13.8px | normal |
| caption | Manrope | 10px | 700 | 14px | 1px |
| feature-mobile | EBGaramond | 34px | 440 | normal | normal |
| action-mobile | Overpass Mono | 11px | 400 | 16px | normal |
| detail-mobile | EBGaramond | 20px | 400 | normal | normal |

## Layout

The desktop feature occupies 629 × 44 CSS pixels. Its text uses 34px type with normal leading. The navigation example uses 10px text and 0px 12px padding. The action occupies 163 × 17 CSS pixels including its 0px padding.

### Spacing

Padding and gaps include 4px, 8px, 12px, 16px, 32px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, navigation, action, detail, field, section, item, copy, link, control, caption, feature-mobile, action-mobile, detail-mobile |
| 2px | Additional page element |

## Components

### Collection features and shopping links

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h2 | 629 × 44 | 0px | 0px | 0px |
| navigation | button | 68 × 46 | 0px 12px | 0px | 0px |
| action | a | 163 × 17 | 0px | 0px | 0px |
| detail | p | 629 × 52 | 0px | 0px | 0px |
| field | input | 129 × 18 | 0px | 0px | 0px |
| section | h2 | 62 × 39 | 0px | 0px | 0px |
| item | h3 | 108 × 24 | 0px | 0px | 0px |
| copy | p | 222 × 36 | 0px | 0px | 0px |
| link | a | 84 × 48 | 0px | 0px | 0px |
| control | button | 20 × 23 | 0px | 0px | 0px |
| caption | span | 44 × 14 | 0px | 0px | 0px |
| feature-mobile | h2 | 290 × 88 | 0px | 0px | 0px |
| action-mobile | a | 163 × 17 | 0px | 0px | 0px |
| detail-mobile | p | 360 × 52 | 0px | 0px | 0px |

### Pointer states

On the desktop homepage, the header sits over video. Category labels, the search icon, placeholder and search rule appear white. The search field is transparent with a 1px bottom border in the current text color. The zero in the table refers to its top edge.

Hovering a category turns the header white and the category labels and search field black. A single gray line grows from zero to the full width of the hovered button, including its padding. It is 1px tall and sits 1px below the button. The transition takes 300ms with ease-in-out timing. The compact scrolled header keeps the category row and moves the search row out of view.

## Do's and Don'ts

- Preserve the contrast between the 34px feature and the 20px detail.
- Keep the action’s 0px radius and its 400 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 34px | 34px | 629 → 290 |
| action | 11px | 11px | 163 → 163 |
| detail | 20px | 20px | 629 → 360 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the Manrope navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to collection features and shopping links in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and other motion timing are outside this guide. The sample layout is illustrative.
