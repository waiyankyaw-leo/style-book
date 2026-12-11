---
version: "1"
name: Supabase
description: Two lines of Manrope share the opening with a short introduction. Green marks the second line and primary
  actions. The plan grid pairs monospaced prices with compact Inter labels.
colors:
  canvas: '#fdfdfd'
  ink: '#030303'
  surface: '#ffffff'
  line: '#e9e9e9'
  text-secondary: '#696969'
  nav: '#464646'
  primary: '#0e7e4e'
  on-primary: '#fafcfb'
  primary-hover: '#007243'
  note: '#f6f6f6'
  dark-canvas: '#131413'
  dark-ink: '#edefee'
  dark-surface: '#181a19'
  dark-raised: '#1e201f'
  dark-line: '#232423'
  dark-secondary: '#989a99'
  dark-nav: '#bcbdbc'
  dark-primary: '#006338'
  dark-accent: '#4acd8b'
  dark-hover: '#076e43'
  dark-note: '#1f2120'
  dark-button: '#1a1b1a'
typography:
  display:
    fontFamily: Manrope
    fontSize: 46px
    fontWeight: 500
    lineHeight: 46px
  phone:
    fontFamily: Manrope
    fontSize: 34px
    fontWeight: 500
    lineHeight: 37.7778px
  lead:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 450
    lineHeight: 24px
  nav:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: 500
    lineHeight: 19.5px
  small:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
  button:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  feature:
    fontFamily: Manrope
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
  body:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 450
    lineHeight: 20px
  pricing:
    fontFamily: Manrope
    fontSize: 34px
    fontWeight: 500
    lineHeight: 40.8px
  pricing-tablet:
    fontFamily: Manrope
    fontSize: 35.2px
    fontWeight: 500
    lineHeight: 42.24px
  pricing-phone:
    fontFamily: Manrope
    fontSize: 28.8px
    fontWeight: 500
    lineHeight: 34.56px
  description:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 450
    lineHeight: 20px
  plan:
    fontFamily: Source Code Pro
    fontSize: 22px
    fontWeight: 500
    lineHeight: 29.3333px
  amount:
    fontFamily: Source Code Pro
    fontSize: 46px
    fontWeight: 450
    lineHeight: 46px
  unit:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: 450
    lineHeight: 16px
  plan-button:
    fontFamily: Inter
    fontSize: 15px
    fontWeight: 500
    lineHeight: 22.5px
  note:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: 450
    lineHeight: 20px
  benefit:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: 450
    lineHeight: 19.5px
  docs:
    fontFamily: Manrope
    fontSize: 34px
    fontWeight: 600
    lineHeight: 37.7778px
  docs-lead:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 500
    lineHeight: 28px
  code:
    fontFamily: Source Code Pro
    fontSize: 12px
    fontWeight: 450
    lineHeight: 24px
rounded:
  code: 4px
  small: 8px
  action: 9.29231px
  purchase: 9.72308px
  note: 10.6667px
  panel: 16px
spacing:
  unit: 4px
  actions: 8px
  tiles: 12px
  columns: 16px
  panel: 24px
  action-row: 32px
  phone-top: 48px
  tile-offset: 64px
  wide-inset: 96px
  hero-top: 160px
