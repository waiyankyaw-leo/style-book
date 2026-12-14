---
version: '1'
name: Riot Games
description: Riot Games uses a compact red sign-in control beside uppercase navigation. News headlines take up the width below.
colors:
  primary: '#d13639'
  on-primary: '#111111'
  canvas: '#252423'
  ink: '#e7e6e3'
  text-secondary: '#ffffff'
  surface: '#252423'
  line: '#141212'
  feature-ink: '#f9f9f9'
  navigation-ink: '#f9f9f9'
  detail-ink: '#f9f9f9'
  detail-fill: '#82828233'
  field-ink: '#ffffff'
  section-ink: '#0a0a0a'
  item-ink: '#f9f9f9'
  copy-ink: '#f9f9f9'
  link-ink: '#d1363a'
  control-ink: '#141212'
  control-fill: '#f0f0f0'
  label-ink: '#ffffff'
  caption-ink: '#f9f9f9'
  menu-ink: '#d1363a'
  menu-hover-ink: '#2b2a29'
  pointer-ink: '#141212'
  pointer-fill: '#f0f0f0'
  pointer-hover-ink: '#141212'
  pointer-hover-fill: '#dcdcdc'
  feature-mobile-ink: '#f9f9f9'
  detail-mobile-ink: '#f9f9f9'
  detail-mobile-fill: '#82828233'
  feature-base: '#0a0a0a'
  nav-base: '#252423'
  action-base: '#d13639'
  detail-base: '#252423'
  feature-label: '#ffffff'
typography:
  feature:
    fontFamily: Riot Sans Latin
    fontSize: 48px
    fontWeight: 700
    lineHeight: 72px
    letterSpacing: -1.44px
  navigation:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: 600
    lineHeight: 15.6px
    letterSpacing: 1.04px
  action:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: 600
    letterSpacing: 0.96px
  detail:
    fontFamily: Inter V Latin
    fontSize: 13.008px
    fontWeight: 800
    lineHeight: 13.008px
    letterSpacing: -0.39024px
  field:
    fontFamily: Arial
    fontSize: 12px
    fontWeight: 700
  section:
    fontFamily: Riot Sans Latin
    fontSize: 48px
    fontWeight: 700
    lineHeight: 48px
    letterSpacing: -1.44px
  item:
    fontFamily: Inter V Latin
    fontSize: 31.008px
    fontWeight: 700
    lineHeight: 37.2096px
    letterSpacing: -0.93024px
  copy:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: 600
    lineHeight: 15.6px
    letterSpacing: 1.04px
  link:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 700
    letterSpacing: -0.48px
  control:
    fontFamily: Helvetica
    fontSize: 16px
    fontWeight: 700
    lineHeight: 16px
  label:
    fontFamily: Helvetica
    fontSize: 16px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: -0.48px
  caption:
    fontFamily: Inter V Latin
    fontSize: 13.008px
    fontWeight: 800
    lineHeight: 13.008px
    letterSpacing: -0.39024px
  menu:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 700
    letterSpacing: -0.48px
  menu-hover:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 700
    letterSpacing: -0.48px
  pointer:
    fontFamily: Helvetica
    fontSize: 16px
    fontWeight: 700
    lineHeight: 16px
  pointer-hover:
    fontFamily: Helvetica
    fontSize: 16px
    fontWeight: 700
    lineHeight: 16px
  feature-mobile:
    fontFamily: Riot Sans Latin
    fontSize: 31.008px
    fontWeight: 700
    lineHeight: 46.512px
    letterSpacing: -0.93024px
  detail-mobile:
    fontFamily: Inter V Latin
    fontSize: 13.008px
    fontWeight: 800
    lineHeight: 13.008px
    letterSpacing: -0.39024px
rounded:
  radius-0: 0px
  radius-25-6: 25.6px
  radius-6-5: 6.5px
  radius-4: 4px
  radius-8: 8px
  radius-24: 24px
spacing:
  space-1: 7.5px
  space-2: 8px
  space-3: 9.6px
  space-4: 10px
  space-5: 12px
  space-6: 16px
  space-7: 20px
  space-8: 22px
  space-9: 22.4px
  space-10: 48px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-0}'
    height: 66px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-25-6}'
    padding: 9.6px 22.4px
    height: 34px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    backgroundColor: '{colors.detail-fill}'
    rounded: '{rounded.radius-6-5}'
    padding: 8px 12px
    height: 29px
  field:
    typography: '{typography.field}'
    textColor: '{colors.field-ink}'
    rounded: '{rounded.radius-0}'
    height: 25px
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
    padding: 7.5px 16px
  link:
    typography: '{typography.link}'
    textColor: '{colors.link-ink}'
    rounded: '{rounded.radius-0}'
    height: 26px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    backgroundColor: '{colors.control-fill}'
    rounded: '{rounded.radius-4}'
    padding: 8px 12px
    height: 34px
  label:
    typography: '{typography.label}'
    textColor: '{colors.label-ink}'
    rounded: '{rounded.radius-0}'
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  menu:
    typography: '{typography.menu}'
    textColor: '{colors.menu-ink}'
    rounded: '{rounded.radius-0}'
    height: 26px
  menu-hover:
    typography: '{typography.menu-hover}'
    textColor: '{colors.menu-hover-ink}'
    rounded: '{rounded.radius-0}'
    height: 26px
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    rounded: '{rounded.radius-4}'
    padding: 8px 12px
    height: 34px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    rounded: '{rounded.radius-4}'
    padding: 8px 12px
    height: 34px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    backgroundColor: '{colors.detail-mobile-fill}'
    rounded: '{rounded.radius-6-5}'
    padding: 16px
    height: 45px
