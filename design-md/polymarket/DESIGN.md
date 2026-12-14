---
version: '1'
name: Polymarket Sports
description: Polymarket Sports puts the event, its probabilities and the order panel side
  by side. Muted labels keep the focus on changing values. Blue marks the main action
  and a raised edge separates prices from ordinary text.
colors:
  primary: '#2e5cff'
  canvas: '#ffffff'
  ink: '#23272d'
  surface: '#f4f5f7'
  line: '#e6e8ec'
  card: '#ffffff'
  'yes': '#007e26'
  team: '#454a52'
  home: '#ea8504'
  away: '#2742b0'
  draw: '#abb2bb'
  nav: '#23272d'
  on-primary: '#ffffff'
  text-secondary: '#6b727b'
  nav-hover: '#8b929b'
  primary-hover: '#2c57f2'
  primary-dark: '#3262ff'
  canvas-dark: '#0c0e13'
  ink-dark: '#ffffff'
  surface-dark: '#1c1f27'
  line-dark: '#2d3037'
  card-dark: '#1c1f27'
  yes-dark: '#007723'
  team-dark: '#d2d4d9'
  draw-dark: '#7d8189'
  nav-dark: '#edeff1'
  text-secondary-dark: '#b6bbc4'
  nav-hover-dark: '#999ea7'
  primary-hover-dark: '#4672ff'
typography:
  body:
    fontFamily: interCore
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  product:
    fontFamily: interCore
    fontSize: 14px
    fontWeight: 580
    lineHeight: 20px
    letterSpacing: -0.1px
  search:
    fontFamily: interCore
    fontSize: 14px
    fontWeight: 500
    lineHeight: 16px
    letterSpacing: -0.09px
  button:
    fontFamily: interCore
    fontSize: 14px
    fontWeight: 600
    lineHeight: 16px
    letterSpacing: -0.09px
  category:
    fontFamily: interCore
    fontSize: 14px
    fontWeight: 600
    lineHeight: 16px
    letterSpacing: -0.09px
  count:
    fontFamily: interCore
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
  heading:
    fontFamily: interCore
    fontSize: 24px
    fontWeight: 600
    lineHeight: 28px
    letterSpacing: -0.36px
  timer:
    fontFamily: interCore
    fontSize: 13px
    fontWeight: 490
    lineHeight: 16px
    letterSpacing: -0.1px
  team:
    fontFamily: interCore
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  volume:
    fontFamily: interCore
    fontSize: 13px
    fontWeight: 600
    lineHeight: 16px
    letterSpacing: -0.1px
  legend:
    fontFamily: interCore
    fontSize: 13px
    fontWeight: 500
    lineHeight: 14px
  probability:
    fontFamily: interCore
    fontSize: 26px
    fontWeight: 600
    lineHeight: 26px
  code:
    fontFamily: interCore
    fontSize: 12px
    fontWeight: 600
    lineHeight: 21px
    letterSpacing: 0.15px
  price:
    fontFamily: interCore
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: 0.15px
  side:
    fontFamily: interCore
    fontSize: 16px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: -0.18px
  choice:
    fontFamily: interCore
    fontSize: 15px
    fontWeight: 600
    lineHeight: 18.75px
  amount:
    fontFamily: interCore
    fontSize: 40px
    fontWeight: 600
    lineHeight: 60px
    letterSpacing: -1px
  increment:
    fontFamily: interCore
    fontSize: 12px
    fontWeight: 600
    lineHeight: 16px
    letterSpacing: -0.1px
  caption:
    fontFamily: interCore
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16px
rounded:
  range: 7.2px
  quote: 9.2px
  action: 10px
  related: 11.2px
  search: 12px
  panel: 15.2px
  combo: 20px
spacing:
  step-4: 4px
  step-6: 6px
  step-8: 8px
  step-10: 10px
  step-12: 12px
  step-16: 16px
  step-24: 24px
  step-32: 32px
