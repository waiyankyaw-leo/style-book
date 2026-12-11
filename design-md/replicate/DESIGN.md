---
version: "1"
name: Replicate
description: Explore frames model outputs with square rules, small index tabs and a single red link.
colors:
  primary: "#202020"  # Compact header action
  on-primary: "#fcfcfc"  # Label on filled action
  canvas: "#ffffff"  # Page background
  ink: "#202020"  # Titles and strong borders
  text-secondary: "#646464"  # Navigation and units
  line: "#e8e8e8"  # Model border and shortcut
  surface: "#fcfcfc"  # Featured model
  field: "#ffffff"  # Search input
  rate: "#f9f9f9"  # Rate strip and table heading
  divider: "#f0f0f0"  # Internal card rule
  rule: "#e0e0e0"  # Hardware boundaries
  hover: "#bbbbbb"  # Model border on hover
  accent: "#ea2804"  # Featured model link
  dark-primary: "#eeeeee"  # Header action in dark mode
  dark-label: "#111111"  # Inverted action type
  dark-canvas: "#111111"  # Dark background
  dark-ink: "#eeeeee"  # Light titles
  dark-muted: "#b4b4b4"  # Dark mode units
  dark-line: "#2a2a2a"  # Dark mode border
  dark-surface: "#111111"  # Dark featured model
  dark-field: "#000000"  # Dark search
  dark-rate: "#191919"  # Dark rate strip
  dark-divider: "#222222"  # Dark internal rule
  dark-rule: "#313131"  # Dark hardware rule
typography:
  display:
    fontFamily: rb-freigeist-neue
    fontSize: 72px
    fontWeight: 700
    lineHeight: 72px
    letterSpacing: -1.8px
  heading:
    fontFamily: rb-freigeist-neue
    fontSize: 36px
    fontWeight: 600
    lineHeight: 45px
    letterSpacing: -0.9px
  feature:
    fontFamily: basier-square
    fontSize: 30px
    fontWeight: 400
    lineHeight: 36px
  section:
    fontFamily: rb-freigeist-neue
    fontSize: 24px
    fontWeight: 600
    lineHeight: 32px
  subtitle:
    fontFamily: basier-square
    fontSize: 20px
    fontWeight: 400
    lineHeight: 28px
  model:
    fontFamily: rb-freigeist-neue
    fontSize: 18px
    fontWeight: 600
    lineHeight: 28px
  body:
    fontFamily: basier-square
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  link:
    fontFamily: basier-square
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  rate-name:
    fontFamily: basier-square
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
  copy:
    fontFamily: basier-square
    fontSize: 14px
    fontWeight: 400
    lineHeight: 22.75px
  nav:
    fontFamily: basier-square
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  tab:
    fontFamily: basier-square
    fontSize: 12px
    fontWeight: 600
    lineHeight: 16px
    letterSpacing: 0.3px
  key:
    fontFamily: jetbrains-mono
    fontSize: 10px
    fontWeight: 400
    lineHeight: 15px
  rate:
    fontFamily: jetbrains-mono
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  hardware:
    fontFamily: basier-square
    fontSize: 14px
    fontWeight: 700
    lineHeight: 20px
  phone-name:
    fontFamily: basier-square
    fontSize: 16px
    fontWeight: 700
    lineHeight: 20px
  phone-key:
    fontFamily: basier-square
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16px
  detail-price:
    fontFamily: rb-freigeist-neue
    fontSize: 24px
    fontWeight: 600
    lineHeight: 32px
rounded:
  square: 0px
spacing:
  tight: 4px
  cell: 8px
  criteria: 12px
  grid: 16px
  gutter: 24px
  column: 32px
  margin: 64px
  header: 72px
components:
  nav-link:
    textColor: "{colors.text-secondary}"
    typography: "{typography.nav}"
    rounded: "{rounded.square}"
    padding: 0px 4px
    height: 20px
  nav-link-hover:
    textColor: "{colors.ink}"
    typography: "{typography.nav}"
    rounded: "{rounded.square}"
    padding: 0px 4px
    height: 20px
  button-primary:
    textColor: "{colors.on-primary}"
    backgroundColor: "{colors.primary}"
    typography: "{typography.nav}"
    rounded: "{rounded.square}"
    padding: 0px 4px
    height: 20px
  button-primary-hover:
    textColor: "{colors.ink}"
    typography: "{typography.nav}"
    rounded: "{rounded.square}"
    padding: 0px 4px
    height: 20px
  button-secondary:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.canvas}"
    typography: "{typography.nav}"
    rounded: "{rounded.square}"
    padding: 6px 10px
    height: 34px
  search:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.field}"
    typography: "{typography.nav}"
    rounded: "{rounded.square}"
    padding: 6px 56px 6px 28px
    height: 34px
  shortcut:
    textColor: "{colors.text-secondary}"
    backgroundColor: "{colors.line}"
    typography: "{typography.key}"
    rounded: "{rounded.square}"
    padding: 2px 6px
    height: 19px
  index-tab:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.canvas}"
    typography: "{typography.tab}"
    rounded: "{rounded.square}"
    padding: 10px 16px
    height: 38px
  feature:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.surface}"
    typography: "{typography.body}"
    rounded: "{rounded.square}"
    padding: 0px
  rate-card:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.canvas}"
    typography: "{typography.body}"
    rounded: "{rounded.square}"
    padding: 0px
  rate-copy:
    textColor: "{colors.ink}"
    typography: "{typography.nav}"
    rounded: "{rounded.square}"
    padding: 8px
  rate-strip:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.rate}"
    typography: "{typography.rate}"
    rounded: "{rounded.square}"
    height: 37px
  table-heading:
    textColor: "{colors.text-secondary}"
    backgroundColor: "{colors.rate}"
    typography: "{typography.nav}"
    rounded: "{rounded.square}"
    padding: 8px
  table-price:
    textColor: "{colors.ink}"
    typography: "{typography.rate}"
    rounded: "{rounded.square}"
    padding: 8px
  hardware-head:
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    rounded: "{rounded.square}"
    padding: 8px
  criteria:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.surface}"
    typography: "{typography.nav}"
    rounded: "{rounded.square}"
    padding: 12px
