---
version: '1'
name: Intercom
description: Intercom pairs a dark trial action with a lighter demo link. The headline uses the same type family as the navigation.
colors:
  primary: '#111111'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#000000'
  text-secondary: '#111111'
  surface: '#faf9f6'
  line: '#000000'
  feature-ink: '#111111'
  navigation-ink: '#111111'
  detail-ink: '#111111'
  section-ink: '#111111'
  item-ink: '#111111'
  copy-ink: '#111111cc'
  link-ink: '#111111'
  control-ink: '#111111'
  caption-ink: '#111111'
  pointer-ink: '#ffffff'
  pointer-fill: '#111111'
  pointer-hover-ink: '#ffffff'
  pointer-hover-fill: '#0007cb'
  feature-mobile-ink: '#111111'
  action-mobile-ink: '#ffffff'
  action-mobile-fill: '#111111'
  detail-mobile-ink: '#111111'
  feature-base: '#ffffff'
  nav-base: '#ffffff'
  action-base: '#111111'
  detail-base: '#ffffff'
  feature-label: '#000000'
typography:
  feature:
    fontFamily: Saans
    fontSize: 64px
    fontWeight: 400
    lineHeight: 64px
    letterSpacing: -2.4px
  navigation:
    fontFamily: Saans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  action:
    fontFamily: Saans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 15.4px
  detail:
    fontFamily: Serrif
    fontSize: 16px
    fontWeight: 300
    lineHeight: 22.4px
    letterSpacing: -0.16px
  section:
    fontFamily: Saans
    fontSize: 24px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: -0.48px
  item:
    fontFamily: Saans
    fontSize: 20px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: -0.2px
  copy:
    fontFamily: Saans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 19.6px
  link:
    fontFamily: Saans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  control:
    fontFamily: Saans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  caption:
    fontFamily: Saans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 18.004px
    letterSpacing: 0.496px
  pointer:
    fontFamily: Saans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 15.4px
  pointer-hover:
    fontFamily: Saans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 15.4px
  feature-mobile:
    fontFamily: Saans
    fontSize: 40px
    fontWeight: 400
    lineHeight: 38px
    letterSpacing: -1.2px
  action-mobile:
    fontFamily: Saans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 15.4px
  detail-mobile:
    fontFamily: Serrif
    fontSize: 16px
    fontWeight: 300
    lineHeight: 22.4px
    letterSpacing: -0.16px
rounded:
  radius-0: 0px
  radius-6: 6px
  radius-4: 4px
  radius-2: 2px
spacing:
  space-1: 4px
  space-2: 4.2px
  space-3: 6px
  space-4: 8px
  space-5: 10px
  space-6: 12px
  space-7: 14px
  space-8: 16px
  space-9: 24px
  space-10: 56px
  space-11: 64px
  space-12: 80px
  space-13: 100px
  space-14: 112px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-6}'
    padding: 0px 12px
    height: 40px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-4}'
    padding: 0px 12px
    height: 40px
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
    padding: 24px 24px 8px 56px
  copy:
    typography: '{typography.copy}'
    textColor: '{colors.copy-ink}'
    rounded: '{rounded.radius-0}'
  link:
    typography: '{typography.link}'
    textColor: '{colors.link-ink}'
    rounded: '{rounded.radius-0}'
    padding: 8px 0px
    height: 34px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-0}'
    padding: 8px
    height: 32px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    rounded: '{rounded.radius-4}'
    padding: 0px 12px
    height: 40px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    rounded: '{rounded.radius-4}'
    padding: 0px 12px
    height: 40px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill}'
    rounded: '{rounded.radius-4}'
    padding: 0px 12px
    height: 40px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
---

## Overview

Intercom pairs a dark trial action with a lighter demo link. The headline uses the same type family as the navigation.

This guide covers support products and trial entry. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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

Saans, Serrif. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | Saans | 64px | 400 | 64px | -2.4px |
| navigation | Saans | 16px | 400 | 24px | normal |
| action | Saans | 14px | 400 | 15.4px | normal |
| detail | Serrif | 16px | 300 | 22.4px | -0.16px |
| section | Saans | 24px | 400 | 24px | -0.48px |
| item | Saans | 20px | 400 | 24px | -0.2px |
| copy | Saans | 14px | 400 | 19.6px | normal |
| link | Saans | 14px | 400 | 20px | normal |
| control | Saans | 14px | 400 | 20px | normal |
| caption | Saans | 14px | 400 | 18.004px | 0.496px |
| pointer | Saans | 14px | 400 | 15.4px | normal |
| pointer-hover | Saans | 14px | 400 | 15.4px | normal |
| feature-mobile | Saans | 40px | 400 | 38px | -1.2px |
| action-mobile | Saans | 14px | 400 | 15.4px | normal |
| detail-mobile | Serrif | 16px | 300 | 22.4px | -0.16px |

## Layout

The desktop feature occupies 583 × 192 CSS pixels. Its text uses 64px type with 64px leading. The navigation example uses 16px text and 0px 12px padding. The action occupies 108 × 40 CSS pixels including its 0px 12px padding.

### Spacing

Padding and gaps include 4px, 4.2px, 6px, 8px, 10px, 12px, 14px, 16px, 24px, 56px, 64px, 80px, 100px, 112px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, detail, section, item, copy, link, control, caption, feature-mobile, detail-mobile |
| 2px | Additional page element |
| 4px | action, pointer, pointer-hover, action-mobile |
| 6px | navigation |

## Components

### Support products and trial entry

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 583 × 192 | 0px | 0px | 0px |
| navigation | a | 67 × 40 | 0px 12px | 6px | 0px |
| action | a | 108 × 40 | 0px 12px | 4px | 0px |
| detail | p | 640 × 67 | 0px | 0px | 0px |
| section | h2 | 1171 × 24 | 0px | 0px | 0px |
| item | h3 | 390 × 80 | 24px 24px 8px 56px | 0px | 0px |
| copy | p | 310 × 59 | 0px | 0px | 0px |
| link | a | 1400 × 34 | 8px 0px | 0px | 0px |
| control | button | 32 × 32 | 8px | 0px | 0px |
| caption | span | 497 × 18 | 0px | 0px | 0px |
| pointer | a | 108 × 40 | 0px 12px | 4px | 0px |
| pointer-hover | a | 108 × 40 | 0px 12px | 4px | 0px |
| feature-mobile | h1 | 358 × 152 | 0px | 0px | 0px |
| action-mobile | a | 108 × 40 | 0px 12px | 4px | 0px |
| detail-mobile | p | 334 × 45 | 0px | 0px | 0px |

### Pointer states

On the desktop “Product” link, background-color changes from `rgba(0, 0, 0, 0)` to `rgb(241, 238, 233)`.

Compare `pointer` with `pointer-hover` for the a element.

## Do's and Don'ts

- Preserve the contrast between the 64px feature and the 16px detail.
- Keep the action’s 4px radius and its 400 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 64px | 40px | 583 → 358 |
| action | 14px | 14px | 108 → 108 |
| detail | 16px | 16px | 640 → 334 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the Saans navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to support products and trial entry in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
