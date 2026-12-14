---
version: '1'
name: Apple Music
description: Apple Music keeps player navigation and queue labels close in size. Regional links and footer details sit a step
  below.
colors:
  primary: '#000000'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#000000'
  text-secondary: '#000000'
  surface: '#fbfbfb'
  line: '#707070'
  feature-ink: '#000000e0'
  selection: '#1f1f1f0a'
  selection-dark: '#ffffff0d'
  navigation-ink: '#000000e0'
  detail-ink: '#0000008f'
  link-ink: '#000000e0'
  control-ink: '#000000e0'
  caption-ink: '#000000e0'
  footer-ink: '#000000e0'
  footer-fill: '#fbfbfb'
  navigation-mobile-ink: '#000000e0'
  action-mobile-ink: '#ffffff'
  action-mobile-fill: '#000000'
  detail-mobile-ink: '#0000008f'
  feature-base: '#ffffff'
  nav-base: '#ffffff'
  action-base: '#000000'
  detail-base: '#fbfbfb'
  feature-label: '#000000'
  canvas-dark: '#1f1f1f'
  ink-dark: '#ffffffeb'
  text-secondary-dark: '#ffffffeb'
  surface-dark: '#1f1f1f'
  line-dark: '#ffffffeb'
  feature-ink-dark: '#ffffffeb'
  feature-base-dark: '#1f1f1f'
  navigation-ink-dark: '#ffffffeb'
  nav-base-dark: '#1f1f1f'
  on-primary-dark: '#000000'
  primary-dark: '#ffffff'
  action-base-dark: '#ffffff'
  detail-ink-dark: '#ffffffa3'
  detail-base-dark: '#323232'
  link-ink-dark: '#ffffffeb'
  control-ink-dark: '#ffffffeb'
  caption-ink-dark: '#ffffffeb'
  footer-ink-dark: '#ffffffeb'
  footer-fill-dark: '#323232'
  action-mobile-ink-dark: '#000000'
  action-mobile-fill-dark: '#ffffff'
  feature-label-dark: '#ffffff'
typography:
  feature:
    fontFamily: -apple-system
    fontSize: 13px
    fontWeight: 400
    lineHeight: 16px
  navigation:
    fontFamily: -apple-system
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20.0003px
  action:
    fontFamily: -apple-system
    fontSize: 14px
    fontWeight: 400
    lineHeight: 17.2308px
  detail:
    fontFamily: -apple-system
    fontSize: 11px
    fontWeight: 400
    lineHeight: 14px
  link:
    fontFamily: -apple-system
    fontSize: 13px
    fontWeight: 400
    lineHeight: 16px
  control:
    fontFamily: -apple-system
    fontSize: 13px
    fontWeight: 400
    lineHeight: 16px
  caption:
    fontFamily: -apple-system
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20.0003px
  footer:
    fontFamily: -apple-system
    fontSize: 11px
    fontWeight: 400
    lineHeight: 14px
  navigation-mobile:
    fontFamily: -apple-system
    fontSize: 16px
    fontWeight: 600
    lineHeight: 22px
  action-mobile:
    fontFamily: -apple-system
    fontSize: 14px
    fontWeight: 400
    lineHeight: 17.2308px
  detail-mobile:
    fontFamily: -apple-system
    fontSize: 10px
    fontWeight: 400
    lineHeight: 13px
rounded:
  radius-0: 0px
  radius-1000: 1000px
  radius-8: 8px
  radius-4: 4px
  radius-7: 7px
