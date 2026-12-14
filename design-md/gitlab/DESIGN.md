---
version: '1'
name: GitLab
description: GitLab uses a large pale headline and a light trial action on a dark introduction. The same type family carries
  the smaller links.
colors:
  primary: '#fcfbfc'
  on-primary: '#18171d'
  canvas: '#fcfbfc'
  ink: '#18171d'
  text-secondary: '#0000ee'
  surface: '#fcfbfc'
  line: '#ffffff33'
  feature-ink: '#fcfbfc'
  navigation-ink: '#fcfbfc'
  detail-ink: '#ffffffd9'
  section-ink: '#fcfbfc'
  item-ink: '#18171d'
  copy-ink: '#fcfbfc'
  link-ink: '#fcfbfc'
  control-ink: '#fcfbfc'
  caption-ink: '#fcfbfc'
  footer-ink: '#18171d'
  feature-mobile-ink: '#fcfbfc'
  action-mobile-ink: '#fcfbfc'
  action-mobile-fill: '#18171d'
  detail-mobile-ink: '#ffffffd9'
  feature-base: '#18171d'
  nav-base: '#18171d'
  action-base: '#fcfbfc'
  detail-base: '#18171d'
  feature-label: '#fcfbfc'
typography:
  feature:
    fontFamily: GitLab Sans
    fontSize: 96px
    fontWeight: 660
    lineHeight: 99.84px
    letterSpacing: -2.88px
  navigation:
    fontFamily: GitLab Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  action:
    fontFamily: GitLab Sans
    fontSize: 18px
    fontWeight: 660
    lineHeight: 22.5px
  detail:
    fontFamily: GitLab Sans
    fontSize: 24px
    fontWeight: 400
    lineHeight: 31.92px
    letterSpacing: -0.48px
  section:
    fontFamily: GitLab Sans
    fontSize: 18px
    fontWeight: 660
    lineHeight: 28px
  item:
    fontFamily: GitLab Sans
    fontSize: 32px
    fontWeight: 580
    lineHeight: 36px
    letterSpacing: -0.64px
  copy:
    fontFamily: GitLab Sans
    fontSize: 96px
    fontWeight: 660
    lineHeight: 99.84px
    letterSpacing: -2.88px
  link:
    fontFamily: GitLab Sans
    fontSize: 18px
    fontWeight: 660
    lineHeight: 22.5px
  control:
    fontFamily: GitLab Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  caption:
    fontFamily: GitLab Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  footer:
    fontFamily: GitLab Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  feature-mobile:
    fontFamily: GitLab Sans
    fontSize: 48px
    fontWeight: 660
    lineHeight: 49.92px
    letterSpacing: -1.44px
  action-mobile:
    fontFamily: GitLab Sans
    fontSize: 14px
    fontWeight: 660
    lineHeight: 17.5px
  detail-mobile:
    fontFamily: GitLab Sans
    fontSize: 22px
    fontWeight: 400
    lineHeight: 29.26px
    letterSpacing: -0.44px
rounded:
  radius-0: 0px
  radius-4: 4px
  radius-120: 120px
spacing:
  space-1: 1px
  space-2: 4px
  space-3: 6px
  space-4: 8px
  space-5: 11px
  space-6: 12px
  space-7: 16px
  space-8: 24px
  space-9: 32px
  space-10: 40px
  space-11: 48px
  space-12: 64px
  space-13: 96px
  space-14: 120px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-4}'
    height: 24px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-4}'
    padding: 11px 16px
    height: 47px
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
    rounded: '{rounded.radius-4}'
    padding: 11px 16px
    height: 45px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-4}'
    height: 24px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  footer:
    typography: '{typography.footer}'
    textColor: '{colors.footer-ink}'
    rounded: '{rounded.radius-0}'
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  action-mobile:
    typography: '{typography.action-mobile}'
    textColor: '{colors.action-mobile-ink}'
    backgroundColor: '{colors.action-mobile-fill}'
    rounded: '{rounded.radius-4}'
    padding: 8px 12px
    height: 36px
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
---

## Overview

GitLab uses a large pale headline and a light trial action on a dark introduction. The same type family carries the smaller links.

This guide covers project onboarding and trials. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Footer Ink** (`{colors.footer-ink}`): Footer text.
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

GitLab Sans. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | GitLab Sans | 96px | 660 | 99.84px | -2.88px |
| navigation | GitLab Sans | 16px | 400 | 24px | normal |
| action | GitLab Sans | 18px | 660 | 22.5px | normal |
| detail | GitLab Sans | 24px | 400 | 31.92px | -0.48px |
| section | GitLab Sans | 18px | 660 | 28px | normal |
| item | GitLab Sans | 32px | 580 | 36px | -0.64px |
| copy | GitLab Sans | 96px | 660 | 99.84px | -2.88px |
| link | GitLab Sans | 18px | 660 | 22.5px | normal |
| control | GitLab Sans | 16px | 400 | 24px | normal |
| caption | GitLab Sans | 16px | 400 | 24px | normal |
| footer | GitLab Sans | 16px | 400 | 24px | normal |
| feature-mobile | GitLab Sans | 48px | 660 | 49.92px | -1.44px |
| action-mobile | GitLab Sans | 14px | 660 | 17.5px | normal |
| detail-mobile | GitLab Sans | 22px | 400 | 29.26px | -0.44px |

## Layout

The desktop feature occupies 1111 × 200 CSS pixels. Its text uses 96px type with 99.84px leading. The navigation example uses 16px text and 0px padding. The action occupies 141 × 47 CSS pixels including its 11px 16px padding.

### Spacing

Padding and gaps include 1px, 4px, 6px, 8px, 11px, 12px, 16px, 24px, 32px, 40px, 48px, 64px, 96px, 120px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, detail, section, item, copy, caption, footer, feature-mobile, detail-mobile |
| 4px | navigation, action, link, control, action-mobile |
| 120px | Additional page element |

## Components

### Project onboarding and trials

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h1 | 1111 × 200 | 0px | 0px | 0px |
| navigation | a | 52 × 24 | 0px | 4px | 0px |
| action | a | 141 × 47 | 11px 16px | 4px | 1px |
| detail | p | 370 × 64 | 0px | 0px | 0px |
| section | h2 | 290 × 56 | 0px | 0px | 0px |
| item | h3 | 477 × 72 | 0px | 0px | 0px |
| copy | p | 1111 × 200 | 0px | 0px | 0px |
| link | a | 170 × 45 | 11px 16px | 4px | 0px |
| control | button | 83 × 24 | 0px | 4px | 0px |
| caption | span | 63 × 24 | 0px | 0px | 0px |
| footer | footer | 164 × 92 | 0px | 0px | 0px |
| feature-mobile | h1 | 356 × 150 | 0px | 0px | 0px |
| action-mobile | a | 111 × 36 | 8px 12px | 4px | 1px |
| detail-mobile | p | 356 × 59 | 0px | 0px | 0px |

### Pointer states

On the desktop “Platform” link, color changes from `rgb(252, 251, 252)` to `rgb(209, 208, 211)`.

## Do's and Don'ts

- Preserve the contrast between the 96px feature and the 24px detail.
- Keep the action’s 4px radius and its 660 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 96px | 48px | 1111 → 356 |
| action | 18px | 14px | 141 → 111 |
| detail | 24px | 22px | 370 → 356 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the GitLab Sans navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to project onboarding and trials in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
