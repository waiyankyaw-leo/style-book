---
version: '1'
name: Google Cloud
description: Google Cloud uses a restrained headline above product announcements. Blue links pick out the paths into developer
  resources.
colors:
  primary: '#ffffff'
  on-primary: '#2051da'
  canvas: '#ffffff'
  ink: '#5f6368'
  text-secondary: '#212226'
  surface: '#f8f9fc'
  line: '#dadce0'
  feature-ink: '#212226'
  navigation-ink: '#5f6368'
  detail-ink: '#212226'
  item-ink: '#212226'
  copy-ink: '#212226'
  link-ink: '#5f6368'
  control-ink: '#000000'
  caption-ink: '#212226'
  menu-ink: '#5f6368'
  menu-hover-ink: '#121317'
  feature-mobile-ink: '#212226'
  navigation-mobile-ink: '#5f6368'
  action-mobile-ink: '#2051da'
  detail-mobile-ink: '#212226'
  feature-base: '#ffffff'
  nav-base: '#ffffff'
  action-base: '#ffffff'
  detail-base: '#ffffff'
  feature-label: '#000000'
typography:
  feature:
    fontFamily: Google Sans
    fontSize: 45px
    fontWeight: 500
    lineHeight: 52px
  navigation:
    fontFamily: Google Sans Text
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  action:
    fontFamily: Google Sans Text
    fontSize: 16px
    fontWeight: 400
    lineHeight: 20px
  detail:
    fontFamily: Google Sans
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  item:
    fontFamily: Google Sans
    fontSize: 36px
    fontWeight: 500
    lineHeight: 44px
  copy:
    fontFamily: Google Sans
    fontSize: 45px
    fontWeight: 500
    lineHeight: 52px
  link:
    fontFamily: Google Sans Text
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  control:
    fontFamily: Google Sans Text
    fontSize: 16px
    fontWeight: 400
    lineHeight: 18.4px
  caption:
    fontFamily: Google Sans
    fontSize: 57px
    fontWeight: 500
    lineHeight: 64px
  menu:
    fontFamily: Google Sans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 16px
  menu-hover:
    fontFamily: Google Sans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 16px
  feature-mobile:
    fontFamily: Google Sans
    fontSize: 28px
    fontWeight: 500
    lineHeight: 36px
  navigation-mobile:
    fontFamily: Google Sans Text
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  action-mobile:
    fontFamily: Google Sans Text
    fontSize: 16px
    fontWeight: 400
    lineHeight: 20px
  detail-mobile:
    fontFamily: Google Sans
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
rounded:
  radius-0: 0px
  radius-4: 4px
  radius-20: 20px
  radius-8: 8px
  radius-12: 12px
  radius-16: 16px
spacing:
  space-1: 4px
  space-2: 8px
  space-3: 10px
  space-4: 12px
  space-5: 16px
  space-6: 18px
  space-7: 20px
  space-8: 21px
  space-9: 24px
  space-10: 36px
  space-11: 80px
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
    rounded: '{rounded.radius-4}'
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
    rounded: '{rounded.radius-20}'
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    height: 48px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  menu:
    typography: '{typography.menu}'
    textColor: '{colors.menu-ink}'
    rounded: '{rounded.radius-0}'
    height: 65px
  menu-hover:
    typography: '{typography.menu-hover}'
    textColor: '{colors.menu-hover-ink}'
    rounded: '{rounded.radius-0}'
    height: 65px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  navigation-mobile:
    typography: '{typography.navigation-mobile}'
    textColor: '{colors.navigation-mobile-ink}'
    rounded: '{rounded.radius-0}'
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    rounded: '{rounded.radius-4}'
    height: 48px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
---

## Overview

Google Cloud uses a restrained headline above product announcements. Blue links pick out the paths into developer resources.

