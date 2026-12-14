---
version: "1"
name: Crypto.com
description: Crypto.com pairs a midnight background with bright blue actions on its Arabic UAE landing page. The English price directory uses the same navy behind compact rows.
colors:
  primary: '#1199fa'
  on-primary: '#f7f9fa'
  canvas: '#080d1b'
  ink: '#f7f9fa'
  text-secondary: '#a0a9be'
  surface: '#1199fa33'
  line: '#1199fa33'
  navigation: '#f7f9fa'
  nav-hover: '#7b849b'
  primary-hover: '#1199fa'
  login: '#92d1ff'
typography:
  heading:
    fontFamily: Inter
    fontSize: 84px
    fontWeight: 550
    lineHeight: 92.4px
    letterSpacing: -1.68px
  heading-mobile:
    fontFamily: Inter
    fontSize: 45px
    fontWeight: 550
    lineHeight: 45px
    letterSpacing: -1.44px
  body:
    fontFamily: Inter
    fontSize: 28px
    fontWeight: 600
  nav:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  action:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
  detail:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 600
    lineHeight: 19.88px
  price:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: 600
    lineHeight: 32px
rounded:
  action: 72px
  login: 24px
  hero: 10px
spacing:
  step-1: 8px
  step-2: 12px
  step-3: 24px
  step-4: 25px
components:
  nav-link:
    textColor: '{colors.navigation}'
    typography: '{typography.nav}'
  button-primary:
    backgroundColor: '{colors.primary}'
    textColor: '{colors.on-primary}'
    typography: '{typography.action}'
    rounded: '{rounded.action}'
    padding: 0px 12px
    height: 32px
  button-secondary:
    backgroundColor: '{colors.surface}'
    textColor: '{colors.login}'
    typography: '{typography.action}'
    rounded: '{rounded.login}'
    padding: 0px 12px
    height: 32px
  large-action:
    backgroundColor: '{colors.primary}'
    textColor: '{colors.on-primary}'
    typography: '{typography.detail}'
    rounded: '{rounded.hero}'
    padding: 12px 24px
    height: 59px
  button-primary-hover:
    backgroundColor: '{colors.primary-hover}'
    textColor: '{colors.on-primary}'
    typography: '{typography.action}'
---

# Crypto.com

## Overview

Crypto.com pairs a midnight background with bright blue actions on its Arabic UAE landing page. The English price directory uses the same navy behind compact rows.

## Colors

Use near-white for navigation and muted blue-gray for the supporting line. A 20% blue wash distinguishes Log in from the solid sign-up action.

## Typography

Set the headline at weight 550 and tighten its tracking from −1.68px on desktop to −1.44px on phones. The price directory uses a 24px heading with 32px leading.

## Layout

Center the desktop headline in an 800px column. Leave 24px before the supporting line and another 24px before the action. On a phone the headline spans 340px. The price directory uses a 52px table header and a 60px first row. On phones the price heading drops to 18px and the first row to 52px.

## Elevation & Depth

The flat blue controls sit directly on navy without a drop shadow.

## Shapes

| Role | Radius |
| --- | --- |
| Action | 72px |
| Login | 24px |
| Hero | 10px |

## Components

### Navigation

The 115px mobile header includes an app banner above the account controls. The markets link shifts to #7B849B at 90% opacity. The header and hero actions retain their blue fill at 90% opacity.

### Account controls

| Control | Height | Padding |
| --- | --- | --- |
| Button primary | 32px | 0px 12px |
| Button secondary | 32px | 0px 12px |
| Large action | 59px | 12px 24px |

## Do's and Don'ts

- Center the short message and leave space around the single action.
- Avoid applying the oversized hero type to price rows.

## Responsive Behavior

### Breakpoints

| Viewport | Heading size and leading | Header height |
| --- | --- | --- |
| 1440px | 84px / 92.4px | 54px |
| 390px | 45px / 45px | 115px |

These widths describe two layouts. Intermediate transition widths remain unconfirmed.

## Iteration Guide

Check the headline wrap in each language before adjusting the action position.

## Known Gaps

Other regional landing pages, signed-in views and alternate themes. Keyboard focus and validation states remain unconfirmed.