components:
  button-primary:
    textColor: '{colors.on-primary}'
    typography: '{typography.button}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.action}'
    height: 32px
    padding: 0px 6px
  button-primary-hover:
    textColor: '{colors.on-primary}'
    typography: '{typography.button}'
    backgroundColor: '{colors.primary-hover}'
    rounded: '{rounded.action}'
    height: 32px
    padding: 0px 6px
  login:
    textColor: '{colors.nav}'
    typography: '{typography.button}'
    rounded: '{rounded.action}'
    height: 32px
    padding: 0px 6px
  search:
    textColor: '{colors.nav}'
    typography: '{typography.search}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.search}'
    height: 40px
    padding: 0px 10px
  category:
    textColor: '{colors.text-secondary}'
    typography: '{typography.category}'
    height: 48px
  category-hover:
    textColor: '{colors.nav-hover}'
    typography: '{typography.category}'
    height: 48px
  category-active:
    textColor: '{colors.nav}'
    typography: '{typography.category}'
    height: 48px
  sport:
    textColor: '{colors.ink}'
    typography: '{typography.category}'
    rounded: '{rounded.search}'
    height: 40px
  count:
    textColor: '{colors.text-secondary}'
    typography: '{typography.count}'
  event:
    textColor: '{colors.ink}'
    typography: '{typography.heading}'
  team:
    textColor: '{colors.team}'
    typography: '{typography.team}'
  time:
    textColor: '{colors.text-secondary}'
    typography: '{typography.timer}'
  volume:
    textColor: '{colors.text-secondary}'
    typography: '{typography.volume}'
  home-probability:
    textColor: '{colors.home}'
    typography: '{typography.probability}'
  away-probability:
    textColor: '{colors.away}'
    typography: '{typography.probability}'
  draw-probability:
    textColor: '{colors.draw}'
    typography: '{typography.probability}'
  order-panel:
    textColor: '{colors.ink}'
    typography: '{typography.body}'
    backgroundColor: '{colors.card}'
    rounded: '{rounded.panel}'
    padding: 16px
  selection-panel:
    textColor: '{colors.ink}'
    typography: '{typography.body}'
    rounded: '{rounded.combo}'
  tab:
    textColor: '{colors.text-secondary}'
    typography: '{typography.side}'
  tab-selected:
    textColor: '{colors.ink}'
    typography: '{typography.side}'
  yes-selected:
    textColor: '{colors.on-primary}'
    typography: '{typography.choice}'
    backgroundColor: '{colors.yes}'
    rounded: '{rounded.quote}'
    height: 43px
  no-neutral:
    textColor: '{colors.ink}'
    typography: '{typography.choice}'
    backgroundColor: '{colors.card}'
    rounded: '{rounded.quote}'
    height: 43px
  amount:
    textColor: '{colors.ink}'
    typography: '{typography.amount}'
  shortcut:
    textColor: '{colors.text-secondary}'
    typography: '{typography.increment}'
    rounded: '{rounded.quote}'
    height: 30px
    padding: 0px 10px
  submit:
    textColor: '{colors.on-primary}'
    typography: '{typography.price}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.quote}'
    height: 43px
  related:
    textColor: '{colors.ink}'
    typography: '{typography.body}'
    rounded: '{rounded.related}'
    height: 92px
    padding: 12px
  header:
    backgroundColor: '{colors.canvas}'
    height: 112px
  market-divider:
    backgroundColor: '{colors.line}'
    height: 1px
  button-primary-dark:
    textColor: '{colors.on-primary}'
    typography: '{typography.button}'
    backgroundColor: '{colors.primary-dark}'
    rounded: '{rounded.action}'
    height: 32px
    padding: 0px 6px
  button-primary-hover-dark:
    textColor: '{colors.on-primary}'
    typography: '{typography.button}'
    backgroundColor: '{colors.primary-hover-dark}'
    rounded: '{rounded.action}'
    height: 32px
    padding: 0px 6px
  login-dark:
    textColor: '{colors.nav-dark}'
    typography: '{typography.button}'
    rounded: '{rounded.action}'
    height: 32px
    padding: 0px 6px
  search-dark:
    textColor: '{colors.nav-dark}'
    typography: '{typography.search}'
    backgroundColor: '{colors.surface-dark}'
    rounded: '{rounded.search}'
    height: 40px
    padding: 0px 10px
  category-dark:
    textColor: '{colors.text-secondary-dark}'
    typography: '{typography.category}'
    height: 48px
  category-hover-dark:
    textColor: '{colors.nav-hover-dark}'
    typography: '{typography.category}'
    height: 48px
  category-active-dark:
    textColor: '{colors.nav-dark}'
    typography: '{typography.category}'
    height: 48px
  sport-dark:
    textColor: '{colors.ink-dark}'
    typography: '{typography.category}'
    rounded: '{rounded.search}'
    height: 40px
  count-dark:
    textColor: '{colors.text-secondary-dark}'
    typography: '{typography.count}'
  event-dark:
    textColor: '{colors.ink-dark}'
    typography: '{typography.heading}'
  team-dark:
    textColor: '{colors.team-dark}'
    typography: '{typography.team}'
  time-dark:
    textColor: '{colors.text-secondary-dark}'
    typography: '{typography.timer}'
  volume-dark:
    textColor: '{colors.text-secondary-dark}'
    typography: '{typography.volume}'
  draw-probability-dark:
    textColor: '{colors.draw-dark}'
    typography: '{typography.probability}'
  order-panel-dark:
    textColor: '{colors.ink-dark}'
    typography: '{typography.body}'
    backgroundColor: '{colors.card-dark}'
    rounded: '{rounded.panel}'
    padding: 16px
  selection-panel-dark:
    textColor: '{colors.ink-dark}'
    typography: '{typography.body}'
    rounded: '{rounded.combo}'
  tab-dark:
    textColor: '{colors.text-secondary-dark}'
    typography: '{typography.side}'
  tab-selected-dark:
    textColor: '{colors.ink-dark}'
    typography: '{typography.side}'
  yes-selected-dark:
    textColor: '{colors.on-primary}'
    typography: '{typography.choice}'
    backgroundColor: '{colors.yes-dark}'
    rounded: '{rounded.quote}'
    height: 43px
  no-neutral-dark:
    textColor: '{colors.ink-dark}'
    typography: '{typography.choice}'
    backgroundColor: '{colors.card-dark}'
    rounded: '{rounded.quote}'
    height: 43px
  amount-dark:
    textColor: '{colors.ink-dark}'
    typography: '{typography.amount}'
  submit-dark:
    textColor: '{colors.on-primary}'
    typography: '{typography.price}'
    backgroundColor: '{colors.primary-dark}'
    rounded: '{rounded.quote}'
    height: 43px
  related-dark:
    textColor: '{colors.ink-dark}'
    typography: '{typography.body}'
    rounded: '{rounded.related}'
    height: 92px
    padding: 12px
  header-dark:
    backgroundColor: '{colors.canvas-dark}'
    height: 112px
  market-divider-dark:
    backgroundColor: '{colors.line-dark}'
    height: 1px
