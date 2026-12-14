---
version: '1'
name: Railway
description: Railway combines a serif introduction with compact deployment controls. Deep violet separates the main action
  from the dark page.
colors:
  primary: '#553f83'
  on-primary: '#ffffff'
  canvas: '#13111c'
  ink: '#ffffff'
  text-secondary: '#a667e4'
  surface: '#1c1a29'
  line: '#ffffff26'
  feature-ink: '#ffffff'
  navigation-ink: '#dcdce0'
  detail-ink: '#ffffffcc'
  section-ink: '#ffffff'
  item-ink: '#c4c4ca'
  copy-ink: '#a667e4'
  link-ink: '#a667e4'
  control-ink: '#f7f7f8'
  caption-ink: '#dcdce0'
  feature-mobile-ink: '#ffffff'
  action-mobile-ink: '#ffffff'
  action-mobile-fill: '#553f83'
  detail-mobile-ink: '#ffffffcc'
  feature-base: '#13111c'
  nav-base: '#13111c'
  action-base: '#553f83'
  detail-base: '#13111c'
  feature-label: '#ffffff'
typography:
  feature:
    fontFamily: IBM Plex Serif
    fontSize: 54px
    fontWeight: 500
    lineHeight: 60.48px
    letterSpacing: -1.96px
  navigation:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  action:
    fontFamily: Inter
    fontSize: 20px
    fontWeight: 500
    lineHeight: 32px
    letterSpacing: -0.2px
  detail:
    fontFamily: Inter
    fontSize: 20px
    fontWeight: 400
    lineHeight: 28px
  section:
    fontFamily: IBM Plex Serif
    fontSize: 36px
    fontWeight: 400
    lineHeight: 48px
    letterSpacing: -0.72px
  item:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: 500
    lineHeight: 20px
  copy:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  link:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 26px
  control:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 26px
  caption:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  feature-mobile:
    fontFamily: IBM Plex Serif
    fontSize: 40px
    fontWeight: 500
    lineHeight: 44.8px
    letterSpacing: -1.96px
  action-mobile:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 500
    lineHeight: 32px
    letterSpacing: -0.2px
  detail-mobile:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 400
    lineHeight: 28px
rounded:
  radius-0: 0px
  radius-8: 8px
  radius-6: 6px
  radius-12: 12px
  radius-9999: 9999px
spacing:
  space-1: 4px
  space-2: 6px
  space-3: 8px
  space-4: 10px
  space-5: 12px
  space-6: 16px
  space-7: 20px
  space-8: 24px
  space-9: 28px
  space-10: 96px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 12px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-8}'
    padding: 12px 24px
    height: 58px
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
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-6}'
    padding: 6px 12px
    height: 32px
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
    padding: 12px 24px
    height: 58px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
---

## Overview

Railway combines a serif introduction with compact deployment controls. Deep violet separates the main action from the dark page.

This guide covers service deployment and pricing. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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

IBM Plex Serif, Inter. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | IBM Plex Serif | 54px | 500 | 60.48px | -1.96px |
| navigation | Inter | 14px | 500 | 20px | normal |
| action | Inter | 20px | 500 | 32px | -0.2px |
| detail | Inter | 20px | 400 | 28px | normal |
| section | IBM Plex Serif | 36px | 400 | 48px | -0.72px |
| item | Inter | 13px | 500 | 20px | normal |
| copy | Inter | 14px | 500 | 20px | normal |
| link | Inter | 16px | 400 | 26px | normal |
| control | Inter | 16px | 400 | 26px | normal |
| caption | Inter | 14px | 500 | 20px | normal |
| feature-mobile | IBM Plex Serif | 40px | 500 | 44.8px | -1.96px |
| action-mobile | Inter | 18px | 500 | 32px | -0.2px |
| detail-mobile | Inter | 18px | 400 | 28px | normal |

## Layout

The desktop feature occupies 591 × 121 CSS pixels. Its text uses 54px type with 60.48px leading. The navigation example uses 14px text and 0px 12px padding. The action occupies 136 × 58 CSS pixels including its 12px 24px padding.

### Spacing

Padding and gaps include 4px, 6px, 8px, 10px, 12px, 16px, 20px, 24px, 28px, 96px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, navigation, detail, section, item, copy, link, caption, feature-mobile, detail-mobile |
| 6px | control |
| 8px | action, action-mobile |
| 12px | Additional page element |
| 9999px | Additional page element |

## Components

### Service deployment and pricing

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 591 × 121 | 0px | 0px | 0px |
| navigation | a | 71 × 17 | 0px 12px | 0px | 0px |
| action | a | 136 × 58 | 12px 24px | 8px | 1px |
| detail | p | 743 × 28 | 0px | 0px | 0px |
| section | h2 | 544 × 96 | 0px | 0px | 0px |
| item | h3 | 167 × 20 | 0px | 0px | 0px |
| copy | p | 440 × 20 | 0px | 0px | 0px |
| link | a | 92 × 20 | 0px | 0px | 0px |
| control | button | 97 × 32 | 6px 12px | 6px | 0px |
| caption | span | 53 × 20 | 0px | 0px | 0px |
| feature-mobile | h1 | 318 × 134 | 0px | 0px | 0px |
| action-mobile | a | 128 × 58 | 12px 24px | 8px | 1px |
| detail-mobile | p | 318 × 84 | 0px | 0px | 0px |

### Pointer states

On the desktop “Product” link, background-color changes from `rgba(0, 0, 0, 0)` to `rgb(28, 26, 40)`.

## Do's and Don'ts

- Preserve the contrast between the 54px feature and the 20px detail.
- Keep the action’s 8px radius and its 500 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 54px | 40px | 591 → 318 |
| action | 20px | 18px | 136 → 128 |
| detail | 20px | 18px | 743 → 318 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the Inter navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to service deployment and pricing in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
