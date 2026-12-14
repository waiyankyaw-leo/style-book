---
version: '1'
name: Vimeo
description: Vimeo balances a pale header with a dark video feature. Cyan connects the header action to the invitation below.
colors:
  primary: '#17d5ff'
  on-primary: '#141a20'
  canvas: '#fafcfd'
  ink: '#23313b'
  text-secondary: '#0a0e12'
  surface: '#dfe4ea'
  line: '#2a4f823d'
  feature-ink: '#fafcfd'
  navigation-ink: '#0a0e12'
  detail-ink: '#fafcfd'
  field-ink: '#0e1216'
  field-fill: '#fafcfd'
  item-ink: '#0e1216'
  copy-ink: '#4c5864'
  link-ink: '#0a0e12'
  control-ink: '#000000'
  caption-ink: '#4c5864'
  feature-mobile-ink: '#fafcfd'
  navigation-mobile-ink: '#0a0e12'
  detail-mobile-ink: '#fafcfd'
  feature-base: '#000000'
  nav-base: '#fafcfd'
  action-base: '#17d5ff'
  detail-base: '#000000'
  feature-label: '#fafcfd'
typography:
  feature:
    fontFamily: ABCRepro
    fontSize: 48px
    fontWeight: 500
    lineHeight: 57.6px
    letterSpacing: -2.4px
  navigation:
    fontFamily: ABCRepro
    fontSize: 16px
    fontWeight: 400
  action:
    fontFamily: ABCRepro
    fontSize: 16px
    fontWeight: 400
  detail:
    fontFamily: ABCRepro
    fontSize: 16px
    fontWeight: 400
    lineHeight: 22.4px
    letterSpacing: -0.48px
  field:
    fontFamily: ABCRepro
    fontSize: 14px
    fontWeight: 400
    lineHeight: 19.6px
    letterSpacing: -0.42px
  item:
    fontFamily: ABCRepro
    fontSize: 16px
    fontWeight: 500
    lineHeight: 22.4px
    letterSpacing: -0.48px
  copy:
    fontFamily: ABCRepro
    fontSize: 12px
    fontWeight: 400
    lineHeight: 14.4px
    letterSpacing: -0.36px
  link:
    fontFamily: ABCRepro
    fontSize: 16px
    fontWeight: 400
  control:
    fontFamily: ABCRepro
    fontSize: 13.3333px
    fontWeight: 400
  caption:
    fontFamily: ABCRepro
    fontSize: 16px
    fontWeight: 500
    lineHeight: 19.2px
    letterSpacing: -0.48px
  feature-mobile:
    fontFamily: ABCRepro
    fontSize: 30px
    fontWeight: 500
    lineHeight: 36px
    letterSpacing: -1.2px
  navigation-mobile:
    fontFamily: ABCRepro
    fontSize: 16px
    fontWeight: 400
  detail-mobile:
    fontFamily: ABCRepro
    fontSize: 14px
    fontWeight: 400
    lineHeight: 19.6px
    letterSpacing: -0.42px
rounded:
  radius-0: 0px
  radius-12: 12px
  radius-8: 8px
  radius-16: 16px
  radius-20: 20px
  radius-4: 4px
  radius-6: 6px
spacing:
  space-1: 1px
  space-2: 4px
  space-3: 6px
  space-4: 8px
  space-5: 10px
  space-6: 12px
  space-7: 14px
  space-8: 16px
  space-9: 20px
  space-10: 32px
  space-11: 40px
  space-12: 44px
  space-13: 48px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-0}'
    padding: 32px 8px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-12}'
    padding: 12px 16px
    height: 48px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    rounded: '{rounded.radius-0}'
  field:
    typography: '{typography.field}'
    textColor: '{colors.field-ink}'
    backgroundColor: '{colors.field-fill}'
    rounded: '{rounded.radius-12}'
    padding: 1px 44px
    height: 40px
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
    rounded: '{rounded.radius-8}'
    padding: 8px
    height: 56px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-0}'
    padding: 32px 8px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  navigation-mobile:
    typography: '{typography.navigation-mobile}'
    textColor: '{colors.navigation-mobile-ink}'
    rounded: '{rounded.radius-0}'
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
---

## Overview

Vimeo balances a pale header with a dark video feature. Cyan connects the header action to the invitation below.

