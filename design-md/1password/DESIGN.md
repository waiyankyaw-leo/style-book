---
version: '1'
name: 1Password
description: 1Password places pale display type over a dark introduction. Smaller business links lead into account setup.
colors:
  primary: '#1d1d21'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#000000'
  text-secondary: '#303136'
  surface: '#ffffff'
  line: '#303136'
  feature-ink: '#ffffff'
  navigation-ink: '#ffffff'
  detail-ink: '#ffffff'
  item-ink: '#000000'
  copy-ink: '#ffffff'
  link-ink: '#000000'
  control-ink: '#ffffff'
  control-fill: '#00000080'
  caption-ink: '#303136'
  feature-mobile-ink: '#ffffff'
  detail-mobile-ink: '#ffffff'
  feature-base: '#1d1d21'
  nav-base: '#1d1d21'
  action-base: '#1d1d21'
  detail-base: '#1d1d21'
  feature-label: '#ffffff'
typography:
  feature:
    fontFamily: agileSans
    fontSize: 64px
    fontWeight: 300
    lineHeight: 70.4px
    letterSpacing: -1.28px
  navigation:
    fontFamily: agileSans
    fontSize: 16px
    fontWeight: 350
    lineHeight: 24px
  action:
    fontFamily: agileSans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  detail:
    fontFamily: agileSans
    fontSize: 64px
    fontWeight: 300
    lineHeight: 70.4px
    letterSpacing: -1.28px
  item:
    fontFamily: agileSans
    fontSize: 16px
    fontWeight: 350
    lineHeight: 24px
  copy:
    fontFamily: agileSans
    fontSize: 20px
    fontWeight: 300
    lineHeight: 30px
    letterSpacing: -0.4px
  link:
    fontFamily: agileSans
    fontSize: 16px
    fontWeight: 350
    lineHeight: 24px
  control:
    fontFamily: agileSans
    fontSize: 16px
    fontWeight: 350
    lineHeight: 24px
  caption:
    fontFamily: agileSans
    fontSize: 16px
    fontWeight: 350
    lineHeight: 24px
  feature-mobile:
    fontFamily: agileSans
    fontSize: 40px
    fontWeight: 300
    lineHeight: 44px
    letterSpacing: -0.8px
  detail-mobile:
    fontFamily: agileSans
    fontSize: 40px
    fontWeight: 300
    lineHeight: 44px
    letterSpacing: -0.8px
rounded:
  radius-0: 0px
  radius-9999: 9999px
  radius-2: 2px
  radius-4: 4px
spacing:
  space-1: 2px
  space-2: 3px
  space-3: 4px
  space-4: 8px
  space-5: 10px
  space-6: 24px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-0}'
    padding: 2px 0px
    height: 28px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    rounded: '{rounded.radius-9999}'
    padding: 10px 24px
    height: 46px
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
    rounded: '{rounded.radius-0}'
    height: 24px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    backgroundColor: '{colors.control-fill}'
    rounded: '{rounded.radius-9999}'
    height: 32px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 0px 2px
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

1Password places pale display type over a dark introduction. Smaller business links lead into account setup.

This guide covers business security and account setup. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

## Colors

### Surfaces and labels

- **Primary** (`{colors.primary}`): Example background for the transparent action.
- **On Primary** (`{colors.on-primary}`): Action label.
- **Canvas** (`{colors.canvas}`): White browser backing for a transparent page.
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
- **Control Fill** (`{colors.control-fill}`): Control fill.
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

agileSans. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | agileSans | 64px | 300 | 70.4px | -1.28px |
| navigation | agileSans | 16px | 350 | 24px | normal |
| action | agileSans | 16px | 400 | 24px | normal |
| detail | agileSans | 64px | 300 | 70.4px | -1.28px |
| item | agileSans | 16px | 350 | 24px | normal |
| copy | agileSans | 20px | 300 | 30px | -0.4px |
| link | agileSans | 16px | 350 | 24px | normal |
| control | agileSans | 16px | 350 | 24px | normal |
| caption | agileSans | 16px | 350 | 24px | normal |
| feature-mobile | agileSans | 40px | 300 | 44px | -0.8px |
| detail-mobile | agileSans | 40px | 300 | 44px | -0.8px |

## Layout

The desktop feature occupies 822 × 141 CSS pixels. Its text uses 64px type with 70.4px leading. The navigation example uses 16px text and 2px 0px padding. The action occupies 168 × 46 CSS pixels including its 10px 24px padding.

### Spacing

Padding and gaps include 2px, 3px, 4px, 8px, 10px, 24px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, navigation, detail, item, copy, link, caption, feature-mobile, detail-mobile |
| 2px | Additional page element |
| 4px | Additional page element |
| 9999px | action, control |

## Components

### Business security and account setup

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 822 × 141 | 0px | 0px | 0px |
| navigation | button | 78 × 28 | 2px 0px | 0px | 0px |
| action | a | 168 × 46 | 10px 24px | 9999px | 1px |
| detail | h2 | 822 × 211 | 0px | 0px | 0px |
| item | h3 | 268 × 158 | 0px | 0px | 0px |
| copy | p | 822 × 30 | 0px | 0px | 0px |
| link | a | 588 × 24 | 0px | 0px | 0px |
| control | button | 32 × 32 | 0px | 9999px | 0px |
| caption | span | 588 × 23 | 0px 0px 2px | 0px | 0px |
| feature-mobile | h1 | 342 × 132 | 0px | 0px | 0px |
| detail-mobile | h2 | 342 × 176 | 0px | 0px | 0px |

### Pointer states

Business and Pricing keep white labels on the dark desktop header. Hovering either reveals a single thin white line below the label. For Business, the line extends under the chevron as well. The visible label uses weight 400 inside a control with weight 350.

## Do's and Don'ts

- Preserve the contrast between the 64px feature and the 64px detail.
- Keep the action’s 9999px radius and its 400 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 64px | 40px | 822 → 342 |
| detail | 64px | 40px | 822 → 342 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the agileSans navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to business security and account setup in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
