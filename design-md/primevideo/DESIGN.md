---
version: '1'
name: Prime Video
description: Prime Video organizes films into horizontal collections. A translucent blue membership action sits beside the
  subdued navigation.
colors:
  primary: '#1a98ffcc'
  on-primary: '#ffffff'
  canvas: '#00050d'
  ink: '#ffffff'
  text-secondary: '#8197a4'
  surface: '#00050d'
  line: '#8197a4'
  feature-ink: '#ffffff'
  navigation-ink: '#ffffff'
  detail-ink: '#ffffff'
  section-ink: '#ffffff'
  link-ink: '#ffffff'
  link-fill: '#ffffff33'
  control-ink: '#ffffff'
  caption-ink: '#ffffff'
  group-ink: '#ffffff'
  menu-ink: '#ffffff'
  menu-fill: '#ffffff33'
  menu-hover-ink: '#00050d'
  menu-hover-fill: '#ffffffe6'
  pointer-ink: '#ffffff'
  pointer-fill: '#ffffff33'
  pointer-hover-ink: '#00050d'
  pointer-hover-fill: '#ffffffe6'
  feature-mobile-ink: '#ffffff'
  detail-mobile-ink: '#ffffff'
  feature-base: '#00050d'
  nav-base: '#00050d'
  action-base: '#00050d'
  detail-base: '#00050d'
  feature-label: '#ffffff'
typography:
  feature:
    fontFamily: Amazon Ember
    fontSize: 20px
    fontWeight: 700
    lineHeight: 28px
  navigation:
    fontFamily: Amazon Ember
    fontSize: 16px
    fontWeight: 500
    letterSpacing: 0.64px
  action:
    fontFamily: Amazon Ember
    fontSize: 16px
    fontWeight: 500
    letterSpacing: 0.64px
  detail:
    fontFamily: Amazon Ember
    fontSize: 20px
    fontWeight: 400
    lineHeight: 28px
  section:
    fontFamily: Amazon Ember
    fontSize: 50px
    fontWeight: 900
    lineHeight: 56px
    letterSpacing: 0.5px
  link:
    fontFamily: Amazon Ember
    fontSize: 16px
    fontWeight: 500
    letterSpacing: 0.64px
  control:
    fontFamily: Amazon Ember
    fontSize: 16px
    fontWeight: 500
    letterSpacing: 0.64px
  caption:
    fontFamily: Amazon Ember
    fontSize: 16px
    fontWeight: 500
    letterSpacing: 0.64px
  group:
    fontFamily: Amazon Ember
    fontSize: 20px
    fontWeight: 400
    lineHeight: 28px
  menu:
    fontFamily: Amazon Ember
    fontSize: 16px
    fontWeight: 500
    letterSpacing: 0.64px
  menu-hover:
    fontFamily: Amazon Ember
    fontSize: 16px
    fontWeight: 500
    letterSpacing: 0.64px
  pointer:
    fontFamily: Amazon Ember
    fontSize: 16px
    fontWeight: 500
    letterSpacing: 0.64px
  pointer-hover:
    fontFamily: Amazon Ember
    fontSize: 16px
    fontWeight: 500
    letterSpacing: 0.64px
  feature-mobile:
    fontFamily: Amazon Ember
    fontSize: 16px
    fontWeight: 700
    lineHeight: 22px
  detail-mobile:
    fontFamily: Amazon Ember
    fontSize: 16px
    fontWeight: 400
    lineHeight: 22px
rounded:
  radius-0: 0px
  radius-8: 8px
  radius-10000: 10000px
spacing:
  space-1: 3px
  space-2: 4px
  space-3: 5px
  space-4: 7px
  space-5: 8px
  space-6: 11px
  space-7: 14px
  space-8: 16px
  space-9: 21px
  space-10: 24px
  space-11: 51px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-8}'
    padding: 0px 14px
    height: 42px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-8}'
    padding: 0px 14px
    height: 42px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    rounded: '{rounded.radius-0}'
    height: 24px
  section:
    typography: '{typography.section}'
    textColor: '{colors.section-ink}'
    rounded: '{rounded.radius-0}'
  link:
    typography: '{typography.link}'
    textColor: '{colors.link-ink}'
    backgroundColor: '{colors.link-fill}'
    rounded: '{rounded.radius-8}'
    padding: 0px 14px
    height: 42px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-10000}'
    height: 37px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  group:
    typography: '{typography.group}'
    textColor: '{colors.group-ink}'
    rounded: '{rounded.radius-8}'
  menu:
    typography: '{typography.menu}'
    textColor: '{colors.menu-ink}'
    backgroundColor: '{colors.menu-fill}'
    rounded: '{rounded.radius-8}'
    padding: 0px 14px
    height: 42px
  menu-hover:
    typography: '{typography.menu-hover}'
    textColor: '{colors.menu-hover-ink}'
    backgroundColor: '{colors.menu-hover-fill}'
    rounded: '{rounded.radius-8}'
    padding: 0px 14px
    height: 42px
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    rounded: '{rounded.radius-8}'
    padding: 0px 14px
    height: 42px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    rounded: '{rounded.radius-8}'
    padding: 0px 14px
    height: 42px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
    height: 24px
---

## Overview

Prime Video organizes films into horizontal collections. A translucent blue membership action sits beside the subdued navigation.

