---
version: '1'
name: Substack
description: Substack uses a serif invitation above the feed. Orange distinguishes the publishing action from the topic links.
colors:
  primary: '#ff6719'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#363737'
  text-secondary: '#1a1a1a'
  surface: '#f5f5f5'
  line: '#363737'
  feature-ink: '#ffffff'
  navigation-ink: '#ffffff'
  navigation-fill: '#363737'
  detail-ink: '#111111'
  detail-fill: '#ffffff'
  link-ink: '#363737'
  control-ink: '#363737'
  caption-ink: '#ffe6d6'
  pointer-ink: '#ffffff'
  pointer-fill: '#ff6719'
  pointer-hover-ink: '#ffffff'
  pointer-hover-fill: '#d74d00'
  feature-mobile-ink: '#ffffff'
  navigation-mobile-ink: '#ffffff'
  navigation-mobile-fill: '#363737'
  detail-mobile-ink: '#111111'
  detail-mobile-fill: '#ffffff'
  feature-base: '#0e0e10'
  nav-base: '#363737'
  action-base: '#0e0e10'
  detail-base: '#ffffff'
  feature-label: '#ffffff'
  canvas-dark: '#161718'
  ink-dark: '#eeeeee'
  text-secondary-dark: '#eeeeee'
  surface-dark: '#161718'
  line-dark: '#eeeeee'
  feature-base-dark: '#161718'
  navigation-ink-dark: '#161718'
  navigation-fill-dark: '#eeeeee'
  nav-base-dark: '#eeeeee'
  action-base-dark: '#161718'
  link-ink-dark: '#eeeeee'
  control-ink-dark: '#eeeeee'
  navigation-mobile-ink-dark: '#161718'
  navigation-mobile-fill-dark: '#eeeeee'
typography:
  feature:
    fontFamily: Cahuenga
    fontSize: 60.34px
    fontWeight: 400
    lineHeight: 66.736px
  navigation:
    fontFamily: system-ui
    fontSize: 14px
    fontWeight: 600
  action:
    fontFamily: system-ui
    fontSize: 15px
    fontWeight: 600
    lineHeight: 20px
  detail:
    fontFamily: system-ui
    fontSize: 15px
    fontWeight: 600
  link:
    fontFamily: system-ui
    fontSize: 19px
    fontWeight: 400
  control:
    fontFamily: system-ui
    fontSize: 15px
    fontWeight: 600
    lineHeight: 20px
  caption:
    fontFamily: system-ui
    fontSize: 13.5px
    fontWeight: 400
    lineHeight: 13.5px
  pointer:
    fontFamily: system-ui
    fontSize: 15px
    fontWeight: 600
    lineHeight: 20px
  pointer-hover:
    fontFamily: system-ui
    fontSize: 15px
    fontWeight: 600
    lineHeight: 20px
  feature-mobile:
    fontFamily: Cahuenga
    fontSize: 32px
    fontWeight: 400
    lineHeight: 35.392px
  navigation-mobile:
    fontFamily: system-ui
    fontSize: 14px
    fontWeight: 600
  detail-mobile:
    fontFamily: system-ui
    fontSize: 15px
    fontWeight: 600
rounded:
  radius-0: 0px
  radius-999: 999px
  radius-8: 8px
  radius-12: 12px
  radius-4: 4px
  radius-9999: 9999px
  radius-20: 20px
