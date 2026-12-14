---
version: '1'
name: Property Finder
description: Property Finder puts a white search headline above a location field. Red marks the search action and account
  entry.
colors:
  primary: '#ea3934'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#333333'
  text-secondary: '#3a307f'
  surface: '#e7e5f4'
  line: '#cccccc'
  feature-ink: '#ffffff'
  navigation-ink: '#333333'
  detail-ink: '#333333'
  section-ink: '#ffffff'
  item-ink: '#707070'
  copy-ink: '#333333'
  link-ink: '#ffffff'
  link-fill: '#ea3934'
  control-ink: '#333333'
  label-ink: '#707070'
  caption-ink: '#333333'
  group-ink: '#333333'
  group-fill: '#eff9ff'
  footer-ink: '#333333'
  footer-fill: '#f7f7fc'
  pointer-ink: '#ffffff'
  pointer-fill: '#ea3934'
  pointer-hover-ink: '#ffffff'
  pointer-hover-fill: '#97211e'
  feature-mobile-ink: '#ffffff'
  action-mobile-ink: '#ffffff'
  action-mobile-fill: '#ea3934'
  detail-mobile-ink: '#333333'
  feature-base: '#000000'
  nav-base: '#ffffff'
  action-base: '#ea3934'
  detail-base: '#ffffff'
  feature-label: '#ffffff'
typography:
  feature:
    fontFamily: __Open_Sans_85df9f
    fontSize: 48px
    fontWeight: 700
    lineHeight: 72px
  navigation:
    fontFamily: __Open_Sans_85df9f
    fontSize: 14px
    fontWeight: 400
    lineHeight: 24px
  action:
    fontFamily: __Open_Sans_85df9f
    fontSize: 14px
    fontWeight: 600
    lineHeight: 24px
  detail:
    fontFamily: __Open_Sans_85df9f
    fontSize: 16px
    fontWeight: 400
    lineHeight: 28px
  section:
    fontFamily: __Open_Sans_85df9f
    fontSize: 20px
    fontWeight: 400
    lineHeight: 32px
  item:
    fontFamily: __Open_Sans_85df9f
    fontSize: 14px
    fontWeight: 400
    lineHeight: 24px
  copy:
    fontFamily: __Open_Sans_85df9f
    fontSize: 16px
    fontWeight: 600
    lineHeight: 28px
  link:
    fontFamily: __Open_Sans_85df9f
    fontSize: 16px
    fontWeight: 600
    lineHeight: 28px
  control:
    fontFamily: __Open_Sans_85df9f
    fontSize: 16px
    fontWeight: 400
    lineHeight: 18.4px
  label:
    fontFamily: __Open_Sans_85df9f
    fontSize: 16px
    fontWeight: 400
    lineHeight: 28px
  caption:
    fontFamily: __Open_Sans_85df9f
    fontSize: 14px
    fontWeight: 400
    lineHeight: 24px
  group:
    fontFamily: __Open_Sans_85df9f
    fontSize: 16px
    fontWeight: 400
    lineHeight: 28px
  footer:
    fontFamily: __Open_Sans_85df9f
    fontSize: 16px
    fontWeight: 400
    lineHeight: 28px
  pointer:
    fontFamily: __Open_Sans_85df9f
    fontSize: 14px
    fontWeight: 600
    lineHeight: 24px
  pointer-hover:
    fontFamily: __Open_Sans_85df9f
    fontSize: 14px
    fontWeight: 600
    lineHeight: 24px
  feature-mobile:
    fontFamily: __Open_Sans_85df9f
    fontSize: 48px
    fontWeight: 700
    lineHeight: 72px
  action-mobile:
    fontFamily: __Open_Sans_85df9f
    fontSize: 14px
    fontWeight: 600
    lineHeight: 24px
  detail-mobile:
    fontFamily: __Open_Sans_85df9f
    fontSize: 16px
    fontWeight: 400
    lineHeight: 28px
rounded:
  radius-0: 0px
  radius-64: 64px
  radius-8: 8px
  radius-512: 512px
  radius-16: 16px
  radius-24: 24px
  radius-12: 12px
  radius-80: 80px
  radius-20: 20px
spacing:
  space-1: 4px
  space-2: 8px
  space-3: 12px
  space-4: 16px
  space-5: 20px
  space-6: 24px
  space-7: 32px
  space-8: 48px
  space-9: 64px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 4px
    height: 44px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-64}'
    padding: 0px 12px
    height: 36px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    rounded: '{rounded.radius-0}'
    height: 28px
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
    backgroundColor: '{colors.link-fill}'
    rounded: '{rounded.radius-8}'
    padding: 0px 12px
    height: 48px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-512}'
    height: 44px
  label:
    typography: '{typography.label}'
    textColor: '{colors.label-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 12px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  group:
    typography: '{typography.group}'
    textColor: '{colors.group-ink}'
    backgroundColor: '{colors.group-fill}'
    rounded: '{rounded.radius-16}'
    padding: 12px
  footer:
    typography: '{typography.footer}'
    textColor: '{colors.footer-ink}'
    backgroundColor: '{colors.footer-fill}'
    rounded: '{rounded.radius-0}'
    padding: 64px 0px 24px
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    rounded: '{rounded.radius-512}'
    padding: 0px 20px
    height: 44px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    rounded: '{rounded.radius-512}'
    padding: 0px 20px
    height: 44px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill}'
    rounded: '{rounded.radius-64}'
    padding: 0px 12px
    height: 36px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
    height: 28px
