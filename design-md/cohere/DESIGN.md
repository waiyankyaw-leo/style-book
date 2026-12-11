---
version: "1"
name: Cohere
description: Cohere centers expansive headings above wide illustrations.
colors:
  primary: '#17171c'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#212121'
  text-secondary: '#525260'
  surface: '#f2f2f2'
  line: '#d9d9dd'
  primary-hover: '#000000'
  focus: '#4c6ee6'
  coral: '#ff7759'
  violet: '#7670c5'
  table: '#fafafa'
  warm: '#f0eee9'
  platform: '#062c22'
  north: '#0a0910'
  closing: '#355146'
  footer-label: '#93939f'
  footer-link: '#fafafa'
typography:
  heading:
    fontFamily: CohereText
    fontSize: 96px
    fontWeight: 400
    lineHeight: 96px
    letterSpacing: -1.92px
  heading-mobile:
    fontFamily: CohereText
    fontSize: 60px
    fontWeight: 400
    lineHeight: 60px
    letterSpacing: -1.2px
  body:
    fontFamily: Unica77 Cohere Web
    fontSize: 18px
    fontWeight: 400
    lineHeight: 25.2px
  body-mobile:
    fontFamily: Unica77 Cohere Web
    fontSize: 16px
    fontWeight: 400
    lineHeight: 22.4px
  nav:
    fontFamily: Unica77 Cohere Web
    fontSize: 14px
    fontWeight: 400
    lineHeight: 19.6px
  button:
    fontFamily: Unica77 Cohere Web
    fontSize: 18px
    fontWeight: 400
    lineHeight: 25.2px
  section:
    fontFamily: Unica77 Cohere Web
    fontSize: 60px
    fontWeight: 400
    lineHeight: 60px
    letterSpacing: -1.2px
  platform:
    fontFamily: Unica77 Cohere Web
    fontSize: 48px
    fontWeight: 400
    lineHeight: 57.6px
    letterSpacing: -0.48px
  caption:
    fontFamily: CohereMono
    fontSize: 14px
    fontWeight: 400
    lineHeight: 19.6px
    letterSpacing: 0.28px
  pricing:
    fontFamily: CohereText
    fontSize: 72px
    fontWeight: 400
    lineHeight: 72px
    letterSpacing: -1.44px
  pricing-mobile:
    fontFamily: CohereText
    fontSize: 40px
    fontWeight: 400
    lineHeight: 40px
    letterSpacing: -0.8px
  plan:
    fontFamily: Unica77 Cohere Web
    fontSize: 24px
    fontWeight: 400
    lineHeight: 31.2px
  plan-mobile:
    fontFamily: Unica77 Cohere Web
    fontSize: 20px
    fontWeight: 400
    lineHeight: 26px
  feature:
    fontFamily: Unica77 Cohere Web
    fontSize: 14px
    fontWeight: 400
    lineHeight: 19.6px
  rate-label:
    fontFamily: Unica77 Cohere Web
    fontSize: 14px
    fontWeight: 400
    lineHeight: 19.6px
  rate:
    fontFamily: Unica77 Cohere Web
    fontSize: 18px
    fontWeight: 400
    lineHeight: 25.2px
  column:
    fontFamily: Unica77 Cohere Web
    fontSize: 18px
    fontWeight: 700
    lineHeight: 25.2px
  rate-mobile:
    fontFamily: Unica77 Cohere Web
    fontSize: 16px
    fontWeight: 400
    lineHeight: 22.4px
  footer:
    fontFamily: Unica77 Cohere Web
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16.8px
  faq:
    fontFamily: Unica77 Cohere Web
    fontSize: 18px
    fontWeight: 400
    lineHeight: 25.2px
rounded:
  inner: 10px
  panel: 12px
  phone: 20px
  pill: 9999px
spacing:
  frame: 2px
  navigation: 6px
  icon: 8px
  cell: 12px
  mobile: 16px
  gap: 20px
  card: 24px
  edge: 40px
  plan: 48px
  section: 80px
components:
  nav-link:
    padding: 6px 12px
    height: 32px
    textColor: '{colors.primary-hover}'
    rounded: '{rounded.pill}'
    typography: '{typography.nav}'
  nav-link-hover:
    padding: 6px 12px
    height: 32px
    textColor: '{colors.primary-hover}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.pill}'
    typography: '{typography.nav}'
  button-primary:
    padding: 12px 24px
    height: 53px
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    typography: '{typography.button}'
  button-primary-hover:
    padding: 12px 24px
    height: 53px
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-hover}'
    rounded: '{rounded.pill}'
    typography: '{typography.button}'
  button-compact:
    padding: 0px 16px
    height: 36px
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    typography: '{typography.nav}'
  button-compact-hover:
    padding: 0px 16px
    height: 36px
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-hover}'
    rounded: '{rounded.pill}'
    typography: '{typography.nav}'
  button-outline:
    padding: 12px 16px
    height: 46px
    textColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    typography: '{typography.nav}'
  button-outline-hover:
    padding: 12px 16px
    height: 46px
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    typography: '{typography.nav}'
  button-reverse:
    padding: 12px 24px
    height: 53px
    textColor: '{colors.primary}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.pill}'
    typography: '{typography.button}'
  workplace:
    padding: 48px 24px
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.panel}'
    typography: '{typography.feature}'
  plan-inner:
    padding: 48px 24px
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.inner}'
    typography: '{typography.feature}'
  plan-mobile:
    padding: 28px 20px
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.inner}'
    typography: '{typography.feature}'
  model:
    padding: 48px 24px
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.panel}'
    typography: '{typography.feature}'
  rate-table:
    padding: 0px
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.panel}'
    typography: '{typography.rate}'
  rate-heading:
    padding: 0px
    textColor: '{colors.ink}'
    backgroundColor: '{colors.table}'
    typography: '{typography.column}'
  footer:
    padding: 80px 40px 48px
    textColor: '{colors.footer-link}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.nav}'
