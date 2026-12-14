---
version: '1'
name: Porsche
description: Porsche keeps the model index, menu and region selector close in size. Vehicle notes use a smaller cut of Porsche
  Next.
colors:
  primary: '#000000'
  on-primary: '#fafbff'
  canvas: '#ffffff'
  ink: '#000000'
  text-secondary: '#000000'
  surface: '#ffffff'
  line: '#000000'
  feature-ink: '#000000'
  navigation-ink: '#fafbff'
  detail-ink: '#1a1a1eb3'
  link-ink: '#000000'
  control-ink: '#fafbff'
  caption-ink: '#fafbff'
  group-ink: '#000000'
  action-mobile-ink: '#fafbff'
  detail-mobile-ink: '#1a1a1eb3'
  feature-base: '#ffffff'
  nav-base: '#000000'
  action-base: '#000000'
  detail-base: '#ffffff'
  feature-label: '#000000'
typography:
  feature:
    fontFamily: Porsche Next
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  navigation:
    fontFamily: Porsche Next
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  action:
    fontFamily: Porsche Next
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  detail:
    fontFamily: Porsche Next
    fontSize: 12px
    fontWeight: 400
    lineHeight: 19.5px
  link:
    fontFamily: Porsche Next
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  control:
    fontFamily: Porsche Next
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  caption:
    fontFamily: Porsche Next
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  group:
    fontFamily: Porsche Next
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  action-mobile:
    fontFamily: Porsche Next
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  detail-mobile:
    fontFamily: Porsche Next
    fontSize: 12px
    fontWeight: 400
    lineHeight: 19.5px
rounded:
  radius-0: 0px
  radius-8: 8px
  radius-32: 32px
spacing:
  space-1: 4px
  space-2: 6px
  space-3: 8px
  space-4: 24px
  space-5: 30px
  space-6: 60px
  space-7: 62.6px
  space-8: 81.2px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
    padding: 62.6px 0px
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-0}'
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    rounded: '{rounded.radius-0}'
    height: 24px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    rounded: '{rounded.radius-0}'
  link:
    typography: '{typography.link}'
    textColor: '{colors.link-ink}'
    rounded: '{rounded.radius-8}'
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-8}'
    height: 24px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 24px 0px 0px
  group:
    typography: '{typography.group}'
    textColor: '{colors.group-ink}'
    rounded: '{rounded.radius-0}'
    padding: 81.2px 0px 62.6px
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    rounded: '{rounded.radius-0}'
    height: 24px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
---

## Overview

Porsche keeps the model index, menu and region selector close in size. Vehicle notes use a smaller cut of Porsche Next.

This guide covers model directory and region menu. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

## Colors

### Surfaces and labels

- **Primary** (`{colors.primary}`): Example background for the transparent action.
- **On Primary** (`{colors.on-primary}`): Action label.
- **Canvas** (`{colors.canvas}`): White browser backing for a transparent page.
- **Ink** (`{colors.ink}`): High contrast type on the page.
- **Text Secondary** (`{colors.text-secondary}`): Supporting type in the example.
- **Surface** (`{colors.surface}`): Supporting surface in the example.
- **Line** (`{colors.line}`): Divider color in the example.
- **Feature Ink** (`{colors.feature-ink}`): Feature text.
- **Navigation Ink** (`{colors.navigation-ink}`): Navigation text.
- **Detail Ink** (`{colors.detail-ink}`): Detail text.
- **Link Ink** (`{colors.link-ink}`): Link text.
- **Control Ink** (`{colors.control-ink}`): Control text.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
- **Group Ink** (`{colors.group-ink}`): Group text.
- **Action Mobile Ink** (`{colors.action-mobile-ink}`): Action mobile text.
- **Detail Mobile Ink** (`{colors.detail-mobile-ink}`): Detail mobile text.
- **Feature Base** (`{colors.feature-base}`): Example backdrop for the feature text.
- **Nav Base** (`{colors.nav-base}`): Example backdrop for navigation.
- **Action Base** (`{colors.action-base}`): Example backdrop for the action.
- **Detail Base** (`{colors.detail-base}`): Example backdrop for supporting text.
- **Feature Label** (`{colors.feature-label}`): Supporting text over the feature.

A transparent control inherits its surrounding surface. Example backdrops pair colors for legibility when campaign imagery is absent. The surface and divider roles describe the example composition.

## Typography

### Font Family

Porsche Next. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | Porsche Next | 16px | 400 | 24px | normal |
| navigation | Porsche Next | 16px | 400 | 24px | normal |
| action | Porsche Next | 16px | 400 | 24px | normal |
| detail | Porsche Next | 12px | 400 | 19.5px | normal |
| link | Porsche Next | 16px | 400 | 24px | normal |
| control | Porsche Next | 16px | 400 | 24px | normal |
| caption | Porsche Next | 16px | 400 | 24px | normal |
| group | Porsche Next | 16px | 400 | 24px | normal |
| action-mobile | Porsche Next | 16px | 400 | 24px | normal |
| detail-mobile | Porsche Next | 12px | 400 | 19.5px | normal |

## Layout

The desktop feature occupies 1354 × 2329 CSS pixels. Its text uses 16px type with 24px leading. The navigation example uses 16px text and 0px padding. The action occupies 51 × 24 CSS pixels including its 0px padding.

### Spacing

Padding and gaps include 4px, 6px, 8px, 24px, 30px, 60px, 62.6px, 81.2px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, navigation, action, detail, caption, group, action-mobile, detail-mobile |
| 8px | link, control |
| 32px | Additional page element |

## Components

### Model directory and region menu

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | section | 1354 × 2329 | 62.6px 0px | 0px | 0px |
| navigation | span | 38 × 24 | 0px | 0px | 0px |
| action | a | 51 × 24 | 0px | 0px | 0px |
| detail | span | 912 × 19 | 0px | 0px | 0px |
| link | a | 210 × 14 | 0px | 8px | 0px |
| control | button | 66 × 24 | 0px | 8px | 0px |
| caption | span | 178 × 24 | 0px 24px 0px 0px | 0px | 0px |
| group | article | 1440 × 509 | 81.2px 0px 62.6px | 0px | 0px |
| action-mobile | a | 51 × 24 | 0px | 0px | 0px |
| detail-mobile | span | 320 × 58 | 0px | 0px | 0px |

### Pointer states

Hovering Menu adds a translucent gray fill to the inner 28px-high label and icon group. Its corners use an 8px radius.

## Do's and Don'ts

- Preserve the contrast between the 16px feature and the 12px detail.
- Keep the action’s 0px radius and its 400 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| action | 16px | 16px | 51 → 51 |
| detail | 12px | 12px | 912 → 320 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the Porsche Next navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to model directory and region menu in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and other motion timing are outside this guide. The sample layout is illustrative.
