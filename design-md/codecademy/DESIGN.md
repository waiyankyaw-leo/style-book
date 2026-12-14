---
version: '1'
name: Codecademy
description: Codecademy uses yellow registration controls against dark sections. The course introduction uses broad display
  type.
colors:
  primary: '#ffd300'
  on-primary: '#10162f'
  canvas: '#ffffff'
  ink: '#10162f'
  text-secondary: '#0a0d1c'
  surface: '#ffd300'
  line: '#10152fbf'
  feature-ink: '#ffffff'
  navigation-ink: '#ffffff'
  detail-ink: '#10162f'
  detail-fill: '#ffd300'
  field-base: '#000000'
  field-hint: '#ffffffa6'
  field-edge: '#ffffff33'
  field-ink: '#ffffff'
  field-fill: '#ffffff0a'
  section-ink: '#ffffff'
  item-ink: '#ffffff'
  copy-ink: '#ffffff'
  link-ink: '#ffffff'
  control-ink: '#ffffff'
  caption-ink: '#ffffff'
  menu-ink: '#ffffff'
  menu-hover-ink: '#ffd300'
  pointer-ink: '#10162f'
  pointer-fill: '#ffd300'
  pointer-hover-ink: '#10162f'
  pointer-hover-fill: '#cca900'
  action-mobile-ink: '#10162f'
  action-mobile-fill: '#ffd300'
  detail-mobile-ink: '#10162f'
  detail-mobile-fill: '#ffd300'
  feature-base: '#000000'
  nav-base: '#000000'
  action-base: '#ffd300'
  detail-base: '#ffd300'
  feature-label: '#ffffff'
typography:
  feature:
    fontFamily: Apercu
    fontSize: 76px
    fontWeight: 400
    lineHeight: 91.2px
  navigation:
    fontFamily: Apercu
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  action:
    fontFamily: Apercu
    fontSize: 16px
    fontWeight: 700
    lineHeight: 24px
  detail:
    fontFamily: Apercu
    fontSize: 18px
    fontWeight: 700
    lineHeight: 27px
  field-mobile:
    fontFamily: Suisse
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  field:
    fontFamily: Suisse
    fontSize: 22px
    fontWeight: 400
    lineHeight: 33px
  section:
    fontFamily: Suisse
    fontSize: 26px
    fontWeight: 400
    lineHeight: 33.8px
  item:
    fontFamily: Suisse
    fontSize: 26px
    fontWeight: 400
    lineHeight: 33.8px
  copy:
    fontFamily: Apercu
    fontSize: 26px
    fontWeight: 400
    lineHeight: 39px
  link:
    fontFamily: Apercu
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  control:
    fontFamily: Apercu
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  caption:
    fontFamily: Apercu
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  menu:
    fontFamily: Apercu
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  menu-hover:
    fontFamily: Apercu
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  pointer:
    fontFamily: Apercu
    fontSize: 16px
    fontWeight: 700
    lineHeight: 24px
  pointer-hover:
    fontFamily: Apercu
    fontSize: 16px
    fontWeight: 700
    lineHeight: 24px
  action-mobile:
    fontFamily: Apercu
    fontSize: 14px
    fontWeight: 700
    lineHeight: 21px
  detail-mobile:
    fontFamily: Apercu
    fontSize: 18px
    fontWeight: 700
    lineHeight: 27px
rounded:
  radius-0: 0px
  radius-4: 4px
  radius-16: 16px
  radius-8: 8px
spacing:
  space-1: 4px
  space-2: 8px
  space-3: 16px
  space-4: 24px
  space-5: 32px
  space-6: 40px
  space-7: 56px
  space-8: 96px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-0}'
    padding: 8px 0px
    height: 41px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-4}'
    padding: 4px 16px
    height: 40px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    backgroundColor: '{colors.detail-fill}'
    rounded: '{rounded.radius-4}'
    padding: 4px 16px
    height: 48px
  search-panel:
    backgroundColor: '{colors.field-base}'
  field-mobile:
    typography: '{typography.field-mobile}'
    textColor: '{colors.field-ink}'
    backgroundColor: '{colors.field-fill}'
    padding: 32px 56px 32px 32px
  field:
    typography: '{typography.field}'
    textColor: '{colors.field-ink}'
    backgroundColor: '{colors.field-fill}'
    padding: 32px 56px 32px 32px
  section:
    typography: '{typography.section}'
    textColor: '{colors.section-ink}'
    rounded: '{rounded.radius-0}'
    padding: 16px 0px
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
    rounded: '{rounded.radius-4}'
    height: 40px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  menu:
    typography: '{typography.menu}'
    textColor: '{colors.menu-ink}'
    rounded: '{rounded.radius-0}'
    padding: 8px 0px
    height: 41px
  menu-hover:
    typography: '{typography.menu-hover}'
    textColor: '{colors.menu-hover-ink}'
    rounded: '{rounded.radius-0}'
    padding: 8px 0px
    height: 41px
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    rounded: '{rounded.radius-4}'
    padding: 4px 16px
    height: 40px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    rounded: '{rounded.radius-4}'
    padding: 4px 16px
    height: 40px
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill}'
    rounded: '{rounded.radius-4}'
    padding: 4px 8px
    height: 32px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    backgroundColor: '{colors.detail-mobile-fill}'
    rounded: '{rounded.radius-4}'
    padding: 4px 16px
    height: 48px