spacing:
  space-1: 3px
  space-2: 4px
  space-3: 10px
  space-4: 14px
  space-5: 16px
  space-6: 30px
  space-7: 40px
  space-8: 90px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
    height: 24px
  nav-selected:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    backgroundColor: '{colors.selection}'
    rounded: '{rounded.radius-8}'
    height: 36px
  nav-selected-dark:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink-dark}'
    backgroundColor: '{colors.selection-dark}'
    rounded: '{rounded.radius-8}'
    height: 36px
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-0}'
    padding: 4px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-1000}'
    padding: 0px 16px
    height: 36px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    rounded: '{rounded.radius-0}'
  link:
    typography: '{typography.link}'
    textColor: '{colors.link-ink}'
    rounded: '{rounded.radius-0}'
    height: 24px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-0}'
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
    padding: 4px
  footer:
    typography: '{typography.footer}'
    textColor: '{colors.footer-ink}'
    backgroundColor: '{colors.footer-fill}'
    rounded: '{rounded.radius-0}'
    padding: 14px 40px 90px 300px
  navigation-mobile:
    typography: '{typography.navigation-mobile}'
    textColor: '{colors.navigation-mobile-ink}'
    rounded: '{rounded.radius-0}'
    padding: 4px
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill}'
    rounded: '{rounded.radius-1000}'
    padding: 0px 16px
    height: 36px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
  feature-dark:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink-dark}'
    rounded: '{rounded.radius-0}'
    height: 24px
  nav-link-dark:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink-dark}'
    rounded: '{rounded.radius-0}'
    padding: 4px
  button-primary-dark:
    typography: '{typography.action}'
    textColor: '{colors.on-primary-dark}'
    backgroundColor: '{colors.primary-dark}'
    rounded: '{rounded.radius-1000}'
    padding: 0px 16px
    height: 36px
  detail-dark:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink-dark}'
    rounded: '{rounded.radius-0}'
  link-dark:
    typography: '{typography.link}'
    textColor: '{colors.link-ink-dark}'
    rounded: '{rounded.radius-0}'
    height: 24px
  control-dark:
    typography: '{typography.control}'
    textColor: '{colors.control-ink-dark}'
    rounded: '{rounded.radius-0}'
  caption-dark:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink-dark}'
    rounded: '{rounded.radius-0}'
    padding: 4px
  footer-dark:
    typography: '{typography.footer}'
    textColor: '{colors.footer-ink-dark}'
    backgroundColor: '{colors.footer-fill-dark}'
    rounded: '{rounded.radius-0}'
    padding: 14px 40px 90px 300px
  action-mobile-dark:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink-dark}'
    backgroundColor: '{colors.action-mobile-fill-dark}'
    rounded: '{rounded.radius-1000}'
    padding: 0px 16px
    height: 36px
---

## Overview

Apple Music keeps player navigation and queue labels close in size. Regional links and footer details sit a step below.

This guide covers player navigation and sign-in. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Selected row** (`{colors.selection}` and `{colors.selection-dark}`) — A translucent fill marks the current destination.
- **Navigation Ink** (`{colors.navigation-ink}`): Navigation text.
- **Detail Ink** (`{colors.detail-ink}`): Detail text.
- **Link Ink** (`{colors.link-ink}`): Link text.
- **Control Ink** (`{colors.control-ink}`): Control text.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
- **Footer Ink** (`{colors.footer-ink}`): Footer text.
- **Footer Fill** (`{colors.footer-fill}`): Footer fill.
- **Navigation Mobile Ink** (`{colors.navigation-mobile-ink}`): Navigation mobile text.
- **Action Mobile Ink** (`{colors.action-mobile-ink}`): Action mobile text.
- **Action Mobile Fill** (`{colors.action-mobile-fill}`): Action mobile fill.
- **Detail Mobile Ink** (`{colors.detail-mobile-ink}`): Detail mobile text.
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
- **Navigation Ink Dark** (`{colors.navigation-ink-dark}`): Navigation text in dark mode.
- **Nav Base Dark** (`{colors.nav-base-dark}`): Example backdrop for navigation in dark mode.
- **On Primary Dark** (`{colors.on-primary-dark}`): Action label in dark mode.
- **Primary Dark** (`{colors.primary-dark}`): Action fill in dark mode.
- **Action Base Dark** (`{colors.action-base-dark}`): Example backdrop for the action in dark mode.
- **Detail Ink Dark** (`{colors.detail-ink-dark}`): Detail text in dark mode.
- **Detail Base Dark** (`{colors.detail-base-dark}`): Example backdrop for supporting text in dark mode.
- **Link Ink Dark** (`{colors.link-ink-dark}`): Link text in dark mode.
- **Control Ink Dark** (`{colors.control-ink-dark}`): Control text in dark mode.
- **Caption Ink Dark** (`{colors.caption-ink-dark}`): Caption text in dark mode.
- **Footer Ink Dark** (`{colors.footer-ink-dark}`): Footer text in dark mode.
- **Footer Fill Dark** (`{colors.footer-fill-dark}`): Footer fill in dark mode.
- **Action Mobile Ink Dark** (`{colors.action-mobile-ink-dark}`): Action mobile text in dark mode.
- **Action Mobile Fill Dark** (`{colors.action-mobile-fill-dark}`): Action mobile fill in dark mode.
- **Feature Label Dark** (`{colors.feature-label-dark}`): Supporting text over the feature in dark mode.

