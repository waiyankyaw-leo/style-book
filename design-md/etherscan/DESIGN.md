---
version: '1'
name: Etherscan
description: Etherscan places a wide search field above network statistics and two
  activity feeds. Blue links identify blocks and transactions, while smaller timestamps
  keep the rows easy to scan.
colors:
  primary: '#0784c3'
  on-primary: '#ffffff'
  current: '#0784c3e6'
  canvas: '#ffffff'
  ink: '#212529'
  text-secondary: '#6c757d'
  surface: '#ffffff'
  card: '#ffffff'
  line: '#e9ecef'
  link: '#0784c3'
  nav: '#000000'
  banner: '#081d35'
  on-banner: '#ffffff'
  control-label: '#212529'
  control-hover: '#e9ecef'
  canvas-dim: '#111a2e'
  ink-dim: '#e3e9f1'
  text-secondary-dim: '#93a3b8'
  surface-dim: '#162138'
  card-dim: '#111a2e'
  line-dim: '#273343'
  link-dim: '#0784c3'
  nav-dim: '#cbd5e1'
  banner-dim: '#0b1120'
  on-banner-dim: '#f2f6fa'
  control-label-dim: '#f2f6fa'
  control-hover-dim: '#162138'
  canvas-dark: '#111111'
  ink-dark: '#f5f5f5'
  text-secondary-dark: '#bbbbbb'
  surface-dark: '#151515'
  card-dark: '#111111'
  line-dark: '#222222'
  link-dark: '#6ab5db'
  nav-dark: '#cccccc'
  banner-dark: '#0a0a0a'
  on-banner-dark: '#fafafa'
  control-label-dark: '#fafafa'
  control-hover-dark: '#222222'
typography:
  heading:
    fontFamily: Roboto
    fontSize: 19.6875px
    fontWeight: 500
    lineHeight: 23.625px
  body:
    fontFamily: Roboto
    fontSize: 14.4992px
    fontWeight: 400
    lineHeight: 21.7488px
  search:
    fontFamily: Roboto
    fontSize: 15px
    fontWeight: 400
    lineHeight: 22.5px
  section:
    fontFamily: Roboto
    fontSize: 15px
    fontWeight: 500
    lineHeight: 18px
  button:
    fontFamily: Roboto
    fontSize: 12.5625px
    fontWeight: 400
    lineHeight: 18.8438px
  age:
    fontFamily: Roboto
    fontSize: 12.6868px
    fontWeight: 400
    lineHeight: 19.0302px
  page:
    fontFamily: Roboto
    fontSize: 18.75px
    fontWeight: 500
    lineHeight: 22.5px
  column:
    fontFamily: Roboto
    fontSize: 12.5625px
    fontWeight: 700
    lineHeight: 18.8438px
rounded:
  control: 6px
  search: 8px
  card: 12px
spacing:
  step-4: 4px
  step-6: 6px
  step-8: 8px
  step-12: 12px
  step-16: 16px
  step-20: 20px
  step-32: 32px
components:
  button-primary:
    textColor: '{colors.control-label}'
    typography: '{typography.button}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.control}'
    padding: 4px 8px
  button-primary-hover:
    textColor: '{colors.control-label}'
    typography: '{typography.button}'
    backgroundColor: '{colors.control-hover}'
    rounded: '{rounded.control}'
    padding: 4px 8px
  nav-link:
    textColor: '{colors.nav}'
    typography: '{typography.body}'
    padding: 16px 12px
  nav-link-hover:
    textColor: '{colors.primary}'
    typography: '{typography.body}'
  nav-current:
    textColor: '{colors.current}'
    typography: '{typography.body}'
  hero:
    textColor: '{colors.on-banner}'
    typography: '{typography.heading}'
    backgroundColor: '{colors.banner}'
  search:
    textColor: '{colors.ink}'
    typography: '{typography.search}'
    backgroundColor: '{colors.card}'
    rounded: '{rounded.search}'
    height: 48px
    padding: 6px
  summary:
    textColor: '{colors.ink}'
    typography: '{typography.body}'
    backgroundColor: '{colors.card}'
    rounded: '{rounded.card}'
    padding: 20px 16px
  feed:
    textColor: '{colors.ink}'
    typography: '{typography.body}'
    backgroundColor: '{colors.card}'
    rounded: '{rounded.card}'
  feed-title:
    textColor: '{colors.ink}'
    typography: '{typography.section}'
    padding: 16px
  age:
    textColor: '{colors.text-secondary}'
    typography: '{typography.age}'
  identifier:
    textColor: '{colors.link}'
    typography: '{typography.body}'
  page-title:
    textColor: '{colors.ink}'
    typography: '{typography.page}'
  column:
    textColor: '{colors.ink}'
    typography: '{typography.column}'
    padding: 9.6px 8px 9.6px 16px
  data-cell:
    textColor: '{colors.ink}'
    typography: '{typography.body}'
    padding: 9.6px 8px 9.6px 16px
