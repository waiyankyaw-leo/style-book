---
version: '1'
name: LinkedIn
description: LinkedIn pairs a lightweight welcome headline with a blue membership action. Legal copy steps down below the
  account choices.
colors:
  primary: '#0a66c2'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#0a66c2'
  text-secondary: '#b24020'
  surface: '#eae6df'
  line: '#00000014'
  feature-ink: '#000000e6'
  navigation-ink: '#00000099'
  detail-ink: '#00000099'
  section-ink: '#000000e6'
  item-ink: '#000000e6'
  copy-ink: '#000000e6'
  link-ink: '#0a66c2'
  control-ink: '#000000bf'
  caption-ink: '#ffffff'
  menu-ink: '#0a66c2'
  menu-hover-ink: '#004182'
  pointer-ink: '#ffffff'
  pointer-fill: '#0a66c2'
  pointer-hover-ink: '#ffffff'
  pointer-hover-fill: '#004182'
  feature-mobile-ink: '#000000e6'
  navigation-mobile-ink: '#00000099'
  action-mobile-ink: '#ffffff'
  action-mobile-fill: '#0a66c2'
  detail-mobile-ink: '#00000099'
  feature-base: '#ffffff'
  nav-base: '#ffffff'
  action-base: '#0a66c2'
  detail-base: '#ffffff'
  feature-label: '#b24020'
typography:
  feature:
    fontFamily: -apple-system
    fontSize: 48px
    fontWeight: 400
    lineHeight: 60px
  navigation:
    fontFamily: -apple-system
    fontSize: 12px
    fontWeight: 400
    lineHeight: 15px
  action:
    fontFamily: -apple-system
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
  detail:
    fontFamily: -apple-system
    fontSize: 12px
    fontWeight: 400
    lineHeight: 18px
  section:
    fontFamily: -apple-system
    fontSize: 32px
    fontWeight: 400
    lineHeight: 40px
  item:
    fontFamily: -apple-system
    fontSize: 16px
    fontWeight: 600
    lineHeight: 20px
  copy:
    fontFamily: -apple-system
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  link:
    fontFamily: -apple-system
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
  control:
    fontFamily: -apple-system
    fontSize: 14px
    fontWeight: 600
  caption:
    fontFamily: Google Sans
    fontSize: 14px
    fontWeight: 500
    lineHeight: 21px
    letterSpacing: 0.25px
  menu:
    fontFamily: -apple-system
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
  menu-hover:
    fontFamily: -apple-system
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
  pointer:
    fontFamily: -apple-system
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
  pointer-hover:
    fontFamily: -apple-system
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
  feature-mobile:
    fontFamily: -apple-system
    fontSize: 32px
    fontWeight: 400
    lineHeight: 40px
  navigation-mobile:
    fontFamily: -apple-system
    fontSize: 12px
    fontWeight: 400
    lineHeight: 15px
  action-mobile:
    fontFamily: -apple-system
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
  detail-mobile:
    fontFamily: -apple-system
    fontSize: 12px
    fontWeight: 400
    lineHeight: 18px
rounded:
  radius-0: 0px
  radius-24: 24px
  radius-25: 25px
  radius-20: 20px
  radius-8: 8px
spacing:
  space-1: 7px
  space-2: 8px
  space-3: 12px
  space-4: 16px
  space-5: 24px
  space-6: 32px
  space-7: 48px
  space-8: 60px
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
    rounded: '{rounded.radius-24}'
    padding: 12px 24px
    height: 48px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 0px 16px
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
    height: 52px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-24}'
    padding: 7px 16px
    height: 36px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  menu:
    typography: '{typography.menu}'
    textColor: '{colors.menu-ink}'
    rounded: '{rounded.radius-0}'
    height: 52px
  menu-hover:
    typography: '{typography.menu-hover}'
    textColor: '{colors.menu-hover-ink}'
    rounded: '{rounded.radius-0}'
    height: 52px
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    rounded: '{rounded.radius-24}'
    padding: 12px 24px
    height: 48px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    rounded: '{rounded.radius-24}'
    padding: 12px 24px
    height: 48px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 0px 24px
  navigation-mobile:
    typography: '{typography.navigation-mobile}'
    textColor: '{colors.navigation-mobile-ink}'
    rounded: '{rounded.radius-0}'
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill}'
    rounded: '{rounded.radius-24}'
    padding: 12px 24px
    height: 48px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 0px 16px
---

## Overview

LinkedIn pairs a lightweight welcome headline with a blue membership action. Legal copy steps down below the account choices.