A transparent control inherits its surrounding surface. Example backdrops pair colors for legibility when campaign imagery is absent. The surface and divider roles describe the example composition.

## Typography

### Font Family

-apple-system. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | -apple-system | 13px | 400 | 16px | normal |
| navigation | -apple-system | 14px | 600 | 20.0003px | normal |
| action | -apple-system | 14px | 400 | 17.2308px | normal |
| detail | -apple-system | 11px | 400 | 14px | normal |
| link | -apple-system | 13px | 400 | 16px | normal |
| control | -apple-system | 13px | 400 | 16px | normal |
| caption | -apple-system | 14px | 400 | 20.0003px | normal |
| footer | -apple-system | 11px | 400 | 14px | normal |
| navigation-mobile | -apple-system | 16px | 600 | 22px | normal |
| action-mobile | -apple-system | 14px | 400 | 17.2308px | normal |
| detail-mobile | -apple-system | 10px | 400 | 13px | normal |

## Layout

The desktop feature occupies 24 × 24 CSS pixels. Its text uses 13px type with 16px leading. The navigation example uses 14px text and 4px padding. The action occupies 235 × 36 CSS pixels including its 0px 16px padding.

### Spacing

Padding and gaps include 3px, 4px, 10px, 14px, 16px, 30px, 40px, 90px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, navigation, detail, link, control, caption, footer, navigation-mobile, detail-mobile |
| 4px | Additional page element |
| 7px | Additional page element |
| 8px | Additional page element |
| 1000px | action, action-mobile |

## Components

### Player navigation and sign-in

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | button | 24 × 24 | 0px | 0px | 0px |
| navigation | span | 197 × 28 | 4px | 0px | 0px |
| action | button | 235 × 36 | 0px 16px | 1000px | 0px |
| detail | p | 1100 × 14 | 0px | 0px | 0px |
| link | a | 107 × 24 | 0px | 0px | 0px |
| control | button | 235 × 22 | 0px | 0px | 0px |
| caption | span | 197 × 28 | 4px | 0px | 0px |
| footer | footer | 1440 × 182 | 14px 40px 90px 300px | 0px | 0px |
| navigation-mobile | span | 320 × 30 | 4px | 0px | 0px |
| action-mobile | button | 77 × 36 | 0px 16px | 1000px | 0px |
| detail-mobile | p | 340 × 13 | 0px | 0px | 0px |

### Pointer states

The navigation type sample represents the selected label. On the New page, the selected row uses weight 600 and an 8px radius on a 36px-high container. Its fill is rgba(31, 31, 31, 0.04) in light mode and rgba(255, 255, 255, 0.05) in dark mode. The label itself has square corners.

Inactive labels use weight 400 on a transparent row. Hovering Home shows a pointer and leaves New highlighted. The Home label and row kept the same colors on mouse-down in both themes.

## Do's and Don'ts

- Preserve the contrast between the 13px feature and the 11px detail.
- Keep the action’s 1000px radius and its 400 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| navigation | 14px | 16px | 197 → 320 |
| action | 14px | 14px | 235 → 77 |
| detail | 11px | 10px | 1100 → 340 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the -apple-system navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to player navigation and sign-in in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
