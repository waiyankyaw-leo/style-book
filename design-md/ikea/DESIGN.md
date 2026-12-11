---
version: "1"
name: IKEA
description: IKEA pairs square photography with compact product names, large prices and round shopping controls.
colors:
  primary: "#111111"  # Main account action
  on-primary: "#ffffff"  # Button lettering
  canvas: "#ffffff"  # Product grid
  ink: "#111111"  # Product names
  text-secondary: "#484848"  # Body text
  line: "#dfdfdf"  # Save button and filter edges
  surface: "#f5f5f5"  # Product search and footer
  primary-hover: "#333333"  # Account hover
  press: "#000000"  # Account press
  cart: "#0058a3"  # Add to bag
  member: "#007cc1"  # Member prices
  popular: "#e00751"  # Bestseller label
  new: "#ca5008"  # New item label
  chat: "#ffdb00"  # Service chat
  check: "#929292"  # Compare box
typography:
  heading:
    fontFamily: Noto IKEA
    fontSize: 40px
    fontWeight: 700
    lineHeight: 50px
    letterSpacing: -1.39286px
  heading-mobile:
    fontFamily: Noto IKEA
    fontSize: 24px
    fontWeight: 700
    lineHeight: 30px
    letterSpacing: -0.535714px
  section:
    fontFamily: Noto IKEA
    fontSize: 28px
    fontWeight: 700
    lineHeight: 35px
    letterSpacing: -0.75px
  campaign:
    fontFamily: Noto IKEA
    fontSize: 24px
    fontWeight: 700
    lineHeight: 30px
    letterSpacing: -0.535714px
  nav:
    fontFamily: Noto IKEA
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21.994px
  body:
    fontFamily: Noto IKEA
    fontSize: 12px
    fontWeight: 700
    lineHeight: 15px
    letterSpacing: 0.107143px
  button:
    fontFamily: Noto IKEA
    fontSize: 12px
    fontWeight: 700
    lineHeight: 15px
    letterSpacing: 0.107143px
  search:
    fontFamily: Noto IKEA
    fontSize: 16px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: -0.0535714px
  category:
    fontFamily: Noto IKEA
    fontSize: 14px
    fontWeight: 700
    lineHeight: 21px
  product:
    fontFamily: Noto IKEA
    fontSize: 14px
    fontWeight: 700
    lineHeight: 17.5px
  detail:
    fontFamily: Noto IKEA
    fontSize: 14px
    fontWeight: 400
    lineHeight: 17.5px
  price:
    fontFamily: Noto IKEA
    fontSize: 28px
    fontWeight: 700
    lineHeight: 28px
  currency:
    fontFamily: Noto IKEA
    fontSize: 14px
    fontWeight: 700
    lineHeight: 18.2px
  caption:
    fontFamily: Noto IKEA
    fontSize: 12px
    fontWeight: 400
    lineHeight: 15px
    letterSpacing: 0.0535714px
  tag:
    fontFamily: Noto IKEA
    fontSize: 12px
    fontWeight: 700
    lineHeight: 15.84px
  help-title:
    fontFamily: Noto IKEA
    fontSize: 28px
    fontWeight: 700
    lineHeight: 40.6px
    letterSpacing: -0.1176px
  footer-title:
    fontFamily: Noto IKEA
    fontSize: 16px
    fontWeight: 700
    lineHeight: 25.136px
rounded:
  pill: 64px
  option: 4px
  square: 0px
spacing:
  label: 4px
  compact: 8px
  grid: 12px
  option: 16px
  product: 20px
  action: 24px
  tablet: 32px
  desktop: 48px
  footer: 64px
components:
  button-primary:
    textColor: "{colors.on-primary}"
    backgroundColor: "{colors.primary}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 0px 24px
    height: 40px
  button-primary-hover:
    textColor: "{colors.on-primary}"
    backgroundColor: "{colors.primary-hover}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 0px 24px
    height: 40px
  button-primary-press:
    textColor: "{colors.on-primary}"
    backgroundColor: "{colors.press}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 0px 24px
    height: 40px
  nav-link:
    textColor: "{colors.text-secondary}"
    typography: "{typography.nav}"
    rounded: "{rounded.square}"
    padding: 12px 16px
    height: 46px
  nav-link-hover:
    textColor: "{colors.ink}"
    typography: "{typography.nav}"
    rounded: "{rounded.square}"
    padding: 12px 16px
    height: 46px
  search:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.surface}"
    typography: "{typography.search}"
    rounded: "{rounded.pill}"
    padding: 0px 12px 0px 0px
    height: 48px
  category:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.surface}"
    typography: "{typography.category}"
    rounded: "{rounded.pill}"
    padding: 12px
    height: 48px
  category-mobile:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.surface}"
    typography: "{typography.category}"
    rounded: "{rounded.pill}"
    padding: 8px
    height: 48px
  filter:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.surface}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 0px 24px
    height: 40px
  filter-current:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.surface}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 0px 24px
    height: 40px
  compare:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.option}"
    padding: 0px
    height: 18px
    width: 18px
  badge:
    textColor: "{colors.on-primary}"
    backgroundColor: "{colors.popular}"
    typography: "{typography.tag}"
    rounded: "{rounded.square}"
    padding: 4px 6px
  product:
    textColor: "{colors.ink}"
    typography: "{typography.product}"
    rounded: "{rounded.square}"
    padding: 0px 20px 40px
  cart:
    textColor: "{colors.canvas}"
    backgroundColor: "{colors.cart}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 0px 8px
    height: 40px
    width: 40px
  save:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.pill}"
    padding: 0px
    height: 42px
    width: 42px
  service-search:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.surface}"
    typography: "{typography.body}"
    rounded: "{rounded.square}"
    padding: 0px 0px 0px 48px
    height: 50px
  help-chat:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.chat}"
    padding: 16px
    height: 42px
    width: 41px
  member-label:
    textColor: "{colors.member}"
    typography: "{typography.product}"
    padding: 0px
  arrival:
    textColor: "{colors.canvas}"
    backgroundColor: "{colors.new}"
    typography: "{typography.button}"
    rounded: "{rounded.square}"
    padding: 4px 6px