spacing:
  space-1: 2px
  space-2: 6px
  space-3: 8px
  space-4: 10px
  space-5: 12px
  space-6: 16px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    backgroundColor: '{colors.navigation-fill}'
    rounded: '{rounded.radius-999}'
    padding: 0px 16px
    height: 42px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-8}'
    padding: 0px 16px
    height: 40px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    backgroundColor: '{colors.detail-fill}'
    rounded: '{rounded.radius-12}'
    padding: 0px 16px
  link:
    typography: '{typography.link}'
    textColor: '{colors.link-ink}'
    rounded: '{rounded.radius-0}'
    height: 24px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-8}'
    padding: 0px 16px
    height: 40px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    rounded: '{rounded.radius-8}'
    padding: 0px 16px
    height: 40px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    rounded: '{rounded.radius-8}'
    padding: 0px 16px
    height: 40px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
    height: 71px
  navigation-mobile:
    typography: '{typography.navigation-mobile}'
    textColor: '{colors.navigation-mobile-ink}'
    backgroundColor: '{colors.navigation-mobile-fill}'
    rounded: '{rounded.radius-999}'
    padding: 0px 16px
    height: 42px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    backgroundColor: '{colors.detail-mobile-fill}'
    rounded: '{rounded.radius-12}'
    padding: 0px 16px
  nav-link-dark:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink-dark}'
    backgroundColor: '{colors.navigation-fill-dark}'
    rounded: '{rounded.radius-999}'
    padding: 0px 16px
    height: 42px
  link-dark:
    typography: '{typography.link}'
    textColor: '{colors.link-ink-dark}'
    rounded: '{rounded.radius-0}'
    height: 24px
  control-dark:
    typography: '{typography.control}'
    textColor: '{colors.control-ink-dark}'
    rounded: '{rounded.radius-8}'
    padding: 0px 16px
    height: 40px
  navigation-mobile-dark:
    typography: '{typography.navigation-mobile}'
    textColor: '{colors.navigation-mobile-ink-dark}'
    backgroundColor: '{colors.navigation-mobile-fill-dark}'
    rounded: '{rounded.radius-999}'
    padding: 0px 16px
    height: 42px
---

## Overview

Substack uses a serif invitation above the feed. Orange distinguishes the publishing action from the topic links.

This guide covers publishing and reader discovery. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Detail Fill** (`{colors.detail-fill}`): Detail fill.
- **Link Ink** (`{colors.link-ink}`): Link text.
- **Control Ink** (`{colors.control-ink}`): Control text.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
- **Pointer Ink** (`{colors.pointer-ink}`): Pointer text.
- **Pointer Fill** (`{colors.pointer-fill}`): Pointer fill.
- **Pointer Hover Ink** (`{colors.pointer-hover-ink}`): Pointer hover text.
- **Pointer Hover Fill** (`{colors.pointer-hover-fill}`): Pointer hover fill.
- **Feature Mobile Ink** (`{colors.feature-mobile-ink}`): Feature mobile text.
- **Navigation Mobile Ink** (`{colors.navigation-mobile-ink}`): Navigation mobile text.
- **Navigation Mobile Fill** (`{colors.navigation-mobile-fill}`): Navigation mobile fill.
- **Detail Mobile Ink** (`{colors.detail-mobile-ink}`): Detail mobile text.
- **Detail Mobile Fill** (`{colors.detail-mobile-fill}`): Detail mobile fill.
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
- **Feature Base Dark** (`{colors.feature-base-dark}`): Example backdrop for the feature text in dark mode.
- **Navigation Ink Dark** (`{colors.navigation-ink-dark}`): Navigation text in dark mode.
- **Navigation Fill Dark** (`{colors.navigation-fill-dark}`): Navigation fill in dark mode.
- **Nav Base Dark** (`{colors.nav-base-dark}`): Example backdrop for navigation in dark mode.
- **Action Base Dark** (`{colors.action-base-dark}`): Example backdrop for the action in dark mode.
- **Link Ink Dark** (`{colors.link-ink-dark}`): Link text in dark mode.
- **Control Ink Dark** (`{colors.control-ink-dark}`): Control text in dark mode.
- **Navigation Mobile Ink Dark** (`{colors.navigation-mobile-ink-dark}`): Navigation mobile text in dark mode.
- **Navigation Mobile Fill Dark** (`{colors.navigation-mobile-fill-dark}`): Navigation mobile fill in dark mode.

