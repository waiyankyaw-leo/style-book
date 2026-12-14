---
version: '1'
name: Bybit
description: Bybit pairs a bold introduction with a compact market board. Orange draws
  attention to sign-up and marks the selected market, while green and red distinguish
  gains from losses.
colors:
  primary: '#ff9c2e'
  primary-hover: '#ffad52'
  nav-hover: '#f29229'
  on-primary: '#000000'
  canvas: '#ffffff'
  ink: '#121214'
  heading: '#1d1d1f'
  text-secondary: '#6a6e73'
  tab-hover: '#333333'
  placeholder: '#adb1b8'
  field: '#e9ecf0'
  surface: '#f5f7fa'
  card: '#ffffff'
  line: '#d5dae080'
  gain: '#20b26c'
  loss: '#f63649'
typography:
  heading:
    fontFamily: Inter
    fontSize: 48px
    fontWeight: 800
    lineHeight: 52.8px
    letterSpacing: -0.72px
  heading-phone:
    fontFamily: Inter
    fontSize: 32px
    fontWeight: 600
    lineHeight: 40px
  section:
    fontFamily: Inter
    fontSize: 40px
    fontWeight: 600
    lineHeight: 48px
  section-phone:
    fontFamily: Inter
    fontSize: 24px
    fontWeight: 600
    lineHeight: 32px
  stat:
    fontFamily: Inter
    fontSize: 36px
    fontWeight: 700
    lineHeight: 44px
  tab:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 600
    lineHeight: 26px
  eyebrow:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
    letterSpacing: 0.5px
  button:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 600
    lineHeight: 21px
  input:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 16px
  nav:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 48px
  nav-action:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 600
    lineHeight: 18px
  body:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 14px
  pair:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  pair-phone:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 600
    lineHeight: 22px
  change-phone:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: 400
    lineHeight: 12px
  change-small:
    fontFamily: Inter
    fontSize: 10px
    fontWeight: 600
    lineHeight: 14px
rounded:
  row: 8px
  card: 16px
  button: 24px
  pill: 100px
spacing:
  step-4: 4px
  step-6: 6px
  step-10: 10px
  step-12: 12px
  step-16: 16px
  step-20: 20px
  step-24: 24px
components:
  nav-link:
    textColor: '{colors.on-primary}'
    typography: '{typography.nav}'
  nav-link-hover:
    textColor: '{colors.nav-hover}'
    typography: '{typography.nav}'
  nav-action:
    textColor: '{colors.on-primary}'
    typography: '{typography.nav-action}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    height: 28px
    padding: 5px 16px
  hero-title:
    textColor: '{colors.heading}'
    typography: '{typography.heading}'
  hero-title-phone:
    textColor: '{colors.on-primary}'
    typography: '{typography.heading-phone}'
  signup:
    textColor: '{colors.placeholder}'
    typography: '{typography.input}'
    backgroundColor: '{colors.field}'
    rounded: '{rounded.pill}'
    height: 72px
    padding: 12px 12px 12px 24px
  button-primary:
    textColor: '{colors.on-primary}'
    typography: '{typography.button}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.button}'
    height: 48px
    padding: 0px 24px
  button-primary-hover:
    textColor: '{colors.on-primary}'
    typography: '{typography.button}'
    backgroundColor: '{colors.primary-hover}'
    rounded: '{rounded.button}'
    height: 48px
    padding: 0px 24px
  board:
    textColor: '{colors.heading}'
    typography: '{typography.body}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.card}'
    padding: 16px
  market-card:
    textColor: '{colors.on-primary}'
    typography: '{typography.tab}'
    backgroundColor: '{colors.card}'
    rounded: '{rounded.card}'
    padding: 24px
  market-card-phone:
    textColor: '{colors.on-primary}'
    typography: '{typography.pair-phone}'
    backgroundColor: '{colors.card}'
    rounded: '{rounded.card}'
    padding: 20px 16px
  tab:
    textColor: '{colors.text-secondary}'
    typography: '{typography.tab}'
  tab-active:
    textColor: '{colors.on-primary}'
    typography: '{typography.tab}'
  tab-hover:
    textColor: '{colors.tab-hover}'
    typography: '{typography.tab}'
  market-row:
    textColor: '{colors.on-primary}'
    typography: '{typography.pair}'
    rounded: '{rounded.row}'
    padding: 10px 0px
  change-up:
    textColor: '{colors.gain}'
    typography: '{typography.change-small}'
  change-down:
    textColor: '{colors.loss}'
    typography: '{typography.change-small}'
  stat:
    textColor: '{colors.ink}'
    typography: '{typography.stat}'
---

## Overview

The homepage puts a single sign-up action beside a compact market overview. The introduction has room for a multi-line heading. The board fits two summaries above a wider list, with a strip of platform figures below both columns.

## Colors