This guide covers announcements and platform navigation. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Navigation Ink** (`{colors.navigation-ink}`): Navigation text.
- **Detail Ink** (`{colors.detail-ink}`): Detail text.
- **Item Ink** (`{colors.item-ink}`): Item text.
- **Copy Ink** (`{colors.copy-ink}`): Copy text.
- **Link Ink** (`{colors.link-ink}`): Link text.
- **Control Ink** (`{colors.control-ink}`): Control text.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
- **Menu Ink** (`{colors.menu-ink}`): Menu text.
- **Menu Hover Ink** (`{colors.menu-hover-ink}`): Menu hover text.
- **Feature Mobile Ink** (`{colors.feature-mobile-ink}`): Feature mobile text.
- **Navigation Mobile Ink** (`{colors.navigation-mobile-ink}`): Navigation mobile text.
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

Google Sans, Google Sans Text. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | Google Sans | 45px | 500 | 52px | normal |
| navigation | Google Sans Text | 16px | 400 | 24px | normal |
| action | Google Sans Text | 16px | 400 | 20px | normal |
| detail | Google Sans | 16px | 500 | 24px | normal |
| item | Google Sans | 36px | 500 | 44px | normal |
| copy | Google Sans | 45px | 500 | 52px | normal |
| link | Google Sans Text | 16px | 400 | 24px | normal |
| control | Google Sans Text | 16px | 400 | 18.4px | normal |
| caption | Google Sans | 57px | 500 | 64px | normal |
| menu | Google Sans | 14px | 400 | 16px | normal |
| menu-hover | Google Sans | 14px | 400 | 16px | normal |
| feature-mobile | Google Sans | 28px | 500 | 36px | normal |
| navigation-mobile | Google Sans Text | 16px | 400 | 24px | normal |
| action-mobile | Google Sans Text | 16px | 400 | 20px | normal |
| detail-mobile | Google Sans | 16px | 500 | 24px | normal |

## Layout

The desktop feature occupies 856 × 64 CSS pixels. Its text uses 45px type with 52px leading. The navigation example uses 16px text and 0px padding. The action occupies 194 × 48 CSS pixels including its 0px padding.

### Spacing

Padding and gaps include 4px, 8px, 10px, 12px, 16px, 18px, 20px, 21px, 24px, 36px, 80px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, navigation, detail, item, copy, caption, menu, menu-hover, feature-mobile, navigation-mobile, detail-mobile |
| 4px | action, action-mobile |
| 8px | Additional page element |
| 12px | Additional page element |
| 16px | Additional page element |
| 20px | link |

## Components

### Announcements and platform navigation

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 856 × 64 | 0px | 0px | 0px |
| navigation | p | 856 × 24 | 0px | 0px | 0px |
| action | a | 194 × 48 | 0px | 4px | 0px |
| detail | p | 272 × 24 | 0px | 0px | 0px |
| item | h3 | 616 × 88 | 0px | 0px | 0px |
| copy | p | 856 × 64 | 0px | 0px | 0px |
| link | a | 448 × 300 | 0px | 20px | 0px |
| control | button | 48 × 48 | 0px | 50% | 0px |
| caption | span | 571 × 71 | 0px | 0px | 0px |
| menu | a | 60 × 65 | 0px | 0px | 0px |
| menu-hover | a | 60 × 65 | 0px | 0px | 0px |
| feature-mobile | h1 | 334 × 88 | 0px | 0px | 0px |
| navigation-mobile | p | 334 × 72 | 0px | 0px | 0px |
| action-mobile | a | 334 × 48 | 0px | 4px | 0px |
| detail-mobile | p | 142 × 48 | 0px | 0px | 0px |

### Pointer states

On the desktop “Overview” link, color changes from `rgb(95, 99, 104)` to `rgb(18, 19, 23)`.

Compare `menu` with `menu-hover` for the a element.

## Do's and Don'ts

- Preserve the contrast between the 45px feature and the 16px detail.
- Keep the action’s 4px radius and its 400 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 45px | 28px | 856 → 334 |
| navigation | 16px | 16px | 856 → 334 |
| action | 16px | 16px | 194 → 334 |
| detail | 16px | 16px | 272 → 142 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the Google Sans Text navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to announcements and platform navigation in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
