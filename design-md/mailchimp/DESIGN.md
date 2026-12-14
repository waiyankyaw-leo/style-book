---
version: '1'
name: Mailchimp
description: Mailchimp gives trial buttons a yellow fill and dark lettering. Large serif campaign copy sits above the offer
  details.
colors:
  primary: '#ffe01b'
  on-primary: '#231e15'
  canvas: '#ffffff'
  ink: '#000000'
  text-secondary: '#004e56'
  surface: '#ffe01b'
  line: '#bcbab6'
  feature-ink: '#ffffff'
  navigation-ink: '#231e15'
  detail-ink: '#ffffff'
  section-ink: '#231e15'
  item-ink: '#231e15'
  copy-ink: '#ffffff'
  link-ink: '#004e56'
  label-ink: '#ffffff'
  label-fill: '#231e15'
  caption-ink: '#ffffff'
  group-ink: '#000000'
  group-fill: '#ffffff'
  feature-mobile-ink: '#ffffff'
  action-mobile-ink: '#231e15'
  action-mobile-fill: '#ffe01b'
  detail-mobile-ink: '#ffffff'
  feature-base: '#000000'
  nav-base: '#ffffff'
  action-base: '#ffe01b'
  detail-base: '#000000'
  feature-label: '#ffffff'
typography:
  feature:
    fontFamily: Means Web
    fontSize: 64px
    fontWeight: 400
    lineHeight: 76.8px
    letterSpacing: -1.2px
  navigation:
    fontFamily: Tally
    fontSize: 13px
    fontWeight: 700
    lineHeight: 14.3px
  action:
    fontFamily: Tally
    fontSize: 15px
    fontWeight: 600
    lineHeight: 24px
  detail:
    fontFamily: Tally
    fontSize: 20px
    fontWeight: 400
    lineHeight: 32px
  section:
    fontFamily: Means Web
    fontSize: 40px
    fontWeight: 400
    lineHeight: 40px
    letterSpacing: -0.5px
  item:
    fontFamily: Tally
    fontSize: 23px
    fontWeight: 400
    lineHeight: 30px
  copy:
    fontFamily: Tally
    fontSize: 13px
    fontWeight: 400
    lineHeight: 17.55px
  link:
    fontFamily: Tally
    fontSize: 16px
    fontWeight: 400
    lineHeight: 0px
  label:
    fontFamily: Tally
    fontSize: 13px
    fontWeight: 500
    lineHeight: 16.25px
  caption:
    fontFamily: Tally
    fontSize: 13px
    fontWeight: 400
    lineHeight: 17.55px
  group:
    fontFamily: Tally
    fontSize: 16px
    fontWeight: 400
    lineHeight: 21.6px
  feature-mobile:
    fontFamily: Means Web
    fontSize: 36px
    fontWeight: 400
    lineHeight: 46.8px
  action-mobile:
    fontFamily: Tally
    fontSize: 13px
    fontWeight: 700
    lineHeight: 19.5px
  detail-mobile:
    fontFamily: Tally
    fontSize: 16px
    fontWeight: 400
    lineHeight: 20px
rounded:
  radius-0: 0px
  radius-3: 3px
  radius-40: 40px
  radius-30: 30px
  radius-24: 24px
  radius-26: 26px
  radius-32: 32px
  radius-10: 10px
spacing:
  space-1: 2px
  space-2: 6px
  space-3: 8px
  space-4: 10px
  space-5: 12px
  space-6: 14px
  space-7: 16px
  space-8: 24px
  space-9: 32px
  space-10: 38px
  space-11: 40px
  space-12: 48px
  space-13: 60px
  space-14: 64px
  space-15: 68px
  space-16: 80px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-3}'
    padding: 8px
    height: 30px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-40}'
    padding: 12px 24px
    height: 48px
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
    padding: 6px 0px 0px
  label:
    typography: '{typography.label}'
    textColor: '{colors.label-ink}'
    backgroundColor: '{colors.label-fill}'
    rounded: '{rounded.radius-30}'
    padding: 8px 10px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  group:
    typography: '{typography.group}'
    textColor: '{colors.group-ink}'
    backgroundColor: '{colors.group-fill}'
    rounded: '{rounded.radius-24}'
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill}'
    rounded: '{rounded.radius-26}'
    padding: 6px 16px
    height: 32px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
