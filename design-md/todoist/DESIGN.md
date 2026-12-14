---
version: '1'
name: Todoist
description: Todoist pairs warm paper tones with red registration buttons. Its supporting sentence takes a generous line beneath
  the headline.
colors:
  primary: '#e34432'
  on-primary: '#ffffff'
  canvas: '#fefdfc'
  ink: '#25221e'
  text-secondary: '#6f6d6b'
  surface: '#ffefe5'
  line: '#27211c2e'
  feature-ink: '#25221e'
  navigation-ink: '#25221e'
  detail-ink: '#24211ea8'
  section-ink: '#25221e'
  item-ink: '#25221e'
  copy-ink: '#25231f7d'
  link-ink: '#25221e'
  control-ink: '#ffffff'
  control-fill: '#e44232'
  label-ink: '#6f6d6b'
  caption-ink: '#6f6d6b'
  group-ink: '#25221e'
  group-fill: '#ffffff'
  footer-ink: '#25221e'
  pointer-ink: '#ffffff'
  pointer-fill: '#e44232'
  pointer-hover-ink: '#ffffff'
  pointer-hover-fill: '#e74535'
  feature-mobile-ink: '#25221e'
  action-mobile-ink: '#ffffff'
  action-mobile-fill: '#e34432'
  detail-mobile-ink: '#24211ea8'
  feature-base: '#fefdfc'
  nav-base: '#fefdfc'
  action-base: '#e34432'
  detail-base: '#fefdfc'
  feature-label: '#25221e'
typography:
  feature:
    fontFamily: Graphik-1bbd4a4c7a2fb472
    fontSize: 55px
    fontWeight: 600
    lineHeight: 63.25px
    letterSpacing: -0.55px
  navigation:
    fontFamily: Inter-5486e50ce5a4efdf
    fontSize: 15.5008px
    fontWeight: 500
    lineHeight: 20.9261px
    letterSpacing: 0.155008px
  action:
    fontFamily: Inter-5486e50ce5a4efdf
    fontSize: 15.5008px
    fontWeight: 600
    lineHeight: 20.9261px
    letterSpacing: 0.155008px
  detail:
    fontFamily: Inter-5486e50ce5a4efdf
    fontSize: 20.5008px
    fontWeight: 500
    lineHeight: 32.8013px
  section:
    fontFamily: Graphik-1bbd4a4c7a2fb472
    fontSize: 38px
    fontWeight: 600
    lineHeight: 48.64px
    letterSpacing: -0.19px
  item:
    fontFamily: Graphik-1bbd4a4c7a2fb472
    fontSize: 22px
    fontWeight: 600
    lineHeight: 28.16px
  copy:
    fontFamily: Inter-5486e50ce5a4efdf
    fontSize: 14.5008px
    fontWeight: 500
    lineHeight: 21.7512px
    letterSpacing: 0.18126px
  link:
    fontFamily: Graphik-1bbd4a4c7a2fb472
    fontSize: 16px
    fontWeight: 400
    lineHeight: 16px
  control:
    fontFamily: Graphik-1bbd4a4c7a2fb472
    fontSize: 15.5px
    fontWeight: 600
    lineHeight: 21px
  label:
    fontFamily: Helvetica
    fontSize: 16px
    fontWeight: 400
    lineHeight: 17.6px
  caption:
    fontFamily: Helvetica
    fontSize: 16px
    fontWeight: 400
    lineHeight: 17.6px
  group:
    fontFamily: Graphik-1bbd4a4c7a2fb472
    fontSize: 16px
    fontWeight: 400
    lineHeight: 16px
  footer:
    fontFamily: Graphik-1bbd4a4c7a2fb472
    fontSize: 16px
    fontWeight: 400
    lineHeight: 16px
  pointer:
    fontFamily: Graphik-1bbd4a4c7a2fb472
    fontSize: 15.5px
    fontWeight: 600
    lineHeight: 21px
  pointer-hover:
    fontFamily: Graphik-1bbd4a4c7a2fb472
    fontSize: 15.5px
    fontWeight: 600
    lineHeight: 21px
  feature-mobile:
    fontFamily: Graphik-1bbd4a4c7a2fb472
    fontSize: 37px
    fontWeight: 600
    lineHeight: 42.55px
    letterSpacing: -0.37px
  action-mobile:
    fontFamily: Inter-5486e50ce5a4efdf
    fontSize: 15px
    fontWeight: 600
    lineHeight: 20.25px
    letterSpacing: 0.15px
  detail-mobile:
    fontFamily: Inter-5486e50ce5a4efdf
    fontSize: 18px
    fontWeight: 500
    lineHeight: 28.8px
rounded:
  radius-0: 0px
  radius-8: 8px
  radius-10: 10px
  radius-15: 15px
  radius-6: 6px
spacing:
  space-1: 2px
  space-2: 4px
  space-3: 6px
  space-4: 6.5px
  space-5: 7px
  space-6: 8px
  space-7: 9px
  space-8: 10px
  space-9: 12px
  space-10: 13px
  space-11: 14px
  space-12: 16px
  space-13: 18px
  space-14: 24px
  space-15: 32px
  space-16: 35px
  space-17: 48px
  space-18: 96px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-8}'
    padding: 9px 14px
    height: 39px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-8}'
    padding: 9px 14px
    height: 39px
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
    backgroundColor: '{colors.control-fill}'
    rounded: '{rounded.radius-8}'
    padding: 9px 14px
    height: 39px
  label:
    typography: '{typography.label}'
    textColor: '{colors.label-ink}'
    rounded: '{rounded.radius-0}'
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  group:
    typography: '{typography.group}'
    textColor: '{colors.group-ink}'
    backgroundColor: '{colors.group-fill}'
    rounded: '{rounded.radius-10}'
    padding: 24px 24px 12px
  footer:
    typography: '{typography.footer}'
    textColor: '{colors.footer-ink}'
    rounded: '{rounded.radius-0}'
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    rounded: '{rounded.radius-8}'
    padding: 9px 14px
    height: 39px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    rounded: '{rounded.radius-8}'
    padding: 9px 14px
    height: 39px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill}'
    rounded: '{rounded.radius-8}'
    padding: 9px 14px
    height: 38px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
