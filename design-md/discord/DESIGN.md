---
version: '1'
name: Discord
description: Discord pairs tightly packed display lettering with a more open reading face. The download and browser actions
  use different fills.
colors:
  primary: '#5865f2'
  on-primary: '#ffffff'
  canvas: '#1a2081'
  ink: '#ffffff'
  text-secondary: '#ffffff'
  surface: '#1a2081'
  line: '#ffffff'
  feature-ink: '#ffffff'
  navigation-ink: '#ffffff'
  detail-ink: '#ffffff'
  section-ink: '#ffffff'
  item-ink: '#ffffffb3'
  copy-ink: '#ffffff'
  link-ink: '#000000'
  link-fill: '#ffffff'
  caption-ink: '#ffffff'
  menu-ink: '#ffffff'
  menu-hover-ink: '#ffffff'
  menu-hover-fill: '#5865f2'
  pointer-ink: '#000000'
  pointer-fill: '#ffffff'
  pointer-hover-ink: '#000000'
  pointer-hover-fill: '#c7c8ce'
  feature-mobile-ink: '#ffffff'
  action-mobile-ink: '#ffffff'
  action-mobile-fill: '#5865f2'
  detail-mobile-ink: '#ffffff'
  feature-base: '#1a2081'
  nav-base: '#1a2081'
  action-base: '#5865f2'
  detail-base: '#1a2081'
  feature-label: '#ffffff'
typography:
  feature:
    fontFamily: Abcgintodiscordnord
    fontSize: 56px
    fontWeight: 700
    lineHeight: 48px
    letterSpacing: -0.56px
  navigation:
    fontFamily: Abcgintodiscord
    fontSize: 16px
    fontWeight: 500
    lineHeight: 19.2px
  action:
    fontFamily: Abcgintodiscord
    fontSize: 20px
    fontWeight: 400
    lineHeight: 26px
    letterSpacing: 0.25px
  detail:
    fontFamily: Abcgintodiscord
    fontSize: 20px
    fontWeight: 400
    lineHeight: 26px
    letterSpacing: 0.32px
  section:
    fontFamily: Abcgintodiscordnord
    fontSize: 36px
    fontWeight: 800
    lineHeight: 33.48px
    letterSpacing: -0.36px
  item:
    fontFamily: Abcgintodiscord
    fontSize: 16px
    fontWeight: 400
    lineHeight: 20px
  copy:
    fontFamily: Abcgintodiscord
    fontSize: 20px
    fontWeight: 400
    lineHeight: 26px
    letterSpacing: 0.32px
  link:
    fontFamily: Abcgintodiscord
    fontSize: 16px
    fontWeight: 500
    lineHeight: 19.2px
    letterSpacing: 0.25px
  caption:
    fontFamily: Abcgintodiscord
    fontSize: 16px
    fontWeight: 500
    lineHeight: 19.2px
  menu:
    fontFamily: Abcgintodiscord
    fontSize: 16px
    fontWeight: 500
    lineHeight: 19.2px
  menu-hover:
    fontFamily: Abcgintodiscord
    fontSize: 16px
    fontWeight: 500
    lineHeight: 19.2px
  pointer:
    fontFamily: Abcgintodiscord
    fontSize: 16px
    fontWeight: 500
    lineHeight: 19.2px
    letterSpacing: 0.25px
  pointer-hover:
    fontFamily: Abcgintodiscord
    fontSize: 16px
    fontWeight: 500
    lineHeight: 19.2px
    letterSpacing: 0.25px
  feature-mobile:
    fontFamily: Abcgintodiscordnord
    fontSize: 27px
    fontWeight: 700
    lineHeight: 24px
    letterSpacing: -0.27px
  action-mobile:
    fontFamily: Abcgintodiscord
    fontSize: 18px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: 0.25px
  detail-mobile:
    fontFamily: Abcgintodiscord
    fontSize: 16px
    fontWeight: 400
    lineHeight: 20.8px
    letterSpacing: 0.32px
rounded:
  radius-0: 0px
  radius-12: 12px
  radius-16: 16px
spacing:
  space-1: 4px
  space-2: 8px
  space-3: 10px
  space-4: 11.2px
  space-5: 12px
  space-6: 15px
  space-7: 16px
  space-8: 17.5px
  space-9: 19.5px
  space-10: 20px
  space-11: 24px
  space-12: 56px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-12}'
    padding: 10px 16px
    height: 39px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-12}'
    padding: 19.5px 24px
    height: 65px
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
    padding: 0px 20px 0px 0px
  link:
    typography: '{typography.link}'
    textColor: '{colors.link-ink}'
    backgroundColor: '{colors.link-fill}'
    rounded: '{rounded.radius-16}'
    padding: 10px 16px
    height: 39px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  menu:
    typography: '{typography.menu}'
    textColor: '{colors.menu-ink}'
    rounded: '{rounded.radius-12}'
    padding: 10px 16px
    height: 39px
  menu-hover:
    typography: '{typography.menu-hover}'
    textColor: '{colors.menu-hover-ink}'
    backgroundColor: '{colors.menu-hover-fill}'
    rounded: '{rounded.radius-12}'
    padding: 10px 16px
    height: 39px
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    rounded: '{rounded.radius-16}'
    padding: 10px 16px
    height: 39px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    rounded: '{rounded.radius-16}'
    padding: 10px 16px
    height: 39px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill}'
    rounded: '{rounded.radius-12}'
    padding: 16.7px 24px
    height: 56px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 16px 0px 0px
