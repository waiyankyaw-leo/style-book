---
version: '1'
name: Coinbase
description: Coinbase pairs a large, regular-weight headline with a blue sign-up button.
  Explore uses compact filters and aligned prices, then switches to ranked asset rows
  on phones.
colors:
  primary: '#0052ff'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#0a0b0d'
  text-secondary: '#5b616e'
  surface: '#eef0f3'
  selected: '#282b31'
  line: '#5b616e33'
  field-edge: '#5b616ea8'
  gain: '#098551'
  loss: '#cf202f'
  nav-hover: '#f7f7f7e0'
  primary-hover: '#0048e0e0'
  secondary-hover: '#e5e7eae0'
typography:
  display:
    fontFamily: CoinbaseDisplay
    fontSize: 80px
    fontWeight: 400
    lineHeight: 80px
  display-phone:
    fontFamily: CoinbaseDisplay
    fontSize: 52px
    fontWeight: 400
    lineHeight: 52px
  heading:
    fontFamily: CoinbaseDisplay
    fontSize: 28px
    fontWeight: 600
    lineHeight: 36px
  subheading:
    fontFamily: CoinbaseSans
    fontSize: 20px
    fontWeight: 600
    lineHeight: 28px
  lead:
    fontFamily: CoinbaseText
    fontSize: 18px
    fontWeight: 400
    lineHeight: 28px
  nav:
    fontFamily: CoinbaseSans
    fontSize: 16px
    fontWeight: 600
    lineHeight: 20px
  label:
    fontFamily: CoinbaseSans
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
  body:
    fontFamily: CoinbaseSans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  column:
    fontFamily: CoinbaseSans
    fontSize: 16px
    fontWeight: 700
    lineHeight: 18.4px
  cell:
    fontFamily: CoinbaseSans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 18.4px
  caption:
    fontFamily: CoinbaseSans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  tab:
    fontFamily: CoinbaseSans
    fontSize: 14px
    fontWeight: 600
    lineHeight: 24px
  range:
    fontFamily: CoinbaseSans
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
rounded:
  field: 8px
  chip: 40px
  pill: 56px
  full: 100000px
spacing:
  step-4: 4px
  step-6: 6px
  step-8: 8px
  step-12: 12px
  step-16: 16px
  step-24: 24px
  step-32: 32px
  step-48: 48px
