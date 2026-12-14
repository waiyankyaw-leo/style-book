---
version: '1'
name: SoundCloud
description: SoundCloud sets a charcoal search field inside a darker header. White account controls stand out from the surrounding
  links.
colors:
  primary: '#ffffff'
  on-primary: '#121212'
  canvas: '#121212'
  ink: '#ffffff'
  text-secondary: '#999999'
  surface: '#303030'
  line: '#303030'
  feature-ink: '#ffffff'
  navigation-ink: '#999999'
  detail-ink: '#ffffff'
  detail-fill: '#303030'
  field-ink: '#ffffff'
  field-fill: '#303030'
  section-ink: '#ffffff'
  copy-ink: '#ffffff'
  link-ink: '#999999'
  control-ink: '#999999'
  caption-ink: '#ffffff'
  feature-mobile-ink: '#ffffff'
  navigation-mobile-ink: '#999999'
  feature-base: '#666666'
  nav-base: '#121212'
  action-base: '#ffffff'
  detail-base: '#303030'
  feature-label: '#ffffff'
typography:
  feature:
    fontFamily: Söhne
    fontSize: 28px
    fontWeight: 600
    lineHeight: 36px
  navigation:
    fontFamily: Söhne
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
  action:
    fontFamily: Söhne
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
  detail:
    fontFamily: Söhne
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  field:
    fontFamily: Söhne
    fontSize: 18px
    fontWeight: 400
    lineHeight: 20px
  section:
    fontFamily: Söhne
    fontSize: 65px
    fontWeight: 800
    lineHeight: 55.25px
    letterSpacing: -1.3px
  copy:
    fontFamily: Söhne
    fontSize: 19px
    fontWeight: 600
    lineHeight: 20.9px
    letterSpacing: -0.19px
  link:
    fontFamily: Söhne
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
  control:
    fontFamily: Söhne
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
  caption:
    fontFamily: Söhne
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
  feature-mobile:
    fontFamily: Söhne
    fontSize: 28px
    fontWeight: 600
    lineHeight: 36px
  navigation-mobile:
    fontFamily: Söhne
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
rounded:
  radius-0: 0px
  radius-9999: 9999px
  radius-3: 3px
  radius-4: 4px
  radius-8: 8px
spacing:
  space-1: 4px
  space-2: 6px
  space-3: 8px
  space-4: 12px
  space-5: 13px
  space-6: 16px
  space-7: 18px
  space-8: 20px
  space-9: 23px
  space-10: 24px
  space-11: 40px
  space-12: 75px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-0}'
    padding: 13px 8px
    height: 46px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-9999}'
    padding: 6px 12px
    height: 32px
  detail:
    typography: '{typography.detail}'
    textColor: '{colors.detail-ink}'
    backgroundColor: '{colors.detail-fill}'
    rounded: '{rounded.radius-3}'
    padding: 8px 40px 8px 16px
    height: 36px
  field:
    typography: '{typography.field}'
    textColor: '{colors.field-ink}'
    backgroundColor: '{colors.field-fill}'
    rounded: '{rounded.radius-9999}'
    padding: 8px 40px 8px 20px
    height: 46px
  section:
    typography: '{typography.section}'
    textColor: '{colors.section-ink}'
    rounded: '{rounded.radius-0}'
  copy:
    typography: '{typography.copy}'
    textColor: '{colors.copy-ink}'
    rounded: '{rounded.radius-0}'
  link:
    typography: '{typography.link}'
    textColor: '{colors.link-ink}'
    rounded: '{rounded.radius-0}'
    padding: 12px 8px
    height: 46px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-0}'
    height: 24px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  navigation-mobile:
    typography: '{typography.navigation-mobile}'
    textColor: '{colors.navigation-mobile-ink}'
    rounded: '{rounded.radius-0}'
    padding: 13px 8px
    height: 46px
---

## Overview

SoundCloud sets a charcoal search field inside a darker header. White account controls stand out from the surrounding links.