---

## Overview

Polymarket Sports puts the event, its probabilities and the order panel side by side. Muted labels keep the focus on changing values. Blue marks the main action and a raised edge separates prices from ordinary text.

## Colors

### Navigation and surfaces

- **Canvas** (`{colors.canvas}`) surrounds the event. The order panel uses `{colors.card}`, matching the light page and lifting away from the dark page.
- **Primary** (`{colors.primary}`) fills Sign up and Trade. Only the header action was tested with `{colors.primary-hover}`.
- **Secondary text** (`{colors.text-secondary}`) identifies inactive categories, time and volume. Trending shifts to `{colors.nav-hover}` when another section is active.

### Event colors

- **Yes** (`{colors.yes}`) fills the selected affirmative choice. The adjacent negative choice is neutral in this state.
- **Home, away and draw** (`{colors.home}`, `{colors.away}`, `{colors.draw}`) identify chart labels for this particular football match. Teams can change between events.
- For dark presentation substitute the matching -dark role wherever defined. The blue action becomes lighter on hover in dark mode and darker in light mode.

## Typography

### Font Family

The declared stack is interCore, interExtended, "interCore Fallback". The event title tightens tracking by 0.36px. The percentage uses a line box equal to its font size.

### Hierarchy

| Role | Family | Size | Weight | Line height |
|---|---|---|---|---|
| body | interCore | 16px | 400 | 24px |
| product | interCore | 14px | 580 | 20px |
| search | interCore | 14px | 500 | 16px |
| button | interCore | 14px | 600 | 16px |
| category | interCore | 14px | 600 | 16px |
| count | interCore | 12px | 500 | 16px |
| heading | interCore | 24px | 600 | 28px |
| timer | interCore | 13px | 490 | 16px |
| team | interCore | 16px | 500 | 24px |
| volume | interCore | 13px | 600 | 16px |
| legend | interCore | 13px | 500 | 14px |
| probability | interCore | 26px | 600 | 26px |
| code | interCore | 12px | 600 | 21px |
| price | interCore | 14px | 600 | 20px |
| side | interCore | 16px | 600 | 20px |
| choice | interCore | 15px | 600 | 18.75px |
| amount | interCore | 40px | 600 | 60px |
| increment | interCore | 12px | 600 | 16px |
| caption | interCore | 12px | 400 | 16px |