A transparent control inherits its surrounding surface. Example backdrops pair colors for legibility when campaign imagery is absent. The surface and divider roles describe the example composition.

## Typography

### Font Family

Cahuenga, system-ui. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | Cahuenga | 60.34px | 400 | 66.736px | normal |
| navigation | system-ui | 14px | 600 | normal | normal |
| action | system-ui | 15px | 600 | 20px | normal |
| detail | system-ui | 15px | 600 | normal | normal |
| link | system-ui | 19px | 400 | normal | normal |
| control | system-ui | 15px | 600 | 20px | normal |
| caption | system-ui | 13.5px | 400 | 13.5px | normal |
| pointer | system-ui | 15px | 600 | 20px | normal |
| pointer-hover | system-ui | 15px | 600 | 20px | normal |
| feature-mobile | Cahuenga | 32px | 400 | 35.392px | normal |
| navigation-mobile | system-ui | 14px | 600 | normal | normal |
| detail-mobile | system-ui | 15px | 600 | normal | normal |

## Layout

The desktop feature occupies 540 × 133 CSS pixels. Its text uses 60.34px type with 66.736px leading. The navigation example uses 14px text and 0px 16px padding. The action occupies 164 × 40 CSS pixels including its 0px 16px padding.

### Spacing

Padding and gaps include 2px, 6px, 8px, 10px, 12px, 16px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

| Level | Treatment | Radius |
|---|---|---|
| action | rgba(255, 255, 255, 0.2) 0px 1px 0px 0px inset, rgba(0, 0, 0, 0.1) 0px -1px 0px 0px inset | 8px |
| detail | rgba(0, 0, 0, 0.12) 0px 1px 2px 0px, rgba(0, 0, 0, 0.4) 0px 8px 24px -12px | 12px |
| pointer | rgba(255, 255, 255, 0.2) 0px 1px 0px 0px inset, rgba(0, 0, 0, 0.1) 0px -1px 0px 0px inset | 8px |
| pointer-hover | rgba(255, 255, 255, 0.2) 0px 1px 0px 0px inset, rgba(0, 0, 0, 0.1) 0px -1px 0px 0px inset | 8px |

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, link, caption, feature-mobile |
| 4px | Additional page element |
| 8px | action, control, pointer, pointer-hover |
| 12px | detail, detail-mobile |
| 20px | Additional page element |
| 999px | navigation, navigation-mobile |
| 9999px | Additional page element |

## Components

### Publishing and reader discovery

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | a | 540 × 133 | 0px | 0px | 0px |
| navigation | a | 51 × 42 | 0px 16px | 999px | 1px |
| action | button | 164 × 40 | 0px 16px | 8px | 0px |
| detail | span | 124 × 48 | 0px 16px | 12px | 0px |
| link | a | 139 × 24 | 0px | 0px | 0px |
| control | button | 79 × 40 | 0px 16px | 8px | 0px |
| caption | span | 540 × 40 | 0px | 0px | 0px |
| pointer | button | 164 × 40 | 0px 16px | 8px | 0px |
| pointer-hover | button | 164 × 40 | 0px 16px | 8px | 0px |
| feature-mobile | a | 310 × 71 | 0px | 0px | 0px |
| navigation-mobile | a | 51 × 42 | 0px 16px | 999px | 1px |
| detail-mobile | span | 124 × 48 | 0px 16px | 12px | 0px |

### Pointer states

On the desktop “Start your Substack” action, background-color changes from `rgb(255, 103, 25)` to `rgb(215, 77, 0)`.

Compare `pointer` with `pointer-hover` for the button element.

## Do's and Don'ts

- Preserve the contrast between the 60.34px feature and the 15px detail.
- Keep the action’s 8px radius and its 600 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 60.34px | 32px | 540 → 310 |
| navigation | 14px | 14px | 51 → 51 |
| detail | 15px | 15px | 124 → 124 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the system-ui navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to publishing and reader discovery in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