components:
  nav-link:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    rounded: '{rounded.full}'
    padding: 12px 24px
  nav-link-hover:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    backgroundColor: '{colors.nav-hover}'
    rounded: '{rounded.full}'
    padding: 12px 24px
  signup:
    textColor: '{colors.on-primary}'
    typography: '{typography.nav}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    height: 44px
    padding: 0px 24px
  signin:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.pill}'
    height: 44px
    padding: 0px 24px
  signin-hover:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    backgroundColor: '{colors.secondary-hover}'
    rounded: '{rounded.pill}'
    height: 44px
    padding: 0px 24px
  signup-hover:
    textColor: '{colors.on-primary}'
    typography: '{typography.nav}'
    backgroundColor: '{colors.primary-hover}'
    rounded: '{rounded.pill}'
    height: 44px
    padding: 0px 24px
  button-primary:
    textColor: '{colors.on-primary}'
    typography: '{typography.label}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    height: 58px
    padding: 16px 32px
  button-phone:
    textColor: '{colors.on-primary}'
    typography: '{typography.label}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    height: 56px
    padding: 16px 32px
  email:
    textColor: '{colors.text-secondary}'
    typography: '{typography.body}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.field}'
    height: 58px
    padding: 16px
  search:
    textColor: '{colors.text-secondary}'
    typography: '{typography.body}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.full}'
    height: 42px
  title:
    textColor: '{colors.ink}'
    typography: '{typography.display}'
  title-phone:
    textColor: '{colors.ink}'
    typography: '{typography.display-phone}'
  intro:
    textColor: '{colors.ink}'
    typography: '{typography.lead}'
  explore-title:
    textColor: '{colors.ink}'
    typography: '{typography.heading}'
  asset-title-phone:
    textColor: '{colors.ink}'
    typography: '{typography.subheading}'
  filter-active:
    textColor: '{colors.on-primary}'
    typography: '{typography.label}'
    backgroundColor: '{colors.selected}'
    rounded: '{rounded.chip}'
    height: 42px
    padding: 8px 16px
  tab-active:
    textColor: '{colors.on-primary}'
    typography: '{typography.tab}'
    backgroundColor: '{colors.selected}'
    rounded: '{rounded.chip}'
    height: 38px
    padding: 6px 12px
  filter-idle:
    textColor: '{colors.ink}'
    typography: '{typography.label}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.chip}'
    height: 42px
    padding: 8px 16px
  tab-idle:
    textColor: '{colors.ink}'
    typography: '{typography.tab}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.chip}'
    height: 38px
    padding: 6px 12px
  column-header:
    textColor: '{colors.text-secondary}'
    typography: '{typography.column}'
    backgroundColor: '{colors.canvas}'
    height: 56px
    padding: 8px 16px
  asset-name:
    textColor: '{colors.ink}'
    typography: '{typography.label}'
  asset-symbol:
    textColor: '{colors.text-secondary}'
    typography: '{typography.caption}'
  asset-cell:
    textColor: '{colors.ink}'
    typography: '{typography.cell}'
    height: 76px
  rank-row:
    textColor: '{colors.ink}'
    typography: '{typography.body}'
    height: 68px
    padding: 12px 0px
  gain:
    textColor: '{colors.gain}'
    typography: '{typography.caption}'
  loss:
    textColor: '{colors.loss}'
    typography: '{typography.caption}'
  time-range:
    textColor: '{colors.ink}'
    typography: '{typography.range}'
    rounded: '{rounded.full}'
    height: 36px
---

## Overview

The homepage leads with a product illustration and a short invitation to sign up. Explore gives more space to comparing assets. The Bitcoin detail page keeps the same blue action and uses a smaller set of tabs to organize information about one asset.

## Colors

### Actions and selection
- **Primary** (`{colors.primary}`) — Sign-up, purchase action and email focus ring.
- **On primary** (`{colors.on-primary}`) — White labels on blue or charcoal.
- **Selected** (`{colors.selected}`) — Selected market filter and active asset tab.
- **Nav hover** (`{colors.nav-hover}`) — Translucent fill behind the hovered desktop category.
- **Primary hover** (`{colors.primary-hover}`) — Hovered sign-up fill.
- **Secondary hover** (`{colors.secondary-hover}`) — Hovered sign-in fill.

### Text and surfaces
- **Canvas** (`{colors.canvas}`) — White page and table headings.
- **Ink** (`{colors.ink}`) — Main titles, prices and asset names.
- **Text secondary** (`{colors.text-secondary}`) — Tickers, rankings, column labels and hints.
- **Surface** (`{colors.surface}`) — Search, secondary action and idle chips.
- **Line** (`{colors.line}`) — Header and market summary rules.
- **Field edge** (`{colors.field-edge}`) — Email field border.

### Market movement
- **Gain** (`{colors.gain}`) — Positive percentage with a plus sign or rising arrow.
- **Loss** (`{colors.loss}`) — Negative percentage with a minus sign or falling arrow.

## Typography

CoinbaseDisplay sets the regular homepage headline and semibold Explore title. CoinbaseText carries the introduction. CoinbaseSans sets controls, mobile section titles and market data. The outer table cell and its nested name have different weights.

