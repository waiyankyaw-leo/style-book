---
version: '1'
name: DefiLlama
description: DefiLlama combines a compact network selector with a chart, key metrics
  and protocol rankings. Monospaced totals stand apart from the smaller text used
  for labels and links.
colors:
  canvas: '#090b0c'
  ink: '#ffffff'
  text-secondary: '#c6c6c6'
  surface: '#181a1b'
  card: '#131516'
  line: '#ffffff0f'
  link: '#599aff'
  chip: '#1a222c'
  chip-hover: '#1c2636'
  gain: '#12b167'
  loss: '#ff686f'
  primary: '#1f67d2'
  on-primary: '#ffffff'
  canvas-light: '#f7f7f7'
  ink-light: '#090b0c'
  text-secondary-light: '#484848'
  surface-light: '#eeeeee'
  card-light: '#ffffff'
  line-light: '#090b0c0f'
  link-light: '#145abe'
  chip-light: '#dde7f6'
  chip-hover-light: '#d0def3'
  gain-light: '#016d3c'
  loss-light: '#bd0a31'
typography:
  heading:
    fontFamily: Inter var
    fontSize: 20px
    fontWeight: 600
    lineHeight: 24px
  section:
    fontFamily: Inter var
    fontSize: 18px
    fontWeight: 600
    lineHeight: 22px
  body:
    fontFamily: Inter var
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  stat:
    fontFamily: JetBrains Mono
    fontSize: 24px
    fontWeight: 700
    lineHeight: 32px
  delta:
    fontFamily: JetBrains Mono
    fontSize: 14px
    fontWeight: 400
    lineHeight: 19px
  button:
    fontFamily: Inter var
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
  nav:
    fontFamily: Inter var
    fontSize: 14px
    fontWeight: 400
    lineHeight: 18px
  link:
    fontFamily: Inter var
    fontSize: 14px
    fontWeight: 500
    lineHeight: 17px
  column:
    fontFamily: Inter var
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  header:
    fontFamily: Inter var
    fontSize: 14px
    fontWeight: 700
    lineHeight: 20px
  caption:
    fontFamily: Inter var
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16px
rounded:
  chip: 4px
  nav: 6px
  panel: 8px
spacing:
  step-4: 4px
  step-6: 6px
  step-8: 8px
  step-10: 10px
  step-12: 12px
  step-16: 16px
  step-24: 24px
components:
  nav-link:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    rounded: '{rounded.nav}'
    padding: 6px
  nav-link-hover:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    backgroundColor: '{colors.line}'
    rounded: '{rounded.nav}'
    padding: 6px
  nav-active:
    textColor: '{colors.on-primary}'
    typography: '{typography.nav}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.nav}'
    height: 30px
    padding: 6px
  button-primary:
    textColor: '{colors.on-primary}'
    typography: '{typography.button}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.chip}'
    height: 24px
    padding: 4px 8px
  chain:
    textColor: '{colors.link}'
    typography: '{typography.button}'
    backgroundColor: '{colors.chip}'
    rounded: '{rounded.chip}'
    height: 24px
    padding: 4px 8px
  chain-hover:
    textColor: '{colors.link}'
    typography: '{typography.button}'
    backgroundColor: '{colors.chip-hover}'
    rounded: '{rounded.chip}'
    height: 24px
    padding: 4px 8px
  include:
    textColor: '{colors.ink}'
    typography: '{typography.button}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.panel}'
    height: 32px
    padding: 8px 12px
  panel:
    textColor: '{colors.ink}'
    typography: '{typography.body}'
    backgroundColor: '{colors.card}'
    rounded: '{rounded.panel}'
    padding: 12px
  overview:
    textColor: '{colors.ink}'
    typography: '{typography.heading}'
  metric-label:
    textColor: '{colors.text-secondary}'
    typography: '{typography.body}'
  total:
    textColor: '{colors.ink}'
    typography: '{typography.stat}'
  change:
    textColor: '{colors.loss}'
    typography: '{typography.delta}'
  rank-title:
    textColor: '{colors.ink}'
    typography: '{typography.section}'
  column-label:
    textColor: '{colors.ink}'
    typography: '{typography.column}'
  rank-link:
    textColor: '{colors.link}'
    typography: '{typography.link}'
  rank-cell:
    textColor: '{colors.ink}'
    typography: '{typography.body}'
    padding: 8px 12px
  positive:
    textColor: '{colors.gain}'
    typography: '{typography.body}'
  negative:
    textColor: '{colors.loss}'
    typography: '{typography.body}'