## Layout

### Grid and container

At 1440px the header and content share a 1350px wrapper with 24px side padding. The header uses a 64px upper row and a 48px category row. The sports rail occupies 208px. The middle column is 706px wide and the outer right column is 372px including the space before its 340px panel. Event content inside the center column has 16px insets on each side.

### Spacing

The order panel has 16px padding. The search shell uses 10px horizontal padding. The header button has 6px of outer padding on each side plus an inner label wrapper. Keep these layers separate.

## Elevation & Depth

| Element | Treatment | Purpose |
|---|---|---|
| Market group | 1px line | Group related prices |
| Neutral outcome | 1px inset line and 5px solid lower edge in light mode | Define the face and base |
| Selected outcome | 5px colored base overlaid with black at 20% | Show selection |
| Light order panel | Thin translucent outline and black shadows at 6% with y offsets of 1, 3 and 6px | Separate the panel from the canvas |

## Shapes

| Token | Value | Use |
|---|---|---|
| `{rounded.range}` | 7.2px | Spread selector |
| `{rounded.quote}` | 9.2px | Outcome and amount buttons |
| `{rounded.action}` | 10px | Header actions |
| `{rounded.related}` | 11.2px | Related fixture |
| `{rounded.search}` | 12px | Search and sports rows |
| `{rounded.panel}` | 15.2px | Market groups and order panel |
| `{rounded.combo}` | 20px | Combo summary |

## Components

### Header and sports navigation

The search input sits in a 480px wide shell at desktop. Account actions use a compact 32px height. A line beneath the selected category distinguishes it from the other labels. Sports rows pair a left label with a right count in a 40px row.

### Event and chart

The title leads into the countdown, team names, start time and volume. Three labeled percentages distinguish the two teams and a draw. The chart region sits above interval controls and market tabs. Keep team names beside the percentages so color is optional.

### Markets and order panel

Moneyline uses three parallel quotes. A 39px face and 5px base form the price control. Buy and Sell sit above two side-by-side outcomes. The selected Yes and neutral No each have a 43px face and 5px base. A right-aligned amount sits above the 30px increment buttons and a full-width Trade action.

### Combos

The match list pairs teams with price columns inside rounded groups. The empty selection panel is 340px wide and 222px tall. It has a larger radius than the order panel.

## Do's and Don'ts

- Align amounts by their right edges and label each chart series.
- Reserve the green fill for the observed selection state. Avoid inferring the selected No color from the neutral example.
- Keep the account action flat. Use the lower edge for prices and the order action.

## Responsive Behavior

### Breakpoints

| Viewport | Header | Content |
|---|---|---|
| 1440px | Search and both account actions in the upper row | Three sports columns |
| 390px | 56px upper row with Sign up above the 48px category strip | Desktop capture omits the mobile event body |

These are observed viewport sizes. The exact transition width is unknown.

## Iteration Guide

Check the category hover separately from the selected underline. Test the order panel on both backgrounds, then compare the compact Combos controls with the larger order actions.

## Known Gaps

This guide covers a football event and Sports Combos. The Trending feed, native mobile content, signed-in states and order submission are outside its scope. Dark values come from the supplied theme styles. The theme switch itself and the original font binaries were unavailable. Chart data and mobile stacking in the example are illustrative.
