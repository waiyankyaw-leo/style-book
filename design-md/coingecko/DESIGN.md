---
version: '1'
name: CoinGecko
description: CoinGecko puts market totals, trending coins and gainers above a dense
  ranking table. Green marks account actions, while signed percentages separate gains
  from losses.
colors:
  primary: '#4bcc00'
  on-primary: '#ffffff'
  primary-hover: '#35af00'
  nav-hover: '#4bcc00'
  canvas: '#ffffff'
  ink: '#0f172a'
  text-secondary: '#64748b'
  label: '#334155'
  nav: '#334155'
  line: '#eff2f5'
  surface: '#eff2f5'
  row-hover: '#f8fafc'
  gain: '#00a83e'
  loss: '#ff3a33'
  base: '#35af00'
  hover-base: '#239200'
  primary-dark: '#80e038'
  on-primary-dark: '#0b6100'
  primary-hover-dark: '#a6ef5f'
  canvas-dark: '#0d1217'
  ink-dark: '#dfe5ec'
  text-secondary-dark: '#9eb0c7'
  label-dark: '#becbda'
  nav-dark: '#dfe5ec'
  line-dark: '#212d3b'
  surface-dark: '#212d3b'
  row-hover-dark: '#1b232d'
  gain-dark: '#32ca5b'
typography:
  heading:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: 700
    lineHeight: 32px
  nav:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
  body:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  button:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: 600
    lineHeight: 16px
  metric:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
  change:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: 600
    lineHeight: 18.525px
  cell:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  symbol:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
  asset:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 700
    lineHeight: 28px
  key:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
rounded:
  tag: 6px
  control: 8px
  card: 12px
spacing:
  step-4: 4px
  step-6: 6px
  step-8: 8px
  step-10: 10px
  step-12: 12px
  step-16: 16px
components:
  button-primary:
    textColor: '{colors.on-primary}'
    typography: '{typography.button}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.control}'
    height: 28px
    padding: 6px 10px
  button-primary-hover:
    textColor: '{colors.on-primary}'
    typography: '{typography.button}'
    backgroundColor: '{colors.primary-hover}'
    rounded: '{rounded.control}'
    height: 28px
    padding: 6px 10px
  nav-link:
    textColor: '{colors.nav}'
    typography: '{typography.nav}'
  nav-link-hover:
    textColor: '{colors.nav-hover}'
    typography: '{typography.nav}'
  title:
    textColor: '{colors.ink}'
    typography: '{typography.heading}'
  title-phone:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
  summary:
    textColor: '{colors.label}'
    typography: '{typography.metric}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.card}'
    padding: 16px
  column:
    textColor: '{colors.ink}'
    typography: '{typography.button}'
    backgroundColor: '{colors.canvas}'
    height: 42px
    padding: 12px 4px 12px 10px
  rank:
    textColor: '{colors.ink}'
    typography: '{typography.cell}'
    backgroundColor: '{colors.canvas}'
    height: 69px
    padding: 10px
  rank-hover:
    textColor: '{colors.ink}'
    typography: '{typography.cell}'
    backgroundColor: '{colors.row-hover}'
    height: 69px
    padding: 10px
  ticker:
    textColor: '{colors.text-secondary}'
    typography: '{typography.symbol}'
  coin:
    textColor: '{colors.label}'
    typography: '{typography.nav}'
  buy:
    textColor: '{colors.primary}'
    typography: '{typography.symbol}'
    rounded: '{rounded.tag}'
    height: 18px
    padding: 0px 6px
  asset-name:
    textColor: '{colors.ink}'
    typography: '{typography.asset}'
  metric-key:
    textColor: '{colors.text-secondary}'
    typography: '{typography.key}'
  metric-value:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
  gain:
    textColor: '{colors.gain}'
    typography: '{typography.change}'
  loss:
    textColor: '{colors.loss}'
    typography: '{typography.change}'
---

## Overview

CoinGecko puts market totals, trending coins and gainers above a dense ranking table. Green marks account actions, while signed percentages separate gains from losses.

## Colors

