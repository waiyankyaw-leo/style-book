---
version: "1"
name: Postman
description: Cream type and a bright orange word sit above a glowing terminal. The same orange picks out prices and actions
  on white plan cards.
colors:
  canvas: '#0e0704'
  ink: '#fff0de'
  primary: '#e0531f'
  surface: '#100218'
  line: '#2a2018'
  accent: '#ff6c37'
  navigation: '#8a8178'
  paper: '#ffffff'
  body: '#212121'
  caption: '#6b6b6b'
  rule: '#e6e6e6'
  outline: '#cfcfcf'
  inactive: '#707070'
  selected: '#2b2b2b'
  saving: '#027f31'
  plum: '#290021'
  chrome: '#f9f9f9'
  divider: '#ededed'
  send: '#2e9a5d'
  success: '#247e4c'
  mint: '#eefff5'
  string: '#d75653'
  violet: '#b387f5'
  blue: '#198cf7'
  pink: '#f37ffe'
  green: '#1da32b'
  text-secondary: '#cdbfad'
  on-primary: '#ffffff'
  nav-hover: '#ffffff'
  action-hover: '#ff6c37'
typography:
  heading:
    fontFamily: gtStandard
    fontWeight: 500
    fontSize: 63.36px
    lineHeight: 64.6272px
    letterSpacing: -1.2672px
  tablet:
    fontFamily: gtStandard
    fontWeight: 500
    fontSize: 36px
    lineHeight: 36.72px
    letterSpacing: -0.72px
  phone:
    fontFamily: gtStandard
    fontWeight: 500
    fontSize: 58px
    lineHeight: 59.16px
    letterSpacing: -1.16px
  body:
    fontFamily: inter
    fontWeight: 400
    fontSize: 19px
    lineHeight: 30.4px
    letterSpacing: -0.16px
  narrow:
    fontFamily: inter
    fontWeight: 400
    fontSize: 17px
    lineHeight: 27.2px
    letterSpacing: -0.16px
  nav:
    fontFamily: inter
    fontWeight: 600
    fontSize: 14px
    lineHeight: 16.1px
  button:
    fontFamily: inter
    fontWeight: 600
    fontSize: 14px
    lineHeight: 24.5px
    letterSpacing: -0.16px
  agent:
    fontFamily: inter
    fontWeight: 600
    fontSize: 16px
    lineHeight: 19.2px
    letterSpacing: -0.16px
  download:
    fontFamily: system-ui
    fontWeight: 600
    fontSize: 16px
    lineHeight: 24px
    letterSpacing: -0.16px
  note:
    fontFamily: inter
    fontWeight: 400
    fontSize: 12px
    lineHeight: 16.8px
    letterSpacing: -0.16px
  pricing:
    fontFamily: gtStandard
    fontWeight: 700
    fontSize: 55px
    lineHeight: 49.5px
    letterSpacing: 0.6px
  intro:
    fontFamily: inter
    fontWeight: 400
    fontSize: 22px
    lineHeight: 32px
    letterSpacing: -0.36px
  interval:
    fontFamily: system-ui
    fontWeight: 500
    fontSize: 13px
    lineHeight: 14.95px
    letterSpacing: -0.16px
  chosen:
    fontFamily: system-ui
    fontWeight: 600
    fontSize: 13px
    lineHeight: 14.95px
    letterSpacing: -0.16px
  savings:
    fontFamily: system-ui
    fontWeight: 600
    fontSize: 11px
    lineHeight: 12.65px
    letterSpacing: -0.16px
  plan:
    fontFamily: gtStandard
    fontWeight: 600
    fontSize: 28px
    lineHeight: 32.0001px
    letterSpacing: 0.64px
  compact:
    fontFamily: gtStandard
    fontWeight: 600
    fontSize: 24px
    lineHeight: 36px
    letterSpacing: 0.64px
  description:
    fontFamily: inter
    fontWeight: 400
    fontSize: 14px
    lineHeight: 22px
    letterSpacing: -0.16px
  billing:
    fontFamily: inter
    fontWeight: 400
    fontSize: 11px
    lineHeight: 17.2857px
    letterSpacing: -0.16px
  purchase:
    fontFamily: inter
    fontWeight: 600
    fontSize: 12px
    lineHeight: 24.5px
    letterSpacing: -0.16px
  feature:
    fontFamily: system-ui
    fontWeight: 400
    fontSize: 14px
    lineHeight: 21px
    letterSpacing: -0.16px
  product:
    fontFamily: gtStandard
    fontWeight: 700
    fontSize: 55px
    lineHeight: 49.5px
    letterSpacing: -0.25px
  subtitle:
    fontFamily: inter
    fontWeight: 400
    fontSize: 22px
    lineHeight: 35.75px
    letterSpacing: -0.36px
  start:
    fontFamily: inter
    fontWeight: 600
    fontSize: 16px
    lineHeight: 24.5px
    letterSpacing: -0.16px
  method:
    fontFamily: ProductSlice Inter
    fontWeight: 600
    fontSize: 9px
    lineHeight: 18px
    letterSpacing: 0.2px
  request:
    fontFamily: ProductSlice IBMPlexMono
    fontWeight: 400
    fontSize: 11px
    lineHeight: 18px
    letterSpacing: -0.16px
  submit:
    fontFamily: ProductSlice Inter
    fontWeight: 600
    fontSize: 12px
    lineHeight: 18px
    letterSpacing: -0.16px
  pricing-phone:
    fontFamily: gtStandard
    fontWeight: 700
    fontSize: 55px
    lineHeight: 55px
    letterSpacing: 0.6px
  product-phone:
    fontFamily: gtStandard
    fontWeight: 700
    fontSize: 36px
    lineHeight: 36px
    letterSpacing: -0.25px
