---
version: '1'
name: Starbucks
description: Starbucks repeats green in the seasonal headline and order action. A separate black membership control sits in
  the header.
colors:
  primary: '#006242'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#000000'
  text-secondary: '#006141'
  surface: '#f5f1eb'
  line: '#000000de'
  feature-ink: '#006342'
  navigation-ink: '#000000e6'
  detail-ink: '#ffffff'
  section-ink: '#006342'
  copy-ink: '#00000094'
  link-ink: '#006141'
  control-ink: '#ffffff'
  control-fill: '#008248'
  pointer-ink: '#ffffff'
  pointer-fill: '#000000'
  pointer-hover-ink: '#ffffff'
  pointer-hover-fill: '#000000b3'
  feature-mobile-ink: '#006342'
  action-mobile-ink: '#ffffff'
  action-mobile-fill: '#006242'
  detail-mobile-ink: '#ffffff'
  feature-base: '#f5f1eb'
  nav-base: '#ffffff'
  action-base: '#006242'
  detail-base: '#006242'
  feature-label: '#000000'
typography:
  feature:
    fontFamily: SoDoSans
    fontSize: 24px
    fontWeight: 600
    lineHeight: 33.6px
    letterSpacing: -0.24px
  navigation:
    fontFamily: SoDoSans
    fontSize: 14px
    fontWeight: 700
    lineHeight: 21px
    letterSpacing: 1.4px
  action:
    fontFamily: SoDoSans
    fontSize: 19px
    fontWeight: 300
    lineHeight: 33.25px
    letterSpacing: -0.19px
  detail:
    fontFamily: SoDoSans
    fontSize: 19px
    fontWeight: 600
    lineHeight: 33.25px
    letterSpacing: -0.19px
  section:
    fontFamily: SoDoSans
    fontSize: 24px
    fontWeight: 600
    lineHeight: 33.6px
    letterSpacing: -0.24px
  copy:
    fontFamily: SoDoSans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
    letterSpacing: -0.16px
  link:
    fontFamily: SoDoSans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: -0.16px
  control:
    fontFamily: SodoSans_Normal
    fontSize: 14px
    fontWeight: 400
    lineHeight: 16.8px
    letterSpacing: -0.16px
  pointer:
    fontFamily: SoDoSans
    fontSize: 14px
    fontWeight: 600
    lineHeight: 16.8px
    letterSpacing: -0.16px
  pointer-hover:
    fontFamily: SoDoSans
    fontSize: 14px
    fontWeight: 600
    lineHeight: 16.8px
    letterSpacing: -0.16px
  feature-mobile:
    fontFamily: SoDoSans
    fontSize: 22px
    fontWeight: 600
    lineHeight: 30.8px
    letterSpacing: -0.22px
  action-mobile:
    fontFamily: SoDoSans
    fontSize: 16px
    fontWeight: 300
    lineHeight: 28px
    letterSpacing: -0.16px
  detail-mobile:
    fontFamily: SoDoSans
    fontSize: 16px
    fontWeight: 600
    lineHeight: 28px
    letterSpacing: -0.16px
rounded:
  radius-0: 0px
  radius-50: 50px
spacing:
  space-1: 2px
  space-2: 7px
  space-3: 8px
  space-4: 12px
  space-5: 16px
  space-6: 40px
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
    rounded: '{rounded.radius-50}'
    padding: 2px 12px
    height: 41px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    rounded: '{rounded.radius-0}'
  section:
    typography: '{typography.section}'
    textColor: '{colors.section-ink}'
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
    backgroundColor: '{colors.control-fill}'
    rounded: '{rounded.radius-50}'
    padding: 7px 16px
    height: 33px
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    rounded: '{rounded.radius-50}'
    padding: 7px 16px
    height: 33px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    rounded: '{rounded.radius-50}'
    padding: 7px 16px
    height: 33px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill}'
    rounded: '{rounded.radius-50}'
    padding: 2px 12px
    height: 36px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
