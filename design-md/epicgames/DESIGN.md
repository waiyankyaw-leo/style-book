---
version: '1'
name: Epic Games Store
description: Epic Games Store pairs a dark catalog with bright white actions. Game covers lead each row, with blue discount
  pills beside the prices.
colors:
  primary: '#ffffff'
  primary-hover: '#a6a6a6'
  on-primary: '#000000f2'
  canvas: '#101014'
  surface: '#202024'
  search: '#404044'
  ink: '#fffffff2'
  text-secondary: '#ffffffa6'
  filter-fill: '#ffffff0d'
  chip: '#ffffff26'
  discount: '#33bfff'
  on-discount: '#0a2633'
typography:
  heading:
    fontFamily: Inter Tight
    fontSize: 32px
    fontWeight: 900
    lineHeight: 40px
  product:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 700
    lineHeight: 19.2px
    letterSpacing: -0.08px
  body:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 26.4px
    letterSpacing: 0.16px
  campaign:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: 0.16px
  nav:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 23.1px
    letterSpacing: 0.28px
  field:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 19.6px
    letterSpacing: 0.28px
  button:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 500
    lineHeight: 19.6px
    letterSpacing: 0.28px
  search:
    fontFamily: Arial
    fontSize: 13.3333px
    fontWeight: 400
    lineHeight: 18.6666px
  caption:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: 400
    lineHeight: 15.6px
    letterSpacing: 0.36px
  discount:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: 500
    lineHeight: 15.6px
    letterSpacing: 0.36px
  eyebrow:
    fontFamily: Inter
    fontSize: 12px
    fontWeight: 700
    lineHeight: 12px
    letterSpacing: 1.2px
rounded:
  sm: 6px
  md: 8px
  lg: 10px
  card: 12px
  cover: 16px
  pill: 9999px
spacing:
  xs: 2px
  sm: 8px
  md: 12px
  lg: 16px
  xl: 20px
  xxl: 32px
components:
  store-bar:
    typography: '{typography.nav}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    height: 100px
    padding: 5px 0px
  nav-link:
    typography: '{typography.nav}'
    textColor: '{colors.text-secondary}'
  nav-link-hover:
    typography: '{typography.nav}'
    textColor: '{colors.ink}'
  nav-current:
    typography: '{typography.nav}'
    textColor: '{colors.ink}'
  nav-mobile:
    typography: '{typography.field}'
    textColor: '{colors.ink}'
  store-search:
    typography: '{typography.search}'
    textColor: '{colors.primary}'
    backgroundColor: '{colors.search}'
    rounded: '{rounded.pill}'
    height: 40px
    padding: 0px 13.6px 0px 39.95px
    width: 230px
  button-primary:
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.md}'
    height: 40px
    padding: 0px 16px
  button-primary-hover:
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-hover}'
    rounded: '{rounded.md}'
    height: 40px
    padding: 0px 16px
  button-campaign:
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.lg}'
    height: 48px
    padding: 0px 20px
  campaign-label:
    typography: '{typography.eyebrow}'
    textColor: '{colors.ink}'
  campaign-copy:
    typography: '{typography.campaign}'
    textColor: '{colors.ink}'
    width: 360px
  promo-copy:
    typography: '{typography.body}'
    textColor: '{colors.text-secondary}'
  trial-label:
    typography: '{typography.caption}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.chip}'
  discount-pill:
    typography: '{typography.discount}'
    textColor: '{colors.on-discount}'
    backgroundColor: '{colors.discount}'
    rounded: '{rounded.pill}'
    height: 20px
    padding: 0px 8px
  price:
    typography: '{typography.button}'
    textColor: '{colors.ink}'
  old-price:
    typography: '{typography.button}'
    textColor: '{colors.text-secondary}'
  section-heading:
    typography: '{typography.heading}'
    textColor: '{colors.ink}'
  genre-card:
    typography: '{typography.body}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.card}'
    height: 242px
    padding: 32px 0px 20px
    width: 270px
  genre-card-mobile:
    typography: '{typography.body}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.card}'
    height: 161px
    padding: 16px 0px
    width: 162px
  product-type:
    typography: '{typography.caption}'
    textColor: '{colors.text-secondary}'
  product-title:
    typography: '{typography.product}'
    textColor: '{colors.ink}'
  filter-heading:
    typography: '{typography.product}'
    textColor: '{colors.ink}'
  filter-keyword:
    typography: '{typography.field}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.filter-fill}'
    rounded: '{rounded.pill}'
    height: 40px
    padding: 0px 40px 0px 44px
    width: 206px
  filter-row:
    typography: '{typography.body}'
    textColor: '{colors.ink}'
    height: 50px
    padding: 12px
    width: 206px
  filter-mobile:
    typography: '{typography.button}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.chip}'
    rounded: '{rounded.sm}'
    height: 32px
    padding: 0px 12px
---

## Overview

