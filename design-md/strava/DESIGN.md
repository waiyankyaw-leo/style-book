---
version: '1'
name: Strava
description: Strava brings activity categories and login together above a registration panel. The account choices share a
  consistent label size.
colors:
  primary: '#fafafa'
  on-primary: '#21211f'
  canvas: '#ffffff'
  ink: '#000000'
  text-secondary: '#21211f'
  surface: '#fafafa'
  line: '#e0e0de'
  feature-ink: '#000000'
  navigation-ink: '#000000'
  detail-ink: '#43423f'
  copy-ink: '#64635e'
  link-ink: '#000000'
  control-ink: '#ffffff'
  control-fill: '#050505'
  footer-ink: '#000000'
  footer-fill: '#f9f8f5'
  feature-mobile-ink: '#ffffff'
  feature-base: '#ffffff'
  nav-base: '#ffffff'
  action-base: '#fafafa'
  detail-base: '#ffffff'
  feature-label: '#000000'
typography:
  feature:
    fontFamily: Boathouse
    fontSize: 32px
    fontWeight: 600
    lineHeight: 32px
  navigation:
    fontFamily: Boathouse
    fontSize: 16px
    fontWeight: 400
    lineHeight: 20.8px
  action:
    fontFamily: Boathouse
    fontSize: 16px
    fontWeight: 600
  detail:
    fontFamily: Boathouse
    fontSize: 14px
    fontWeight: 400
    lineHeight: 14px
  copy:
    fontFamily: Boathouse
    fontSize: 16px
    fontWeight: 400
    lineHeight: 16px
  link:
    fontFamily: Boathouse
    fontSize: 16px
    fontWeight: 400
    lineHeight: 20.8px
  control:
    fontFamily: Boathouse
    fontSize: 15px
    fontWeight: 600
  footer:
    fontFamily: Boathouse
    fontSize: 14px
    fontWeight: 400
    lineHeight: 18px
  feature-mobile:
    fontFamily: Boathouse
    fontSize: 32px
    fontWeight: 600
    lineHeight: 48px
rounded:
  radius-0: 0px
  radius-4: 4px
  radius-3-75: 3.75px
spacing:
  space-1: 6px
  space-2: 8px
  space-3: 10px
  space-4: 12px
  space-5: 15px
  space-6: 20px
  space-7: 24px
  space-8: 26px
  space-9: 32px
  space-10: 50px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-4}'
    padding: 26px 20px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-4}'
    padding: 10px 50px
    height: 43px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    rounded: '{rounded.radius-0}'
  copy:
    typography: '{typography.copy}'
    textColor: '{colors.copy-ink}'
    rounded: '{rounded.radius-0}'
  link:
    typography: '{typography.link}'
    textColor: '{colors.link-ink}'
    rounded: '{rounded.radius-0}'
    padding: 26px 20px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    backgroundColor: '{colors.control-fill}'
    rounded: '{rounded.radius-3-75}'
    padding: 15px
    height: 54px
  footer:
    typography: '{typography.footer}'
    textColor: '{colors.footer-ink}'
    backgroundColor: '{colors.footer-fill}'
    rounded: '{rounded.radius-0}'
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
    padding: 16px
---

## Overview

Strava brings activity categories and login together above a registration panel. The account choices share a consistent label size.

This guide covers activity tracking and registration. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Copy Ink** (`{colors.copy-ink}`): Copy text.
- **Link Ink** (`{colors.link-ink}`): Link text.
- **Control Ink** (`{colors.control-ink}`): Control text.
- **Control Fill** (`{colors.control-fill}`): Control fill.
- **Footer Ink** (`{colors.footer-ink}`): Footer text.
- **Footer Fill** (`{colors.footer-fill}`): Footer fill.
- **Feature Mobile Ink** (`{colors.feature-mobile-ink}`): Feature mobile text.
- **Feature Base** (`{colors.feature-base}`): Example backdrop for the feature text.
- **Nav Base** (`{colors.nav-base}`): Example backdrop for navigation.
- **Action Base** (`{colors.action-base}`): Example backdrop for the action.
- **Detail Base** (`{colors.detail-base}`): Example backdrop for supporting text.
- **Feature Label** (`{colors.feature-label}`): Supporting text over the feature.

A transparent control inherits its surrounding surface. Example backdrops pair colors for legibility when campaign imagery is absent. The surface and divider roles describe the example composition.

## Typography

### Font Family

Boathouse. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | Boathouse | 32px | 600 | 32px | normal |
| navigation | Boathouse | 16px | 400 | 20.8px | normal |
| action | Boathouse | 16px | 600 | normal | normal |
| detail | Boathouse | 14px | 400 | 14px | normal |
| copy | Boathouse | 16px | 400 | 16px | normal |
| link | Boathouse | 16px | 400 | 20.8px | normal |
| control | Boathouse | 15px | 600 | normal | normal |
| footer | Boathouse | 14px | 400 | 18px | normal |
| feature-mobile | Boathouse | 32px | 600 | 48px | normal |

## Layout

The desktop feature occupies 404 × 64 CSS pixels. Its text uses 32px type with 32px leading. The navigation example uses 16px text and 26px 20px padding. The action occupies 404 × 43 CSS pixels including its 10px 50px padding.

### Spacing

Padding and gaps include 6px, 8px, 10px, 12px, 15px, 20px, 24px, 26px, 32px, 50px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, detail, copy, link, footer, feature-mobile |
| 3.75px | control |
| 4px | navigation, action |

## Components

### Activity tracking and registration

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 404 × 64 | 0px | 0px | 0px |
| navigation | button | 130 × 73 | 26px 20px | 4px | 0px |
| action | button | 404 × 43 | 10px 50px | 4px | 1px |
| detail | p | 404 × 28 | 0px | 0px | 0px |
| copy | p | 181 × 16 | 0px | 0px | 0px |
| link | a | 102 × 73 | 26px 20px | 0px | 0px |
| control | button | 286 × 54 | 15px | 3.75px | 2px |
| footer | footer | 1440 × 362 | 0px | 0px | 0px |
| feature-mobile | h1 | 390 × 312 | 16px | 0px | 0px |

### Pointer states

On the desktop “Activities” link, text-decoration-line changes from `none` to `underline`.

## Do's and Don'ts

- Preserve the contrast between the 32px feature and the 14px detail.
- Keep the action’s 4px radius and its 600 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 32px | 32px | 404 → 390 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the Boathouse navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to activity tracking and registration in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