### Actions and reading
- **Primary** (`{colors.primary}`) — Sign-up fill and the outlined Buy label on white.
- **On primary** (`{colors.on-primary}`) — Sign-up text.
- **Nav hover** (`{colors.nav-hover}`) — Hovered Cryptocurrencies link in both themes.
- **Primary hover** (`{colors.primary-hover}`) — Sign-up fill on pointer entry.
- **Ink** (`{colors.ink}`) — Page title and prices.
- **Label** (`{colors.label}`) — Coin names and market totals.
- **Text secondary** (`{colors.text-secondary}`) — Tickers and explanatory copy.

### Surfaces and movement
- **Canvas** (`{colors.canvas}`) — Page, cards and rank cells.
- **Line** (`{colors.line}`) — Summary panel outline.
- **Row hover** (`{colors.row-hover}`) — Hovered ranking.
- **Gain** (`{colors.gain}`) — Rising values.
- **Loss** (`{colors.loss}`) — Falling values in both themes.

### Dark mode

The theme switch changes the canvas, text, outline, positive change and account action together. The sign-up label becomes dark green on a lighter fill. The red loss value stays constant. The operating system preference alone did not activate this palette.

## Typography

Inter carries the entire hierarchy. Read the inner sign-up label and Bitcoin name independently from their outer containers. Market totals use semibold figures. Tickers use smaller medium text.

| Role | Family | Size | Weight | Line height |
|---|---|---|---|---|
| heading | Inter | 24px | 700 | 32px |
| nav | Inter | 14px | 600 | 20px |
| body | Inter | 14px | 400 | 20px |
| button | Inter | 12px | 600 | 16px |
| metric | Inter | 16px | 600 | 24px |
| change | Inter | 13px | 600 | 18.525px |
| cell | Inter | 14px | 400 | 20px |
| symbol | Inter | 12px | 500 | 16px |
| asset | Inter | 18px | 700 | 28px |
| key | Inter | 14px | 500 | 20px |

## Layout

On desktop the horizontal market summary groups a chart with trending and gaining assets. Its cards have 16px insets and 8px gaps. The ranking table follows the filter strip. Leading header cells have 12px vertical padding, 10px left and 4px right. Rank cells have 10px padding.

## Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| Outline | 0 0 0 2px {colors.line} | Summary panels |
| Action | 0 4px 0 {colors.base} | Sign up |
| Hover | 0 4px 0 {colors.hover-base} | Sign up under the pointer |

## Shapes

| Token | Value | Use |
|---|---|---|
| `{rounded.tag}` | 6px | Buy outline |
| `{rounded.control}` | 8px | Login and sign-up |
| `{rounded.card}` | 12px | Summary panel |

## Components

### Navigation and controls

The category link changes from slate to green on hover. Sign up uses a 28px face above a 4px hard shadow. On hover the face darkens in light mode and brightens in dark mode. Login has a white face and a slate base in light mode. Its fill becomes pale grey on hover.

### Ranking table

A compact 42px header precedes 69px rows. Pair each semibold name with a muted ticker. Keep prices right aligned. The entire row gains a subtle fill on hover. A Buy label uses a thin green outline and 6px horizontal padding.

### Bitcoin detail

The name inside the title uses 18px bold type with 28px leading. The ticker is regular 14px. Market cap pairs a medium label with a semibold value and 8px of left inset. Both use 20px leading.

## Do's and Don'ts

- Align values within each column and keep the change sign visible.
- Keep the hard edge on the raised action separate from the card outline.
- Avoid enlarging the ticker to the size of the coin name.

## Responsive Behavior

### Breakpoints

| Surface | 1440px | 390px |
|---|---|---|
| Heading | 24px bold with 32px leading | 14px semibold with 20px leading |
| Highlights | Adjacent panels | Carousel with slide indicators |
| Rankings | 69px rows | Same height, 4px horizontal inset for the coin cell |

## Iteration Guide

Check the sign-up face and its lower edge separately in both themes. Test long tickers and changes with opposite signs in adjacent rows.

## Known Gaps

The sample uses fictional values and a simplified trend line. Account flows, portfolio editing, live updates, precise breakpoint boundaries and mobile Bitcoin detail states are outside this guide.