components:
  header:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    height: 56px
  nav-link:
    typography: '{typography.nav}'
    textColor: '{colors.nav}'
    height: 56px
    padding: 0px 14px
  nav-link-hover:
    typography: '{typography.nav}'
    textColor: '{colors.ink}'
    height: 56px
    padding: 0px 14px
  header-action:
    typography: '{typography.small}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.small}'
    height: 26px
    padding: 4px 10px
  header-action-hover:
    typography: '{typography.small}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-hover}'
    rounded: '{rounded.small}'
    height: 26px
    padding: 4px 10px
  button-primary:
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.action}'
    height: 38px
    padding: 8px 16px
  button-primary-hover:
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-hover}'
    rounded: '{rounded.action}'
    height: 38px
    padding: 8px 16px
  button-secondary:
    typography: '{typography.button}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.action}'
    height: 38px
    padding: 8px 16px
  button-secondary-hover:
    typography: '{typography.button}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.note}'
    rounded: '{rounded.action}'
    height: 38px
    padding: 8px 16px
  page-title:
    typography: '{typography.display}'
    textColor: '{colors.ink}'
  intro:
    typography: '{typography.lead}'
    textColor: '{colors.text-secondary}'
  product:
    typography: '{typography.body}'
    textColor: '{colors.text-secondary}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.panel}'
    padding: 24px 16px
  product-heading:
    typography: '{typography.feature}'
    textColor: '{colors.ink}'
  pricing-title:
    typography: '{typography.pricing}'
    textColor: '{colors.ink}'
  plan-card:
    typography: '{typography.body}'
    textColor: '{colors.nav}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.panel}'
  plan-name:
    typography: '{typography.plan}'
    textColor: '{colors.ink}'
  price:
    typography: '{typography.amount}'
    textColor: '{colors.ink}'
  price-unit:
    typography: '{typography.unit}'
    textColor: '{colors.text-secondary}'
  plan-action:
    typography: '{typography.plan-button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.purchase}'
    height: 42px
    padding: 8px 16px
  plan-secondary:
    typography: '{typography.plan-button}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.purchase}'
    height: 42px
    padding: 8px 16px
  plan-note:
    typography: '{typography.note}'
    textColor: '{colors.nav}'
    backgroundColor: '{colors.note}'
    rounded: '{rounded.note}'
    padding: 10px 12px
  inclusion:
    typography: '{typography.benefit}'
    textColor: '{colors.ink}'
    padding: 8px 0px
  docs-heading:
    typography: '{typography.docs}'
    textColor: '{colors.ink}'
  command:
    typography: '{typography.code}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.note}'
    rounded: '{rounded.code}'
    padding: 1px 4px
  plan-edge:
    backgroundColor: '{colors.line}'
  dark-page:
    typography: '{typography.lead}'
    textColor: '{colors.dark-ink}'
    backgroundColor: '{colors.dark-canvas}'
  dark-panel:
    typography: '{typography.body}'
    textColor: '{colors.dark-secondary}'
    backgroundColor: '{colors.dark-surface}'
    rounded: '{rounded.panel}'
  dark-featured:
    typography: '{typography.plan}'
    textColor: '{colors.dark-ink}'
    backgroundColor: '{colors.dark-raised}'
    rounded: '{rounded.panel}'
  dark-edge:
    backgroundColor: '{colors.dark-line}'
  dark-link:
    typography: '{typography.nav}'
    textColor: '{colors.dark-nav}'
  dark-action:
    typography: '{typography.button}'
    textColor: '{colors.dark-ink}'
    backgroundColor: '{colors.dark-primary}'
    rounded: '{rounded.action}'
    height: 38px
    padding: 8px 16px
  dark-action-hover:
    typography: '{typography.button}'
    textColor: '{colors.dark-ink}'
    backgroundColor: '{colors.dark-hover}'
    rounded: '{rounded.action}'
    height: 38px
    padding: 8px 16px
  dark-title:
    typography: '{typography.display}'
    textColor: '{colors.dark-accent}'
  dark-note:
    typography: '{typography.note}'
    textColor: '{colors.dark-nav}'
    backgroundColor: '{colors.dark-note}'
    rounded: '{rounded.note}'
    padding: 10px 12px
  dark-secondary:
    typography: '{typography.button}'
    textColor: '{colors.dark-ink}'
    backgroundColor: '{colors.dark-button}'
    rounded: '{rounded.action}'
    height: 38px
    padding: 8px 16px
---

## Overview

Supabase opens with a split introduction above a grid of product drawings. The first panel takes half the row. Pricing changes the rhythm with a centered heading, four touching columns and one slightly larger surface. Documentation places instructions beside the introduction.

## Colors

### Light surfaces

- **Canvas** (`{colors.canvas}`): Page and standard plan background.
- **Ink** (`{colors.ink}`): Heading and feature text.
- **Surface** (`{colors.surface}`): Product panels and raised plan.
- **Line** (`{colors.line}`): Thin plan edge over the canvas.
- **Text secondary** (`{colors.text-secondary}`): Supporting copy and rate units.
- **Nav** (`{colors.nav}`): Resting links and plan descriptions.
- **Primary** (`{colors.primary}`): Action fill and second title line.
- **On primary** (`{colors.on-primary}`): Label on green.
- **Primary hover** (`{colors.primary-hover}`): Hovered action.
- **Note** (`{colors.note}`): Inset plan note over the canvas.

