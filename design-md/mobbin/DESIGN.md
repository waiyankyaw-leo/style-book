---
version: '1'
name: Mobbin
description: Mobbin pairs a large headline with a black join button and a softer plan link. Its supporting text stays close
  to the actions.
colors:
  primary: '#141414'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#141414'
  text-secondary: '#707070'
  surface: '#ffffff'
  line: '#707070'
  feature-ink: '#141414'
  navigation-ink: '#141414'
  detail-ink: '#707070'
  section-ink: '#141414'
  copy-ink: '#707070'
  link-ink: '#141414'
  control-ink: '#141414'
  caption-ink: '#141414'
  menu-ink: '#141414'
  menu-hover-ink: '#707070'
  pointer-ink: '#ffffff'
  pointer-fill: '#141414'
  pointer-hover-ink: '#ffffff'
  pointer-hover-fill: '#262626'
  feature-mobile-ink: '#141414'
  action-mobile-ink: '#ffffff'
  action-mobile-fill: '#141414'
  detail-mobile-ink: '#707070'
  feature-base: '#ffffff'
  nav-base: '#ffffff'
  action-base: '#141414'
  detail-base: '#ffffff'
  feature-label: '#141414'
typography:
  feature:
    fontFamily: saans
    fontSize: 80px
    fontWeight: 652
    lineHeight: 80px
    letterSpacing: -0.6px
  navigation:
    fontFamily: saans
    fontSize: 16px
    fontWeight: 600
    lineHeight: 22px
    letterSpacing: 0.2px
  action:
    fontFamily: saans
    fontSize: 16px
    fontWeight: 600
    lineHeight: 22px
    letterSpacing: 0.2px
  detail:
    fontFamily: saans
    fontSize: 20px
    fontWeight: 440
    lineHeight: 26px
  section:
    fontFamily: saans
    fontSize: 44px
    fontWeight: 652
    lineHeight: 48px
    letterSpacing: -0.4px
  copy:
    fontFamily: saans
    fontSize: 14px
    fontWeight: 456
    lineHeight: 20px
    letterSpacing: 0.2px
  link:
    fontFamily: saans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  control:
    fontFamily: saans
    fontSize: 80px
    fontWeight: 652
    lineHeight: 80px
    letterSpacing: -0.6px
  caption:
    fontFamily: saans
    fontSize: 80px
    fontWeight: 652
    lineHeight: 80px
    letterSpacing: -0.6px
  menu:
    fontFamily: saans
    fontSize: 16px
    fontWeight: 600
    lineHeight: 22px
    letterSpacing: 0.2px
  menu-hover:
    fontFamily: saans
    fontSize: 16px
    fontWeight: 600
    lineHeight: 22px
    letterSpacing: 0.2px
  pointer:
    fontFamily: saans
    fontSize: 16px
    fontWeight: 600
    lineHeight: 22px
    letterSpacing: 0.2px
  pointer-hover:
    fontFamily: saans
    fontSize: 16px
    fontWeight: 600
    lineHeight: 22px
    letterSpacing: 0.2px
  feature-mobile:
    fontFamily: saans
    fontSize: 36.8421px
    fontWeight: 652
    lineHeight: 36.8421px
    letterSpacing: -0.4px
  action-mobile:
    fontFamily: saans
    fontSize: 16px
    fontWeight: 600
    lineHeight: 22px
    letterSpacing: 0.2px
  detail-mobile:
    fontFamily: saans
    fontSize: 20px
    fontWeight: 440
    lineHeight: 26px
rounded:
  radius-0: 0px
  radius-9999: 9999px
  radius-24: 24px
spacing:
  space-1: 2px
  space-2: 8px
  space-3: 11px
  space-4: 12px
  space-5: 16px
  space-6: 20px
  space-7: 24px
  space-8: 32px
  space-9: 40px
  space-10: 64px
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
    padding: 0px 12px
    height: 44px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-9999}'
    padding: 0px 16px
    height: 44px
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
    padding: 0px 12px
    height: 44px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    height: 68px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
    padding: 24px
  menu:
    typography: '{typography.menu}'
    textColor: '{colors.menu-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 12px
    height: 44px
  menu-hover:
    typography: '{typography.menu-hover}'
    textColor: '{colors.menu-hover-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 12px
    height: 44px
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    rounded: '{rounded.radius-9999}'
    padding: 0px 16px
    height: 44px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    rounded: '{rounded.radius-9999}'
    padding: 0px 16px
    height: 44px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill}'
    rounded: '{rounded.radius-9999}'
    padding: 0px 16px
    height: 44px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
