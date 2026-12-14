---
version: '1'
name: Deliveroo
description: Deliveroo gives the delivery search a turquoise action. Dark labels and a short location field anchor the ordering
  area.
colors:
  primary: '#43ddc8'
  on-primary: '#003935'
  canvas: '#ffffff'
  ink: '#2e3333'
  text-secondary: '#01857c'
  surface: '#43ddc8'
  line: '#43ddc8'
  feature-ink: '#2e3333'
  navigation-ink: '#003935'
  navigation-fill: '#43ddc8'
  detail-ink: '#0b0e0e'
  detail-fill: '#ffffff'
  section-ink: '#0b0e0e'
  item-ink: '#ffffff'
  copy-ink: '#003935'
  link-ink: '#01857c'
  control-ink: '#01857c'
  control-fill: '#ffffff'
  label-ink: '#0b0e0e'
  caption-ink: '#003935'
  pointer-ink: '#003935'
  pointer-fill: '#43ddc8'
  pointer-hover-ink: '#defffd'
  pointer-hover-fill: '#03706d'
  feature-mobile-ink: '#2e3333'
  action-mobile-ink: '#003935'
  action-mobile-fill: '#43ddc8'
  detail-mobile-ink: '#0b0e0e'
  detail-mobile-fill: '#ffffff'
  feature-base: '#f1f0f0'
  nav-base: '#43ddc8'
  action-base: '#43ddc8'
  detail-base: '#ffffff'
  feature-label: '#000000'
typography:
  feature:
    fontFamily: stratos
    fontSize: 40px
    fontWeight: 600
    lineHeight: 48px
  navigation:
    fontFamily: plex-sans
    fontSize: 13.3333px
    fontWeight: 400
    lineHeight: 24px
  action:
    fontFamily: plex-sans
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
  detail:
    fontFamily: plex-sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  section:
    fontFamily: stratos
    fontSize: 28px
    fontWeight: 600
    lineHeight: 36px
  item:
    fontFamily: plex-sans
    fontSize: 18px
    fontWeight: 700
    lineHeight: 24px
  copy:
    fontFamily: plex-sans
    fontSize: 16px
    fontWeight: 600
    lineHeight: 22px
  link:
    fontFamily: plex-sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 16px
  control:
    fontFamily: plex-sans
    fontSize: 13.3333px
    fontWeight: 400
    lineHeight: 24px
  label:
    fontFamily: plex-sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 22px
  caption:
    fontFamily: plex-sans
    fontSize: 13.3333px
    fontWeight: 400
    lineHeight: 24px
  pointer:
    fontFamily: plex-sans
    fontSize: 13.3333px
    fontWeight: 400
    lineHeight: 24px
  pointer-hover:
    fontFamily: plex-sans
    fontSize: 13.3333px
    fontWeight: 400
    lineHeight: 24px
  feature-mobile:
    fontFamily: stratos
    fontSize: 28px
    fontWeight: 600
    lineHeight: 36px
  action-mobile:
    fontFamily: plex-sans
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
  detail-mobile:
    fontFamily: plex-sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
rounded:
  radius-0: 0px
  radius-4: 4px
  radius-100: 100px
  radius-3: 3px
spacing:
  space-1: 4px
  space-2: 8px
  space-3: 12px
  space-4: 16px
  space-5: 24px
  space-6: 32px
  space-7: 40px
  space-8: 48px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 0px 32px
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    backgroundColor: '{colors.navigation-fill}'
    rounded: '{rounded.radius-4}'
    padding: 8px 16px
    height: 40px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-100}'
    padding: 16px 40px
    height: 56px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    backgroundColor: '{colors.detail-fill}'
    rounded: '{rounded.radius-100}'
    padding: 12px 40px 12px 48px
    height: 64px
  section:
    typography: '{typography.section}'
    textColor: '{colors.section-ink}'
    rounded: '{rounded.radius-0}'
  item:
    typography: '{typography.item}'
    textColor: '{colors.item-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 0px 8px
  copy:
    typography: '{typography.copy}'
    textColor: '{colors.copy-ink}'
    rounded: '{rounded.radius-0}'
  link:
    typography: '{typography.link}'
    textColor: '{colors.link-ink}'
    rounded: '{rounded.radius-3}'
    height: 32px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    backgroundColor: '{colors.control-fill}'
    rounded: '{rounded.radius-4}'
    padding: 8px 16px
    height: 40px
  label:
    typography: '{typography.label}'
    textColor: '{colors.label-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 0px 16px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    rounded: '{rounded.radius-4}'
    padding: 8px 16px
    height: 40px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    rounded: '{rounded.radius-4}'
    padding: 8px 16px
    height: 40px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 0px 16px
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill}'
    rounded: '{rounded.radius-100}'
    padding: 8px 16px
    height: 40px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    backgroundColor: '{colors.detail-mobile-fill}'
    rounded: '{rounded.radius-100}'
    padding: 12px 32px
    height: 48px
---

## Overview

Deliveroo gives the delivery search a turquoise action. Dark labels and a short location field anchor the ordering area.