### Dark surfaces

- **Dark canvas** (`{colors.dark-canvas}`): Page background.
- **Dark ink** (`{colors.dark-ink}`): Heading and primary label.
- **Dark surface** (`{colors.dark-surface}`): Panels and standard plans.
- **Dark raised** (`{colors.dark-raised}`): Raised plan.
- **Dark line** (`{colors.dark-line}`): Border over dark canvas.
- **Dark secondary** (`{colors.dark-secondary}`): Supporting copy.
- **Dark nav** (`{colors.dark-nav}`): Resting links.
- **Dark primary** (`{colors.dark-primary}`): Action background.
- **Dark accent** (`{colors.dark-accent}`): Second line of the title.
- **Dark hover** (`{colors.dark-hover}`): Hovered action.
- **Dark note** (`{colors.dark-note}`): Inset plan note over a standard panel.
- **Dark button** (`{colors.dark-button}`): Secondary action over canvas.

## Typography

Keep the two opening lines at equal weight and size. The green line carries the emphasis. Inter at 450 handles longer text, while Source Code Pro fixes the width of digits across plans. The documentation heading uses a heavier cut and a shorter line than the pricing heading.

| Role | Family | Size / line | Weight | Tracking | Use |
|---|---|---|---|---|---|
| `{typography.display}` | Manrope | 46px / 46px | 500 | normal | Opening title |
| `{typography.phone}` | Manrope | 34px / 37.7778px | 500 | normal | Compact title |
| `{typography.lead}` | Inter | 16px / 24px | 450 | normal | Introduction |
| `{typography.nav}` | Inter | 13px / 19.5px | 500 | normal | Header links |
| `{typography.small}` | Inter | 12px / 16px | 500 | normal | Compact action |
| `{typography.button}` | Inter | 14px / 20px | 500 | normal | Hero actions |
| `{typography.feature}` | Manrope | 16px / 24px | 600 | normal | Product heading |
| `{typography.body}` | Inter | 14px / 20px | 450 | normal | Product copy |
| `{typography.pricing}` | Manrope | 34px / 40.8px | 500 | normal | Pricing title |
| `{typography.pricing-tablet}` | Manrope | 35.2px / 42.24px | 500 | normal | Tablet pricing |
| `{typography.pricing-phone}` | Manrope | 28.8px / 34.56px | 500 | normal | Phone pricing |
| `{typography.description}` | Inter | 16px / 20px | 450 | normal | Pricing introduction |
| `{typography.plan}` | Source Code Pro | 22px / 29.3333px | 500 | normal | Plan title |
| `{typography.amount}` | Source Code Pro | 46px / 46px | 450 | normal | Monthly figure |
| `{typography.unit}` | Inter | 13px / 16px | 450 | normal | Period |
| `{typography.plan-button}` | Inter | 15px / 22.5px | 500 | normal | Plan action |
| `{typography.note}` | Inter | 13px / 20px | 450 | normal | Plan note |
| `{typography.benefit}` | Inter | 13px / 19.5px | 450 | normal | Included feature |
| `{typography.docs}` | Manrope | 34px / 37.7778px | 600 | normal | Documentation title |
| `{typography.docs-lead}` | Inter | 18px / 28px | 500 | normal | Documentation summary |
| `{typography.code}` | Source Code Pro | 12px / 24px | 450 | normal | Inline command |

## Layout

### Home
Center a 1280px wrapper with 96px side padding. The 1088px interior divides into two 536px columns with a 16px gutter. Bottom-align the 72px summary with the 92px heading. Leave 32px above the actions and 64px below. In the first row a 538px panel spans two tracks. All three panels stand 400px high. Use a 1px shell around a 24px inset.

### Pricing
The title block has 64px vertical padding. Place four 280px tracks across 1120px. Extending the second panel by 4px on all sides makes it 288px wide. Its extra 4px of top padding aligns its heading with the adjacent plan. Reserve 60px for descriptions and 72px for prices before the 42px actions.

### Spacing

- `{spacing.unit}` (4px)
- `{spacing.actions}` (8px)
- `{spacing.tiles}` (12px)
- `{spacing.columns}` (16px)
- `{spacing.panel}` (24px)
- `{spacing.action-row}` (32px)
- `{spacing.phone-top}` (48px)
- `{spacing.tile-offset}` (64px)
- `{spacing.wide-inset}` (96px)
- `{spacing.hero-top}` (160px)

## Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| Page | Almost white or charcoal | Background |
| Action | 0 1px 3px rgb(0 0 0 / 4%) | Light secondary control with additional inset strokes |
| Plan | Overlapping surface | Raised second column with a one-pixel edge |

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.code}` | 4px | Inline commands |
| `{rounded.small}` | 8px | Compact actions |
| `{rounded.action}` | 9.29231px | Hero actions |
| `{rounded.purchase}` | 9.72308px | Plan actions |
| `{rounded.note}` | 10.6667px | Plan notes and compact tiles |
| `{rounded.panel}` | 16px | Product panels and plan corners |

## Components

### Header and actions
At 390px the 30px menu control opens a product list with account actions along the bottom. Escape closes the list.

A 56px link row fits the compact 26px action. Hover on a text link replaces the muted color with the heading color over 150ms. Use a 200ms background transition with cubic-bezier(.22,1,.36,1) for the main action. The light fill moves from oklch(0.525 0.12 157.5) to oklch(0.485 0.12 157.5). In dark mode lightness rises from 0.43627 to 0.47627 at chroma 0.11. The secondary action uses a stack of inset edges around its 38px box.

### Focus and press
Keyboard focus adds a 2px canvas gap and an outer 2px green ring to the main action and navigation links. The ring uses oklch(0.7 0.15 157.5 / 0.55) in light mode and oklch(0.76 0.15 157.5 / 0.55) in dark mode. Pressing the primary action scales it to 97% over 200ms. Moving off the action before release cancels navigation.

### Compute estimate
The Pro and Team controls are 26px high. The Team label changes from the navigation gray to the heading color on hover. Choosing Team updates the plan description and the monthly estimate together. Choosing Pro restores the earlier breakdown.

### Product panels
Set the heading and small line symbol 8px apart. Give the first panel a narrow copy column over a short list with 4px gaps. Keep the diagram on the opposite side. Adjacent panels place diagrams below the description.

### Plans
The shared outline uses oklch(0.1 0 337.5 / 0.0812725) in light mode and oklch(0.95 0.001485 157.5 / 0.075125) in dark mode. Hex values for translucent edges and fills represent their appearance on the stated surface. Set the monthly label 4px from the figure. Follow the action with 16px of space and a note with 10px by 12px padding. Benefit rows have 8px vertical padding and a 24px icon slot.

### Documentation
Give the introduction 558px on desktop. At 390px the documentation title steps down to 28px with 33.6px leading. Separate the heading and summary by 12px. Place the two 44px-high instruction tabs 20px apart. Inline commands use 1px by 4px padding with a hairline outline.

## Do's and Don'ts

### Do
- Separate the brighter dark title accent from the deeper button fill.
- Give the price and monthly unit a shared baseline.
### Don't
- Avoid expanding the narrow product description across its artwork.
- Keep the four-column tiers joined. Use gaps when the plans wrap.

## Responsive Behavior

### Breakpoints

| Viewport | Layout | Details |
|---|---|---|
| 1440px | Split introduction | 1088px product area and four joined 280px plans. |
| 1280px | Four joined plans | At 1279px the grid becomes two 408px columns with a 16px gap. |
| 1024px | Two plans per row | At 1023px the plans stack, the introduction becomes one column and a menu replaces the header links. |
| 768px | Stacked introduction | Keep 160px above the title. The first panel spans 720px. Stack 448px plans with 16px gaps. |
| 767px | Centered product drawings | The first title line starts 72px below the header. At 639px the title drops from 46px to 34px. |
| 390px | Compact product list | Use 24px sides, 48px above the title and 32px below the controls. Hide large diagrams. Each 358px plan has 32px inner side padding. |

## Iteration Guide

1. Fit both title lines before balancing the adjacent text.
2. Check the action baseline across the four plans and let descriptions grow on narrow screens.
3. Switch themes and check the contrast of the secondary control on each surface.

## Known Gaps

- Dashboard, sign-in, project creation and paid checkout are outside this guide.
- Temporary announcement artwork and additional compute configurations are outside this guide. Local font availability can change line breaks.