---

## Overview

Starbucks repeats green in the seasonal headline and order action. A separate black membership control sits in the header.

This guide covers seasonal menus and pickup orders. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Copy Ink** (`{colors.copy-ink}`): Copy text.
- **Link Ink** (`{colors.link-ink}`): Link text.
- **Control Ink** (`{colors.control-ink}`): Control text.
- **Control Fill** (`{colors.control-fill}`): Control fill.
- **Pointer Ink** (`{colors.pointer-ink}`): Pointer text.
- **Pointer Fill** (`{colors.pointer-fill}`): Pointer fill.
- **Pointer Hover Ink** (`{colors.pointer-hover-ink}`): Pointer hover text.
- **Pointer Hover Fill** (`{colors.pointer-hover-fill}`): Pointer hover fill.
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

SoDoSans, SodoSans_Normal. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | SoDoSans | 24px | 600 | 33.6px | -0.24px |
| navigation | SoDoSans | 14px | 700 | 21px | 1.4px |
| action | SoDoSans | 19px | 300 | 33.25px | -0.19px |
| detail | SoDoSans | 19px | 600 | 33.25px | -0.19px |
| section | SoDoSans | 24px | 600 | 33.6px | -0.24px |
| copy | SoDoSans | 14px | 400 | 21px | -0.16px |
| link | SoDoSans | 16px | 400 | 24px | -0.16px |
| control | SodoSans_Normal | 14px | 400 | 16.8px | -0.16px |
| pointer | SoDoSans | 14px | 600 | 16.8px | -0.16px |
| pointer-hover | SoDoSans | 14px | 600 | 16.8px | -0.16px |
| feature-mobile | SoDoSans | 22px | 600 | 30.8px | -0.22px |
| action-mobile | SoDoSans | 16px | 300 | 28px | -0.16px |
| detail-mobile | SoDoSans | 16px | 600 | 28px | -0.16px |

## Layout

The desktop feature occupies 435 × 34 CSS pixels. Its text uses 24px type with 33.6px leading. The navigation example uses 14px text and 0px padding. The action occupies 150 × 41 CSS pixels including its 2px 12px padding.

### Spacing

Padding and gaps include 2px, 7px, 8px, 12px, 16px, 40px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, navigation, detail, section, copy, link, feature-mobile, detail-mobile |
| 50px | action, control, pointer, pointer-hover, action-mobile |

## Components

### Seasonal menus and pickup orders

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 435 × 34 | 0px | 0px | 0px |
| navigation | a | 48 × 21 | 0px | 0px | 0px |
| action | a | 150 × 41 | 2px 12px | 50px | 2px |
| detail | h2 | 816 × 56 | 0px | 0px | 0px |
| section | h2 | 435 × 67 | 0px | 0px | 0px |
| copy | p | 1360 × 21 | 0px | 0px | 0px |
| link | a | 52 × 52 | 0px | 0px | 0px |
| control | button | 72 × 33 | 7px 16px | 50px | 1px |
| pointer | a | 93 × 33 | 7px 16px | 50px | 1px |
| pointer-hover | a | 93 × 33 | 7px 16px | 50px | 1px |
| feature-mobile | h1 | 326 × 31 | 0px | 0px | 0px |
| action-mobile | a | 131 × 36 | 2px 12px | 50px | 2px |
| detail-mobile | h2 | 358 × 51 | 0px | 0px | 0px |

### Pointer states

On the desktop “MENU” link, color changes from `rgba(0, 0, 0, 0.9)` to `rgb(0, 117, 74)`.

Compare `pointer` with `pointer-hover` for the a element.

## Do's and Don'ts

- Preserve the contrast between the 24px feature and the 19px detail.
- Keep the action’s 50px radius and its 300 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 24px | 22px | 435 → 326 |
| action | 19px | 16px | 150 → 131 |
| detail | 19px | 16px | 816 → 358 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the SoDoSans navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to seasonal menus and pickup orders in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