| Role | Family | Size | Weight | Line height |
|---|---|---|---|---|
| display | CoinbaseDisplay | 80px | 400 | 80px |
| display-phone | CoinbaseDisplay | 52px | 400 | 52px |
| heading | CoinbaseDisplay | 28px | 600 | 36px |
| subheading | CoinbaseSans | 20px | 600 | 28px |
| lead | CoinbaseText | 18px | 400 | 28px |
| nav | CoinbaseSans | 16px | 600 | 20px |
| label | CoinbaseSans | 16px | 600 | 24px |
| body | CoinbaseSans | 16px | 400 | 24px |
| column | CoinbaseSans | 16px | 700 | 18.4px |
| cell | CoinbaseSans | 16px | 400 | 18.4px |
| caption | CoinbaseSans | 14px | 400 | 20px |
| tab | CoinbaseSans | 14px | 600 | 24px |
| range | CoinbaseSans | 14px | 600 | 20px |

## Layout

At 1440px the homepage has 32px side insets, two roughly 657px columns and a 48px gap. The square illustration sits on the left. The heading, lead and form on the right use 24px gaps. The form leaves 16px between the email field and button.

Explore centers a heading above a 444px search capsule. Filters precede a horizontal summary of market indicators. The table uses 56px column headers and 76px data cells. The asset name and symbol form a 44px stack. Phone rankings use 68px rows with 12px vertical padding and align the price above its change.

## Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| Divider | 1px solid `{colors.line}` | Header and market summary |
| Field | 1px solid `{colors.field-edge}` | Email entry |
| Focus | 0 0 0 1px #0052ff | Email wrapper, with its original border intact |

## Shapes

| Token | Value | Use |
|---|---|---|
| `{rounded.field}` | 8px | Email field and table control |
| `{rounded.chip}` | 40px | Explore filters and asset tabs |
| `{rounded.pill}` | 56px | Sign-in and sign-up buttons |
| `{rounded.full}` | 100000px | Search and navigation capsules |

## Components

### Header

The desktop category label has 12px vertical and 24px horizontal padding. On hover its container gains a translucent grey fill. The label remains dark. The header actions are 44px tall, with a 24px inset on either side. Sign in has a dark inner label. Sign up has a white one. Both change fill on hover.

### Sign-up and search

The homepage field has a 56px inner input and a 1px border on each side. Focus adds a blue ring around the wrapper. The desktop button stretches to match the 58px outer field. On Explore, the search container has a transparent 1px border around a 40px control. The input uses 8px vertical padding, 4px on the icon side and 16px at the end.

### Market filters and rankings

Explore filters use a 1px border matching the fill, with an inner 8px by 16px inset. The selected chip has white text on charcoal. The desktop table aligns prices by column. Phone rows show a rank beneath each name, a small trend line and two right-aligned values.

### Bitcoin detail

The About and Info tabs use 14px semibold labels, 6px by 12px inner padding and a 38px total height. The purchase button is 56px high. The hourly chart control is 36px high and uses a 14px label with 20px leading.

## Do's and Don'ts

- Keep the homepage headline regular even at large sizes.
- Keep signs or arrows alongside the market colors.
- Use charcoal for selected filters and blue for the account action.
- Avoid applying the table header weight to every price.

## Responsive Behavior

### Breakpoints

| Surface | Desktop at 1440px | Phone at 390px |
|---|---|---|
| Header | 69px including divider, horizontal categories | 72px including divider, menu and sign-up action |
| Homepage | 80px heading, illustration on left | 52px heading, stacked form above illustration, 16px gutters |
| Explore | 28px title, table below summary | 28px title, 358px search, ranked list |
| Bitcoin | 28px CoinbaseDisplay title | 20px CoinbaseSans title, full-width purchase action |

## Iteration Guide

Compare label and container colors separately. Check the email ring at focus and the header fills at hover. Keep the name and price legible together when switching from table to list.

## Known Gaps

The public views stayed light with a dark browser preference. Signed-in portfolios, order entry, form errors, exact breakpoint boundaries and interactive chart behavior are outside this guide. The illustration, prices and line paths in the preview are illustrative. Proprietary font files are not bundled.
