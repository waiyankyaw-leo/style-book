---
version: "1"
name: Rainbow-design-analysis
description: The Rainbow homepage sets rounded white headings on charcoal. A quiet side index follows the page, translucent download controls glow on hover, and colored discs distinguish market categories.
colors:
  canvas: '#111111'
  ink: '#ffffff'
  primary: '#1f1f1f'
  on-primary: '#ffffff'
  card: '#1f1f1f'
  line: '#9f9f9f'
  text-secondary: '#9f9f9f'
  crypto: '#ff9900'
  predictions: '#a615d4'
  perps: '#064c43'
typography:
  display:
    fontFamily: SF Rounded Web
    fontSize: 42px
    fontWeight: 700
    letterSpacing: 0.35px
  display-mobile:
    fontFamily: SF Rounded Web
    fontSize: 26px
    fontWeight: 700
    letterSpacing: 0.35px
  section:
    fontFamily: SF Rounded Web
    fontSize: 42px
    fontWeight: 700
    letterSpacing: 0.35px
  body:
    fontFamily: SF Rounded Web
    fontSize: 30px
    fontWeight: 500
    letterSpacing: 0.2px
  body-mobile:
    fontFamily: SF Rounded Web
    fontSize: 19px
    fontWeight: 500
    letterSpacing: 0.2px
  nav:
    fontFamily: SF Rounded Web
    fontSize: 16px
    fontWeight: 500
    lineHeight: 20px
    letterSpacing: -0.2px
  button:
    fontFamily: SF Rounded Web
    fontSize: 16px
    fontWeight: 600
    lineHeight: 16px
    letterSpacing: -0.2px
  large:
    fontFamily: SF Rounded Web
    fontSize: 20px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: 0.38px
  platform:
    fontFamily: SF Rounded Web
    fontSize: 16px
    fontWeight: 500
    lineHeight: 20px
    letterSpacing: -0.2px
  footer:
    fontFamily: SF Rounded Web
    fontSize: 16px
    fontWeight: 500
    lineHeight: 20px
    letterSpacing: -0.2px
rounded:
  scan: 18px
  full: 32px
  button: 80px
spacing:
  platform: 4px
  link: 8px
  inset: 14px
  mobile: 16px
  footer: 24px
  action: 36px
  stack: 42px
  section: 120px
components:
  nav-link:
    textColor: '{colors.text-secondary}'
    typography: '{typography.nav}'
    padding: 8px
  nav-action:
    backgroundColor: '{colors.primary}'
    textColor: '{colors.ink}'
    typography: '{typography.button}'
    rounded: '{rounded.button}'
    height: 48px
    padding: 14px 36px
  button-primary:
    backgroundColor: '{colors.primary}'
    textColor: '{colors.ink}'
    typography: '{typography.large}'
    rounded: '{rounded.button}'
    height: 72px
    padding: 24px 40px
  platform:
    textColor: '{colors.ink}'
    typography: '{typography.platform}'
    padding: 4px
  crypto:
    backgroundColor: '{colors.crypto}'
    rounded: '{rounded.full}'
    height: 64px
  predictions:
    backgroundColor: '{colors.predictions}'
    rounded: '{rounded.full}'
    height: 64px
  perps:
    backgroundColor: '{colors.perps}'
    rounded: '{rounded.full}'
    height: 64px
  headline:
    textColor: '{colors.ink}'
    typography: '{typography.display}'
---

## Overview

The Rainbow homepage sets rounded white headings on charcoal. A quiet side index follows the page, translucent download controls glow on hover, and colored discs distinguish market categories.

## Colors

### Surfaces

Start with `{colors.canvas}` and set reading text in `{colors.ink}`. Save {colors.crypto}, {colors.predictions} and {colors.perps} for the circular category markers. Keep helper labels in {colors.text-secondary}.

### Actions

Use a 6% white overlay for the download fill. The flat {colors.primary} approximates that overlay on charcoal. On hover increase it to 8% and bring the 94% white text to full white.

## Typography

Set the lead headline in SF Rounded Web at 42px with natural leading and weight 700. Use SF Rounded Web at 30px with natural leading and weight 500 for supporting copy. Use natural leading for the 42px heading and 30px supporting text. Track the heading at +0.35px and the description at +0.2px.

## Layout

Center a 1280px stage at desktop width. Use 400px copy columns inside the feature sections. Leave 42px between the disc, title and supporting text. Start the next section with 120px of space.

## Values Outside the Token Schema

Clip a 170° white gradient to the description, from 54% opacity at 9% to 24% at 110%. Pair a transparent 2px button border with a soft glow.

## Elevation & Depth

| Level | Treatment | Use |
| --- | --- | --- |
| Base | Flat | Page background |
| Download | 0 4px 9px rgba(0,0,0,.15), 0 0 64px rgba(255,255,255,.04) | Compact and closing actions |

## Shapes

| Token | Radius | Use |
| --- | --- | --- |
| `{rounded.scan}` | 18px | Scan control |
| `{rounded.full}` | 32px | 64px category disc at 50% |
| `{rounded.button}` | 80px | Download actions |

## Components

### Buttons

Give the compact download 14px by 36px padding. The closing action uses 24px by 40px. On hover the white halo grows from 64px at 4% to 84px at 10% in 300ms.

### Navigation

The desktop index sits on the right. Links use 8px padding and gray text at 40% opacity. Hover brings the link to full opacity in 200ms. The compact action sits above the index.

### Market categories

Use a 64px circle with a 1px edge. The orange disc has a pale inset highlight above an amber glow. On mobile, reduce the disc to 52px and the space below it to 16px.

## Do's and Don'ts

- Use one hue per category.
- Avoid coloring the entire section behind the disc.

## Responsive Behavior

### Breakpoints

| Width | Headline | Layout |
| --- | --- | --- |
| 1440px | 42px | Right-side index and 48px download |
| 390px | 26px | Index hidden, 42px download, 66px feature insets and 19px descriptions |

## Iteration Guide

Check the title at 26px beside a 52px disc. Keep the download label on one line and the description within the content column.

## Known Gaps

The support center has a separate type system. Scan flows and scroll-driven transitions remain unverified. The preview keeps a horizontal index. The public homepage kept its palette under light and dark system preferences. Intermediate breakpoints, keyboard focus, disabled states and signed-in screens remain unverified.
