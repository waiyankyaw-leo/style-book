---
version: '1'
name: Headspace
description: Headspace pairs a friendly headline with a small blue trial button. The topic selectors use a larger, more conversational
  label.
colors:
  primary: '#0061ef'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#4b4c4d'
  text-secondary: '#2d2c2b'
  surface: '#f9f4f2'
  line: '#e2ded9'
  feature-ink: '#2d2c2b'
  navigation-ink: '#2d2c2b'
  detail-ink: '#2d2c2b'
  field-ink: '#000000'
  field-fill: '#ffffff'
  section-ink: '#2d2c2b'
  item-ink: '#2d2c2b'
  copy-ink: '#2d2c2b'
  link-ink: '#2d2c2b'
  control-ink: '#ffffff'
  control-fill: '#2d2c2b'
  label-ink: '#63605d'
  caption-ink: '#2d2c2b'
  footer-ink: '#4b4c4d'
  pointer-ink: '#ffffff'
  pointer-fill: '#0061ef'
  pointer-hover-ink: '#ffffff'
  pointer-hover-fill: '#0040ea'
  feature-mobile-ink: '#2d2c2b'
  action-mobile-ink: '#ffffff'
  action-mobile-fill: '#0061ef'
  detail-mobile-ink: '#2d2c2b'
  feature-base: '#ffffff'
  nav-base: '#ffffff'
  action-base: '#0061ef'
  detail-base: '#f9f4f2'
  feature-label: '#000000'
typography:
  feature:
    fontFamily: Headspace Apercu
    fontSize: 52px
    fontWeight: 700
    lineHeight: 57.2px
    letterSpacing: -1.56px
  navigation:
    fontFamily: Headspace Apercu
    fontSize: 16px
    fontWeight: 400
    lineHeight: 18.4px
  action:
    fontFamily: Headspace Apercu
    fontSize: 14px
    fontWeight: 700
    lineHeight: 15.4px
  detail:
    fontFamily: Headspace Apercu
    fontSize: 32px
    fontWeight: 700
    lineHeight: 38.4px
    letterSpacing: -0.96px
  field:
    fontFamily: Headspace Apercu
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  section:
    fontFamily: Headspace Apercu
    fontSize: 32px
    fontWeight: 700
    lineHeight: 38.4px
    letterSpacing: -0.96px
  item:
    fontFamily: Headspace Apercu
    fontSize: 40px
    fontWeight: 700
    lineHeight: 46px
    letterSpacing: -1.2px
  copy:
    fontFamily: Headspace Apercu
    fontSize: 18px
    fontWeight: 500
    lineHeight: 26px
    letterSpacing: -0.18px
  link:
    fontFamily: Headspace Apercu
    fontSize: 16px
    fontWeight: 500
    lineHeight: 22px
    letterSpacing: -0.16px
  control:
    fontFamily: Headspace Apercu
    fontSize: 18px
    fontWeight: 700
    lineHeight: 21.6px
    letterSpacing: -0.54px
  label:
    fontFamily: Headspace Apercu
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  caption:
    fontFamily: Headspace Apercu
    fontSize: 16px
    fontWeight: 400
    lineHeight: 17.6px
  footer:
    fontFamily: Headspace Apercu
    fontSize: 16px
    fontWeight: 400
    lineHeight: 18.4px
  pointer:
    fontFamily: Headspace Apercu
    fontSize: 14px
    fontWeight: 700
    lineHeight: 15.4px
  pointer-hover:
    fontFamily: Headspace Apercu
    fontSize: 14px
    fontWeight: 700
    lineHeight: 15.4px
  feature-mobile:
    fontFamily: Headspace Apercu
    fontSize: 36px
    fontWeight: 700
    lineHeight: 36px
    letterSpacing: -1.08px
  action-mobile:
    fontFamily: Headspace Apercu
    fontSize: 14px
    fontWeight: 700
    lineHeight: 15.4px
  detail-mobile:
    fontFamily: Headspace Apercu
    fontSize: 24px
    fontWeight: 700
    lineHeight: 28.8px
    letterSpacing: -0.72px