rounded:
  small: 5px
  pill: 9999px
  panel: 15px
  field: 6px
  status: 4px
spacing:
  switch: 5px
  toolbar: 8px
  price: 10px
  helper: 12px
  gutter: 16px
  card: 20px
  hero: 24px
  columns: 40px
  media: 60px
  page: 80px
  opening: 120px
components:
  header:
    backgroundColor: '{colors.canvas}'
    height: 54px
    padding: 8px 16px
  nav-link:
    typography: '{typography.nav}'
    textColor: '{colors.navigation}'
    padding: 0px 15px
  nav-link-hover:
    typography: '{typography.nav}'
    textColor: '{colors.nav-hover}'
    padding: 0px 15px
  button-primary:
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.small}'
    height: 32.5px
    padding: 4px 12px
  button-primary-hover:
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.action-hover}'
    rounded: '{rounded.small}'
    height: 32.5px
    padding: 4px 12px
  login:
    typography: '{typography.button}'
    textColor: '{colors.text-secondary}'
    rounded: '{rounded.small}'
    height: 34.5px
    padding: 4px 12px
  headline:
    typography: '{typography.heading}'
    textColor: '{colors.ink}'
  lead:
    typography: '{typography.body}'
    textColor: '{colors.text-secondary}'
  agent:
    typography: '{typography.agent}'
    textColor: '{colors.ink}'
    rounded: '{rounded.pill}'
    height: 50px
    padding: 6px 18px 6px 8px
  download:
    typography: '{typography.download}'
    textColor: '{colors.on-primary}'
    rounded: '{rounded.pill}'
    height: 50px
    padding: 10px 22px
  pricing-title:
    typography: '{typography.pricing}'
    textColor: '{colors.body}'
  switch:
    rounded: '{rounded.panel}'
    padding: 5px
  month:
    typography: '{typography.interval}'
    textColor: '{colors.inactive}'
    rounded: '{rounded.panel}'
    padding: 15px 40px
  year:
    typography: '{typography.chosen}'
    textColor: '{colors.selected}'
    rounded: '{rounded.panel}'
    padding: 15px 40px
  plan-card:
    textColor: '{colors.body}'
    backgroundColor: '{colors.paper}'
    rounded: '{rounded.panel}'
    padding: 10px 20px
  plan-title:
    typography: '{typography.plan}'
    textColor: '{colors.body}'
  amount:
    typography: '{typography.plan}'
    textColor: '{colors.primary}'
  period:
    typography: '{typography.billing}'
    textColor: '{colors.caption}'
  plan-action:
    typography: '{typography.purchase}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.small}'
    padding: 8px 16px
    height: 40.5px
  free-action:
    typography: '{typography.purchase}'
    textColor: '{colors.body}'
    rounded: '{rounded.small}'
    padding: 8px 16px
    height: 42.5px
  product-title:
    typography: '{typography.product}'
    textColor: '{colors.paper}'
  product-action:
    typography: '{typography.start}'
    textColor: '{colors.paper}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.small}'
    padding: 8px 16px
    height: 42px
  docs:
    typography: '{typography.start}'
    textColor: '{colors.paper}'
    rounded: '{rounded.small}'
    padding: 8px 16px
    height: 42px
  address:
    typography: '{typography.request}'
    textColor: '{colors.body}'
    backgroundColor: '{colors.paper}'
    rounded: '{rounded.field}'
  send:
    typography: '{typography.submit}'
    textColor: '{colors.paper}'
    backgroundColor: '{colors.send}'
    rounded: '{rounded.field}'
    padding: 0px 14px
  status:
    typography: '{typography.request}'
    textColor: '{colors.success}'
    backgroundColor: '{colors.mint}'
    rounded: '{rounded.status}'
    padding: 0px 8px
