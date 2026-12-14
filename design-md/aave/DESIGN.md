---
version: "1"
name: Aave
description: Aave’s public savings homepage centers a tightly spaced headline above two lavender actions. The header uses a smaller charcoal pill. The FAQ shifts to left-aligned questions
  with generous horizontal space.
colors:
  canvas: "#ffffff"
  ink: "#221d1d"
  text-muted: "#736f73"
  line: "#f7f7f7"
  surface: "#f5f4ff"
  primary: "#998eff"
  on-primary: "#ffffff"
  charcoal: "#252228"
  header-hover: "#3b383e"
  primary-hover: "#8e82f2"
  nav-hover: "#272228"
typography:
  heading:
    fontFamily: Aave Repro
    fontSize: 72px
    fontWeight: 550
    lineHeight: 79.2px
    letterSpacing: -3.6px
  mobile-heading:
    fontFamily: Aave Repro
    fontSize: 48px
    fontWeight: 550
    lineHeight: 52.8px
    letterSpacing: -1.44px
  faq:
    fontFamily: Aave Repro
    fontSize: 40px
    fontWeight: 500
    lineHeight: 54px
    letterSpacing: -0.8px
  faq-mobile:
    fontFamily: Aave Repro
    fontSize: 32px
    fontWeight: 500
    lineHeight: 38.4px
    letterSpacing: -1.2px
  body:
    fontFamily: Aave Repro
    fontSize: 20px
    fontWeight: 400
    lineHeight: 27.2px
    letterSpacing: -0.2px
  question:
    fontFamily: Aave Repro
    fontSize: 18px
    fontWeight: 450
    lineHeight: 24.3px
    letterSpacing: -0.33px
  button:
    fontFamily: Aave Repro
    fontSize: 17px
    fontWeight: 500
    letterSpacing: -0.17px
  nav:
    fontFamily: Aave Repro
    fontSize: 14px
    fontWeight: 450
  compact:
    fontFamily: Aave Repro
    fontSize: 14px
    fontWeight: 450
    lineHeight: 15.4px
    letterSpacing: 0.14px
  caption:
    fontFamily: Aave Repro
    fontSize: 14px
    fontWeight: 450
    lineHeight: 17.5px
rounded:
  square: 0px
  compact: 50px
  pill: 99px
spacing:
  xs: 8px
  sm: 12px
  md: 16px
  base: 20px
  lg: 24px
  xl: 28px
  gutter: 32px
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.on-primary}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    height: 48px
    padding: 0px 24px 0px 20px
  button-secondary:
    backgroundColor: "{colors.surface}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    height: 48px
    padding: 0px 24px
  button-header:
    backgroundColor: "{colors.charcoal}"
    textColor: "{colors.on-primary}"
    typography: "{typography.compact}"
    rounded: "{rounded.compact}"
    height: 32px
    padding: 0px 16px
  nav-link:
    textColor: "{colors.text-muted}"
    typography: "{typography.nav}"
    rounded: "{rounded.compact}"
  question:
    textColor: "{colors.ink}"
    typography: "{typography.question}"
    rounded: "{rounded.square}"
    padding: 24px 16px 14px
  caption:
    typography: "{typography.caption}"
---

## Overview

Aave’s public savings homepage centers a tightly spaced headline above two lavender actions. The header uses a smaller charcoal pill. The FAQ shifts to left-aligned questions with generous horizontal space.

## Colors

The canvas stays white. Lavender identifies the download action and a translucent version fills the companion pill. The charcoal header control stays distinct from both.

### Reading surfaces

Use `{colors.ink}` on `{colors.canvas}` for the strongest contrast. Reserve `{colors.text-muted}` for supporting text.

### Actions

Use `{colors.charcoal}` for the compact header action. Keep `{colors.primary}` for the larger download action.

## Typography

Aave Repro uses weight 550 with −3.6px tracking at 72px. The 20px introduction relaxes to −0.2px. Use weight 450 for navigation and FAQ questions.

| Role | Family | Size / leading | Weight | Tracking |
| --- | --- | --- | --- | --- |
| heading | Aave Repro | 72px / 79.2px | 550 | -3.6px |
| mobile-heading | Aave Repro | 48px / 52.8px | 550 | -1.44px |
| faq | Aave Repro | 40px / 54px | 500 | -0.8px |
| faq-mobile | Aave Repro | 32px / 38.4px | 500 | -1.2px |
| body | Aave Repro | 20px / 27.2px | 400 | -0.2px |
| question | Aave Repro | 18px / 24.3px | 450 | -0.33px |
| button | Aave Repro | 17px / normal | 500 | -0.17px |
| nav | Aave Repro | 14px / normal | 450 | normal |
| compact | Aave Repro | 14px / 15.4px | 450 | 0.14px |
| caption | Aave Repro | 14px / 17.5px | 450 | normal |

## Layout

Center the hero in a 986px column. Leave 12px between the title and supporting sentence, then 32px before the actions. Space the pills 16px apart. The first closed FAQ button measured 662px wide at a 1440px viewport and 382px at 390px. Keep its label left aligned. Bottom padding drops from 14px to 12px on the smaller screen.

## Values Outside the Token Schema

The primary fill is color(display-p3 .592157 .556863 1), changing to color(display-p3 .55 .51 .92). The secondary label uses color(display-p3 .52 .47 1). Heading and lead use color(display-p3 .152941 .133333 .156863) at 90% and 65%. Hex tokens are sRGB approximations. Button text uses normal leading.

## Elevation & Depth

| Level | Treatment | Use |
| --- | --- | --- |
| Base | none | The hero and pills have no shadow. The header starts with a transparent shadow. |

## Shapes

The 32px header action uses a 50px radius. Both 48px hero actions have a 99px radius. FAQ rows stay square.

## Components

Use `{components.button-header}` for the 32px action. Pair `{components.button-primary}` and `{components.button-secondary}` at 48px. Keep the caption 20px below the pair.

### Navigation and actions

Products goes from 65% charcoal to solid #272228 over 200ms on a 3% black wash. Use Aave changes from #252228 to #3b383e. The companion action increases its lavender fill from 10% to 18%.

### Savings introduction and FAQ

Pair a centered heading and supporting sentence with a 240px primary pill. Keep the availability line separate. Below it, align the FAQ prompt and its expansion sign on opposite sides.

## Do's and Don'ts

- Do loosen headline tracking as the viewport shrinks.
- Don't carry the hero’s centered alignment into the questions.

## Responsive Behavior

### Breakpoints

| Viewport | Arrangement |
| --- | --- |
| 1440px | The header is 82px tall. The title uses 72/79.2px and the actions share a row. |
| 390px | The header falls to 64px. The 334px headline block uses 48/52.8px with −1.44px tracking. Both 240px actions stack with a 16px gap. |

## Iteration Guide

Check title wrapping with 28px side gutters. Keep button height fixed and let the actions wrap independently.

## Known Gaps

The public homepage retained the same colors under both system preferences. No alternate theme, connected lending interface or expanded FAQ state is represented. Intermediate widths and exact switch points are unconfirmed.