---

## Overview

Mobbin pairs a large headline with a black join button and a softer plan link. Its supporting text stays close to the actions.

This guide covers design research and membership. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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

saans. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | saans | 80px | 652 | 80px | -0.6px |
| navigation | saans | 16px | 600 | 22px | 0.2px |
| action | saans | 16px | 600 | 22px | 0.2px |
| detail | saans | 20px | 440 | 26px | normal |
| section | saans | 44px | 652 | 48px | -0.4px |
| copy | saans | 14px | 456 | 20px | 0.2px |
| link | saans | 16px | 400 | 24px | normal |
| control | saans | 80px | 652 | 80px | -0.6px |
| caption | saans | 80px | 652 | 80px | -0.6px |
| menu | saans | 16px | 600 | 22px | 0.2px |
| menu-hover | saans | 16px | 600 | 22px | 0.2px |
| pointer | saans | 16px | 600 | 22px | 0.2px |
| pointer-hover | saans | 16px | 600 | 22px | 0.2px |
| feature-mobile | saans | 36.8421px | 652 | 36.8421px | -0.4px |
| action-mobile | saans | 16px | 600 | 22px | 0.2px |
| detail-mobile | saans | 20px | 440 | 26px | normal |

## Layout

The desktop feature occupies 737 × 240 CSS pixels. Its text uses 80px type with 80px leading. The navigation example uses 16px text and 0px 12px padding. The action occupies 122 × 44 CSS pixels including its 0px 16px padding.

### Spacing

Padding and gaps include 2px, 8px, 11px, 12px, 16px, 20px, 24px, 32px, 40px, 64px, 80px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, navigation, detail, section, copy, link, caption, menu, menu-hover, feature-mobile, detail-mobile |
| 24px | Additional page element |
| 9999px | action, pointer, pointer-hover, action-mobile |

## Components

### Design research and membership

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 737 × 240 | 0px | 0px | 0px |
| navigation | a | 61 × 44 | 0px 12px | 0px | 0px |
| action | a | 122 × 44 | 0px 16px | 9999px | 0px |
| detail | p | 431 × 52 | 0px | 0px | 0px |
| section | h2 | 342 × 96 | 0px | 0px | 0px |
| copy | p | 1045 × 20 | 0px | 0px | 0px |
| link | a | 44 × 44 | 0px 12px | 0px | 0px |
| control | button | 68 × 68 | 0px | 20% | 0px |
| caption | span | 785 × 128 | 24px | 0px | 0px |
| menu | a | 61 × 44 | 0px 12px | 0px | 0px |
| menu-hover | a | 61 × 44 | 0px 12px | 0px | 0px |
| pointer | a | 122 × 44 | 0px 16px | 9999px | 0px |
| pointer-hover | a | 122 × 44 | 0px 16px | 9999px | 0px |
| feature-mobile | h1 | 337 × 111 | 0px | 0px | 0px |
| action-mobile | a | 122 × 44 | 0px 16px | 9999px | 0px |
| detail-mobile | p | 350 × 78 | 0px | 0px | 0px |

### Pointer states

On the desktop “MCP” link, color changes from `rgb(20, 20, 20)` to `rgb(112, 112, 112)`, and opacity changes from `1` to `0.8`.

Compare `menu` with `menu-hover` for the a element. Compare `pointer` with `pointer-hover` for the a element.

## Do's and Don'ts

- Preserve the contrast between the 80px feature and the 20px detail.
- Keep the action’s 9999px radius and its 600 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 80px | 36.8421px | 737 → 337 |
| action | 16px | 16px | 122 → 122 |
| detail | 20px | 20px | 431 → 350 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the saans navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to design research and membership in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