rounded:
  radius-0: 0px
  radius-32: 32px
  radius-8: 8px
  radius-24: 24px
  radius-16: 16px
  radius-112: 112px
spacing:
  space-1: 4.8px
  space-2: 6px
  space-3: 8px
  space-4: 11px
  space-5: 12px
  space-6: 12.1px
  space-7: 13.2px
  space-8: 14px
  space-9: 14.3px
  space-10: 16px
  space-11: 20px
  space-12: 24px
  space-13: 32px
  space-14: 40px
  space-15: 48px
  space-16: 56px
  space-17: 64px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-0}'
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-32}'
    padding: 14.3px 24px
    height: 48px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    rounded: '{rounded.radius-0}'
  field:
    typography: '{typography.field}'
    textColor: '{colors.field-ink}'
    backgroundColor: '{colors.field-fill}'
    rounded: '{rounded.radius-8}'
    padding: 24px 16px 8px
    height: 58px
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
    padding: 16px 0px
    height: 58px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    backgroundColor: '{colors.control-fill}'
    rounded: '{rounded.radius-24}'
    padding: 0px 24px
    height: 48px
  label:
    typography: '{typography.label}'
    textColor: '{colors.label-ink}'
    rounded: '{rounded.radius-0}'
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  footer:
    typography: '{typography.footer}'
    textColor: '{colors.footer-ink}'
    rounded: '{rounded.radius-0}'
    padding: 0px 0px 40px
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    rounded: '{rounded.radius-32}'
    padding: 14.3px 24px
    height: 48px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    rounded: '{rounded.radius-32}'
    padding: 14.3px 24px
    height: 48px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill}'
    rounded: '{rounded.radius-32}'
    padding: 14.3px 24px
    height: 33px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
---

## Overview

Headspace pairs a friendly headline with a small blue trial button. The topic selectors use a larger, more conversational label.

This guide covers guided sessions and trial entry. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

## Colors

### Surfaces and labels

- **Primary** (`{colors.primary}`): Action fill.
- **On Primary** (`{colors.on-primary}`): Action label.
- **Canvas** (`{colors.canvas}`): White browser backing for a transparent page.
- **Ink** (`{colors.ink}`): High contrast type on the page.
- **Text Secondary** (`{colors.text-secondary}`): Supporting type in the example.
- **Surface** (`{colors.surface}`): Supporting surface in the example.
- **Line** (`{colors.line}`): Divider color in the example.
- **Feature Ink** (`{colors.feature-ink}`): Feature text.
- **Navigation Ink** (`{colors.navigation-ink}`): Navigation text.
- **Detail Ink** (`{colors.detail-ink}`): Detail text.
- **Field Ink** (`{colors.field-ink}`): Field text.
- **Field Fill** (`{colors.field-fill}`): Field fill.
- **Section Ink** (`{colors.section-ink}`): Section text.
- **Item Ink** (`{colors.item-ink}`): Item text.
- **Copy Ink** (`{colors.copy-ink}`): Copy text.
- **Link Ink** (`{colors.link-ink}`): Link text.
- **Control Ink** (`{colors.control-ink}`): Control text.
- **Control Fill** (`{colors.control-fill}`): Control fill.
- **Label Ink** (`{colors.label-ink}`): Label text.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
- **Footer Ink** (`{colors.footer-ink}`): Footer text.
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