This guide covers postcode search and local ordering. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Navigation Fill** (`{colors.navigation-fill}`): Navigation fill.
- **Detail Ink** (`{colors.detail-ink}`): Detail text.
- **Detail Fill** (`{colors.detail-fill}`): Detail fill.
- **Section Ink** (`{colors.section-ink}`): Section text.
- **Item Ink** (`{colors.item-ink}`): Item text.
- **Copy Ink** (`{colors.copy-ink}`): Copy text.
- **Link Ink** (`{colors.link-ink}`): Link text.
- **Control Ink** (`{colors.control-ink}`): Control text.
- **Control Fill** (`{colors.control-fill}`): Control fill.
- **Label Ink** (`{colors.label-ink}`): Label text.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
- **Pointer Ink** (`{colors.pointer-ink}`): Pointer text.
- **Pointer Fill** (`{colors.pointer-fill}`): Pointer fill.
- **Pointer Hover Ink** (`{colors.pointer-hover-ink}`): Pointer hover text.
- **Pointer Hover Fill** (`{colors.pointer-hover-fill}`): Pointer hover fill.
- **Feature Mobile Ink** (`{colors.feature-mobile-ink}`): Feature mobile text.
- **Action Mobile Ink** (`{colors.action-mobile-ink}`): Action mobile text.
- **Action Mobile Fill** (`{colors.action-mobile-fill}`): Action mobile fill.
- **Detail Mobile Ink** (`{colors.detail-mobile-ink}`): Detail mobile text.
- **Detail Mobile Fill** (`{colors.detail-mobile-fill}`): Detail mobile fill.
- **Feature Base** (`{colors.feature-base}`): Example backdrop for the feature text.
- **Nav Base** (`{colors.nav-base}`): Example backdrop for navigation.
- **Action Base** (`{colors.action-base}`): Example backdrop for the action.
- **Detail Base** (`{colors.detail-base}`): Example backdrop for supporting text.
- **Feature Label** (`{colors.feature-label}`): Supporting text over the feature.

A transparent control inherits its surrounding surface. Example backdrops pair colors for legibility when campaign imagery is absent. The surface and divider roles describe the example composition.

## Typography

### Font Family

stratos, plex-sans. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | stratos | 40px | 600 | 48px | normal |
| navigation | plex-sans | 13.3333px | 400 | 24px | normal |
| action | plex-sans | 16px | 600 | 24px | normal |
| detail | plex-sans | 16px | 400 | 24px | normal |
| section | stratos | 28px | 600 | 36px | normal |
| item | plex-sans | 18px | 700 | 24px | normal |
| copy | plex-sans | 16px | 600 | 22px | normal |
| link | plex-sans | 16px | 400 | 16px | normal |
| control | plex-sans | 13.3333px | 400 | 24px | normal |
| label | plex-sans | 16px | 400 | 22px | normal |
| caption | plex-sans | 13.3333px | 400 | 24px | normal |
| pointer | plex-sans | 13.3333px | 400 | 24px | normal |
| pointer-hover | plex-sans | 13.3333px | 400 | 24px | normal |
| feature-mobile | stratos | 28px | 600 | 36px | normal |
| action-mobile | plex-sans | 16px | 600 | 24px | normal |
| detail-mobile | plex-sans | 16px | 400 | 24px | normal |

## Layout

The desktop feature occupies 664 × 128 CSS pixels. Its text uses 40px type with 48px leading. The navigation example uses 13.3333px text and 8px 16px padding. The action occupies 132 × 56 CSS pixels including its 16px 40px padding.

### Spacing

Padding and gaps include 4px, 8px, 12px, 16px, 24px, 32px, 40px, 48px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

| Level | Treatment | Radius |
|---|---|---|
| detail | rgba(0, 0, 0, 0.08) 0px 1px 3px 0px inset | 100px |

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, section, item, copy, label, caption, feature-mobile |
| 3px | link |
| 4px | navigation, control, pointer, pointer-hover |
| 100px | action, detail, action-mobile, detail-mobile |

## Components

### Postcode search and local ordering

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 664 × 128 | 0px 0px 32px | 0px | 0px |
| navigation | button | 78 × 40 | 8px 16px | 4px | 1px |
| action | button | 132 × 56 | 16px 40px | 100px | 0px |
| detail | input | 600 × 64 | 12px 40px 12px 48px | 100px | 1px |
| section | h2 | 624 × 36 | 0px | 0px | 0px |
| item | h3 | 220 × 32 | 0px 0px 8px | 0px | 0px |
| copy | p | 44 × 22 | 0px | 0px | 0px |
| link | a | 121 × 32 | 0px | 3px | 0px |
| control | button | 87 × 40 | 8px 16px | 4px | 1px |
| label | label | 291 × 38 | 0px 0px 16px | 0px | 0px |
| caption | span | 44 × 22 | 0px | 0px | 0px |
| pointer | button | 78 × 40 | 8px 16px | 4px | 1px |
| pointer-hover | button | 78 × 40 | 8px 16px | 4px | 1px |
| feature-mobile | h1 | 358 × 124 | 0px 0px 16px | 0px | 0px |
| action-mobile | button | 84 × 40 | 8px 16px | 100px | 0px |
| detail-mobile | input | 326 × 48 | 12px 32px | 100px | 1px |

### Pointer states

The white Basket and Partner with us controls use 4px corners. Hovering changes the fill to #defffd and the foreground from #01857c to #0e5454.

Compare `pointer` with `pointer-hover` for the button element.

## Do's and Don'ts

- Preserve the contrast between the 40px feature and the 16px detail.
- Keep the action’s 100px radius and its 600 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 40px | 28px | 664 → 358 |
| action | 16px | 16px | 132 → 84 |
| detail | 16px | 16px | 600 → 326 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the plex-sans navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to postcode search and local ordering in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and other motion timing are outside this guide. The sample layout is illustrative.
