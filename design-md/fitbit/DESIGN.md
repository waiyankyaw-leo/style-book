---
version: '1'
name: Fitbit
description: The Google Store wearables page contrasts broad campaign type with compact navigation. Comparison labels sit
  between those extremes.
colors:
  primary: '#0b57d0'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#3c4043'
  text-secondary: '#191c1d'
  surface: '#f9f9f9'
  line: '#191c1d'
  feature-ink: '#191c1d'
  navigation-ink: '#191c1d'
  detail-ink: '#191c1d'
  field-ink: '#191c1d'
  section-ink: '#191c1d'
  item-ink: '#191c1d'
  copy-ink: '#191c1d'
  link-ink: '#ffffff'
  control-ink: '#ffffff'
  caption-ink: '#ffffff'
  feature-mobile-ink: '#191c1d'
  action-mobile-ink: '#ffffff'
  action-mobile-fill: '#0b57d0'
  detail-mobile-ink: '#191c1d'
  feature-base: '#ffffff'
  nav-base: '#ffffff'
  action-base: '#0b57d0'
  detail-base: '#ffffff'
  feature-label: '#000000'
typography:
  feature:
    fontFamily: Google Sans Flex
    fontSize: 76px
    fontWeight: 500
    lineHeight: 84px
    letterSpacing: -1px
  navigation:
    fontFamily: Google Sans Flex
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  action:
    fontFamily: Google Sans Text
    fontSize: 14px
    fontWeight: 500
    lineHeight: 18px
  detail:
    fontFamily: Google Sans Flex
    fontSize: 24px
    fontWeight: 500
    lineHeight: 30px
  field:
    fontFamily: Google Sans Flex
    fontSize: 16px
    fontWeight: 400
  section:
    fontFamily: Google Sans Flex
    fontSize: 32px
    fontWeight: 500
    lineHeight: 40px
  item:
    fontFamily: Google Sans Flex
    fontSize: 32px
    fontWeight: 500
    lineHeight: 40px
  copy:
    fontFamily: Google Sans Flex
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
    letterSpacing: 0.25px
  link:
    fontFamily: Google Sans Flex
    fontSize: 16px
    fontWeight: 500
    letterSpacing: 0.25px
  control:
    fontFamily: Google Sans Flex
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
    letterSpacing: 0.1px
  caption:
    fontFamily: Google Sans Flex
    fontSize: 16px
    fontWeight: 500
    letterSpacing: 0.25px
  feature-mobile:
    fontFamily: Google Sans Flex
    fontSize: 36px
    fontWeight: 500
    lineHeight: 42px
    letterSpacing: -0.5px
  action-mobile:
    fontFamily: Google Sans Text
    fontSize: 14px
    fontWeight: 500
    lineHeight: 18px
  detail-mobile:
    fontFamily: Google Sans Flex
    fontSize: 20px
    fontWeight: 500
    lineHeight: 24px
rounded:
  radius-0: 0px
  radius-28: 28px
  radius-100: 100px
  radius-4: 4px
spacing:
  space-1: 2px
  space-2: 3px
  space-3: 6px
  space-4: 8px
  space-5: 9px
  space-6: 10px
  space-7: 11px
  space-8: 12px
  space-9: 16px
  space-10: 20px
  space-11: 24px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 0px 3px
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-28}'
    padding: 9px
    height: 36px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-100}'
    padding: 10px 12px
    height: 40px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    rounded: '{rounded.radius-0}'
  field:
    typography: '{typography.field}'
    textColor: '{colors.field-ink}'
    rounded: '{rounded.radius-0}'
    height: 48px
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
    rounded: '{rounded.radius-100}'
    padding: 0px 2px
    height: 24px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-100}'
    padding: 12px 20px
    height: 48px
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
    rounded: '{rounded.radius-100}'
    padding: 10px 12px
    height: 40px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
---

## Overview

The Google Store wearables page contrasts broad campaign type with compact navigation. Comparison labels sit between those extremes.

This guide covers watches and fitness tracker comparisons. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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

Google Sans Flex, Google Sans Text. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | Google Sans Flex | 76px | 500 | 84px | -1px |
| navigation | Google Sans Flex | 14px | 500 | 20px | normal |
| action | Google Sans Text | 14px | 500 | 18px | normal |
| detail | Google Sans Flex | 24px | 500 | 30px | normal |
| field | Google Sans Flex | 16px | 400 | normal | normal |
| section | Google Sans Flex | 32px | 500 | 40px | normal |
| item | Google Sans Flex | 32px | 500 | 40px | normal |
| copy | Google Sans Flex | 14px | 500 | 20px | 0.25px |
| link | Google Sans Flex | 16px | 500 | normal | 0.25px |
| control | Google Sans Flex | 16px | 500 | 24px | 0.1px |
| caption | Google Sans Flex | 16px | 500 | normal | 0.25px |
| feature-mobile | Google Sans Flex | 36px | 500 | 42px | -0.5px |
| action-mobile | Google Sans Text | 14px | 500 | 18px | normal |
| detail-mobile | Google Sans Flex | 20px | 500 | 24px | normal |

## Layout

The desktop feature occupies 920 × 255 CSS pixels. Its text uses 76px type with 84px leading. The navigation example uses 14px text and 9px padding. The action occupies 85 × 40 CSS pixels including its 10px 12px padding.

### Spacing

Padding and gaps include 2px, 3px, 6px, 8px, 9px, 10px, 11px, 12px, 16px, 20px, 24px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, detail, field, section, item, copy, caption, feature-mobile, detail-mobile |
| 4px | Additional page element |
| 28px | navigation |
| 100px | action, link, control, action-mobile |

## Components

### Watches and fitness tracker comparisons

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h2 | 920 × 255 | 0px 0px 3px | 0px | 0px |
| navigation | a | 68 × 36 | 9px | 28px | 0px |
| action | a | 85 × 40 | 10px 12px | 100px | 0px |
| detail | h2 | 368 × 60 | 0px | 0px | 0px |
| field | input | 48 × 48 | 0px | 0px | 0px |
| section | h2 | 684 × 80 | 0px | 0px | 0px |
| item | h3 | 400 × 80 | 0px | 0px | 0px |
| copy | p | 57 × 20 | 0px | 0px | 0px |
| link | a | 105 × 24 | 0px 2px | 100px | 0px |
| control | button | 152 × 48 | 12px 20px | 100px | 0px |
| caption | span | 77 × 20 | 0px | 0px | 0px |
| feature-mobile | h2 | 358 × 168 | 0px | 0px | 0px |
| action-mobile | a | 75 × 40 | 10px 12px | 100px | 0px |
| detail-mobile | h2 | 280 × 72 | 0px | 0px | 0px |

### Pointer states

On the desktop “Watches & Trackers” link, background-color changes from `rgba(0, 0, 0, 0)` to `rgba(25, 28, 29, 0.08)`.

## Do's and Don'ts

- Preserve the contrast between the 76px feature and the 24px detail.
- Keep the action’s 100px radius and its 500 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 76px | 36px | 920 → 358 |
| action | 14px | 14px | 85 → 75 |
| detail | 24px | 20px | 368 → 280 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the Google Sans Flex navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to watches and fitness tracker comparisons in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