### Actions
- **Primary** (`{colors.primary}`) — Orange fills sign-up buttons and underlines the selected market.
- **Primary hover** (`{colors.primary-hover}`) — Lighter orange on the main action.
- **Nav hover** (`{colors.nav-hover}`) — Darker orange on the Markets link.
- **On primary** (`{colors.on-primary}`) — Black action labels and active tabs.

### Surfaces and text
- **Canvas** (`{colors.canvas}`) — White hero area.
- **Card** (`{colors.card}`) — White market panels.
- **Surface** (`{colors.surface}`) — Cool grey board surround and body background.
- **Line** (`{colors.line}`) — Board outline at half opacity.
- **Field** (`{colors.field}`) — Shared desktop sign-up field.
- **Placeholder** (`{colors.placeholder}`) — Email or phone hint.
- **Heading** (`{colors.heading}`) — Desktop headline.
- **Ink** (`{colors.ink}`) — Platform figures.
- **Text secondary** (`{colors.text-secondary}`) — Inactive market tab.
- **Tab hover** (`{colors.tab-hover}`) — Hovered inactive tab.

### Market movement
- **Gain** (`{colors.gain}`) — Positive change with a plus sign.
- **Loss** (`{colors.loss}`) — Negative change with a minus sign.

## Typography

Inter carries the headline, navigation and market labels. The desktop heading uses tight tracking. The short line above it opens the tracking slightly. On phones both return to normal spacing.

| Role | Size | Weight | Line height |
|---|---|---|---|
| heading | 48px | 800 | 52.8px |
| heading-phone | 32px | 600 | 40px |
| section | 40px | 600 | 48px |
| section-phone | 24px | 600 | 32px |
| stat | 36px | 700 | 44px |
| tab | 18px | 600 | 26px |
| eyebrow | 16px | 600 | 24px |
| button | 16px | 600 | 21px |
| input | 16px | 400 | 16px |
| nav | 14px | 400 | 48px |
| nav-action | 14px | 600 | 18px |
| body | 14px | 400 | 14px |
| pair | 14px | 500 | 20px |
| pair-phone | 14px | 600 | 22px |
| change-phone | 12px | 400 | 12px |
| change-small | 10px | 600 | 14px |

## Layout

At 1440px the left column is about 510px wide. The 600px by 597px board has a 1px outline, 16px inset and 16px gaps. Each upper panel measures 275px by 269px. The lower panel measures 566px by 278px. Inside it, four 44px rows have 4px gaps. Allow market names to grow while keeping numbers right aligned.

## Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| Board | 1px solid `{colors.line}` | Outer market group |
| Trending | 0px 4px 20px rgba(0,0,0,0.1) | White summary card |

## Shapes

| Token | Value | Use |
|---|---|---|
| `{rounded.row}` | 8px | Market row |
| `{rounded.card}` | 16px | Board and panels |
| `{rounded.button}` | 24px | Main action |
| `{rounded.pill}` | 100px | Header action and desktop field |

## Components

### Header and sign-up

The 48px header uses black links. Markets changes to `{colors.nav-hover}` on hover. The small sign-up action is 28px high on desktop. In the hero, a 72px field wraps a 48px button. Leave 24px at the leading edge and 12px on the other sides. The input itself has a transparent fill. The main button lightens on hover while its text stays black.

### Market board

The trending panel groups an instrument, a large price, a signed change and a short line chart. The next panel stacks compact instruments. The lower list places an overview link opposite two tabs with a 16px gap. A 2px orange bottom border spans the active label. Hovering the other tab changes its text from grey to charcoal. Each list row has 10px vertical padding and a 10px gap between the instrument icon and label.

### Statistics

Four centered values use bold type on desktop and semibold type on phones. Keep labels close to the figures.

## Do's and Don'ts

- Keep signs on changes so the direction is legible without color.
- Keep the action inside the desktop field and preserve its black label on hover.
- Avoid applying movement colors to neutral actions.

## Responsive Behavior

### Breakpoints

| Viewport | Hero | Markets and statistics |
|---|---|---|
| 1440px | Left aligned, 48px heading at weight 800 | Paired summaries above a wide list, four 36px figures |
| 390px | Centered, 32px heading at weight 600 | Two columns of compact tiles with 12px gaps, 18px figures |

At phone width, the compact tile is 100px high with 20px vertical and 16px horizontal padding. Pair names use a 22px line height and changes use 12px. The header action grows to 32px in height.

## Iteration Guide

Check the longest pair name and a signed change together. Compare the desktop and phone arrangements separately. Check the hover colors for the navigation link, main action and inactive tab independently.

## Known Gaps

This guide covers the signed-out homepage. Trading terminals, account screens, validation, keyboard focus, exact transition widths and chart animation remain unconfirmed. The homepage stayed light with a dark system preference. At 390px the sign-up button measured the full column width beside the input and extended past the viewport. The preview stacks them to keep the action visible. The preview chart illustrates the composition with sample values.
