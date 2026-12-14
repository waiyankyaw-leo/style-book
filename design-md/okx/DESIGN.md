---
version: "1"
name: OKX
description: OKX UAE places a white headline and sign-up form on black. The markets page keeps the black canvas and stretches its table across the page.
colors:
  primary: '#ffffff'
  on-primary: '#000000'
  canvas: '#000000'
  ink: '#ffffff'
  text-secondary: '#ffffff'
  surface: '#141515'
  line: '#ffffff'
  navigation: '#ffffff'
  nav-hover: '#ffffff'
  primary-hover: '#ffffff'
typography:
  heading:
    fontFamily: OKXSans
    fontSize: 55px
    fontWeight: 700
    lineHeight: 64px
  heading-mobile:
    fontFamily: OKXSans
    fontSize: 32px
    fontWeight: 700
    lineHeight: 42.24px
  body:
    fontFamily: OKXSans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 14px
  nav:
    fontFamily: OKXSans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 48px
  action:
    fontFamily: OKXSans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 14px
  detail:
    fontFamily: OKXSans
    fontSize: 20px
    fontWeight: 500
    lineHeight: 16px
  large:
    fontFamily: OKXSans
    fontSize: 20px
    fontWeight: 500
    lineHeight: 20px
  mobile:
    fontFamily: OKXSans
    fontSize: 14px
    fontWeight: 500
    lineHeight: 16px
rounded:
  action: 14px
  hero: 100px
  field: 5px
spacing:
  step-1: 6px
  step-2: 8px
  step-3: 14px
  step-4: 20px
  step-5: 24px
  step-6: 40px
  step-7: 44px
components:
  nav-link:
    textColor: '{colors.navigation}'
    typography: '{typography.nav}'
  button-primary:
    backgroundColor: '{colors.canvas}'
    textColor: '{colors.ink}'
    typography: '{typography.action}'
    rounded: '{rounded.action}'
    padding: 6px 8px
    height: 28px
  button-secondary:
    backgroundColor: '{colors.primary}'
    textColor: '{colors.on-primary}'
    typography: '{typography.large}'
    rounded: '{rounded.hero}'
    padding: 23px 44px
    height: 68px
  field:
    backgroundColor: '{colors.surface}'
    textColor: '{colors.ink}'
    typography: '{typography.detail}'
    rounded: '{rounded.field}'
    padding: 14px 20px
    height: 68px
  button-primary-hover:
    backgroundColor: '{colors.canvas}'
    textColor: '{colors.ink}'
    typography: '{typography.action}'
---

# OKX

## Overview

OKX UAE places a white headline and sign-up form on black. The markets page keeps the black canvas and stretches its table across the page.

## Colors

Use white for the hero action and the 1px outlines. Keep the field charcoal so the white action carries the most contrast.

## Typography

Keep the headline bold and use medium weight for the form. The header links use regular 14px text on a 48px line.

## Layout

At 1440px the heading begins at x 210px in a 498px column. The email field starts 40px below it. The markets table spans 1392px with a 39px header and 60px data rows. At 390px the heading and field both span 342px between 24px margins.

## Elevation & Depth

The input and both actions use a 1px white border and no shadow.

## Shapes

| Role | Radius |
| --- | --- |
| Action | 14px |
| Hero | 100px |
| Field | 5px |

## Components

### Navigation

Keep the 28px sign-up control vertically centered in the 48px bar. Markets and Sign up keep white lettering on hover. Sign up retains its 1px white edge. The filled hero action keeps its white background.

### Outline and fill

| Control | Height | Padding |
| --- | --- | --- |
| Button primary | 28px | 6px 8px |
| Button secondary | 68px | 23px 44px |
| Field | 68px | 14px 20px |

## Do's and Don'ts

- Align the field and action at equal heights on desktop.
- Avoid giving the field the same pill shape as the action.

## Responsive Behavior

### Breakpoints

| Viewport | Heading size and leading | Header height |
| --- | --- | --- |
| 1440px | 55px / 64px | 48px |
| 390px | 32px / 42.24px | 48px |

These widths describe two layouts. Intermediate transition widths remain unconfirmed.

## Iteration Guide

Allow the controls to stack before shortening the email address. At 390px the field is 46px high with 14px type.

## Known Gaps

Trading terminals, account preferences and alternate palettes. Keyboard focus and validation states remain unconfirmed.
