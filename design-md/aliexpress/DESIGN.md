---
version: '1'
name: AliExpress
description: AliExpress uses a dense Arabic storefront with high-contrast search controls and bold offer headings.
colors:
  primary: '#191919'
  on-primary: '#ffffff'
  canvas: '#f2f2f2'
  ink: '#222222'
  text-secondary: '#3a3e4a'
  surface: '#ffffff'
  line: '#0000001a'
  feature-ink: '#222222'
  navigation-ink: '#611d00'
  detail-ink: '#222222'
  field-ink: '#000000'
  field-fill: '#ffffff'
  section-ink: '#191919'
  item-ink: '#000000'
  link-ink: '#3a3e4a'
  caption-ink: '#191919'
  footer-ink: '#222222'
  navigation-mobile-ink: '#611d00'
  feature-base: '#ffffff'
  nav-base: '#f5f5f5'
  action-base: '#191919'
  detail-base: '#ffffff'
  feature-label: '#000000'
typography:
  feature:
    fontFamily: TT Norms Pro
    fontSize: 32px
    fontWeight: 700
  navigation:
    fontFamily: TT Norms Pro
    fontSize: 14px
    fontWeight: 400
  action:
    fontFamily: TT Norms Pro
    fontSize: 14px
    fontWeight: 400
  detail:
    fontFamily: TT Norms Pro
    fontSize: 14px
    fontWeight: 400
  field:
    fontFamily: TT Norms Pro
    fontSize: 14px
    fontWeight: 400
  section:
    fontFamily: TT Norms Pro
    fontSize: 32px
    fontWeight: 700
    lineHeight: 32px
  item:
    fontFamily: TT Norms Pro
    fontSize: 24px
    fontWeight: 700
    lineHeight: 31px
  link:
    fontFamily: TT Norms Pro
    fontSize: 14px
    fontWeight: 400
  caption:
    fontFamily: TT Norms Pro
    fontSize: 12px
    fontWeight: 400
    lineHeight: 12px
  footer:
    fontFamily: TT Norms Pro
    fontSize: 14px
    fontWeight: 400
  navigation-mobile:
    fontFamily: TT Norms Pro
    fontSize: 14px
    fontWeight: 400
rounded:
  radius-0: 0px
  radius-20: 20px
  radius-16: 16px
  radius-30: 30px
spacing:
  space-1: 2px
  space-2: 4px
  space-3: 6px
  space-4: 8px
  space-5: 10px
  space-6: 12px
  space-7: 14px
  space-8: 16px
  space-9: 24px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-0}'
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-20}'
    height: 32px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    rounded: '{rounded.radius-0}'
  field:
    typography: '{typography.field}'
    textColor: '{colors.field-ink}'
    backgroundColor: '{colors.field-fill}'
    rounded: '{rounded.radius-0}'
    padding: 0px 14px 0px 10px
    height: 34px
  section:
    typography: '{typography.section}'
    textColor: '{colors.section-ink}'
    rounded: '{rounded.radius-0}'
  item:
    typography: '{typography.item}'
    textColor: '{colors.item-ink}'
    rounded: '{rounded.radius-0}'
  link:
    typography: '{typography.link}'
    textColor: '{colors.link-ink}'
    rounded: '{rounded.radius-0}'
    height: 40px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  footer:
    typography: '{typography.footer}'
    textColor: '{colors.footer-ink}'
    rounded: '{rounded.radius-0}'
  navigation-mobile:
    typography: '{typography.navigation-mobile}'
    textColor: '{colors.navigation-mobile-ink}'
    rounded: '{rounded.radius-0}'
---

## Overview

AliExpress uses a dense Arabic storefront with high-contrast search controls and bold offer headings.

This guide covers the Arabic storefront and product discovery. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Field Fill** (`{colors.field-fill}`): Field fill.
- **Section Ink** (`{colors.section-ink}`): Section text.
- **Item Ink** (`{colors.item-ink}`): Item text.
- **Link Ink** (`{colors.link-ink}`): Link text.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
- **Footer Ink** (`{colors.footer-ink}`): Footer text.
- **Navigation Mobile Ink** (`{colors.navigation-mobile-ink}`): Navigation mobile text.
- **Feature Base** (`{colors.feature-base}`): Example backdrop for the feature text.
- **Nav Base** (`{colors.nav-base}`): Example backdrop for navigation.
- **Action Base** (`{colors.action-base}`): Example backdrop for the action.
- **Detail Base** (`{colors.detail-base}`): Example backdrop for supporting text.
- **Feature Label** (`{colors.feature-label}`): Supporting text over the feature.

A transparent control inherits its surrounding surface. Example backdrops pair colors for legibility when campaign imagery is absent. The surface and divider roles describe the example composition.

## Typography

### Font Family

TT Norms Pro. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | TT Norms Pro | 32px | 700 | normal | normal |
| navigation | TT Norms Pro | 14px | 400 | normal | normal |
| action | TT Norms Pro | 14px | 400 | normal | normal |
| detail | TT Norms Pro | 14px | 400 | normal | normal |
| field | TT Norms Pro | 14px | 400 | normal | normal |
| section | TT Norms Pro | 32px | 700 | 32px | normal |
| item | TT Norms Pro | 24px | 700 | 31px | normal |
| link | TT Norms Pro | 14px | 400 | normal | normal |
| caption | TT Norms Pro | 12px | 400 | 12px | normal |
| footer | TT Norms Pro | 14px | 400 | normal | normal |
| navigation-mobile | TT Norms Pro | 14px | 400 | normal | normal |

## Layout

The desktop feature occupies 1264 × 41 CSS pixels. Its text uses 32px type with normal leading. The navigation example uses 14px text and 0px padding. The action occupies 52 × 32 CSS pixels including its 0px padding.

### Spacing

Padding and gaps include 2px, 4px, 6px, 8px, 10px, 12px, 14px, 16px, 24px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, navigation, detail, field, section, item, link, caption, footer, navigation-mobile |
| 16px | Additional page element |
| 20px | action |
| 30px | Additional page element |

## Components

### The Arabic storefront and product discovery

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h2 | 1264 × 41 | 0px | 0px | 0px |
| navigation | p | 55 × 19 | 0px | 0px | 0px |
| action | input | 52 × 32 | 0px | 20px | 0px |
| detail | a | 614 × 445 | 0px | 0px | 0px |
| field | input | 458 × 34 | 0px 14px 0px 10px | 0px | 0px |
| section | h2 | 156 × 32 | 0px | 0px | 0px |
| item | h3 | 130 × 31 | 0px | 0px | 0px |
| link | a | 156 × 40 | 0px | 0px | 0px |
| caption | span | 44 × 12 | 0px | 0px | 0px |
| footer | footer | 1440 × 289 | 0px | 0px | 0px |
| navigation-mobile | p | 55 × 19 | 0px | 0px | 0px |

### Pointer states

On the desktop “كل الأصناف” link, background-color changes from `rgba(0, 0, 0, 0)` to `rgb(245, 245, 245)`.

## Do's and Don'ts

- Preserve the contrast between the 32px feature and the 14px detail.
- Keep the action’s 20px radius and its 400 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| navigation | 14px | 14px | 55 → 55 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the TT Norms Pro navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to the Arabic storefront and product discovery in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
