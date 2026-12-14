---
version: '1'
name: BBC
description: BBC uses a serif headline and compact section links. A black registration action sits against the white header.
colors:
  primary: '#000000'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#000000'
  text-secondary: '#eb0000'
  surface: '#e6e8ea'
  line: '#000000'
  feature-ink: '#202224'
  navigation-ink: '#000000'
  detail-ink: '#202224'
  section-ink: '#202224'
  item-ink: '#000000'
  copy-ink: '#545658'
  link-ink: '#000000'
  control-ink: '#000000'
  caption-ink: '#ffffff'
  menu-ink: '#000000'
  menu-fill: '#ffffff'
  menu-hover-ink: '#000000'
  menu-hover-fill: '#e6e8ea'
  pointer-ink: '#000000'
  pointer-fill: '#ffffff'
  pointer-hover-ink: '#000000'
  pointer-hover-fill: '#e6e8ea'
  feature-mobile-ink: '#202224'
  detail-mobile-ink: '#202224'
  feature-base: '#ffffff'
  nav-base: '#ffffff'
  action-base: '#000000'
  detail-base: '#ffffff'
  feature-label: '#000000'
typography:
  feature:
    fontFamily: BBC Reith Serif
    fontSize: 28px
    fontWeight: 500
    lineHeight: 32px
    letterSpacing: -0.56px
  navigation:
    fontFamily: BBC Reith Sans
    fontSize: 14px
    fontWeight: 500
    lineHeight: 18px
  action:
    fontFamily: BBC Reith Sans
    fontSize: 16px
    fontWeight: 500
    lineHeight: 18px
  detail:
    fontFamily: BBC Reith Serif
    fontSize: 14px
    fontWeight: 400
    lineHeight: 18px
  section:
    fontFamily: BBC Reith Serif
    fontSize: 18px
    fontWeight: 500
    lineHeight: 22px
    letterSpacing: -0.36px
  item:
    fontFamily: BBC Reith Serif
    fontSize: 14px
    fontWeight: 500
    lineHeight: 18px
    letterSpacing: -0.28px
  copy:
    fontFamily: BBC Reith Sans
    fontSize: 12px
    fontWeight: 400
    lineHeight: 14px
    letterSpacing: -0.12px
  link:
    fontFamily: BBC Reith Sans
    fontSize: 14px
    fontWeight: 700
    lineHeight: 18px
  control:
    fontFamily: BBC Reith Sans
    fontSize: 16px
    fontWeight: 500
    lineHeight: 18px
  caption:
    fontFamily: BBC Reith Sans
    fontSize: 16px
    fontWeight: 500
    lineHeight: 18px
  menu:
    fontFamily: Times New Roman
    fontSize: 13.3333px
    fontWeight: 400
  menu-hover:
    fontFamily: Times New Roman
    fontSize: 13.3333px
    fontWeight: 400
  pointer:
    fontFamily: Times New Roman
    fontSize: 13.3333px
    fontWeight: 400
  pointer-hover:
    fontFamily: Times New Roman
    fontSize: 13.3333px
    fontWeight: 400
  feature-mobile:
    fontFamily: BBC Reith Serif
    fontSize: 24px
    fontWeight: 500
    lineHeight: 28px
    letterSpacing: -0.48px
  detail-mobile:
    fontFamily: BBC Reith Serif
    fontSize: 14px
    fontWeight: 400
    lineHeight: 18px
rounded:
  radius-0: 0px
spacing:
  space-1: 2px
  space-2: 2.6px
  space-3: 4px
  space-4: 6px
  space-5: 8px
  space-6: 9.3px
  space-7: 12px
  space-8: 16px
  space-9: 24px
components:
  feature:
    typography: '{typography.feature}'
    textColor: '{colors.feature-ink}'
    rounded: '{rounded.radius-0}'
  nav-link:
    typography: '{typography.navigation}'
    textColor: '{colors.navigation-ink}'
    rounded: '{rounded.radius-0}'
    padding: 12px 8px
    height: 42px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.radius-0}'
    padding: 6px 12px
    height: 34px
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
    padding: 12px 8px
    height: 42px
  control:
    typography: '{typography.control}'
    textColor: '{colors.control-ink}'
    rounded: '{rounded.radius-0}'
    padding: 6px 12px
    height: 34px
  caption:
    typography: '{typography.caption}'
    textColor: '{colors.caption-ink}'
    rounded: '{rounded.radius-0}'
  menu:
    typography: '{typography.menu}'
    textColor: '{colors.menu-ink}'
    backgroundColor: '{colors.menu-fill}'
    rounded: '{rounded.radius-0}'
    height: 30px
  menu-hover:
    typography: '{typography.menu-hover}'
    textColor: '{colors.menu-hover-ink}'
    backgroundColor: '{colors.menu-hover-fill}'
    rounded: '{rounded.radius-0}'
    height: 30px
  pointer:
    typography: '{typography.pointer}'
    textColor: '{colors.pointer-ink}'
    backgroundColor: '{colors.pointer-fill}'
    rounded: '{rounded.radius-0}'
    height: 30px
  pointer-hover:
    typography: '{typography.pointer-hover}'
    textColor: '{colors.pointer-hover-ink}'
    backgroundColor: '{colors.pointer-hover-fill}'
    rounded: '{rounded.radius-0}'
    height: 30px
  feature-mobile:
    typography: '{typography.feature-mobile}'
    textColor: '{colors.feature-mobile-ink}'
    rounded: '{rounded.radius-0}'
  detail-mobile:
    typography: '{typography.detail-mobile}'
    textColor: '{colors.detail-mobile-ink}'
    rounded: '{rounded.radius-0}'