---

## Overview

Treat Explore as a catalog. Introduce each collection with a small tab on the rule, then put a large output next to its description. Follow the featured item with a denser index. The home page opens with an oversized API headline and code. The model page gives input and output equal prominence before examples and pricing.

## Colors

### Catalog

Set `{colors.ink}` on `{colors.canvas}`. Use `{colors.surface}` behind the feature and `{colors.text-secondary}` for navigation, model attribution and billing units. Keep `{colors.accent}` for the featured link. The header action pairs `{colors.primary}` with `{colors.on-primary}`.

### Rates and rules

Use `{colors.line}` on model cards, `{colors.divider}` between image, copy and rate, and `{colors.rule}` on hardware rows. Tint the rate strip with `{colors.rate}`. Hover changes the outer stroke to `{colors.hover}`.

### Dark appearance

Put `{colors.dark-ink}` and `{colors.dark-muted}` over `{colors.dark-canvas}`. The feature shares the page tone. The search field drops to `{colors.dark-field}` and the rate strip rises to `{colors.dark-rate}`. Use `{colors.dark-line}`, `{colors.dark-divider}` and `{colors.dark-rule}` for the three border strengths. Retain the red feature link.

## Typography

RB Freigeist Neue sets the home headline at 72/72, weight 700. Explore and Pricing share `{typography.heading}` at 36/45, weight 600 with −0.9px tracking. Use Basier Square for 16/24 body copy, 14/20 navigation and 12/16 uppercase tabs. The lead model name is 30/36 regular. Use JetBrains Mono for the 10/15 shortcut and 14/20 rates.

## Layout

At 1440px, inset Explore by 64px. Divide the 1312px content into 774px and 506px columns with 32px between. The gallery below fits four 310px cards separated by 24px. The model detail uses two 632px panes. Pricing narrows the introduction to 672px and lets model cards occupy 1152px. End the page with a call to action, product links and service status.

## Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| Index | 1px ink border | Tab and lead item |
| Catalog | 1px gray border | Model rate card |
| Action | 4px solid outline | Extension of the header fill |

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.square}` | 0px | Tabs, cards, fields and actions |

Keep image corners flush against the frame. Join the tab to the horizontal divider by overlapping the stroke. Use the space inside the tab to separate the icon from its label.

## Components

### Navigation and search

A 40px announcement sits above the 72px header. Reserve 28px on the left and 56px on the right of the 34px search field. Set `{components.shortcut}` on gray and hide it on phones. The search outline changes from the model line to the hardware rule on hover. `{components.nav-link}` switches to ink on hover or press. The 20px `{components.button-primary}` extends its fill by 4px with an outline. On hover the fill clears and the outline contracts to 1px. Keep the transition immediate.

### Featured model

Put a 38px `{components.index-tab}` above the group. Split `{components.feature}` between artwork and a 24px copy inset. Stack the name, muted 20/28 attribution, 14px description with 22.75px leading and a 16/24 medium link. Set attribution at 18/28 on tablets and 16/24 on phones. Give the popular model cards a 16px gap. Their images occupy one third of the card on desktop and half at 768px and 390px.

### Pricing

Public model examples use a 16px gap. Each `{components.rate-card}` starts with 16:9 media. Give `{components.rate-copy}` 8px padding and pair a 16/24 semibold identifier with a regular 14/20 description. Put the amount and muted output unit on one line inside the 37px `{components.rate-strip}`. The entire card links to its model.

The hardware table uses a 37px header and 57px rows with 8px cell padding. Stack the bold device name over its identifier, then put a per-second amount over a muted hourly equivalent. Keep GPU count, CPU count and both memory columns aligned. On phones, move the identity and cost into `{components.hardware-head}` above two columns of specifications with 12px labels.

The video model detail has its own presentation. A 416px introduction sits beside two 424px panels separated by 16px. Use an 18px semibold resolution label, `{typography.detail-price}` at 24/32 and a 14/20 unit. Separate the criteria with a rule and 12px padding.

## Do's and Don'ts

- Do keep the billing unit attached to its value.
- Do place the strongest stroke around the featured item.
- Don't give every model the red link treatment.
- Don't replace usage rates with subscription tiers.

## Responsive Behavior

| Width | Explore | Pricing |
|---|---|---|
| 1440px | Two lead columns, 64px margins | Three model cards across and a hardware table |
| 768px | Full navigation, 24px margins, horizontal feature | Two 352px cards across |
| 390px | Menu, 342px feature with art above text | One card across, hardware specifications in pairs |

The menu replaces the header links at 767px. The lead model name steps down to 24/32 at tablet and phone widths. Keep the page heading at 36/45.

## Iteration Guide

1. Align the tab and lead border before placing the image.
2. Try a long model identifier and a fractional price. Let the description grow above the rate strip.
3. At phone width, verify the hardware name, both rates and all four specifications remain legible.
4. Check the separation between search, page and rate backgrounds in dark mode.

## Known Gaps

The public prices use output or compute units. There was no monthly or annual switch. The separate Playground requires sign-in on desktop and shows a mobile availability notice on phones. Authenticated generation, billing settings, negotiated rates and purchase flows are outside this guide.