---

## Overview

The US storefront layers a dark utility strip, a white shopping header and a horizontal category list above a square-edged campaign mosaic. The sofa catalog gives filters a separate column. Customer service reuses the heading scale above a much wider help search.

## Colors

### Shopping

Use `{colors.canvas}` for the grid, `{colors.ink}` for product names, `{colors.text-secondary}` for navigation and descriptions, and `{colors.line}` for product separators. Use `{colors.surface}` behind search, filters and the footer. The compare box takes a stronger `{colors.check}` edge.

### Actions and offers

Pair `{colors.primary}` with `{colors.on-primary}`. The account fill shifts through `{colors.primary-hover}` to `{colors.press}`. Reserve `{colors.cart}` for adding an item and `{colors.member}` for member prices. Distinguish `{colors.popular}` bestseller labels from `{colors.new}` arrival labels. The service chat control uses `{colors.chat}`.

## Typography

The Latin lettering comes from Noto IKEA. The stack starts with a currency face for the Saudi riyal. Noto Sans and system fonts follow the regional families. Keep `{typography.heading}` at 40/50px with tight tracking. Use `{typography.section}` at 28/35px and `{typography.body}` at 14px with nearly 22px leading. Set the bold `{typography.product}` and regular `{typography.detail}` on matching 17.5px lines. Raise the 14px `{typography.currency}` beside the 28px `{typography.price}`.

## Layout

Leave 48px page edges at 1440px. A 48px utility strip sits above the 90px shopping row and an 80px category rail. The campaign uses a 666px lead image and two 327px columns with 12px gutters. On the sofa page, the results start at x = 336px. Four 264px cells fit into 1056px. Each cell gives its square product image 224px.

## Elevation & Depth

Keep catalog images flush with the grid. A 1px divider separates products. A white save circle has a visible outline while the blue shopping circle uses its fill. The selected filter uses a 2px dark stroke. Keyboard focus adds a 4px white buffer and a 2px black outline outside it.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.pill}` | 64px | Account and shopping buttons |
| `{rounded.option}` | 4px | Color choices and checkboxes |
| `{rounded.square}` | 0px | Product photography and promotion labels |

The service chat launcher uses a 100% radius, rounding its yellow background into a compact oval.

## Components

### Header

Use 12px vertical and 16px horizontal padding for `{components.nav-link}`. Underline `{components.nav-link-hover}` and switch to the darkest text. The 48px `{components.search}` leaves 48px inside for the search icon. A `{components.category}` capsule holds a 40px picture and a bold label with a 12px gap.

### Filters and goods

Use `{components.filter-current}` and `{components.filter}` at equal heights. Align the 18px `{components.compare}` box above the product image. Keep `{components.badge}` square with 4px vertical and 6px horizontal padding. In the `{components.product}` cell, use 20px side insets and 40px bottom padding. Pair a 40px `{components.cart}` with a 42px `{components.save}` on the home rail.

### Service and membership

The support page uses a 776px heading column and a 1342px wide `{components.service-search}` input at 1440px. The `{components.help-chat}` control floats near the bottom right. Start the pale footer with 64px top padding and place membership beside the link directory. Give `{components.button-primary}` 24px side insets. On hover its inner span takes `{components.button-primary-hover}`. On press it takes `{components.button-primary-press}` and scales to 97%. Transform and opacity use 250ms with cubic-bezier(0.4, 0, 0.4, 1).

## Do's and Don'ts

- Keep the product name, description and price on separate lines.
- Reserve the solid blue circle for adding an item.
- Avoid rounding product images to match filter pills.

## Responsive Behavior

| Viewport | Side inset | Search width | First campaign |
|---|---|---|---|
| 1440px | 48px | 341px | 666 × 777px |
| 768px | 32px | 382px | 704 × 704px |
| 390px | 20px | 350px | 350 × 350px |

At 1200px the product links remain. At 1199px they move into a menu. Tablet search shares a row with account controls. On phones the 40px utility navigation sits above a separate search row. Use `{components.category-mobile}` with 8px gaps. The sofa heading becomes 24/30px. Filters form a horizontal rail and the first product puts text beside the image.

## Iteration Guide

Try a three-line material description and a four-digit price. Check the raised currency symbol and keep room for the bag action on both sides of the menu breakpoint.

## Known Gaps

This entry covers US retail pages. Inventory selection, open department drawers, basket flow, chat conversations and member accounts are outside it. The home header and product controls retained their colors under a dark device preference. No separate theme switch appeared.
