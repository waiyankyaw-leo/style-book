---
version: '1'
name: Disney+
description: Disney+ pairs a bright cyan subscription action with a subdued login link. Fine print sits directly below the
  offer.
colors:
  primary: '#02d6e8'
  on-primary: '#17171c'
  canvas: '#040714'
  ink: '#c0c0c0'
  text-secondary: '#fafafa'
  surface: '#0e0b14'
  line: '#6f717b'
  feature-ink: '#f9f9f9'
  navigation-ink: '#fafafa'
  navigation-fill: '#000000cc'
  detail-ink: '#b7b8bd'
  section-ink: '#f9f9f9'
  item-ink: '#f9f9f9'
  copy-ink: '#b7b8bd'
  link-ink: '#f9f9f9'
  caption-ink: '#fafafa'
  menu-ink: '#fafafa'
  menu-fill: '#000000cc'
  menu-hover-ink: '#17171c'
  menu-hover-fill: '#e8e8e8'
  pointer-ink: '#fafafa'
  pointer-fill: '#000000cc'
  pointer-hover-ink: '#17171c'
  pointer-hover-fill: '#e8e8e8'
  feature-mobile-ink: '#f9f9f9'
  navigation-mobile-ink: '#fafafa'
  navigation-mobile-fill: '#000000cc'
  action-mobile-ink: '#17171c'
  action-mobile-fill: '#02d6e8'
  detail-mobile-ink: '#b7b8bd'
  feature-base: '#040714'
  nav-base: '#040714'
  action-base: '#02d6e8'
  detail-base: '#040714'
  feature-label: '#fafafa'
typography:
  feature:
    fontFamily: Inspire
    fontSize: 44px
    fontWeight: 700
    lineHeight: 48.4px
    letterSpacing: -0.16px
  navigation:
    fontFamily: Inspire
    fontSize: 14px
    fontWeight: 400
    lineHeight: 14px
    letterSpacing: 0.35px
  action:
    fontFamily: Inspire
    fontSize: 16px
    fontWeight: 400
    lineHeight: 16px
    letterSpacing: 0.4px
  detail:
    fontFamily: Inspire
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16.8px
  section:
    fontFamily: Inspire
    fontSize: 40px
    fontWeight: 700
    lineHeight: 48px
  item:
    fontFamily: Inspire
    fontSize: 28px
    fontWeight: 700
    lineHeight: 33.6px
  copy:
    fontFamily: Inspire
    fontSize: 18px
    fontWeight: 400
    lineHeight: 25.2px
  link:
    fontFamily: Inspire
    fontSize: 16px
    fontWeight: 400
    lineHeight: 22px
  caption:
    fontFamily: Inspire
    fontSize: 44px
    fontWeight: 900
    lineHeight: 48.4px
    letterSpacing: -0.16px
  menu:
    fontFamily: Inspire
    fontSize: 14px
    fontWeight: 400
    lineHeight: 14px
    letterSpacing: 0.35px
  menu-hover:
    fontFamily: Inspire
    fontSize: 14px
    fontWeight: 400
    lineHeight: 14px
    letterSpacing: 0.35px
  pointer:
    fontFamily: Inspire
    fontSize: 14px
    fontWeight: 400
    lineHeight: 14px
    letterSpacing: 0.35px
  pointer-hover:
    fontFamily: Inspire
    fontSize: 14px
    fontWeight: 400
    lineHeight: 14px
    letterSpacing: 0.35px
  feature-mobile:
    fontFamily: Inspire
    fontSize: 32px
    fontWeight: 700
    lineHeight: 35.2px
    letterSpacing: -0.16px
  navigation-mobile:
    fontFamily: Inspire
    fontSize: 14px
    fontWeight: 400
    lineHeight: 14px
    letterSpacing: 0.35px
  action-mobile:
    fontFamily: Inspire
    fontSize: 16px
    fontWeight: 400
    lineHeight: 16px
    letterSpacing: 0.4px
  detail-mobile:
    fontFamily: Inspire
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16.8px
rounded:
  radius-0: 0px
  radius-1000: 1000px
spacing:
  space-1: 8px
  space-2: 10px
  space-3: 12px
  space-4: 16px
  space-5: 19px
  space-6: 24px
  space-7: 26px
  space-8: 33.12px
  space-9: 80.64px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    backgroundColor: '{colors.navigation-fill}'
    rounded: '{rounded.radius-1000}'
    padding: 8px 12px
    height: 36px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-1000}'
    padding: 12px 16px
    height: 48px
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
    height: 24px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  menu:
    typography: '{typography.menu}'
    textColor: '{colors.menu-ink}'
    backgroundColor: '{colors.menu-fill}'
    rounded: '{rounded.radius-1000}'
    padding: 8px 12px
    height: 36px
  menu-hover:
    typography: '{typography.menu-hover}'
    textColor: '{colors.menu-hover-ink}'
    backgroundColor: '{colors.menu-hover-fill}'
    rounded: '{rounded.radius-1000}'
    padding: 8px 12px
    height: 36px
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    rounded: '{rounded.radius-1000}'
    padding: 8px 12px
    height: 36px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    rounded: '{rounded.radius-1000}'
    padding: 8px 12px
    height: 36px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  navigation-mobile:
    typography: '{typography.navigation-mobile}'
    textColor: '{colors.navigation-mobile-ink}'
    backgroundColor: '{colors.navigation-mobile-fill}'
    rounded: '{rounded.radius-1000}'
    padding: 8px 12px
    height: 36px
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill}'
    rounded: '{rounded.radius-1000}'
    padding: 12px 16px
    height: 48px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