This guide covers member registration and content discovery. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Menu Ink** (`{colors.menu-ink}`): Menu text.
- **Menu Hover Ink** (`{colors.menu-hover-ink}`): Menu hover text.
- **Pointer Ink** (`{colors.pointer-ink}`): Pointer text.
- **Pointer Fill** (`{colors.pointer-fill}`): Pointer fill.
- **Pointer Hover Ink** (`{colors.pointer-hover-ink}`): Pointer hover text.
- **Pointer Hover Fill** (`{colors.pointer-hover-fill}`): Pointer hover fill.
- **Feature Mobile Ink** (`{colors.feature-mobile-ink}`): Feature mobile text.
- **Navigation Mobile Ink** (`{colors.navigation-mobile-ink}`): Navigation mobile text.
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

-apple-system, Google Sans. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | -apple-system | 48px | 400 | 60px | normal |
| navigation | -apple-system | 12px | 400 | 15px | normal |
| action | -apple-system | 16px | 600 | 24px | normal |
| detail | -apple-system | 12px | 400 | 18px | normal |
| section | -apple-system | 32px | 400 | 40px | normal |
| item | -apple-system | 16px | 600 | 20px | normal |
| copy | -apple-system | 16px | 400 | 24px | normal |
| link | -apple-system | 16px | 600 | 24px | normal |
| control | -apple-system | 14px | 600 | normal | normal |
| caption | Google Sans | 14px | 500 | 21px | 0.25px |
| menu | -apple-system | 16px | 600 | 24px | normal |
| menu-hover | -apple-system | 16px | 600 | 24px | normal |
| pointer | -apple-system | 16px | 600 | 24px | normal |
| pointer-hover | -apple-system | 16px | 600 | 24px | normal |
| feature-mobile | -apple-system | 32px | 400 | 40px | normal |
| navigation-mobile | -apple-system | 12px | 400 | 15px | normal |
| action-mobile | -apple-system | 16px | 600 | 24px | normal |
| detail-mobile | -apple-system | 12px | 400 | 18px | normal |

## Layout

The desktop feature occupies 572 × 120 CSS pixels. Its text uses 48px type with 60px leading. The navigation example uses 12px text and 0px padding. The action occupies 113 × 48 CSS pixels including its 12px 24px padding.

### Spacing

Padding and gaps include 7px, 8px, 12px, 16px, 24px, 32px, 48px, 60px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

| Level | Treatment | Radius |
|---|---|---|
| action | rgba(0, 0, 0, 0) 0px 0px 0px 1px | 24px |
| control | rgba(0, 0, 0, 0.75) 0px 0px 0px 1px | 24px |
| pointer | rgba(0, 0, 0, 0) 0px 0px 0px 1px | 24px |
| pointer-hover | rgba(0, 0, 0, 0) 0px 0px 0px 1px | 24px |

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, navigation, detail, section, item, copy, link, caption, menu, menu-hover, feature-mobile, navigation-mobile, detail-mobile |
| 8px | Additional page element |
| 20px | Additional page element |
| 24px | action, control, pointer, pointer-hover, action-mobile |
| 25px | Additional page element |

## Components

### Member registration and content discovery

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 572 × 120 | 0px | 0px | 0px |
| navigation | span | 65 × 15 | 0px | 0px | 0px |
| action | a | 113 × 48 | 12px 24px | 24px | 0px |
| detail | p | 400 × 52 | 0px 0px 16px | 0px | 0px |
| section | h2 | 429 × 40 | 0px | 0px | 0px |
| item | h3 | 192 × 20 | 0px | 0px | 0px |
| copy | p | 429 × 24 | 0px | 0px | 0px |
| link | a | 102 × 52 | 0px | 0px | 0px |
| control | button | 130 × 36 | 7px 16px | 24px | 1px |
| caption | span | 139 × 21 | 0px | 0px | 0px |
| menu | a | 102 × 52 | 0px | 0px | 0px |
| menu-hover | a | 102 × 52 | 0px | 0px | 0px |
| pointer | a | 113 × 48 | 12px 24px | 24px | 0px |
| pointer-hover | a | 113 × 48 | 12px 24px | 24px | 0px |
| feature-mobile | h1 | 358 × 104 | 0px 0px 24px | 0px | 0px |
| navigation-mobile | span | 65 × 15 | 0px | 0px | 0px |
| action-mobile | a | 113 × 48 | 12px 24px | 24px | 0px |
| detail-mobile | p | 358 × 52 | 0px 0px 16px | 0px | 0px |

### Pointer states

On the desktop “Top Content” link, color changes from `rgba(0, 0, 0, 0.6)` to `rgba(0, 0, 0, 0.9)`.

Compare `menu` with `menu-hover` for the a element. Compare `pointer` with `pointer-hover` for the a element.

## Do's and Don'ts

- Preserve the contrast between the 48px feature and the 12px detail.
- Keep the action’s 24px radius and its 600 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 48px | 32px | 572 → 358 |
| navigation | 12px | 12px | 65 → 65 |
| action | 16px | 16px | 113 → 113 |
| detail | 12px | 12px | 400 → 358 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the -apple-system navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to member registration and content discovery in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