---

## Overview

Mailchimp gives trial buttons a yellow fill and dark lettering. Large serif campaign copy sits above the offer details.

This guide covers trial entry and campaign plans. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Label Ink** (`{colors.label-ink}`): Label text.
- **Label Fill** (`{colors.label-fill}`): Label fill.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
- **Group Ink** (`{colors.group-ink}`): Group text.
- **Group Fill** (`{colors.group-fill}`): Group fill.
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

Means Web, Tally. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | Means Web | 64px | 400 | 76.8px | -1.2px |
| navigation | Tally | 13px | 700 | 14.3px | normal |
| action | Tally | 15px | 600 | 24px | normal |
| detail | Tally | 20px | 400 | 32px | normal |
| section | Means Web | 40px | 400 | 40px | -0.5px |
| item | Tally | 23px | 400 | 30px | normal |
| copy | Tally | 13px | 400 | 17.55px | normal |
| link | Tally | 16px | 400 | 0px | normal |
| label | Tally | 13px | 500 | 16.25px | normal |
| caption | Tally | 13px | 400 | 17.55px | normal |
| group | Tally | 16px | 400 | 21.6px | normal |
| feature-mobile | Means Web | 36px | 400 | 46.8px | normal |
| action-mobile | Tally | 13px | 700 | 19.5px | normal |
| detail-mobile | Tally | 16px | 400 | 20px | normal |

## Layout

The desktop feature occupies 960 × 154 CSS pixels. Its text uses 64px type with 76.8px leading. The navigation example uses 13px text and 8px padding. The action occupies 343 × 48 CSS pixels including its 12px 24px padding.

### Spacing

Padding and gaps include 2px, 6px, 8px, 10px, 12px, 14px, 16px, 24px, 32px, 38px, 40px, 48px, 60px, 64px, 68px, 80px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

| Level | Treatment | Radius |
|---|---|---|
| action | rgb(35, 30, 21) 0px 0px 0px 1px | 40px |

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, detail, section, item, copy, link, caption, feature-mobile, detail-mobile |
| 3px | navigation |
| 10px | Additional page element |
| 24px | group |
| 26px | action-mobile |
| 30px | label |
| 32px | Additional page element |
| 40px | action |

## Components

### Trial entry and campaign plans

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 960 × 154 | 0px | 0px | 0px |
| navigation | button | 186 × 30 | 8px | 3px | 0px |
| action | a | 343 × 48 | 12px 24px | 40px | 0px |
| detail | p | 720 × 64 | 0px | 0px | 0px |
| section | h2 | 591 × 40 | 0px | 0px | 0px |
| item | h3 | 274 × 30 | 0px | 0px | 0px |
| copy | p | 493 × 18 | 0px | 0px | 0px |
| link | a | 2 × 16 | 6px 0px 0px | 0px | 0px |
| label | label | 66 × 32 | 8px 10px | 30px | 0px |
| caption | span | 493 × 18 | 0px | 0px | 0px |
| group | article | 632 × 482 | 0px | 24px | 0px |
| feature-mobile | h1 | 343 × 94 | 0px | 0px | 0px |
| action-mobile | a | 124 × 32 | 6px 16px | 26px | 0px |
| detail-mobile | p | 343 × 60 | 0px | 0px | 0px |

### Pointer states

Pricing keeps its dark label on hover. The background transitions to a 5% tint of #231e15 in 150ms with 3px corners.

## Do's and Don'ts

- Preserve the contrast between the 64px feature and the 20px detail.
- Keep the action’s 40px radius and its 600 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 64px | 36px | 960 → 343 |
| action | 15px | 13px | 343 → 124 |
| detail | 20px | 16px | 720 → 343 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the Tally navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to trial entry and campaign plans in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and other motion timing are outside this guide. The sample layout is illustrative.