---

## Overview

Disney+ pairs a bright cyan subscription action with a subdued login link. Fine print sits directly below the offer.

This guide covers plan selection and viewing benefits. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Navigation Fill** (`{colors.navigation-fill}`): Navigation fill.
- **Detail Ink** (`{colors.detail-ink}`): Detail text.
- **Section Ink** (`{colors.section-ink}`): Section text.
- **Item Ink** (`{colors.item-ink}`): Item text.
- **Copy Ink** (`{colors.copy-ink}`): Copy text.
- **Link Ink** (`{colors.link-ink}`): Link text.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
- **Menu Ink** (`{colors.menu-ink}`): Menu text.
- **Menu Fill** (`{colors.menu-fill}`): Menu fill.
- **Menu Hover Ink** (`{colors.menu-hover-ink}`): Menu hover text.
- **Menu Hover Fill** (`{colors.menu-hover-fill}`): Menu hover fill.
- **Pointer Ink** (`{colors.pointer-ink}`): Pointer text.
- **Pointer Fill** (`{colors.pointer-fill}`): Pointer fill.
- **Pointer Hover Ink** (`{colors.pointer-hover-ink}`): Pointer hover text.
- **Pointer Hover Fill** (`{colors.pointer-hover-fill}`): Pointer hover fill.
- **Feature Mobile Ink** (`{colors.feature-mobile-ink}`): Feature mobile text.
- **Navigation Mobile Ink** (`{colors.navigation-mobile-ink}`): Navigation mobile text.
- **Navigation Mobile Fill** (`{colors.navigation-mobile-fill}`): Navigation mobile fill.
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

Inspire. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | Inspire | 44px | 700 | 48.4px | -0.16px |
| navigation | Inspire | 14px | 400 | 14px | 0.35px |
| action | Inspire | 16px | 400 | 16px | 0.4px |
| detail | Inspire | 12px | 400 | 16.8px | normal |
| section | Inspire | 40px | 700 | 48px | normal |
| item | Inspire | 28px | 700 | 33.6px | normal |
| copy | Inspire | 18px | 400 | 25.2px | normal |
| link | Inspire | 16px | 400 | 22px | normal |
| caption | Inspire | 44px | 900 | 48.4px | -0.16px |
| menu | Inspire | 14px | 400 | 14px | 0.35px |
| menu-hover | Inspire | 14px | 400 | 14px | 0.35px |
| pointer | Inspire | 14px | 400 | 14px | 0.35px |
| pointer-hover | Inspire | 14px | 400 | 14px | 0.35px |
| feature-mobile | Inspire | 32px | 700 | 35.2px | -0.16px |
| navigation-mobile | Inspire | 14px | 400 | 14px | 0.35px |
| action-mobile | Inspire | 16px | 400 | 16px | 0.4px |
| detail-mobile | Inspire | 12px | 400 | 16.8px | normal |

## Layout

The desktop feature occupies 959 × 97 CSS pixels. Its text uses 44px type with 48.4px leading. The navigation example uses 14px text and 8px 12px padding. The action occupies 320 × 48 CSS pixels including its 12px 16px padding.

### Spacing

Padding and gaps include 8px, 10px, 12px, 16px, 19px, 24px, 26px, 33.12px, 80.64px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, detail, section, item, copy, link, caption, feature-mobile, detail-mobile |
| 1000px | navigation, action, menu, menu-hover, pointer, pointer-hover, navigation-mobile, action-mobile |

## Components

### Plan selection and viewing benefits

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 959 × 97 | 0px | 0px | 0px |
| navigation | a | 90 × 36 | 8px 12px | 1000px | 2px |
| action | a | 320 × 48 | 12px 16px | 1000px | 0px |
| detail | p | 959 × 34 | 0px | 0px | 0px |
| section | h2 | 1279 × 48 | 0px | 0px | 0px |
| item | h3 | 287 × 34 | 0px | 0px | 0px |
| copy | p | 1279 × 25 | 0px | 0px | 0px |
| link | a | 24 × 24 | 0px | 0px | 0px |
| caption | span | 887 × 99 | 0px | 0px | 0px |
| menu | a | 90 × 36 | 8px 12px | 1000px | 2px |
| menu-hover | a | 90 × 36 | 8px 12px | 1000px | 2px |
| pointer | a | 90 × 36 | 8px 12px | 1000px | 2px |
| pointer-hover | a | 90 × 36 | 8px 12px | 1000px | 2px |
| feature-mobile | h1 | 351 × 106 | 0px | 0px | 0px |
| navigation-mobile | a | 90 × 36 | 8px 12px | 1000px | 2px |
| action-mobile | a | 320 × 48 | 12px 16px | 1000px | 0px |
| detail-mobile | p | 351 × 34 | 0px | 0px | 0px |

### Pointer states

The desktop Log in link switches from light text over translucent black to dark text on light gray. Its 2px border becomes transparent.

Compare `menu` with `menu-hover` for the a element. Compare `pointer` with `pointer-hover` for the a element.

## Do's and Don'ts

- Preserve the contrast between the 44px feature and the 12px detail.
- Keep the action’s 1000px radius and its 400 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 44px | 32px | 959 → 351 |
| navigation | 14px | 14px | 90 → 90 |
| action | 16px | 16px | 320 → 320 |
| detail | 12px | 12px | 959 → 351 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the Inspire navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to plan selection and viewing benefits in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