---

## Overview

DefiLlama combines a compact network selector with a chart, key metrics and protocol rankings. Monospaced totals stand apart from the smaller text used for labels and links.

## Colors

### Dashboard surfaces
- **Canvas** (`{colors.canvas}`) — Page and desktop rail.
- **Card** (`{colors.card}`) — Metric and chart panels.
- **Line** (`{colors.line}`) — Panel boundaries and navigation hover.
- **Surface** (`{colors.surface}`) — Include in TVL control.
- **Ink** (`{colors.ink}`) — Main text and totals.
- **Secondary** (`{colors.text-secondary}`) — Metric names and chain counts.

### Selection and movement
- **Primary** (`{colors.primary}`) — Active network and selected sidebar entry in both themes.
- **Link** (`{colors.link}`) — Network names and protocol links.
- **Chip** (`{colors.chip}`) — Unselected network background.
- **Chip hover** (`{colors.chip-hover}`) — Hovered network background.
- **Gain** (`{colors.gain}`) — Positive change.
- **Loss** (`{colors.loss}`) — Negative change.

Light mode places white cards on a pale grey page. Links darken and both change colors deepen. The active network keeps its white label and saturated blue fill.

## Typography

Inter var handles descriptions, navigation and table data. JetBrains Mono carries the large total and its adjacent percentage. The table header container has weight 700 but its visible inner label uses 500. Values within a fraction of a thousandth of a pixel are rounded here.

| Role | Family | Size | Weight | Line height |
|---|---|---|---|---|
| heading | Inter var | 20px | 600 | 24px |
| section | Inter var | 18px | 600 | 22px |
| body | Inter var | 14px | 400 | 20px |
| stat | JetBrains Mono | 24px | 700 | 32px |
| delta | JetBrains Mono | 14px | 400 | 19px |
| button | Inter var | 12px | 500 | 16px |
| nav | Inter var | 14px | 400 | 18px |
| link | Inter var | 14px | 500 | 17px |
| column | Inter var | 14px | 500 | 20px |
| header | Inter var | 14px | 700 | 20px |
| caption | Inter var | 12px | 400 | 16px |

## Layout

The desktop rail occupies 228px. The filter strip sits above the overview. A narrow summary panel shares a row with a wider chart. The summary uses 12px padding with 24px between its major groups. Protocol rankings follow the chart and smaller indicators.

## Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| Panel | 1px solid {colors.line} | Summary and chart |
| Control | 1px white at 12% opacity | Dark export control |

## Shapes

| Token | Value | Use |
|---|---|---|
| `{rounded.chip}` | 4px | Chain filters |
| `{rounded.nav}` | 6px | Selected sidebar item |
| `{rounded.panel}` | 8px | Metrics and chart containers |

## Components

### Network selection

All uses the active blue fill. The Ethereum chip keeps its text color on hover while its background darkens slightly. The desktop chips are 24px high with 8px horizontal padding. The mobile network selector is 32px high and spans the content width.

### Overview

A muted metric label sits above the total value locked. A signed change aligns beside it. The chart panel provides metric selection, controls for the selected series and export actions.

### Protocol and chain rankings

The protocol name anchors the first column above its chain count. Its first cell is 53px high. The Chains page uses a 42px Name header above a 41px first cell. Both tables give header cells 10px vertical and 12px horizontal padding. Data cells keep the horizontal inset and reduce vertical padding to 8px.

## Do's and Don'ts

- Keep metric units next to their values.
- Preserve the distinction between a selected network and an ordinary link.
- Avoid using the large monospaced total style for every table cell.

## Responsive Behavior

### Breakpoints

| Surface | 1440px | 390px |
|---|---|---|
| Navigation | 228px sidebar | 64px blue top bar |
| Overview | 20px title and 24px leading | Same title dimensions |
| Protocol name cell | 257px wide | 156px wide |

## Iteration Guide

Check the total and its change in both themes. Keep the secondary line of the name cell visible when reducing the available table width.

## Known Gaps

Account dashboards, custom queries, export dialogs, exact breakpoints and chart gestures are outside this guide. The sample chart is illustrative.
