---
version: '1'
name: Monday.com
description: Monday.com uses violet to connect the sign-up control to the selected department. Poppins gives the heading broad,
  rounded forms.
colors:
  primary: '#6161ff'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#000000'
  text-secondary: '#535768'
  surface: '#d9d7ff'
  line: '#6161ff'
  feature-ink: '#000000'
  navigation-ink: '#535768'
  detail-ink: '#000000'
  section-ink: '#000000'
  item-ink: '#000000'
  copy-ink: '#000000'
  link-ink: '#000000'
  control-ink: '#535768'
  caption-ink: '#6161ff'
  pointer-ink: '#ffffff'
  pointer-fill: '#6161ff'
  pointer-hover-ink: '#ffffff'
  pointer-hover-fill: '#452aea'
  action-mobile-ink: '#000000'
  action-mobile-fill: '#ffffff'
  feature-base: '#ffffff'
  nav-base: '#ffffff'
  action-base: '#6161ff'
  detail-base: '#ffffff'
  feature-label: '#000000'
typography:
  feature:
    fontFamily: Poppins
    fontSize: 56px
    fontWeight: 400
    lineHeight: 67.2px
    letterSpacing: -2.24px
  navigation:
    fontFamily: Poppins
    fontSize: 14px
    fontWeight: 300
    lineHeight: 14px
  action:
    fontFamily: Poppins
    fontSize: 13px
    fontWeight: 300
    lineHeight: 15.6px
  detail:
    fontFamily: Poppins
    fontSize: 16.9656px
    fontWeight: 400
    lineHeight: 27.145px
  section:
    fontFamily: Poppins
    fontSize: 56px
    fontWeight: 400
    lineHeight: 67.2px
    letterSpacing: -1.68px
  item:
    fontFamily: Poppins
    fontSize: 28px
    fontWeight: 400
    lineHeight: 36.4px
  copy:
    fontFamily: Poppins
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  link:
    fontFamily: Poppins
    fontSize: 16px
    fontWeight: 400
    lineHeight: 20px
  control:
    fontFamily: Poppins
    fontSize: 14px
    fontWeight: 300
    lineHeight: 14px
  caption:
    fontFamily: Poppins
    fontSize: 28px
    fontWeight: 400
    lineHeight: 28px
  pointer:
    fontFamily: Poppins
    fontSize: 13px
    fontWeight: 300
    lineHeight: 15.6px
  pointer-hover:
    fontFamily: Poppins
    fontSize: 13px
    fontWeight: 300
    lineHeight: 15.6px
  action-mobile:
    fontFamily: Poppins
    fontSize: 16px
    fontWeight: 400
    lineHeight: 20px
rounded:
  radius-0: 0px
  radius-8: 8px
  radius-160: 160px
  radius-80: 80px
  radius-32: 32px
  radius-1600: 1600px
  radius-28: 28px
  radius-24: 24px
spacing:
  space-1: 2px
  space-2: 4px
  space-3: 8px
  space-4: 10px
  space-5: 12px
  space-6: 14px
  space-7: 16px
  space-8: 20px
  space-9: 24px
  space-10: 32px
  space-11: 36px
  space-12: 48px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-8}'
    padding: 8px 12px
    height: 30px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-160}'
    padding: 12px 16px
    height: 42px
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
  link:
    typography: '{typography.link}'
    textColor: '{colors.link-ink}'
    rounded: '{rounded.radius-0}'
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-8}'
    padding: 8px 10px
    height: 30px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    rounded: '{rounded.radius-160}'
    padding: 12px 16px
    height: 42px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    rounded: '{rounded.radius-160}'
    padding: 12px 16px
    height: 42px
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill}'
    rounded: '{rounded.radius-160}'
    padding: 14px 32px
    height: 50px
---

## Overview

Monday.com uses violet to connect the sign-up control to the selected department. Poppins gives the heading broad, rounded forms.

