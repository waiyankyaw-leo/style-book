---
version: '1'
name: HubSpot
description: HubSpot uses a serif feature headline above smaller product copy. Orange links the demo and registration actions.
colors:
  primary: '#ff4800'
  on-primary: '#ffffff'
  canvas: '#fcfcfa'
  ink: '#1f1f1f'
  text-secondary: '#000000'
  surface: '#ffffff'
  line: '#ff4800'
  feature-ink: '#1f1f1f'
  navigation-ink: '#1f1f1f'
  detail-ink: '#1f1f1f'
  field-ink: '#1f1f1f'
  section-ink: '#f8f5ee'
  item-ink: '#1f1f1f'
  copy-ink: '#1f1f1f'
  link-ink: '#1f1f1f'
  control-ink: '#1f1f1f'
  caption-ink: '#1f1f1f'
  feature-mobile-ink: '#1f1f1f'
  action-mobile-ink: '#ffffff'
  action-mobile-fill: '#ff4800'
  detail-mobile-ink: '#1f1f1f'
  feature-base: '#ffffff'
  nav-base: '#ffffff'
  action-base: '#ff4800'
  detail-base: '#ffffff'
  feature-label: '#000000'
typography:
  feature:
    fontFamily: HubSpot Serif
    fontSize: 65px
    fontWeight: 300
    lineHeight: 78px
  navigation:
    fontFamily: HubSpot Sans
    fontSize: 12px
    fontWeight: 500
    lineHeight: 20px
  action:
    fontFamily: HubSpot Sans
    fontSize: 14px
    fontWeight: 500
    lineHeight: 22px
  detail:
    fontFamily: HubSpot Sans
    fontSize: 18px
    fontWeight: 300
    lineHeight: 32px
  field:
    fontFamily: HubSpot Sans
    fontSize: 16px
    fontWeight: 300
    lineHeight: 28px
  section:
    fontFamily: HubSpot Serif
    fontSize: 28px
    fontWeight: 300
    lineHeight: 30.8px
  item:
    fontFamily: HubSpot Sans
    fontSize: 18px
    fontWeight: 500
    lineHeight: 28px
  copy:
    fontFamily: HubSpot Sans
    fontSize: 14px
    fontWeight: 500
    lineHeight: 22px
  link:
    fontFamily: HubSpot Sans
    fontSize: 16px
    fontWeight: 500
    lineHeight: 28px
  control:
    fontFamily: HubSpot Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 18.4px
  caption:
    fontFamily: HubSpot Sans
    fontSize: 12px
    fontWeight: 500
    lineHeight: 20px
  feature-mobile:
    fontFamily: HubSpot Serif
    fontSize: 40px
    fontWeight: 300
    lineHeight: 41.8182px
  action-mobile:
    fontFamily: HubSpot Sans
    fontSize: 14px
    fontWeight: 500
    lineHeight: 22px
  detail-mobile:
    fontFamily: HubSpot Sans
    fontSize: 18px
    fontWeight: 300
    lineHeight: 32px
rounded:
  radius-0: 0px
  radius-8: 8px
  radius-4: 4px
  radius-16: 16px
spacing:
  space-1: 2px
  space-2: 3.2px
  space-3: 4px
  space-4: 7.2px
  space-5: 8px
  space-6: 12px
  space-7: 16px
  space-8: 24px
  space-9: 32px
  space-10: 40px
  space-11: 48px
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
    rounded: '{rounded.radius-8}'
    padding: 8px 16px
    height: 42px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    rounded: '{rounded.radius-0}'
  field:
    typography: '{typography.field}'
    textColor: '{colors.field-ink}'
    rounded: '{rounded.radius-4}'
    padding: 3.2px 8px
    height: 34px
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
    height: 30px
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
    backgroundColor: '{colors.action-mobile-fill}'
    rounded: '{rounded.radius-8}'
    padding: 8px 16px
    height: 42px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
---

## Overview

HubSpot uses a serif feature headline above smaller product copy. Orange links the demo and registration actions.

This guide covers product demos and marketing services. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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

HubSpot Serif, HubSpot Sans. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | HubSpot Serif | 65px | 300 | 78px | normal |
| navigation | HubSpot Sans | 12px | 500 | 20px | normal |
| action | HubSpot Sans | 14px | 500 | 22px | normal |
| detail | HubSpot Sans | 18px | 300 | 32px | normal |
| field | HubSpot Sans | 16px | 300 | 28px | normal |
| section | HubSpot Serif | 28px | 300 | 30.8px | normal |
| item | HubSpot Sans | 18px | 500 | 28px | normal |
| copy | HubSpot Sans | 14px | 500 | 22px | normal |
| link | HubSpot Sans | 16px | 500 | 28px | normal |
| control | HubSpot Sans | 16px | 400 | 18.4px | normal |
| caption | HubSpot Sans | 12px | 500 | 20px | normal |
| feature-mobile | HubSpot Serif | 40px | 300 | 41.8182px | normal |
| action-mobile | HubSpot Sans | 14px | 500 | 22px | normal |
| detail-mobile | HubSpot Sans | 18px | 300 | 32px | normal |

## Layout

The desktop feature occupies 1078 × 156 CSS pixels. Its text uses 65px type with 78px leading. The navigation example uses 12px text and 0px padding. The action occupies 113 × 42 CSS pixels including its 8px 16px padding.

### Spacing

Padding and gaps include 2px, 3.2px, 4px, 7.2px, 8px, 12px, 16px, 24px, 32px, 40px, 48px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, navigation, detail, section, item, copy, link, control, caption, feature-mobile, detail-mobile |
| 4px | field |
| 8px | action, action-mobile |
| 16px | Additional page element |

## Components

### Product demos and marketing services

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 1078 × 156 | 0px | 0px | 0px |
| navigation | a | 125 × 20 | 0px | 0px | 0px |
| action | a | 113 × 42 | 8px 16px | 8px | 2px |
| detail | p | 1096 × 32 | 0px | 0px | 0px |
| field | input | 16 × 34 | 3.2px 8px | 4px | 0px |
| section | h2 | 400 × 62 | 0px | 0px | 0px |
| item | h3 | 328 × 56 | 0px | 0px | 0px |
| copy | p | 280 × 22 | 0px | 0px | 0px |
| link | a | 100 × 30 | 0px | 0px | 0px |
| control | button | 16 × 16 | 0px | 0px | 0px |
| caption | span | 61 × 20 | 0px | 0px | 0px |
| feature-mobile | h1 | 326 × 209 | 0px | 0px | 0px |
| action-mobile | a | 113 × 42 | 8px 16px | 8px | 2px |
| detail-mobile | p | 326 × 128 | 0px | 0px | 0px |

### Pointer states

The desktop language control underlines its label on hover while keeping the same text color.

## Do's and Don'ts

- Preserve the contrast between the 65px feature and the 18px detail.
- Keep the action’s 8px radius and its 500 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 65px | 40px | 1078 → 326 |
| action | 14px | 14px | 113 → 113 |
| detail | 18px | 18px | 1096 → 326 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the HubSpot Sans navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to product demos and marketing services in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