---

## Overview

Property Finder puts a white search headline above a location field. Red marks the search action and account entry.

This guide covers location search and listing filters. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Control Ink** (`{colors.control-ink}`): Control text.
- **Label Ink** (`{colors.label-ink}`): Label text.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
- **Group Ink** (`{colors.group-ink}`): Group text.
- **Group Fill** (`{colors.group-fill}`): Group fill.
- **Footer Ink** (`{colors.footer-ink}`): Footer text.
- **Footer Fill** (`{colors.footer-fill}`): Footer fill.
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

__Open_Sans_85df9f. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | __Open_Sans_85df9f | 48px | 700 | 72px | normal |
| navigation | __Open_Sans_85df9f | 14px | 400 | 24px | normal |
| action | __Open_Sans_85df9f | 14px | 600 | 24px | normal |
| detail | __Open_Sans_85df9f | 16px | 400 | 28px | normal |
| section | __Open_Sans_85df9f | 20px | 400 | 32px | normal |
| item | __Open_Sans_85df9f | 14px | 400 | 24px | normal |
| copy | __Open_Sans_85df9f | 16px | 600 | 28px | normal |
| link | __Open_Sans_85df9f | 16px | 600 | 28px | normal |
| control | __Open_Sans_85df9f | 16px | 400 | 18.4px | normal |
| label | __Open_Sans_85df9f | 16px | 400 | 28px | normal |
| caption | __Open_Sans_85df9f | 14px | 400 | 24px | normal |
| group | __Open_Sans_85df9f | 16px | 400 | 28px | normal |
| footer | __Open_Sans_85df9f | 16px | 400 | 28px | normal |
| pointer | __Open_Sans_85df9f | 14px | 600 | 24px | normal |
| pointer-hover | __Open_Sans_85df9f | 14px | 600 | 24px | normal |
| feature-mobile | __Open_Sans_85df9f | 48px | 700 | 72px | normal |
| action-mobile | __Open_Sans_85df9f | 14px | 600 | 24px | normal |
| detail-mobile | __Open_Sans_85df9f | 16px | 400 | 28px | normal |

## Layout

The desktop feature occupies 1440 × 72 CSS pixels. Its text uses 48px type with 72px leading. The navigation example uses 14px text and 0px 4px padding. The action occupies 70 × 36 CSS pixels including its 0px 12px padding.

### Spacing

Padding and gaps include 4px, 8px, 12px, 16px, 20px, 24px, 32px, 48px, 64px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, navigation, detail, section, item, copy, label, caption, footer, feature-mobile, detail-mobile |
| 8px | link |
| 12px | Additional page element |
| 16px | group |
| 20px | Additional page element |
| 24px | Additional page element |
| 64px | action, action-mobile |
| 80px | Additional page element |
| 512px | control, pointer, pointer-hover |

## Components

### Location search and listing filters

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 1440 × 72 | 0px | 0px | 0px |
| navigation | a | 33 × 44 | 0px 4px | 0px | 0px |
| action | button | 70 × 36 | 0px 12px | 64px | 0px |
| detail | input | 740 × 28 | 0px | 0px | 0px |
| section | h2 | 1440 × 32 | 0px | 0px | 0px |
| item | h3 | 322 × 24 | 0px | 0px | 0px |
| copy | p | 197 × 28 | 0px | 0px | 0px |
| link | a | 197 × 48 | 0px 12px | 8px | 0px |
| control | button | 44 × 44 | 0px | 512px | 0px |
| label | label | 144 × 28 | 0px 12px | 0px | 0px |
| caption | span | 25 × 24 | 0px | 0px | 0px |
| group | article | 221 × 164 | 12px | 16px | 1px |
| footer | footer | 1440 × 380 | 64px 0px 24px | 0px | 0px |
| pointer | button | 96 × 44 | 0px 20px | 512px | 0px |
| pointer-hover | button | 96 × 44 | 0px 20px | 512px | 0px |
| feature-mobile | h1 | 390 × 216 | 0px | 0px | 0px |
| action-mobile | button | 70 × 36 | 0px 12px | 64px | 0px |
| detail-mobile | input | 152 × 28 | 0px | 0px | 0px |

### Pointer states

On the desktop “Buy” link, the 1px line below the label changes from transparent to fully opaque.

Compare `pointer` with `pointer-hover` for the button element.

## Do's and Don'ts

- Preserve the contrast between the 48px feature and the 16px detail.
- Keep the action’s 64px radius and its 600 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 48px | 48px | 1440 → 390 |
| action | 14px | 14px | 70 → 70 |
| detail | 16px | 16px | 740 → 152 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the __Open_Sans_85df9f navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to location search and listing filters in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
