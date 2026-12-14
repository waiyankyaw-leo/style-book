---
version: '1'
name: Twitch
description: Twitch gives account creation the violet fill. Search and channel navigation share a compact type scale.
colors:
  primary: '#9147ff'
  on-primary: '#ffffff'
  canvas: '#f7f7f8'
  ink: '#0e0e10'
  text-secondary: '#5c16c5'
  surface: '#ffffff'
  line: '#5c16c5'
  feature-ink: '#0e0e10'
  navigation-ink: '#0e0e10'
  detail-ink: '#0e0e10'
  detail-fill: '#ffffff'
  copy-ink: '#0e0e10'
  link-ink: '#5c16c5'
  control-ink: '#0e0e10'
  caption-ink: '#0e0e10'
  menu-ink: '#5c16c5'
  menu-hover-ink: '#772ce8'
  pointer-ink: '#0e0e10'
  pointer-fill: '#adadb638'
  pointer-hover-ink: '#0e0e10'
  pointer-hover-fill: '#acacb759'
  navigation-mobile-ink: '#0e0e10'
  action-mobile-ink: '#ffffff'
  action-mobile-fill: '#9147ff'
  feature-base: '#efeff1'
  nav-base: '#ffffff'
  action-base: '#9147ff'
  detail-base: '#ffffff'
  feature-label: '#0e0e10'
  canvas-dark: '#0e0e10'
  ink-dark: '#efeff1'
  text-secondary-dark: '#efeff1'
  surface-dark: '#0e0e10'
  line-dark: '#efeff1'
  navigation-ink-dark: '#efeff1'
  nav-base-dark: '#18181b'
  detail-ink-dark: '#efeff1'
  detail-fill-dark: '#18181b'
  detail-base-dark: '#18181b'
  copy-ink-dark: '#efeff1'
  link-ink-dark: '#bf94ff'
  control-ink-dark: '#efeff1'
  menu-ink-dark: '#bf94ff'
  pointer-ink-dark: '#efeff1'
  pointer-fill-dark: '#54545f61'
  navigation-mobile-ink-dark: '#efeff1'
typography:
  feature:
    fontFamily: Roobert
    fontSize: 14px
    fontWeight: 600
    lineHeight: 19.6px
  navigation:
    fontFamily: Roobert
    fontSize: 14px
    fontWeight: 400
    lineHeight: 19.6px
  action:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 600
    lineHeight: 19.6px
  detail:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
  copy:
    fontFamily: Roobert
    fontSize: 18px
    fontWeight: 500
    lineHeight: 19.8px
    letterSpacing: -0.18px
  link:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 19.6px
  control:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 600
    lineHeight: 19.6px
  caption:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 19.6px
  menu:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 19.6px
  menu-hover:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 19.6px
  pointer:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 600
    lineHeight: 19.6px
  pointer-hover:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 600
    lineHeight: 19.6px
  navigation-mobile:
    fontFamily: Roobert
    fontSize: 14px
    fontWeight: 400
    lineHeight: 19.6px
  action-mobile:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 600
    lineHeight: 19.6px
rounded:
  radius-0: 0px
  radius-9000: 9000px