Headspace Apercu. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | Headspace Apercu | 52px | 700 | 57.2px | -1.56px |
| navigation | Headspace Apercu | 16px | 400 | 18.4px | normal |
| action | Headspace Apercu | 14px | 700 | 15.4px | normal |
| detail | Headspace Apercu | 32px | 700 | 38.4px | -0.96px |
| field | Headspace Apercu | 16px | 400 | 24px | normal |
| section | Headspace Apercu | 32px | 700 | 38.4px | -0.96px |
| item | Headspace Apercu | 40px | 700 | 46px | -1.2px |
| copy | Headspace Apercu | 18px | 500 | 26px | -0.18px |
| link | Headspace Apercu | 16px | 500 | 22px | -0.16px |
| control | Headspace Apercu | 18px | 700 | 21.6px | -0.54px |
| label | Headspace Apercu | 16px | 400 | 24px | normal |
| caption | Headspace Apercu | 16px | 400 | 17.6px | normal |
| footer | Headspace Apercu | 16px | 400 | 18.4px | normal |
| pointer | Headspace Apercu | 14px | 700 | 15.4px | normal |
| pointer-hover | Headspace Apercu | 14px | 700 | 15.4px | normal |
| feature-mobile | Headspace Apercu | 36px | 700 | 36px | -1.08px |
| action-mobile | Headspace Apercu | 14px | 700 | 15.4px | normal |
| detail-mobile | Headspace Apercu | 24px | 700 | 28.8px | -0.72px |

## Layout

The desktop feature occupies 420 × 57 CSS pixels. Its text uses 52px type with 57.2px leading. The navigation example uses 16px text and 0px padding. The action occupies 122 × 48 CSS pixels including its 14.3px 24px padding.

### Spacing

Padding and gaps include 4.8px, 6px, 8px, 11px, 12px, 12.1px, 13.2px, 14px, 14.3px, 16px, 20px, 24px, 32px, 40px, 48px, 56px, 64px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

| Level | Treatment | Radius |
|---|---|---|
| action | rgba(65, 61, 69, 0.2) 0px 2px 0px 0px | 32px |
| pointer | rgba(65, 61, 69, 0.2) 0px 2px 0px 0px | 32px |
| pointer-hover | rgba(65, 61, 69, 0.2) 0px 2px 0px 0px | 32px |

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, navigation, detail, section, item, copy, link, label, caption, footer, feature-mobile, detail-mobile |
| 8px | field |
| 16px | Additional page element |
| 24px | control |
| 32px | action, pointer, pointer-hover, action-mobile |
| 112px | Additional page element |

## Components

### Guided sessions and trial entry

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h2 | 420 × 57 | 0px | 0px | 0px |
| navigation | a | 53 × 18 | 0px | 0px | 0px |
| action | a | 122 × 48 | 14.3px 24px | 32px | 2px |
| detail | p | 480 × 77 | 0px | 0px | 0px |
| field | input | 283 × 58 | 24px 16px 8px | 8px | 1px |
| section | h2 | 1344 × 38 | 0px | 0px | 0px |
| item | h3 | 336 × 92 | 0px | 0px | 0px |
| copy | p | 1440 × 26 | 0px | 0px | 0px |
| link | a | 1440 × 58 | 16px 0px | 0px | 0px |
| control | button | 158 × 48 | 0px 24px | 24px | 0px |
| label | label | 98 × 24 | 0px | 0px | 0px |
| caption | span | 42 × 44 | 0px | 0px | 0px |
| footer | footer | 1360 × 534 | 0px 0px 40px | 0px | 0px |
| pointer | a | 122 × 48 | 14.3px 24px | 32px | 2px |
| pointer-hover | a | 122 × 48 | 14.3px 24px | 32px | 2px |
| feature-mobile | h2 | 291 × 36 | 0px | 0px | 0px |
| action-mobile | a | 122 × 33 | 14.3px 24px | 32px | 2px |
| detail-mobile | p | 326 × 58 | 0px | 0px | 0px |

### Pointer states

Our Plans changes from regular to bold on hover. Its text stays #2d2c2b and its background remains transparent.

Compare `pointer` with `pointer-hover` for the a element.

## Do's and Don'ts

- Preserve the contrast between the 52px feature and the 32px detail.
- Keep the action’s 32px radius and its 700 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 52px | 36px | 420 → 291 |
| action | 14px | 14px | 122 → 122 |
| detail | 32px | 24px | 480 → 326 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the Headspace Apercu navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to guided sessions and trial entry in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and other motion timing are outside this guide. The sample layout is illustrative.