---

## Overview

Cohere centers expansive headings above wide illustrations. Its North product page opens on a dark canvas, while Pricing uses compact product cards and aligned model rates on light gray.

## Colors

### Editorial pages

Use `{colors.canvas}` with `{colors.ink}` for the home introduction. The warm `{colors.warm}` band holds product panels. `{colors.platform}` supports reversed text while `{colors.north}` is the darker opening specific to the North page. Use `{colors.closing}` for the closing invitation, followed by `{colors.footer-label}` and `{colors.footer-link}` on the dark directory.

### Pricing

Set white cards on `{colors.surface}` with quieter `{colors.text-secondary}` rate labels. The featured edge runs from `{colors.coral}` through `{colors.violet}` to `{colors.focus}`. Use `{colors.table}` behind column names and `{colors.line}` for fine dividers. Pair `{colors.primary}` with `{colors.on-primary}` for the main action.

## Typography

CohereText sets the home title at 96px with equal leading and two percent negative tracking. Pricing opens at 72px. Unica77 Cohere Web carries 18px body copy, 24px card titles and compact 14px descriptions. Keep amounts regular and the hourly table headings bold.

## Layout

A 48px announcement precedes a 60px desktop navigation row. At 1440px center the headline within 1128px and its paragraph within 655px. Leave 80px before a 1360px by 560px image. Follow with a customer strip, a split feature and wide product panels. The North page begins with a dark introduction and a centered 899px by 506px video frame.

Close the home page with a green invitation. The dark `{components.footer}` uses 80px top padding, 40px sides and 48px below the directory.

## Elevation & Depth

Use surface changes for large regions. The first workplace card has a 2px vertical gradient around a white inner panel. The hourly table uses a 1px rule and a lightly tinted header.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.inner}` | 10px | Inner |
| `{rounded.panel}` | 12px | Panel |
| `{rounded.phone}` | 20px | Phone |
| `{rounded.pill}` | 9999px | Pill |

## Components

### Navigation and actions

Use 32px `{components.nav-link}` items with 12px side padding. Hover adds `{colors.surface}` over 200ms. Pair these with the 36px `{components.button-compact}`. The pricing introduction uses a 53px `{components.button-primary}` with 24px horizontal insets. Hover turns its background black over 300ms. Focus adds a pale edge and a blue 2px ring. The 46px `{components.button-outline}` reverses to dark with white lettering on hover and takes a blue 2px edge on focus.

### Workplace and model pricing

Center four product categories above a 900px grid. The workplace view pairs two 440px cards with a 20px gap. Give `{components.plan-inner}` and `{components.workplace}` 48px vertical padding and 24px horizontal padding. Follow the title and description with a custom quote note and an outlined action. Feature text starts 24px after the leading check.

On desktop the generative models view shows four 325px `{components.model}` cards with 20px gaps. Align the rate blocks across the row. The first card separates free key access from the model download. The last quotes a starting hourly rate per instance. A 14px `{typography.rate-label}` precedes the 18px `{typography.rate}`. Keep input and output units adjacent to each amount and separate the feature list with a rule.

### Hourly rates

The 1360px `{components.rate-table}` compares hardware, encryption and two hourly rates in four equal columns. Set the `{components.rate-heading}` labels in bold 18px type. A reduced price sits beside the struck standard amount. Follow with reservation notes and a two-column question section.

## Do's and Don'ts

- Keep the price and its unit on the same line when space permits.
- Use the gradient on the selected edge sparingly.
- Avoid substituting a fixed fee for a custom quote.

## Responsive Behavior

| Width | Home title | Workplace cards |
|---|---|---|
| 1440px | 96px | Two at 440px |
| 768px | 60px | Two at 358px |
| 390px | 60px | One at 358px |

Desktop links start at 1024px. On phones the opening image becomes square. Pricing uses a 40px heading, a single category selector and 28px by 20px inner padding. The 780px hourly grid scrolls horizontally within the 358px phone viewport inset. Keep all four column headings visible above their values and use 16px type at phone and tablet widths.

## Iteration Guide

Try two long model names and a wrapped rate unit. Check that the header and values retain their column alignment on a small screen.

## Known Gaps

Coverage includes the home page, North, workplace and generative pricing views and the public Model Vault table. The dark North opening is page specific. Device preference did not establish another home palette. Commitment terms were text, with no billing-period toggle observed. Private quotes, account tools and purchases remain outside this guide.