---

## Overview

Codecademy uses yellow registration controls against dark sections. The course introduction uses broad display type.

This guide covers course discovery and registration. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Detail Fill** (`{colors.detail-fill}`): Detail fill.
- **Field Base** (`{colors.field-base}`): Black panel beneath the course search.
- **Field Hint** (`{colors.field-hint}`): Translucent white placeholder and magnifier.
- **Field Edge** (`{colors.field-edge}`): Resting top and side borders.
- **Field Ink** (`{colors.field-ink}`): Field text.
- **Field Fill** (`{colors.field-fill}`): Translucent white over the black search panel.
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

Apercu, Suisse. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | Apercu | 76px | 400 | 91.2px | normal |
| navigation | Apercu | 16px | 400 | 24px | normal |
| action | Apercu | 16px | 700 | 24px | normal |
| detail | Apercu | 18px | 700 | 27px | normal |
| field-mobile | Suisse | 16px | 400 | 24px | normal |
| field | Suisse | 22px | 400 | 33px | normal |
| section | Suisse | 26px | 400 | 33.8px | normal |
| item | Suisse | 26px | 400 | 33.8px | normal |
| copy | Apercu | 26px | 400 | 39px | normal |
| link | Apercu | 16px | 400 | 24px | normal |
| control | Apercu | 16px | 400 | 24px | normal |
| caption | Apercu | 16px | 400 | 24px | normal |
| menu | Apercu | 16px | 400 | 24px | normal |
| menu-hover | Apercu | 16px | 400 | 24px | normal |
| pointer | Apercu | 16px | 700 | 24px | normal |
| pointer-hover | Apercu | 16px | 700 | 24px | normal |
| action-mobile | Apercu | 14px | 700 | 21px | normal |
| detail-mobile | Apercu | 18px | 700 | 27px | normal |

## Layout

The desktop feature occupies 472 × 230 CSS pixels. Its text uses 76px type with 91.2px leading. The navigation example uses 16px text and 8px 0px padding. The action occupies 90 × 40 CSS pixels including its 4px 16px padding.

### Spacing

Padding and gaps include 4px, 8px, 16px, 24px, 32px, 40px, 56px, 96px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, navigation, section, item, copy, link, caption, menu, menu-hover |
| 4px | action, detail, control, pointer, pointer-hover, action-mobile, detail-mobile |
| 8px | Additional page element |
| 16px | Additional page element |

## Components

### Course discovery and registration

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 472 × 230 | 0px | 0px | 0px |
| navigation | button | 73 × 41 | 8px 0px | 0px | 0px |
| action | a | 90 × 40 | 4px 16px | 4px | 2px |
| detail | a | 368 × 48 | 4px 16px | 4px | 2px |
| field-mobile | input | 358 × 90 | 32px 56px 32px 32px | 16px 16px 0px 0px | 1px |
| field | input | 1248 × 99 | 32px 56px 32px 32px | 16px 16px 0px 0px | 1px |
| section | h2 | 383 × 100 | 16px 0px | 0px | 0px |
| item | h3 | 185 × 34 | 0px | 0px | 0px |
| copy | p | 544 × 117 | 0px | 0px | 0px |
| link | a | 44 × 24 | 0px | 0px | 0px |
| control | button | 40 × 40 | 0px | 4px | 2px |
| caption | span | 56 × 25 | 0px | 0px | 0px |
| menu | button | 73 × 41 | 8px 0px | 0px | 0px |
| menu-hover | button | 73 × 41 | 8px 0px | 0px | 0px |
| pointer | a | 90 × 40 | 4px 16px | 4px | 2px |
| pointer-hover | a | 90 × 40 | 4px 16px | 4px | 2px |
| action-mobile | a | 67 × 32 | 4px 8px | 4px | 2px |
| detail-mobile | a | 322 × 48 | 4px 16px | 4px | 2px |

### Course search

Place the field on `{colors.field-base}`. The white fill has 4% opacity. Use white at 65% opacity for the placeholder and the 24px search icon, inset 32px from the right. Typed text is solid white. The upper corners have a 16px radius and the lower corners are square.

The 1px resting outline uses white at 20% opacity on the top and sides and solid white along the bottom. Hover changes all edges to `{colors.primary}`. Focus adds a 1px inset ring in the same yellow. At 390px the field is 90px tall, down from 99px at 1440px.

### Pointer states

Compare `menu` with `menu-hover` for the button element. Compare `pointer` with `pointer-hover` for the a element.

## Do's and Don'ts

- Preserve the contrast between the 76px feature and the 18px detail.
- Keep the action’s 4px radius and its 700 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| Course search | 22px | 16px | 1248 → 358 |
| action | 16px | 14px | 90 → 67 |
| detail | 18px | 18px | 368 → 322 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the Apercu navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to course discovery and registration in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
