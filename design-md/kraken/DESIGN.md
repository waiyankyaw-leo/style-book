---
version: "1"
name: Kraken
description: Kraken centers a light display heading above a violet sign-up action. The price directory uses a smaller, heavier heading and full-width rows.
colors:
  primary: '#7132f5'
  on-primary: '#ffffff'
  canvas: '#f6f5f9'
  ink: '#101114'
  text-secondary: '#9497a9'
  surface: '#ffffff'
  line: '#855bfb29'
  navigation: '#101114'
  nav-hover: '#101114'
  primary-hover: '#5b1ecf'
  login: '#855bfb29'
  wash: '#855bfb52'
typography:
  heading:
    fontFamily: Kraken-Brand
    fontSize: 48px
    fontWeight: 400
    lineHeight: 56px
  heading-mobile:
    fontFamily: Kraken-Brand
    fontSize: 32px
    fontWeight: 400
    lineHeight: 40px
  body:
    fontFamily: Kraken-Product
    fontSize: 14px
    fontWeight: 400
    lineHeight: 24px
  nav:
    fontFamily: Kraken-Product
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16px
  action:
    fontFamily: Kraken-Product
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  detail:
    fontFamily: Kraken-Product
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16px
  stat:
    fontFamily: Kraken-Brand
    fontSize: 24px
    fontWeight: 500
    lineHeight: 32px
  large:
    fontFamily: Kraken-Product
    fontSize: 16px
    fontWeight: 500
    lineHeight: 22px
  price:
    fontFamily: Kraken-Brand
    fontSize: 36px
    fontWeight: 700
    lineHeight: 44px
    letterSpacing: -0.5px
rounded:
  action: 12px
spacing:
  step-1: 8px
  step-2: 12px
  step-3: 13px
  step-4: 16px
  step-5: 20px
components:
  nav-link:
    textColor: '{colors.navigation}'
    typography: '{typography.nav}'
  button-primary:
    backgroundColor: '{colors.primary}'
    textColor: '{colors.on-primary}'
    typography: '{typography.action}'
    rounded: '{rounded.action}'
    padding: 8px 12px
    height: 36px
  button-secondary:
    backgroundColor: '{colors.login}'
    textColor: '{colors.primary}'
    typography: '{typography.action}'
    rounded: '{rounded.action}'
    padding: 8px 12px
    height: 36px
  large-action:
    backgroundColor: '{colors.primary}'
    textColor: '{colors.on-primary}'
    typography: '{typography.large}'
    rounded: '{rounded.action}'
    padding: 13px 16px
    height: 48px
  button-primary-hover:
    backgroundColor: '{colors.primary-hover}'
    textColor: '{colors.on-primary}'
    typography: '{typography.action}'
---

# Kraken

## Overview

Kraken centers a light display heading above a violet sign-up action. The price directory uses a smaller, heavier heading and full-width rows.

## Colors

Use violet on the primary control and a translucent violet wash behind Log in. Reserve the cool gray captions for short supporting labels.

## Typography

Use Kraken-Brand for the headline and the 24px figures. Switch to Kraken-Product for controls and captions. The price heading uses 36px type at weight 700 with 44px leading.

## Layout

The desktop navigation spans 1252px between 94px margins. The 290px email input and 113px action share a row. On a phone the heading spans 358px between 16px margins. The prices table uses a 57px header and a 69px first data row.

## Elevation & Depth

Use the tinted fill to separate Log in from the flat primary action.

## Shapes

| Role | Radius |
| --- | --- |
| Action | 12px |

## Components

### Navigation

The desktop sign-up control is 36px tall. On phones it shrinks to 28px. Product links rise from 80% to full opacity. Sign up darkens to #5B1ECF. The Log in fill doubles from 16% to 32% opacity.

### Account actions

| Control | Height | Padding |
| --- | --- | --- |
| Button primary | 36px | 8px 12px |
| Button secondary | 36px | 8px 12px |
| Large action | 48px | 13px 16px |

## Do's and Don'ts

- Align small captions directly under the figures they explain.
- Avoid using caption gray for important amounts.

## Responsive Behavior

### Breakpoints

| Viewport | Heading size and leading | Header height |
| --- | --- | --- |
| 1440px | 48px / 56px | 64px |
| 390px | 32px / 40px | 44px |

These widths describe two layouts. Intermediate transition widths remain unconfirmed.

## Iteration Guide

Check the amount and its caption as a pair before adding another figure.

## Known Gaps

Signed-in balances, order forms and alternate account themes. Keyboard focus and validation states remain unconfirmed.