---

## Overview

Etherscan places a wide search field above network statistics and two activity feeds. Blue links identify blocks and transactions, while smaller timestamps keep the rows easy to scan.

## Colors

### Identity and navigation
- **Primary** (`{colors.primary}`) — Blockchain link on hover.
- **Current** (`{colors.current}`) — Active Home link with reduced opacity.
- **Link** (`{colors.link}`) — Block identifiers and transaction links.
- **Nav** (`{colors.nav}`) — Resting desktop navigation labels.

### Reading surfaces
- **Canvas** (`{colors.canvas}`) — Page background.
- **Banner** (`{colors.banner}`) — Base color beneath the campaign artwork.
- **On banner** (`{colors.on-banner}`) — Explorer heading.
- **Ink** (`{colors.ink}`) — Feed titles and values.
- **Text secondary** (`{colors.text-secondary}`) — Elapsed time.
- **Card** (`{colors.card}`) — Statistics, search shell and feeds.
- **Line** (`{colors.line}`) — Panel boundaries and header dividers.
- **Surface** (`{colors.surface}`) — Customize button.
- **Control hover** (`{colors.control-hover}`) — Customize fill under the pointer.

### Theme selection

Light uses white panels. Dim shifts the page toward navy and retains the blue block links. Dark moves toward neutral black and lightens those links. The hovered Blockchain link retains its blue across the three selections. Auto delegates theme choice to the device.

## Typography

Roboto carries the full interface. The fractional sizes below are computed CSS pixels. The explorer heading keeps the same size at both viewport widths. The Blocks page has a distinct title style.

| Role | Family | Size | Weight | Line height |
|---|---|---|---|---|
| heading | Roboto | 19.6875px | 500 | 23.625px |
| body | Roboto | 14.4992px | 400 | 21.7488px |
| search | Roboto | 15px | 400 | 22.5px |
| section | Roboto | 15px | 500 | 18px |
| button | Roboto | 12.5625px | 400 | 18.8438px |
| age | Roboto | 12.6868px | 400 | 19.0302px |
| page | Roboto | 18.75px | 500 | 22.5px |
| column | Roboto | 12.5625px | 700 | 18.8438px |

## Layout

A slim status line sits above the desktop navigation. The search area crosses the upper part of the page and its background extends behind the statistics card. The summary groups network values and a history chart. Below it, the two feeds share the width with a 16px gutter.

## Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| Light | 0 8px 19.2px rgba(189,197,209,0.2) | Latest Blocks panel |
| Dim and dark | 0 8px 19.2px rgba(82,85,92,0.15) | Latest Blocks panel |

## Shapes

| Token | Value | Use |
|---|---|---|
| `{rounded.control}` | 6px | Customize |
| `{rounded.search}` | 8px | Search shell |
| `{rounded.card}` | 12px | Network summary and feeds |

## Components

### Header and search

The Home link uses 16px vertical and 12px horizontal padding. Hovering Blockchain changes its label color. The search shell is 48px tall with a 1px outline, 6px padding and an 8px gap. The input uses 4.8px vertical padding, 9.6px on the left and 32px on the right.

### Network summary and activity

The summary panel uses 20px vertical and 16px horizontal padding. Each feed header uses a 16px inset and a thin bottom divider. Customize has a 1px border and 4px by 8px padding. Beneath it, place the block or transaction identifier directly above its timestamp.

### Blocks table

The first column uses 9.6px vertical padding with 16px at the leading edge and 8px at the trailing edge. The header measures roughly 39px high. The first data row measures 48px. A thin divider separates records.

## Do's and Don'ts

- Keep the timestamp visually subordinate to the identifier.
- Separate the banner base from the changing campaign artwork.
- Avoid using the dark link color on the light page.

## Responsive Behavior

### Breakpoints

| Element | 1440px | 390px |
|---|---|---|
| Navigation | Horizontal links | Toggle beside sign-in |
| Explorer title | 19.6875px | 19.6875px |
| Feeds | Two columns | Stacked panels |
| Customize | 6px corners | Same radius and label size |

## Iteration Guide

Compare block identifiers and header hover colors independently in all three palettes. Test an address long enough to need truncation at phone width.

## Known Gaps

Account pages, search suggestions, address details, transaction drilldowns, precise breakpoints and mobile theme variations are outside this guide. The sample omits campaign artwork and uses illustrative identifiers.