---

## Overview

Postman uses a dark, left-aligned introduction for the platform and a centered, light comparison for pricing. A warm orange connects the changing word in the headline, the edge of the demonstration and the prices. The API Client page puts a white request editor on a deep plum field.

## Colors

### Home and navigation

Use `{colors.canvas}` behind the navigation, `{colors.line}` for its lower edge and `{colors.surface}` at the base of the hero. Set the headline in `{colors.ink}` and the introduction in `{colors.text-secondary}`. The subdued `{colors.navigation}` becomes `{colors.nav-hover}` on hover. Sign-up pairs `{colors.primary}` with `{colors.on-primary}` and changes to `{colors.action-hover}`.

### Demonstration

The frame picks up `{colors.accent}`. A soft band moves from orange through `{colors.pink}` and `{colors.blue}` to `{colors.green}`. The frame casts a `{colors.violet}` shadow.

### Plans

Pair `{colors.paper}` with `{colors.body}` and `{colors.caption}`. Use `{colors.rule}` between groups and the stronger `{colors.outline}` around the free action. The billing switch pairs `{colors.inactive}` with `{colors.selected}`. Keep the savings note in `{colors.saving}`.

### Request editor

The background starts at `{colors.plum}` and reaches orange below the editor. Use `{colors.chrome}` behind tools and `{colors.divider}` around the address. The submit action uses `{colors.send}`. The response uses `{colors.success}` on `{colors.mint}`. Reserve `{colors.string}` for quoted code.

## Typography

GT Standard (CSS family gtStandard) carries the large headings. The homepage uses weight 500, line height 1.02 and tracking of −0.02em. The pricing title uses 700 with 0.6px tracking. The API Client title has the same desktop size and weight with −0.25px tracking. Both use a tight 49.5px line at 55px.

Inter handles the 19px introduction, 14px account controls and 12px captions. The platform download and billing switch use system-ui. Inside the product example, ProductSlice Inter is paired with ProductSlice IBMPlexMono for addresses, code and response values. Keep 11px billing details below each amount. Plan names and amounts share 28px type with 0.64px tracking.

## Layout

The 54px home bar runs edge to edge with 8px by 16px padding and a 1px bottom rule. At 1440px the opening starts at x=120 and y=154. Keep the copy near 624px wide and leave 24px before the supporting paragraph. The action groups start at x=120 and x=900 on a common baseline. Each has a short explanation below it. Leave 60px before the 1223px wide, 16:9 demonstration.

Pricing uses an 1184px row with 40px gaps. Center the heading and interval control. Leave 40px between the control and cards. The API Client page gives its editor 80px outer gutters at desktop.

## Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| Plan | 0 2px 8px rgba(0,0,0,.2) | Separate the white surface from white paper. |
| Selected interval | 0 .5px 2px rgba(0,0,0,.06) | Raise the brighter part of the switch. |
| Demonstration | 0 4px 24px #b387f5 | Diffuse violet behind the orange edge. |