---

## Overview

Riot Games uses a compact red sign-in control beside uppercase navigation. News headlines take up the width below.

This guide covers news and game updates. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Field Ink** (`{colors.field-ink}`): Field text.
- **Section Ink** (`{colors.section-ink}`): Section text.
- **Item Ink** (`{colors.item-ink}`): Item text.
- **Copy Ink** (`{colors.copy-ink}`): Copy text.
- **Link Ink** (`{colors.link-ink}`): Link text.
- **Control Ink** (`{colors.control-ink}`): Control text.
- **Control Fill** (`{colors.control-fill}`): Control fill.
- **Label Ink** (`{colors.label-ink}`): Label text.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
- **Menu Ink** (`{colors.menu-ink}`): Menu text.
- **Menu Hover Ink** (`{colors.menu-hover-ink}`): Menu hover text.
- **Pointer Ink** (`{colors.pointer-ink}`): Pointer text.
- **Pointer Fill** (`{colors.pointer-fill}`): Pointer fill.
- **Pointer Hover Ink** (`{colors.pointer-hover-ink}`): Pointer hover text.
- **Pointer Hover Fill** (`{colors.pointer-hover-fill}`): Pointer hover fill.
- **Feature Mobile Ink** (`{colors.feature-mobile-ink}`): Feature mobile text.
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

Riot Sans Latin, Inter, Inter V Latin, Arial, Helvetica. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | Riot Sans Latin | 48px | 700 | 72px | -1.44px |
| navigation | Inter | 13px | 600 | 15.6px | 1.04px |
| action | Inter | 12px | 600 | normal | 0.96px |
| detail | Inter V Latin | 13.008px | 800 | 13.008px | -0.39024px |
| field | Arial | 12px | 700 | normal | normal |
| section | Riot Sans Latin | 48px | 700 | 48px | -1.44px |
| item | Inter V Latin | 31.008px | 700 | 37.2096px | -0.93024px |
| copy | Inter | 13px | 600 | 15.6px | 1.04px |
| link | Inter | 14px | 700 | normal | -0.48px |
| control | Helvetica | 16px | 700 | 16px | normal |
| label | Helvetica | 16px | 400 | 20px | -0.48px |
| caption | Inter V Latin | 13.008px | 800 | 13.008px | -0.39024px |
| menu | Inter | 14px | 700 | normal | -0.48px |
| menu-hover | Inter | 14px | 700 | normal | -0.48px |
| pointer | Helvetica | 16px | 700 | 16px | normal |
| pointer-hover | Helvetica | 16px | 700 | 16px | normal |
| feature-mobile | Riot Sans Latin | 31.008px | 700 | 46.512px | -0.93024px |
| detail-mobile | Inter V Latin | 13.008px | 800 | 13.008px | -0.39024px |

## Layout

The desktop feature occupies 414 × 72 CSS pixels. Its text uses 48px type with 72px leading. The navigation example uses 13px text and 0px padding. The action occupies 96 × 34 CSS pixels including its 9.6px 22.4px padding.

### Spacing

Padding and gaps include 7.5px, 8px, 9.6px, 10px, 12px, 16px, 20px, 22px, 22.4px, 48px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, navigation, field, section, item, copy, link, label, caption, menu, menu-hover, feature-mobile |
| 4px | control, pointer, pointer-hover |
| 6.5px | detail, detail-mobile |
| 8px | Additional page element |
| 24px | Additional page element |
| 25.6px | action |

## Components

### News and game updates

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h2 | 414 × 72 | 0px | 0px | 0px |
| navigation | a | 132 × 66 | 0px | 0px | 0px |
| action | a | 96 × 34 | 9.6px 22.4px | 25.6px | 0px |
| detail | a | 87 × 29 | 8px 12px | 6.5px | 0px |
| field | input | 109 × 25 | 0px | 0px | 0px |
| section | h2 | 560 × 48 | 0px | 0px | 0px |
| item | h3 | 754 × 74 | 0px | 0px | 0px |
| copy | p | 128 × 31 | 7.5px 16px | 0px | 0px |
| link | a | 38 × 26 | 0px | 0px | 0px |
| control | button | 240 × 34 | 8px 12px | 4px | 1px |
| label | label | 193 × 24 | 0px | 0px | 0px |
| caption | span | 63 × 16 | 0px | 0px | 0px |
| menu | a | 38 × 26 | 0px | 0px | 0px |
| menu-hover | a | 38 × 26 | 0px | 0px | 0px |
| pointer | button | 240 × 34 | 8px 12px | 4px | 1px |
| pointer-hover | button | 240 × 34 | 8px 12px | 4px | 1px |
| feature-mobile | h2 | 267 × 47 | 0px | 0px | 0px |
| detail-mobile | a | 95 × 45 | 16px | 6.5px | 0px |

### Pointer states

News gets a translucent gray highlight with 6.4px corners and a separate 4px red bar below the label. The white type keeps its color.

Compare `menu` with `menu-hover` for the a element. Compare `pointer` with `pointer-hover` for the button element.

## Do's and Don'ts

- Preserve the contrast between the 48px feature and the 13.008px detail.
- Keep the action’s 25.6px radius and its 600 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 48px | 31.008px | 414 → 267 |
| detail | 13.008px | 13.008px | 87 → 95 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the Inter navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to news and game updates in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and other motion timing are outside this guide. The sample layout is illustrative.