spacing:
  space-1: 3px
  space-2: 4px
  space-3: 5px
  space-4: 8px
  space-5: 12px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-0}'
    height: 50px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-9000}'
    height: 32px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    backgroundColor: '{colors.detail-fill}'
    padding: 0px 12px
    height: 36px
  copy:
    typography: '{typography.copy}'
    textColor: '{colors.copy-ink}'
    rounded: '{rounded.radius-0}'
  link:
    typography: '{typography.link}'
    textColor: '{colors.link-ink}'
    rounded: '{rounded.radius-0}'
    height: 50px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-9000}'
    height: 32px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  menu:
    typography: '{typography.menu}'
    textColor: '{colors.menu-ink}'
    rounded: '{rounded.radius-0}'
    height: 50px
  menu-hover:
    typography: '{typography.menu-hover}'
    textColor: '{colors.menu-hover-ink}'
    rounded: '{rounded.radius-0}'
    height: 50px
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    height: 36px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    height: 36px
  navigation-mobile:
    typography: '{typography.navigation-mobile}'
    textColor: '{colors.navigation-mobile-ink}'
    rounded: '{rounded.radius-0}'
    height: 50px
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill}'
    rounded: '{rounded.radius-9000}'
    height: 32px
  nav-link-dark:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink-dark}'
    rounded: '{rounded.radius-0}'
    height: 50px
  detail-dark:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink-dark}'
    backgroundColor: '{colors.detail-fill-dark}'
    padding: 0px 12px
    height: 36px
  copy-dark:
    typography: '{typography.copy}'
    textColor: '{colors.copy-ink-dark}'
    rounded: '{rounded.radius-0}'
  link-dark:
    typography: '{typography.link}'
    textColor: '{colors.link-ink-dark}'
    rounded: '{rounded.radius-0}'
    height: 50px
  control-dark:
    typography: '{typography.control}'
    textColor: '{colors.control-ink-dark}'
    rounded: '{rounded.radius-9000}'
    height: 32px
  menu-dark:
    typography: '{typography.menu}'
    textColor: '{colors.menu-ink-dark}'
    rounded: '{rounded.radius-0}'
    height: 50px
  pointer-dark:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink-dark}'
    backgroundColor: '{colors.pointer-fill-dark}'
    height: 36px
  navigation-mobile-dark:
    typography: '{typography.navigation-mobile}'
    textColor: '{colors.navigation-mobile-ink-dark}'
    rounded: '{rounded.radius-0}'
    height: 50px
---

## Overview

Twitch gives account creation the violet fill. Search and channel navigation share a compact type scale.

This guide covers channel navigation and discovery. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Navigation Mobile Ink** (`{colors.navigation-mobile-ink}`): Navigation mobile text.
- **Action Mobile Ink** (`{colors.action-mobile-ink}`): Action mobile text.
- **Action Mobile Fill** (`{colors.action-mobile-fill}`): Action mobile fill.
- **Feature Base** (`{colors.feature-base}`): Example backdrop for the feature text.
- **Nav Base** (`{colors.nav-base}`): Example backdrop for navigation.
- **Action Base** (`{colors.action-base}`): Example backdrop for the action.
- **Detail Base** (`{colors.detail-base}`): Example backdrop for supporting text.
- **Feature Label** (`{colors.feature-label}`): Supporting text over the feature.

### Dark colors

- **Canvas Dark** (`{colors.canvas-dark}`): Page background in dark mode.
- **Ink Dark** (`{colors.ink-dark}`): High contrast type on the page in dark mode.
- **Text Secondary Dark** (`{colors.text-secondary-dark}`): Supporting type in the example in dark mode.
- **Surface Dark** (`{colors.surface-dark}`): Supporting surface in the example in dark mode.
- **Line Dark** (`{colors.line-dark}`): Divider color in the example in dark mode.
- **Navigation Ink Dark** (`{colors.navigation-ink-dark}`): Navigation text in dark mode.
- **Nav Base Dark** (`{colors.nav-base-dark}`): Example backdrop for navigation in dark mode.
- **Detail Ink Dark** (`{colors.detail-ink-dark}`): Detail text in dark mode.
- **Detail Fill Dark** (`{colors.detail-fill-dark}`): Detail fill in dark mode.
- **Detail Base Dark** (`{colors.detail-base-dark}`): Example backdrop for supporting text in dark mode.
- **Copy Ink Dark** (`{colors.copy-ink-dark}`): Copy text in dark mode.
- **Link Ink Dark** (`{colors.link-ink-dark}`): Link text in dark mode.
- **Control Ink Dark** (`{colors.control-ink-dark}`): Control text in dark mode.
- **Menu Ink Dark** (`{colors.menu-ink-dark}`): Menu text in dark mode.
- **Pointer Ink Dark** (`{colors.pointer-ink-dark}`): Pointer text in dark mode.
- **Pointer Fill Dark** (`{colors.pointer-fill-dark}`): Pointer fill in dark mode.
- **Navigation Mobile Ink Dark** (`{colors.navigation-mobile-ink-dark}`): Navigation mobile text in dark mode.