---

## Overview

BBC uses a serif headline and compact section links. A black registration action sits against the white header.

This guide covers headline hierarchy and related reports. The examples use original wording. Feature, navigation, action and detail refer to the four elements compared below.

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
- **Section Ink** (`{colors.section-ink}`): Section text.
- **Item Ink** (`{colors.item-ink}`): Item text.
- **Copy Ink** (`{colors.copy-ink}`): Copy text.
- **Link Ink** (`{colors.link-ink}`): Link text.
- **Control Ink** (`{colors.control-ink}`): Control text.
- **Caption Ink** (`{colors.caption-ink}`): Caption text.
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

BBC Reith Serif, BBC Reith Sans, Times New Roman. These are CSS family names. Local availability determines which typeface appears.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| feature | BBC Reith Serif | 28px | 500 | 32px | -0.56px |
| navigation | BBC Reith Sans | 14px | 500 | 18px | normal |
| action | BBC Reith Sans | 16px | 500 | 18px | normal |
| detail | BBC Reith Serif | 14px | 400 | 18px | normal |
| section | BBC Reith Serif | 18px | 500 | 22px | -0.36px |
| item | BBC Reith Serif | 14px | 500 | 18px | -0.28px |
| copy | BBC Reith Sans | 12px | 400 | 14px | -0.12px |
| link | BBC Reith Sans | 14px | 700 | 18px | normal |
| control | BBC Reith Sans | 16px | 500 | 18px | normal |
| caption | BBC Reith Sans | 16px | 500 | 18px | normal |
| menu | Times New Roman | 13.3333px | 400 | normal | normal |
| menu-hover | Times New Roman | 13.3333px | 400 | normal | normal |
| pointer | Times New Roman | 13.3333px | 400 | normal | normal |
| pointer-hover | Times New Roman | 13.3333px | 400 | normal | normal |
| feature-mobile | BBC Reith Serif | 24px | 500 | 28px | -0.48px |
| detail-mobile | BBC Reith Serif | 14px | 400 | 18px | normal |

## Layout

The desktop feature occupies 616 × 96 CSS pixels. Its text uses 28px type with 32px leading. The navigation example uses 14px text and 12px 8px padding. The action occupies 90 × 34 CSS pixels including its 6px 12px padding.

### Spacing

Padding and gaps include 2px, 2.6px, 4px, 6px, 8px, 9.3px, 12px, 16px, 24px. These are observed values. A text-dependent width can change with the label or font.

## Elevation & Depth

The listed elements have no direct box shadow. Their enclosing surfaces and imagery can add depth.

## Shapes

| Radius | Example |
|---|---|
| 0px | feature, navigation, action, detail, section, item, copy, link, control, caption, menu, menu-hover, pointer, pointer-hover, feature-mobile, detail-mobile |

## Components

### Headline hierarchy and related reports

Use the element dimensions to compare hierarchy. Widths and heights are rounded to the nearest CSS pixel. The final column gives the top border width. Padding follows CSS shorthand order.

| Role | Element | Width × height | Padding | Radius | Top border |
|---|---|---|---|---|---|
| feature | h2 | 616 × 96 | 0px | 0px | 0px |
| navigation | a | 52 × 42 | 12px 8px | 0px | 0px |
| action | button | 90 × 34 | 6px 12px | 0px | 2px |
| detail | p | 616 × 36 | 0px | 0px | 0px |
| section | h2 | 300 × 66 | 0px | 0px | 0px |
| item | h3 | 180 × 36 | 0px | 0px | 0px |
| copy | p | 43 × 14 | 0px | 0px | 0px |
| link | a | 56 × 42 | 12px 8px | 0px | 0px |
| control | button | 79 × 34 | 6px 12px | 0px | 2px |
| caption | span | 62 × 18 | 0px | 0px | 0px |
| menu | button | 50 × 30 | 0px | 0px | 0px |
| menu-hover | button | 50 × 30 | 0px | 0px | 0px |
| pointer | button | 50 × 30 | 0px | 0px | 0px |
| pointer-hover | button | 50 × 30 | 0px | 0px | 0px |
| feature-mobile | h2 | 358 × 112 | 0px | 0px | 0px |
| detail-mobile | p | 358 × 54 | 0px | 0px | 0px |

### Pointer states

The desktop menu button changes from white to light gray on hover. The Register button changes from black to `rgb(58, 60, 62)`.

Compare `menu` with `menu-hover` for the button element. Compare `pointer` with `pointer-hover` for the button element.

## Do's and Don'ts

- Preserve the contrast between the 28px feature and the 14px detail.
- Keep the action’s 0px radius and its 500 label weight when using this variant.
- Avoid applying desktop element widths to translated labels or narrow layouts.

## Responsive Behavior

### Breakpoints

| Element | 1440px type | 390px type | Width in CSS pixels |
|---|---|---|---|
| feature | 28px | 24px | 616 → 358 |
| detail | 14px | 14px | 616 → 358 |

The columns describe two viewport samples. First-element comparisons may show different content.

## Iteration Guide

Start with the BBC Reith Sans navigation sample. Compare the action against its surrounding surface, then test long labels and the feature at phone width.

## Known Gaps

Coverage is limited to headline hierarchy and related reports in a signed-out view. Exact breakpoint thresholds, private screens, additional interaction states, image crops and motion timing are outside this guide. The sample layout is illustrative.
