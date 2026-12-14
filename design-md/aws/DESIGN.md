---
version: '1'
name: AWS
description: AWS uses compact account links alongside service navigation. Featured cloud announcements step up to a larger
  display face.
colors:
  primary: '#13100b'
  on-primary: '#0972d3'
  canvas: '#13100b'
  ink: '#ffffff'
  text-secondary: '#e3ded6'
  surface: '#0f141a'
  line: '#f9f8f6'
  feature-ink: '#ffffff'
  navigation-ink: '#ffffff'
  detail-ink: '#2f2c25'
  section-ink: '#e3ded6'
  item-ink: '#ffffff'
  copy-ink: '#000000'
  link-ink: '#0972d3'
  control-ink: '#ffffff'
  caption-ink: '#ffffff'
  menu-ink: '#ffffff'
  menu-hover-ink: '#649fff'
  feature-mobile-ink: '#ffffff'
  feature-base: '#13100b'
  nav-base: '#26231c'
  action-base: '#13100b'
  detail-base: '#f9f8f6'
  feature-label: '#ffffff'
typography:
  feature:
    fontFamily: Ember Modern Display
    fontSize: 40px
    fontWeight: 500
    lineHeight: 48px
  navigation:
    fontFamily: Ember Modern Text
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
  action:
    fontFamily: Arial
    fontSize: 14px
    fontWeight: 400
    lineHeight: 22.4px
  detail:
    fontFamily: Ember Modern Text
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
  section:
    fontFamily: Ember Modern Text
    fontSize: 20px
    fontWeight: 400
    lineHeight: 28px
  item:
    fontFamily: Ember Modern Display
    fontSize: 28px
    fontWeight: 500
    lineHeight: 33.6px
  copy:
    fontFamily: Ember Modern Text
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
  link:
    fontFamily: Arial
    fontSize: 14px
    fontWeight: 400
    lineHeight: 0px
  control:
    fontFamily: Arial
    fontSize: 14px
    fontWeight: 400
    lineHeight: 22.4px
  caption:
    fontFamily: Ember Modern Text
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
  menu:
    fontFamily: Arial
    fontSize: 14px
    fontWeight: 400
    lineHeight: 22.4px
  menu-hover:
    fontFamily: Arial
    fontSize: 14px
    fontWeight: 400
    lineHeight: 22.4px
  feature-mobile:
    fontFamily: Ember Modern Display
    fontSize: 28px
    fontWeight: 500
    lineHeight: 33.6px
rounded:
  radius-0: 0px
  radius-4: 4px
  radius-40: 40px
spacing:
  space-1: 1px
  space-2: 2px
  space-3: 4px
  space-4: 6px
  space-5: 8px
  space-6: 10px
  space-7: 16px
  space-8: 24px
  space-9: 40px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-4}'
    height: 32px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-4}'
    padding: 8px 24px
    height: 44px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    rounded: '{rounded.radius-0}'
    height: 36px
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
    rounded: '{rounded.radius-4}'
    padding: 8px 16px 0px
  link:
    typography: '{typography.link}'
    textColor: '{colors.link-ink}'
    rounded: '{rounded.radius-0}'
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-4}'
    height: 32px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 8px
  menu:
    typography: '{typography.menu}'
    textColor: '{colors.menu-ink}'
    rounded: '{rounded.radius-4}'
    height: 32px
  menu-hover:
    typography: '{typography.menu-hover}'
    textColor: '{colors.menu-hover-ink}'
    rounded: '{rounded.radius-4}'
    height: 32px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
---

## Overview

AWS uses compact account links alongside service navigation. Featured cloud announcements step up to a larger display face.

This guide covers service discovery and registration. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Menu Ink** (`{colors.menu-ink}`): Menu text.
- **Menu Hover Ink** (`{colors.menu-hover-ink}`): Menu hover text.
- **Feature Mobile Ink** (`{colors.feature-mobile-ink}`): Feature mobile text.
- **Feature Base** (`{colors.feature-base}`): Example backdrop for the feature text.
- **Nav Base** (`{colors.nav-base}`): Example backdrop for navigation.
- **Action Base** (`{colors.action-base}`): Example backdrop for the action.
- **Detail Base** (`{colors.detail-base}`): Example backdrop for supporting text.
- **Feature Label** (`{colors.feature-label}`): Supporting text over the feature.

A transparent control inherits its surrounding surface. Example backdrops pair colors for legibility when campaign imagery is absent. The surface and divider roles describe the example composition.

## Typography

### Font Family

Ember Modern Display, Ember Modern Text, Arial. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | Ember Modern Display | 40px | 500 | 48px | normal |
| navigation | Ember Modern Text | 14px | 400 | 21px | normal |
| action | Arial | 14px | 400 | 22.4px | normal |
| detail | Ember Modern Text | 14px | 400 | 21px | normal |
| section | Ember Modern Text | 20px | 400 | 28px | normal |
| item | Ember Modern Display | 28px | 500 | 33.6px | normal |
| copy | Ember Modern Text | 14px | 400 | 21px | normal |
| link | Arial | 14px | 400 | 0px | normal |
| control | Arial | 14px | 400 | 22.4px | normal |
| caption | Ember Modern Text | 14px | 400 | 21px | normal |
| menu | Arial | 14px | 400 | 22.4px | normal |
| menu-hover | Arial | 14px | 400 | 22.4px | normal |
| feature-mobile | Ember Modern Display | 28px | 500 | 33.6px | normal |

## Layout

The desktop feature occupies 379 × 144 CSS pixels. Its text uses 40px type with 48px leading. The navigation example uses 14px text and 0px padding. The action occupies 159 × 44 CSS pixels including its 8px 24px padding.

### Spacing

Padding and gaps include 1px, 2px, 4px, 6px, 8px, 10px, 16px, 24px, 40px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, detail, section, item, link, caption, feature-mobile |
| 4px | navigation, action, copy, control, menu, menu-hover |
| 40px | Additional page element |

## Components

### Service discovery and registration

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 379 × 144 | 0px | 0px | 0px |
| navigation | a | 82 × 32 | 0px | 4px | 0px |
| action | a | 159 × 44 | 8px 24px | 4px | 2px |
| detail | button | 135 × 36 | 0px | 0px | 0px |
| section | h2 | 1200 × 28 | 0px | 0px | 0px |
| item | h3 | 963 × 34 | 0px | 0px | 0px |
| copy | p | 99 × 36 | 8px 16px 0px | 4px | 0px |
| link | a | 55 × 16 | 0px | 0px | 0px |
| control | button | 100 × 32 | 0px | 4px | 0px |
| caption | span | 100 × 21 | 0px 8px | 0px | 0px |
| menu | button | 100 × 32 | 0px | 4px | 0px |
| menu-hover | button | 100 × 32 | 0px | 4px | 0px |
| feature-mobile | h1 | 342 × 67 | 0px | 0px | 0px |

### Pointer states

On the desktop “English” link, color changes from `rgb(255, 255, 255)` to `rgb(100, 159, 255)`.

Compare `menu` with `menu-hover` for the button element.

## Do's and Don'ts

- Preserve the contrast between the 40px feature and the 14px detail.
- Keep the action’s 4px radius and its 400 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 40px | 28px | 379 → 342 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the Ember Modern Text navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to service discovery and registration in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