A transparent control inherits its surrounding surface. Example backdrops pair colors for legibility when campaign imagery is absent. The surface and divider roles describe the example composition.

## Typography

### Font Family

Roobert, Inter. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | Roobert | 14px | 600 | 19.6px | normal |
| navigation | Roobert | 14px | 400 | 19.6px | normal |
| action | Inter | 14px | 600 | 19.6px | normal |
| detail | Inter | 14px | 400 | 21px | normal |
| copy | Roobert | 18px | 500 | 19.8px | -0.18px |
| link | Inter | 14px | 400 | 19.6px | normal |
| control | Inter | 14px | 600 | 19.6px | normal |
| caption | Inter | 14px | 400 | 19.6px | normal |
| menu | Inter | 14px | 400 | 19.6px | normal |
| menu-hover | Inter | 14px | 400 | 19.6px | normal |
| pointer | Inter | 14px | 600 | 19.6px | normal |
| pointer-hover | Inter | 14px | 600 | 19.6px | normal |
| navigation-mobile | Roobert | 14px | 400 | 19.6px | normal |
| action-mobile | Inter | 14px | 600 | 19.6px | normal |

## Layout

The desktop feature occupies 216 × 20 CSS pixels. Its text uses 14px type with 19.6px leading. The navigation example uses 14px text and 0px padding. The action occupies 81 × 32 CSS pixels including its 0px padding.

### Spacing

Padding and gaps include 3px, 4px, 5px, 8px, 12px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

| Level | Treatment | Radius |
|---|---|---|
| detail | rgba(50, 50, 57, 0.62) 0px 0px 0px 1px inset | 8px 0px 0px 8px |

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, navigation, copy, link, caption, menu, menu-hover, navigation-mobile |
| 9000px | action, control, action-mobile |

## Components

### Channel navigation and discovery

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h3 | 216 × 20 | 0px | 0px | 0px |
| navigation | a | 60 × 50 | 0px | 0px | 0px |
| action | button | 81 × 32 | 0px | 9000px | 0px |
| detail | input | 356 × 36 | 0px 12px | 8px 0px 0px 8px | 0px |
| copy | p | 60 × 20 | 0px | 0px | 0px |
| link | a | 52 × 50 | 0px | 0px | 0px |
| control | button | 32 × 32 | 0px | 9000px | 0px |
| caption | span | 26 × 17 | 0px | 0px | 0px |
| menu | a | 52 × 50 | 0px | 0px | 0px |
| menu-hover | a | 52 × 50 | 0px | 0px | 0px |
| pointer | button | 36 × 36 | 0px | 0px 8px 8px 0px | 0px |
| pointer-hover | button | 36 × 36 | 0px | 0px 8px 8px 0px | 0px |
| navigation-mobile | a | 36 × 50 | 0px | 0px | 0px |
| action-mobile | button | 81 × 32 | 0px | 9000px | 0px |

### Pointer states

On the desktop “Browse” link, color changes from `rgb(14, 14, 16)` to `rgb(92, 22, 197)`.

Compare `menu` with `menu-hover` for the a element. Compare `pointer` with `pointer-hover` for the button element.

## Do's and Don'ts

- Preserve the contrast between the 14px feature and the 14px detail.
- Keep the action’s 9000px radius and its 600 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| navigation | 14px | 14px | 60 → 36 |
| action | 14px | 14px | 81 → 81 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the Roobert navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to channel navigation and discovery in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