This guide covers film collections and featured series. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Link Ink** (`{colors.link-ink}`): Link text.
- **Link Fill** (`{colors.link-fill}`): Link fill.
- **Control Ink** (`{colors.control-ink}`): Control text.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
- **Group Ink** (`{colors.group-ink}`): Group text.
- **Menu Ink** (`{colors.menu-ink}`): Menu text.
- **Menu Fill** (`{colors.menu-fill}`): Menu fill.
- **Menu Hover Ink** (`{colors.menu-hover-ink}`): Menu hover text.
- **Menu Hover Fill** (`{colors.menu-hover-fill}`): Menu hover fill.
- **Pointer Ink** (`{colors.pointer-ink}`): Pointer text.
- **Pointer Fill** (`{colors.pointer-fill}`): Pointer fill.
- **Pointer Hover Ink** (`{colors.pointer-hover-ink}`): Pointer hover text.
- **Pointer Hover Fill** (`{colors.pointer-hover-fill}`): Pointer hover fill.
- **Feature Mobile Ink** (`{colors.feature-mobile-ink}`): Feature mobile text.
- **Detail Mobile Ink** (`{colors.detail-mobile-ink}`): Detail mobile text.
- **Feature Base** (`{colors.feature-base}`): Example backdrop for the feature text.
- **Nav Base** (`{colors.nav-base}`): Example backdrop for navigation.
- **Action Base** (`{colors.action-base}`): Example backdrop for the action.
- **Detail Base** (`{colors.detail-base}`): Example backdrop for supporting text.
- **Feature Label** (`{colors.feature-label}`): Supporting text over the feature.

A transparent control inherits its surrounding surface. Example backdrops pair colors for legibility when campaign imagery is absent. The surface and divider roles describe the example composition.

## Typography

### Font Family

Amazon Ember. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | Amazon Ember | 20px | 700 | 28px | normal |
| navigation | Amazon Ember | 16px | 500 | normal | 0.64px |
| action | Amazon Ember | 16px | 500 | normal | 0.64px |
| detail | Amazon Ember | 20px | 400 | 28px | normal |
| section | Amazon Ember | 50px | 900 | 56px | 0.5px |
| link | Amazon Ember | 16px | 500 | normal | 0.64px |
| control | Amazon Ember | 16px | 500 | normal | 0.64px |
| caption | Amazon Ember | 16px | 500 | normal | 0.64px |
| group | Amazon Ember | 20px | 400 | 28px | normal |
| menu | Amazon Ember | 16px | 500 | normal | 0.64px |
| menu-hover | Amazon Ember | 16px | 500 | normal | 0.64px |
| pointer | Amazon Ember | 16px | 500 | normal | 0.64px |
| pointer-hover | Amazon Ember | 16px | 500 | normal | 0.64px |
| feature-mobile | Amazon Ember | 16px | 700 | 22px | normal |
| detail-mobile | Amazon Ember | 16px | 400 | 22px | normal |

## Layout

The desktop feature occupies 129 × 28 CSS pixels. Its text uses 20px type with 28px leading. The navigation example uses 16px text and 0px 14px padding. The action occupies 113 × 42 CSS pixels including its 0px 14px padding.

### Spacing

Padding and gaps include 3px, 4px, 5px, 7px, 8px, 11px, 14px, 16px, 21px, 24px, 51px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

| Level | Treatment | Radius |
|---|---|---|
| action | rgba(26, 152, 255, 0.2) 0px -4px 16px 0px | 8px |
| link | rgba(255, 255, 255, 0.2) 0px -4px 16px 0px | 8px |
| menu | rgba(255, 255, 255, 0.2) 0px -4px 16px 0px | 8px |
| menu-hover | rgba(255, 255, 255, 0.2) 0px -4px 28px 0px | 8px |
| pointer | rgba(255, 255, 255, 0.2) 0px -4px 16px 0px | 8px |
| pointer-hover | rgba(255, 255, 255, 0.2) 0px -4px 28px 0px | 8px |

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, detail, section, caption, feature-mobile, detail-mobile |
| 8px | navigation, action, link, group, menu, menu-hover, pointer, pointer-hover |
| 10000px | control |

## Components

### Film collections and featured series

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h2 | 129 × 28 | 0px | 0px | 0px |
| navigation | a | 83 × 42 | 0px 14px | 8px | 0px |
| action | a | 113 × 42 | 0px 14px | 8px | 0px |
| detail | a | 114 × 24 | 0px | 0px | 0px |
| section | h2 | 374 × 112 | 0px | 0px | 0px |
| link | a | 75 × 42 | 0px 14px | 8px | 0px |
| control | button | 39 × 37 | 0px | 10000px | 0px |
| caption | span | 47 × 20 | 0px | 0px | 0px |
| group | article | 251 × 377 | 0px | 8px | 0px |
| menu | a | 75 × 42 | 0px 14px | 8px | 0px |
| menu-hover | a | 75 × 42 | 0px 14px | 8px | 0px |
| pointer | a | 75 × 42 | 0px 14px | 8px | 0px |
| pointer-hover | a | 75 × 42 | 0px 14px | 8px | 0px |
| feature-mobile | h2 | 104 × 22 | 0px | 0px | 0px |
| detail-mobile | a | 96 × 24 | 0px | 0px | 0px |

### Pointer states

On the desktop “Movies” link, color changes from `rgb(255, 255, 255)` to `rgb(0, 5, 13)`, and background-color changes from `rgba(0, 0, 0, 0)` to `rgba(255, 255, 255, 0.9)`, and box-shadow changes from `none` to `rgba(255, 255, 255, 0.2) 0px -4px 28px 0px`.

Compare `menu` with `menu-hover` for the a element. Compare `pointer` with `pointer-hover` for the a element.

## Do's and Don'ts

- Preserve the contrast between the 20px feature and the 20px detail.
- Keep the action’s 8px radius and its 500 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 20px | 16px | 129 → 104 |
| detail | 20px | 16px | 114 → 96 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the Amazon Ember navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to film collections and featured series in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