Discover leads with an offer and Browse leads with categories. Both place high-contrast actions on a dark canvas. The boldest type identifies a collection, while a smaller bold line identifies each game.

## Colors

### Surfaces and labels

- **Primary** (`{colors.primary}`): Regular and campaign actions, plus search text.
- **Primary Hover** (`{colors.primary-hover}`): Regular action on hover.
- **On Primary** (`{colors.on-primary}`): Text on white actions.
- **Canvas** (`{colors.canvas}`): Store navigation and page background.
- **Surface** (`{colors.surface}`): Genre cards.
- **Search** (`{colors.search}`): Store search field.
- **Ink** (`{colors.ink}`): Titles, current prices and active links.
- **Text Secondary** (`{colors.text-secondary}`): Metadata, previous prices and inactive links.
- **Filter Fill** (`{colors.filter-fill}`): Keyword field in the filters.
- **Chip** (`{colors.chip}`): Trial label and mobile filter button.
- **Discount** (`{colors.discount}`): Discount capsule.
- **On Discount** (`{colors.on-discount}`): Text inside the discount capsule.

The translucent whites depend on the background. Keep their alpha values when placing them over different surfaces.

## Typography

### Font Family

Inter carries the store labels. Inter Tight appears in the category heading. The store search field uses Arial, while the keyword field uses Inter.

### Hierarchy

| Role | Family | Size | Weight | Leading | Tracking |
|---|---|---|---|---|---|
| heading | Inter Tight | 32px | 900 | 40px | normal |
| product | Inter | 16px | 700 | 19.2px | -0.08px |
| body | Inter | 16px | 400 | 26.4px | 0.16px |
| campaign | Inter | 16px | 400 | 24px | 0.16px |
| nav | Inter | 14px | 400 | 23.1px | 0.28px |
| field | Inter | 14px | 400 | 19.6px | 0.28px |
| button | Inter | 14px | 500 | 19.6px | 0.28px |
| search | Arial | 13.3333px | 400 | 18.6666px | normal |
| caption | Inter | 12px | 400 | 15.6px | 0.36px |
| discount | Inter | 12px | 500 | 15.6px | 0.36px |
| eyebrow | Inter | 12px | 700 | 12px | 1.2px |

## Layout

At 1905px of usable desktop width the store occupies the center 75% (1428.75px). A 72px global header sits above the 100px store navigation. The catalog fits five covers per row with {spacing.lg} gaps beside the filter rail. Each cover measures 221.75 × 295.66px. Leave {spacing.xl} before the product type.

The campaign copy spans 360px. Genre cards use {spacing.xxl} above the art and {spacing.xl} below it on desktop. Their labels have {spacing.lg} horizontal padding.

## Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| Page | Dark canvas | Store navigation and grid |
| Panel | Lighter gray | Genre groups |
| Overlay | Translucent white | Trial label and compact filter |

## Shapes

| Token | Value | Use |
|---|---|---|
| {rounded.sm} | 6px | Phone filter |
| {rounded.md} | 8px | Standard action |
| {rounded.lg} | 10px | Campaign action |
| {rounded.card} | 12px | Genre cards and lower cover corners |
| {rounded.cover} | 16px | Upper cover corners |
| {rounded.pill} | 9999px | Search and discounts |

## Components

### Navigation and search

The desktop link wraps a {typography.nav} label with 10px padding. Hover changes the label from {colors.text-secondary} to {colors.ink} over 0.2s. The current link keeps the brighter color. Neither state adds an underline or a background. The desktop search pill is 230 × 40px. The filter keyword field has the same height but reserves more space at both ends.

### Offers

An uppercase {typography.eyebrow} introduces the campaign. Keep an 8px gap between content inside the white actions. The regular action changes to {colors.primary-hover} on hover. The larger campaign action uses a 48px height and 20px side padding.

### Products and filters

Clip the art to a 3:4 rectangle with different upper and lower corners. Lead with the product type and follow with the title. The 20px discount pill uses {spacing.xs} between its contents. Keep previous and current prices at the same weight. A 206px desktop keyword field and 50px accordion rows sit under the filter heading.

## Do's and Don'ts

- Keep the current price brighter than the previous price.
- Preserve the tighter tracking on product titles.
- Avoid adding a second active indicator to the store links.

## Responsive Behavior

### Breakpoints

| View | Width | Layout |
|---|---|---|
| Desktop | 1920px | Five columns, 16px gaps, filter rail and full store links |
| Phone | 390px | Two columns, 8px gap, 16px outer margins and compact filter |

At 375px usable width each cover is 167.5 × 223.33px. The store bar becomes 80px tall and shows the current section. The genre heading stays at 32px. Genre tiles contract to 162 × 161px and the filter button measures 108 × 32px.

## Iteration Guide

Check the cover ratio and label spacing at both widths. Compare the two search fields separately. Test the link and regular action hover states against their resting colors.

## Known Gaps

The two widths describe observed layouts. Exact transition widths, other color schemes, campaign action hover, signed-in screens and checkout remain outside this guide.