This guide covers hosting plans and featured films. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Item Ink** (`{colors.item-ink}`): Item text.
- **Copy Ink** (`{colors.copy-ink}`): Copy text.
- **Link Ink** (`{colors.link-ink}`): Link text.
- **Control Ink** (`{colors.control-ink}`): Control text.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
- **Feature Mobile Ink** (`{colors.feature-mobile-ink}`): Feature mobile text.
- **Navigation Mobile Ink** (`{colors.navigation-mobile-ink}`): Navigation mobile text.
- **Detail Mobile Ink** (`{colors.detail-mobile-ink}`): Detail mobile text.
- **Feature Base** (`{colors.feature-base}`): Example backdrop for the feature text.
- **Nav Base** (`{colors.nav-base}`): Example backdrop for navigation.
- **Action Base** (`{colors.action-base}`): Example backdrop for the action.
- **Detail Base** (`{colors.detail-base}`): Example backdrop for supporting text.
- **Feature Label** (`{colors.feature-label}`): Supporting text over the feature.

A transparent control inherits its surrounding surface. Example backdrops pair colors for legibility when campaign imagery is absent. The surface and divider roles describe the example composition.

## Typography

### Font Family

ABCRepro. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | ABCRepro | 48px | 500 | 57.6px | -2.4px |
| navigation | ABCRepro | 16px | 400 | normal | normal |
| action | ABCRepro | 16px | 400 | normal | normal |
| detail | ABCRepro | 16px | 400 | 22.4px | -0.48px |
| field | ABCRepro | 14px | 400 | 19.6px | -0.42px |
| item | ABCRepro | 16px | 500 | 22.4px | -0.48px |
| copy | ABCRepro | 12px | 400 | 14.4px | -0.36px |
| link | ABCRepro | 16px | 400 | normal | normal |
| control | ABCRepro | 13.3333px | 400 | normal | normal |
| caption | ABCRepro | 16px | 500 | 19.2px | -0.48px |
| feature-mobile | ABCRepro | 30px | 500 | 36px | -1.2px |
| navigation-mobile | ABCRepro | 16px | 400 | normal | normal |
| detail-mobile | ABCRepro | 14px | 400 | 19.6px | -0.42px |

## Layout

The desktop feature occupies 958 × 115 CSS pixels. Its text uses 48px type with 57.6px leading. The navigation example uses 16px text and 32px 8px padding. The action occupies 96 × 48 CSS pixels including its 12px 16px padding.

### Spacing

Padding and gaps include 1px, 4px, 6px, 8px, 10px, 12px, 14px, 16px, 20px, 32px, 40px, 44px, 48px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, navigation, detail, item, copy, control, caption, feature-mobile, navigation-mobile, detail-mobile |
| 4px | Additional page element |
| 6px | Additional page element |
| 8px | link |
| 12px | action, field |
| 16px | Additional page element |
| 20px | Additional page element |

## Components

### Hosting plans and featured films

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 958 × 115 | 0px | 0px | 0px |
| navigation | a | 68 × 83 | 32px 8px | 0px | 0px |
| action | a | 96 × 48 | 12px 16px | 12px | 0px |
| detail | p | 322 × 45 | 0px | 0px | 0px |
| field | input | 445 × 40 | 1px 44px | 12px | 1px |
| item | h3 | 413 × 22 | 0px | 0px | 0px |
| copy | p | 252 × 43 | 0px | 0px | 0px |
| link | a | 260 × 56 | 8px | 8px | 0px |
| control | button | 105 × 84 | 32px 8px | 0px | 0px |
| caption | span | 140 × 19 | 0px | 0px | 0px |
| feature-mobile | h1 | 326 × 72 | 0px | 0px | 0px |
| navigation-mobile | a | 296 × 22 | 0px | 0px | 0px |
| detail-mobile | p | 326 × 39 | 0px | 0px | 0px |

### Pointer states

Hovering Pricing reduces the link opacity to 40%. Features uses the same emphasis on its label and rotates the chevron when the menu opens.

## Do's and Don'ts

- Preserve the contrast between the 48px feature and the 16px detail.
- Keep the action’s 12px radius and its 400 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 48px | 30px | 958 → 326 |
| navigation | 16px | 16px | 68 → 296 |
| detail | 16px | 14px | 322 → 326 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the ABCRepro navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to hosting plans and featured films in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and other motion timing are outside this guide. The sample layout is illustrative.