---

## Overview

Todoist pairs warm paper tones with red registration buttons. Its supporting sentence takes a generous line beneath the headline.

This guide covers task capture and app setup. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Control Fill** (`{colors.control-fill}`): Control fill.
- **Label Ink** (`{colors.label-ink}`): Label text.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
- **Group Ink** (`{colors.group-ink}`): Group text.
- **Group Fill** (`{colors.group-fill}`): Group fill.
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

Graphik-1bbd4a4c7a2fb472, Inter-5486e50ce5a4efdf, Helvetica. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | Graphik-1bbd4a4c7a2fb472 | 55px | 600 | 63.25px | -0.55px |
| navigation | Inter-5486e50ce5a4efdf | 15.5008px | 500 | 20.9261px | 0.155008px |
| action | Inter-5486e50ce5a4efdf | 15.5008px | 600 | 20.9261px | 0.155008px |
| detail | Inter-5486e50ce5a4efdf | 20.5008px | 500 | 32.8013px | normal |
| section | Graphik-1bbd4a4c7a2fb472 | 38px | 600 | 48.64px | -0.19px |
| item | Graphik-1bbd4a4c7a2fb472 | 22px | 600 | 28.16px | normal |
| copy | Inter-5486e50ce5a4efdf | 14.5008px | 500 | 21.7512px | 0.18126px |
| link | Graphik-1bbd4a4c7a2fb472 | 16px | 400 | 16px | normal |
| control | Graphik-1bbd4a4c7a2fb472 | 15.5px | 600 | 21px | normal |
| label | Helvetica | 16px | 400 | 17.6px | normal |
| caption | Helvetica | 16px | 400 | 17.6px | normal |
| group | Graphik-1bbd4a4c7a2fb472 | 16px | 400 | 16px | normal |
| footer | Graphik-1bbd4a4c7a2fb472 | 16px | 400 | 16px | normal |
| pointer | Graphik-1bbd4a4c7a2fb472 | 15.5px | 600 | 21px | normal |
| pointer-hover | Graphik-1bbd4a4c7a2fb472 | 15.5px | 600 | 21px | normal |
| feature-mobile | Graphik-1bbd4a4c7a2fb472 | 37px | 600 | 42.55px | -0.37px |
| action-mobile | Inter-5486e50ce5a4efdf | 15px | 600 | 20.25px | 0.15px |
| detail-mobile | Inter-5486e50ce5a4efdf | 18px | 500 | 28.8px | normal |

## Layout

The desktop feature occupies 802 × 127 CSS pixels. Its text uses 55px type with 63.25px leading. The navigation example uses 15.5008px text and 9px 14px padding. The action occupies 126 × 39 CSS pixels including its 9px 14px padding.

### Spacing

Padding and gaps include 2px, 4px, 6px, 6.5px, 7px, 8px, 9px, 10px, 12px, 13px, 14px, 16px, 18px, 24px, 32px, 35px, 48px, 96px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, detail, section, item, copy, link, label, caption, footer, feature-mobile, detail-mobile |
| 6px | Additional page element |
| 8px | navigation, action, control, pointer, pointer-hover, action-mobile |
| 10px | group |
| 15px | Additional page element |

## Components

### Task capture and app setup

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 802 × 127 | 0px | 0px | 0px |
| navigation | a | 101 × 39 | 9px 14px | 8px | 0px |
| action | a | 126 × 39 | 9px 14px | 8px | 0px |
| detail | p | 802 × 66 | 0px | 0px | 0px |
| section | h2 | 650 × 97 | 0px | 0px | 0px |
| item | h3 | 317 × 28 | 0px | 0px | 0px |
| copy | p | 400 × 44 | 0px | 0px | 0px |
| link | a | 128 × 19 | 0px | 0px | 0px |
| control | button | 108 × 39 | 9px 14px | 8px | 0px |
| label | label | 270 × 24 | 0px | 0px | 0px |
| caption | span | 145 × 18 | 0px | 0px | 0px |
| group | article | 462 × 160 | 24px 24px 12px | 10px | 1px |
| footer | footer | 291 × 48 | 0px | 0px | 0px |
| pointer | button | 108 × 39 | 9px 14px | 8px | 0px |
| pointer-hover | button | 108 × 39 | 9px 14px | 8px | 0px |
| feature-mobile | h1 | 327 × 128 | 0px | 0px | 0px |
| action-mobile | a | 123 × 38 | 9px 14px | 8px | 0px |
| detail-mobile | p | 327 × 115 | 0px | 0px | 0px |

### Pointer states

On the desktop “Business” link, background-color changes from `rgba(0, 0, 0, 0)` to `rgba(37, 34, 30, 0.07)`.

Compare `pointer` with `pointer-hover` for the button element.

## Do's and Don'ts

- Preserve the contrast between the 55px feature and the 20.5008px detail.
- Keep the action’s 8px radius and its 600 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 55px | 37px | 802 → 327 |
| action | 15.5008px | 15px | 126 → 123 |
| detail | 20.5008px | 18px | 802 → 327 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the Inter-5486e50ce5a4efdf navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to task capture and app setup in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