This guide covers search and listener onboarding. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Detail Fill** (`{colors.detail-fill}`): Detail fill.
- **Field Ink** (`{colors.field-ink}`): Field text.
- **Field Fill** (`{colors.field-fill}`): Field fill.
- **Section Ink** (`{colors.section-ink}`): Section text.
- **Copy Ink** (`{colors.copy-ink}`): Copy text.
- **Link Ink** (`{colors.link-ink}`): Link text.
- **Control Ink** (`{colors.control-ink}`): Control text.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
- **Feature Mobile Ink** (`{colors.feature-mobile-ink}`): Feature mobile text.
- **Navigation Mobile Ink** (`{colors.navigation-mobile-ink}`): Navigation mobile text.
- **Feature Base** (`{colors.feature-base}`): Example backdrop for the feature text.
- **Nav Base** (`{colors.nav-base}`): Example backdrop for navigation.
- **Action Base** (`{colors.action-base}`): Example backdrop for the action.
- **Detail Base** (`{colors.detail-base}`): Example backdrop for supporting text.
- **Feature Label** (`{colors.feature-label}`): Supporting text over the feature.

A transparent control inherits its surrounding surface. Example backdrops pair colors for legibility when campaign imagery is absent. The surface and divider roles describe the example composition.

## Typography

### Font Family

Söhne. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | Söhne | 28px | 600 | 36px | normal |
| navigation | Söhne | 14px | 600 | 20px | normal |
| action | Söhne | 14px | 600 | 20px | normal |
| detail | Söhne | 14px | 400 | 20px | normal |
| field | Söhne | 18px | 400 | 20px | normal |
| section | Söhne | 65px | 800 | 55.25px | -1.3px |
| copy | Söhne | 19px | 600 | 20.9px | -0.19px |
| link | Söhne | 14px | 600 | 20px | normal |
| control | Söhne | 14px | 600 | 20px | normal |
| caption | Söhne | 14px | 600 | 20px | normal |
| feature-mobile | Söhne | 28px | 600 | 36px | normal |
| navigation-mobile | Söhne | 14px | 600 | 20px | normal |

## Layout

The desktop feature occupies 184 × 22 CSS pixels. Its text uses 28px type with 36px leading. The navigation example uses 14px text and 13px 8px padding. The action occupies 121 × 32 CSS pixels including its 6px 12px padding.

### Spacing

Padding and gaps include 4px, 6px, 8px, 12px, 13px, 16px, 18px, 20px, 23px, 24px, 40px, 75px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, navigation, section, copy, link, control, caption, feature-mobile, navigation-mobile |
| 3px | detail |
| 4px | Additional page element |
| 8px | Additional page element |
| 9999px | action, field |

## Components

### Search and listener onboarding

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 184 × 22 | 0px | 0px | 0px |
| navigation | a | 54 × 46 | 13px 8px | 0px | 0px |
| action | button | 121 × 32 | 6px 12px | 9999px | 0px |
| detail | input | 440 × 36 | 8px 40px 8px 16px | 3px | 1px |
| field | input | 600 × 46 | 8px 40px 8px 20px | 9999px | 1px |
| section | h2 | 1176 × 111 | 0px | 0px | 0px |
| copy | p | 560 × 63 | 0px | 0px | 0px |
| link | a | 38 × 46 | 12px 8px | 0px | 0px |
| control | button | 24 × 24 | 0px | 0px | 0px |
| caption | span | 43 × 20 | 0px | 0px | 0px |
| feature-mobile | h1 | 184 × 22 | 0px | 0px | 0px |
| navigation-mobile | a | 54 × 46 | 13px 8px | 0px | 0px |

### Pointer states

In the playlist discovery header, Feed changes from #999999 to white on hover. The selected Home link keeps its white bottom rule while the pointer moves across other links.

## Do's and Don'ts

- Preserve the contrast between the 28px feature and the 14px detail.
- Keep the action’s 9999px radius and its 600 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 28px | 28px | 184 → 184 |
| navigation | 14px | 14px | 54 → 54 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the Söhne navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to search and listener onboarding in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and other motion timing are outside this guide. The sample layout is illustrative.