---

## Overview

Discord pairs tightly packed display lettering with a more open reading face. The download and browser actions use different fills.

This guide covers group conversations and app downloads. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Link Fill** (`{colors.link-fill}`): Link fill.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
- **Menu Ink** (`{colors.menu-ink}`): Menu text.
- **Menu Hover Ink** (`{colors.menu-hover-ink}`): Menu hover text.
- **Menu Hover Fill** (`{colors.menu-hover-fill}`): Menu hover fill.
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

Abcgintodiscordnord, Abcgintodiscord. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | Abcgintodiscordnord | 56px | 700 | 48px | -0.56px |
| navigation | Abcgintodiscord | 16px | 500 | 19.2px | normal |
| action | Abcgintodiscord | 20px | 400 | 26px | 0.25px |
| detail | Abcgintodiscord | 20px | 400 | 26px | 0.32px |
| section | Abcgintodiscordnord | 36px | 800 | 33.48px | -0.36px |
| item | Abcgintodiscord | 16px | 400 | 20px | normal |
| copy | Abcgintodiscord | 20px | 400 | 26px | 0.32px |
| link | Abcgintodiscord | 16px | 500 | 19.2px | 0.25px |
| caption | Abcgintodiscord | 16px | 500 | 19.2px | normal |
| menu | Abcgintodiscord | 16px | 500 | 19.2px | normal |
| menu-hover | Abcgintodiscord | 16px | 500 | 19.2px | normal |
| pointer | Abcgintodiscord | 16px | 500 | 19.2px | 0.25px |
| pointer-hover | Abcgintodiscord | 16px | 500 | 19.2px | 0.25px |
| feature-mobile | Abcgintodiscordnord | 27px | 700 | 24px | -0.27px |
| action-mobile | Abcgintodiscord | 18px | 400 | 24px | 0.25px |
| detail-mobile | Abcgintodiscord | 16px | 400 | 20.8px | 0.32px |

## Layout

The desktop feature occupies 491 × 144 CSS pixels. Its text uses 56px type with 48px leading. The navigation example uses 16px text and 10px 16px padding. The action occupies 326 × 65 CSS pixels including its 19.5px 24px padding.

### Spacing

Padding and gaps include 4px, 8px, 10px, 11.2px, 12px, 15px, 16px, 17.5px, 19.5px, 20px, 24px, 56px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, detail, section, item, copy, caption, feature-mobile, detail-mobile |
| 12px | navigation, action, menu, menu-hover, action-mobile |
| 16px | link, pointer, pointer-hover |

## Components

### Group conversations and app downloads

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 491 × 144 | 0px | 0px | 0px |
| navigation | a | 109 × 39 | 10px 16px | 12px | 0px |
| action | button | 326 × 65 | 19.5px 24px | 12px | 0px |
| detail | p | 491 × 104 | 0px | 0px | 0px |
| section | h2 | 384 × 100 | 0px | 0px | 0px |
| item | h3 | 200 × 20 | 0px | 0px | 0px |
| copy | p | 384 × 156 | 0px 20px 0px 0px | 0px | 0px |
| link | a | 80 × 39 | 10px 16px | 16px | 0px |
| caption | span | 65 × 16 | 0px | 0px | 0px |
| menu | a | 109 × 39 | 10px 16px | 12px | 0px |
| menu-hover | a | 109 × 39 | 10px 16px | 12px | 0px |
| pointer | a | 80 × 39 | 10px 16px | 16px | 0px |
| pointer-hover | a | 80 × 39 | 10px 16px | 16px | 0px |
| feature-mobile | h1 | 325 × 72 | 0px | 0px | 0px |
| action-mobile | button | 299 × 56 | 16.7px 24px | 12px | 0px |
| detail-mobile | p | 325 × 83 | 0px 16px 0px 0px | 0px | 0px |

### Pointer states

On the desktop “Download” link, background-color changes from `rgba(0, 0, 0, 0)` to `rgb(88, 101, 242)`.

Compare `menu` with `menu-hover` for the a element. Compare `pointer` with `pointer-hover` for the a element.

## Do's and Don'ts

- Preserve the contrast between the 56px feature and the 20px detail.
- Keep the action’s 12px radius and its 400 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 56px | 27px | 491 → 325 |
| action | 20px | 18px | 326 → 299 |
| detail | 20px | 16px | 491 → 325 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the Abcgintodiscord navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to group conversations and app downloads in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