This guide covers workspace introductions and department choices. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Pointer Ink** (`{colors.pointer-ink}`): Pointer text.
- **Pointer Fill** (`{colors.pointer-fill}`): Pointer fill.
- **Pointer Hover Ink** (`{colors.pointer-hover-ink}`): Pointer hover text.
- **Pointer Hover Fill** (`{colors.pointer-hover-fill}`): Pointer hover fill.
- **Action Mobile Ink** (`{colors.action-mobile-ink}`): Action mobile text.
- **Action Mobile Fill** (`{colors.action-mobile-fill}`): Action mobile fill.
- **Feature Base** (`{colors.feature-base}`): Example backdrop for the feature text.
- **Nav Base** (`{colors.nav-base}`): Example backdrop for navigation.
- **Action Base** (`{colors.action-base}`): Example backdrop for the action.
- **Detail Base** (`{colors.detail-base}`): Example backdrop for supporting text.
- **Feature Label** (`{colors.feature-label}`): Supporting text over the feature.

A transparent control inherits its surrounding surface. Example backdrops pair colors for legibility when campaign imagery is absent. The surface and divider roles describe the example composition.

## Typography

### Font Family

Poppins. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | Poppins | 56px | 400 | 67.2px | -2.24px |
| navigation | Poppins | 14px | 300 | 14px | normal |
| action | Poppins | 13px | 300 | 15.6px | normal |
| detail | Poppins | 16.9656px | 400 | 27.145px | normal |
| section | Poppins | 56px | 400 | 67.2px | -1.68px |
| item | Poppins | 28px | 400 | 36.4px | normal |
| copy | Poppins | 16px | 400 | 24px | normal |
| link | Poppins | 16px | 400 | 20px | normal |
| control | Poppins | 14px | 300 | 14px | normal |
| caption | Poppins | 28px | 400 | 28px | normal |
| pointer | Poppins | 13px | 300 | 15.6px | normal |
| pointer-hover | Poppins | 13px | 300 | 15.6px | normal |
| action-mobile | Poppins | 16px | 400 | 20px | normal |

## Layout

The desktop feature occupies 580 × 134 CSS pixels. Its text uses 56px type with 67.2px leading. The navigation example uses 14px text and 8px 12px padding. The action occupies 131 × 42 CSS pixels including its 12px 16px padding.

### Spacing

Padding and gaps include 2px, 4px, 8px, 10px, 12px, 14px, 16px, 20px, 24px, 32px, 36px, 48px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, detail, section, item, copy, link, caption |
| 8px | navigation, control |
| 24px | Additional page element |
| 28px | Additional page element |
| 32px | Additional page element |
| 80px | Additional page element |
| 160px | action, pointer, pointer-hover, action-mobile |
| 1600px | Additional page element |

## Components

### Workspace introductions and department choices

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 580 × 134 | 0px | 0px | 0px |
| navigation | a | 92 × 30 | 8px 12px | 8px | 0px |
| action | a | 131 × 42 | 12px 16px | 160px | 1px |
| detail | p | 469 × 81 | 0px | 0px | 0px |
| section | h2 | 722 × 67 | 0px | 0px | 0px |
| item | h3 | 203 × 146 | 0px | 0px | 0px |
| copy | p | 203 × 120 | 0px | 0px | 0px |
| link | a | 168 × 20 | 0px | 0px | 0px |
| control | button | 114 × 30 | 8px 10px | 8px | 0px |
| caption | span | 79 × 39 | 0px | 0px | 0px |
| pointer | a | 131 × 42 | 12px 16px | 160px | 1px |
| pointer-hover | a | 131 × 42 | 12px 16px | 160px | 1px |
| action-mobile | a | 177 × 50 | 14px 32px | 160px | 1px |

### Pointer states

On the desktop “AI platform” link, color changes from `rgb(83, 87, 104)` to `rgb(97, 97, 255)`, and background-color changes from `rgba(0, 0, 0, 0)` to `rgb(236, 239, 248)`.

Compare `pointer` with `pointer-hover` for the a element.

## Do's and Don'ts

- Preserve the contrast between the 56px feature and the 16.9656px detail.
- Keep the action’s 160px radius and its 300 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| action | 13px | 16px | 131 → 177 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the Poppins navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to workspace introductions and department choices in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
