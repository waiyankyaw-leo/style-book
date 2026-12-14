---
version: '1'
name: Threads
description: Threads separates a compact feed heading from the black login control. Small navigation labels leave the center
  of the page open.
colors:
  primary: '#000000'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#000000'
  text-secondary: '#385898'
  surface: '#ffffff'
  line: '#000000'
  feature-ink: '#000000'
  navigation-ink: '#385898'
  detail-ink: '#000000'
  link-ink: '#385898'
  caption-ink: '#000000'
  action-mobile-ink: '#ffffff'
  action-mobile-fill: '#000000'
  feature-base: '#ffffff'
  nav-base: '#ffffff'
  action-base: '#000000'
  detail-base: '#ffffff'
  feature-label: '#000000'
  canvas-dark: '#101010'
  ink-dark: '#f3f5f7'
  text-secondary-dark: '#f3f5f7'
  surface-dark: '#101010'
  line-dark: '#f3f5f7'
  feature-ink-dark: '#f3f5f7'
  feature-base-dark: '#101010'
  on-primary-dark: '#000000'
  primary-dark: '#ffffff'
  action-base-dark: '#ffffff'
  detail-ink-dark: '#f3f5f7'
  detail-base-dark: '#101010'
  caption-ink-dark: '#f3f5f7'
  action-mobile-ink-dark: '#000000'
  action-mobile-fill-dark: '#ffffff'
  feature-label-dark: '#ffffff'
typography:
  feature:
    fontFamily: system-ui
    fontSize: 20px
    fontWeight: 600
    lineHeight: 25px
  navigation:
    fontFamily: system-ui
    fontSize: 15px
    fontWeight: 400
    lineHeight: 21px
  action:
    fontFamily: system-ui
    fontSize: 15px
    fontWeight: 600
    lineHeight: 21px
  detail:
    fontFamily: system-ui
    fontSize: 15px
    fontWeight: 400
    lineHeight: 21px
  link:
    fontFamily: system-ui
    fontSize: 15px
    fontWeight: 400
    lineHeight: 21px
  caption:
    fontFamily: system-ui
    fontSize: 15px
    fontWeight: 600
    lineHeight: 21px
  action-mobile:
    fontFamily: system-ui
    fontSize: 15px
    fontWeight: 600
    lineHeight: 21px
rounded:
  radius-0: 0px
  radius-10: 10px
spacing:
  space-1: 16px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-0}'
    height: 32px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-10}'
    padding: 0px 16px
    height: 34px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    rounded: '{rounded.radius-0}'
  link:
    typography: '{typography.link}'
    textColor: '{colors.link-ink}'
    rounded: '{rounded.radius-0}'
    height: 25px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill}'
    rounded: '{rounded.radius-10}'
    padding: 0px 16px
    height: 34px
  feature-dark:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink-dark}'
    rounded: '{rounded.radius-0}'
  button-primary-dark:
    typography: '{typography.action}'
    textColor: '{colors.on-primary-dark}'
    backgroundColor: '{colors.primary-dark}'
    rounded: '{rounded.radius-10}'
    padding: 0px 16px
    height: 34px
  detail-dark:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink-dark}'
    rounded: '{rounded.radius-0}'
  caption-dark:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink-dark}'
    rounded: '{rounded.radius-0}'
  action-mobile-dark:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink-dark}'
    backgroundColor: '{colors.action-mobile-fill-dark}'
    rounded: '{rounded.radius-10}'
    padding: 0px 16px
    height: 34px
---

## Overview

Threads separates a compact feed heading from the black login control. Small navigation labels leave the center of the page open.

This guide covers signed-out feeds and account access. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Link Ink** (`{colors.link-ink}`): Link text.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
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
- **Feature Ink Dark** (`{colors.feature-ink-dark}`): Feature text in dark mode.
- **Feature Base Dark** (`{colors.feature-base-dark}`): Example backdrop for the feature text in dark mode.
- **On Primary Dark** (`{colors.on-primary-dark}`): Action label in dark mode.
- **Primary Dark** (`{colors.primary-dark}`): Action fill in dark mode.
- **Action Base Dark** (`{colors.action-base-dark}`): Example backdrop for the action in dark mode.
- **Detail Ink Dark** (`{colors.detail-ink-dark}`): Detail text in dark mode.
- **Detail Base Dark** (`{colors.detail-base-dark}`): Example backdrop for supporting text in dark mode.
- **Caption Ink Dark** (`{colors.caption-ink-dark}`): Caption text in dark mode.
- **Action Mobile Ink Dark** (`{colors.action-mobile-ink-dark}`): Action mobile text in dark mode.
- **Action Mobile Fill Dark** (`{colors.action-mobile-fill-dark}`): Action mobile fill in dark mode.
- **Feature Label Dark** (`{colors.feature-label-dark}`): Supporting text over the feature in dark mode.

A transparent control inherits its surrounding surface. Example backdrops pair colors for legibility when campaign imagery is absent. The surface and divider roles describe the example composition.

## Typography

### Font Family

system-ui. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | system-ui | 20px | 600 | 25px | normal |
| navigation | system-ui | 15px | 400 | 21px | normal |
| action | system-ui | 15px | 600 | 21px | normal |
| detail | system-ui | 15px | 400 | 21px | normal |
| link | system-ui | 15px | 400 | 21px | normal |
| caption | system-ui | 15px | 600 | 21px | normal |
| action-mobile | system-ui | 15px | 600 | 21px | normal |

## Layout

The desktop feature occupies 55 × 25 CSS pixels. Its text uses 20px type with 25px leading. The navigation example uses 15px text and 0px padding. The action occupies 200 × 34 CSS pixels including its 0px 16px padding.

### Spacing

Padding and gaps include 16px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, navigation, detail, link, caption |
| 10px | action, action-mobile |

## Components

### Signed-out feeds and account access

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 55 × 25 | 0px | 0px | 0px |
| navigation | a | 200 × 32 | 0px | 0px | 0px |
| action | a | 200 × 34 | 0px 16px | 10px | 1px |
| detail | span | 154 × 21 | 0px | 0px | 0px |
| link | a | 55 × 25 | 0px | 0px | 0px |
| caption | span | 154 × 21 | 0px | 0px | 0px |
| action-mobile | a | 76 × 34 | 0px 16px | 10px | 1px |

### Pointer states

The desktop Search row highlights its 200 × 32px inner container with a 3.5% black fill and 8px corners. The light label stays black. The dark variant uses an 8% white fill and #f3f5f7 text with the same corner radius.

## Do's and Don'ts

- Preserve the contrast between the 20px feature and the 15px detail.
- Keep the action’s 10px radius and its 600 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| action | 15px | 15px | 200 → 76 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the system-ui navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to signed-out feeds and account access in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and other motion timing are outside this guide. The sample layout is illustrative.