The home artwork layers fine dots and large concentric curves over a warm horizon. Keep the strongest light behind the demonstration, clear of the first line of copy.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.status}` | 4px | Compact response status |
| `{rounded.small}` | 5px | Account, plan and product buttons |
| `{rounded.field}` | 6px | Address and send action |
| `{rounded.panel}` | 15px | Plan, switch and media frame |
| `{rounded.pill}` | 9999px | Paired home actions |

## Components

### Account and home actions

Keep the 14px navigation label semibold with 15px horizontal padding. The account actions use 4px by 12px padding. The transparent sign-in control adds a 1px warm outline. The main home action is 50px high with an 8px leading inset, space for overlapping marks and 18px at the end. Its companion uses 22px on both sides and a 1px cream border at 40% opacity. Hover makes that border opaque and adds a 10% cream fill over 300ms.

### Plan comparison

The interval track uses 5px of padding, a translucent white 1px edge and a warm gray gradient. Each option has 15px by 40px padding. The selected label uses weight 600 and the other 500. Switching to monthly moves the pale highlight to the left, exchanges the weights and changes the amounts and billing descriptions. Keep the annual savings note with the annual label.

Each white card has a 1px rule, 10px vertical padding and 20px horizontal padding. Separate the description and the centered price with a thin rule. Keep the quote prompt in the same space as a numerical rate. The free action uses a gray tint with a 1px border. Paid actions use solid orange. The annual team plan pairs the primary action with a marketplace purchase option. In the monthly view the primary action uses the full row. Reserve 32px before the feature text for a small orange star. Set the list at 14px on 21px lines.

### API Client

Two 200px by 42px actions share a row with a 16px gap above the editor. Use a pale top bar and sidebar, then a white work area. Separate the request method from the address. Pair the address with a green submit action. Use small status text on mint for the response.

### Interaction states

On the light pricing page, the unselected monthly option changes from `#707070` to `#303030` on hover. It keeps that color while pressed. Dragging off the option and releasing restores the lighter label without switching the interval. Keyboard focus adds a 1px automatic outline in `#101010` with zero offset. Selecting monthly changes the label to `#2b2b2b` at weight 600. Selecting annual again restores the monthly label to weight 500.

At 360px the menu button measures 30px square. The open menu places account actions below the links. Escape closes the menu and restores the three-line icon.

## Do's and Don'ts

### Do

- Preserve a clear reading area above the brightest artwork.
- Keep each price, unit and billing interval together when the column narrows.
- Keep orange for account and plan actions and green for sending a request.

### Don't

- Avoid the dark homepage palette on the comparison cards.
- Avoid applying the pill radius to the compact account controls.

## Responsive Behavior

### Breakpoints

| Viewport | Home | Pricing and product |
|---|---|---|
| 1440px | 63.36px title, two action groups across 1200px. | Four 266px cards. The product title is 55px. |
| 768px | 36px title, 17px copy, stacked actions and 80px text gutters. | Two 344px cards with a 40px gap. Pricing aligns left. |
| 390px | 58px title on 59.16px lines, 20px text gutters and full-width media. | One 375px card per row. Plan headings drop to 24px, the pricing title stays at 55px and the product title drops to 36px. |

The compact header retains its 54px height. At phone width allow both interval labels to wrap and the track to grow.

### Layout changes

- At 1149px and 1150px the header switches from the compact menu to the full navigation. The pricing grid has its own threshold. At 1139px and 1140px it changes from two columns to four.
- At 1024px and 1025px the home actions change from stacked to side by side. The title grows from 45.056px at 1024px to 56.32px at 1280px.
- At 767px and 768px pricing changes from one column to two. At 639px and 640px the homepage text inset grows from 20px to 80px.
- At 575px and 576px the plan title changes from 24px to 28px. At 560px and 561px the home headline steps down from 58px to 36px and the first action label grows from 15px to 16px.

## Iteration Guide

1. Set the display width using the longest rotating word, then check the line break at all three sizes.
2. Align the rates and actions across the wide row. Let individual cards follow their content on phones.
3. Test the two billing states with both per-user and flat rates. Check the outline and solid buttons against their own surfaces.

## Known Gaps

- The dark home and light pricing surfaces persisted with a dark device preference. Timing for the changing headline remains unconfirmed.
- The editor is a public product demonstration. Authenticated workspaces, actual request delivery and checkout are outside this guide. Local font availability can change wrapping.
