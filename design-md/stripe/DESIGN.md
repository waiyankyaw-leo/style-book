---
version: "1"
name: Stripe
description: Stripe’s UAE marketing pages pair light, closely set headings with violet actions and ruled product grids.
colors:
  primary: '#533afd'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#061b31'
  text-secondary: '#50617a'
  line: '#e5edf5'
  surface: '#f8fafd'
  continuation: '#64748d'
  primary-hover: '#4032c8'
  secondary: '#ffffffa6'
  secondary-line: '#b9b9f9'
  secondary-hover: '#2e2b8c'
  focus: '#5451fbbf'
  order: '#5d0252'
  detail: '#fed5e9'
  field: '#d4dee9'
  label: '#3c4f69'
  pay: '#a51d85'
  menu: '#e8e9ff'
  demo-ink: '#1a1a1ae6'
  demo-label: '#1a1a1ab3'
  demo-placeholder: '#1a1a1a99'
  demo-edge: '#e0e0e0'
  demo-focus: '#3297d3'
  demo-ring: '#3297d3e6'
  demo-action: '#0073e6'
typography:
  heading:
    fontFamily: sohne-var
    fontSize: 48px
    fontWeight: 300
    lineHeight: 55.2px
    letterSpacing: -0.96px
  heading-tablet:
    fontFamily: sohne-var
    fontSize: 40px
    fontWeight: 300
    lineHeight: 46px
    letterSpacing: -0.8px
  heading-mobile:
    fontFamily: sohne-var
    fontSize: 34px
    fontWeight: 300
    lineHeight: 35.02px
    letterSpacing: -0.34px
  section:
    fontFamily: sohne-var
    fontSize: 32px
    fontWeight: 300
    lineHeight: 35.2px
    letterSpacing: -0.64px
  card-title:
    fontFamily: sohne-var
    fontSize: 22px
    fontWeight: 300
    lineHeight: 24.2px
    letterSpacing: -0.22px
  body:
    fontFamily: sohne-var
    fontSize: 18px
    fontWeight: 300
    lineHeight: 25.2px
  nav:
    fontFamily: sohne-var
    fontSize: 14px
    fontWeight: 400
    lineHeight: 14px
  button:
    fontFamily: sohne-var
    fontSize: 16px
    fontWeight: 400
    lineHeight: 16px
  footer:
    fontFamily: sohne-var
    fontSize: 16px
    fontWeight: 300
    lineHeight: 20px
  price:
    fontFamily: sohne-var
    fontSize: 16px
    fontWeight: 400
    lineHeight: 19.2px
  pricing:
    fontFamily: sohne-var
    fontSize: 36px
    fontWeight: 300
    lineHeight: 37.8px
    letterSpacing: -0.72px
  checkout:
    fontFamily: sohne-var
    fontSize: 32px
    fontWeight: 300
    lineHeight: 35.2px
    letterSpacing: -0.64px
  checkout-copy:
    fontFamily: sohne-var
    fontSize: 20px
    fontWeight: 300
    lineHeight: 28px
    letterSpacing: -0.2px
  amount:
    fontFamily: sohne-var
    fontSize: 24px
    fontWeight: 400
    lineHeight: 28.8px
    letterSpacing: -0.24px
  detail:
    fontFamily: sohne-var
    fontSize: 12px
    fontWeight: 300
    lineHeight: 16.8px
  field:
    fontFamily: sohne-var
    fontSize: 14px
    fontWeight: 300
    lineHeight: 14px
  label:
    fontFamily: sohne-var
    fontSize: 12px
    fontWeight: 300
    lineHeight: 16.8px
  pay:
    fontFamily: sohne-var
    fontSize: 12px
    fontWeight: 400
    lineHeight: 12px
  demo-heading:
    fontFamily: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica Neue, Ubuntu, sans-serif
    fontSize: 16px
    fontWeight: 500
    lineHeight: 20.8px
  demo-label:
    fontFamily: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica Neue, Ubuntu, sans-serif
    fontSize: 13px
    fontWeight: 500
    lineHeight: 16.9px
  demo-field:
    fontFamily: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica Neue, Ubuntu, sans-serif
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  demo-pay:
    fontFamily: -apple-system, BlinkMacSystemFont, Segoe UI, Roboto, Helvetica Neue, Ubuntu, sans-serif
    fontSize: 16px
    fontWeight: 500
    lineHeight: 55px
rounded:
  control: 4px
  panel: 6px
spacing:
  chevron: 4px
  action: 8px
  field: 12px
  edge: 16px
  menu: 20px
  card: 24px
  hero: 36px
  order: 72px
  demo-card-inset: 16px
  demo-number-end: 72px
components:
  nav-link:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    rounded: '{rounded.control}'
    padding: 12px 0px
    height: 40px
  nav-link-hover:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    rounded: '{rounded.control}'
    padding: 12px 0px
    height: 40px
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 15.5px 24px 16.5px
    height: 48px
  button-primary-hover:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-hover}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 15.5px 24px 16.5px
    height: 48px
  button-secondary:
    textColor: '{colors.primary}'
    backgroundColor: '{colors.secondary}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 14.5px 24px 15.5px
    height: 48px
  button-secondary-hover:
    textColor: '{colors.secondary-hover}'
    backgroundColor: '{colors.secondary}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 14.5px 24px 15.5px
    height: 48px
  button-compact:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.nav}'
    rounded: '{rounded.control}'
    padding: 11.5px 20px 12.5px
    height: 40px
  button-mobile:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 13.5px 24px 14.5px
    height: 44px
  price-row:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.panel}'
    padding: 0px
  price-cell:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.price}'
    padding: 24px
  order-summary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.order}'
    padding: 72px 80px 72px 78px
  email-field:
    textColor: '{colors.ink}'
    typography: '{typography.field}'
    rounded: '{rounded.control}'
    padding: 0px 12px
    height: 38px
  payment:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.pay}'
    typography: '{typography.pay}'
    rounded: '{rounded.control}'
    padding: 0px
    height: 36px
  footer-link:
    textColor: '{colors.text-secondary}'
    typography: '{typography.footer}'
    padding: 0px
  demo-email:
    textColor: '{colors.demo-ink}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.demo-field}'
    padding: 8px 12px
    height: 44px
    rounded: '{rounded.panel}'
  demo-number:
    textColor: '{colors.demo-ink}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.demo-field}'
    padding: 8px 72px 8px 12px
    height: 44px
  demo-expiry:
    textColor: '{colors.demo-ink}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.demo-field}'
    padding: 8px 12px
    height: 44px
  demo-security:
    textColor: '{colors.demo-ink}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.demo-field}'
    padding: 8px 28px 8px 12px
    height: 44px
  demo-pay:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.demo-action}'
    typography: '{typography.demo-pay}'
    padding: 0px
    height: 55px
    rounded: '{rounded.panel}'
---

## Overview

Stripe’s UAE marketing pages pair light, closely set headings with violet actions and ruled product grids. The home page introduces services, Pricing aligns fees beside explanations and Checkout puts a working-size payment example beneath a short introduction. The separate public Checkout demo shows how the embedded form groups fields and marks keyboard focus.

## Colors

### Marketing pages

Use `{colors.ink}` for the opening phrase. A second phrase in `{colors.continuation}` shares its baseline in the product introduction. Set supporting paragraphs in `{colors.text-secondary}` over `{colors.canvas}`. Separate rows with `{colors.line}` and give fee cells `{colors.surface}`.

### Actions

Pair `{colors.primary}` with `{colors.on-primary}`. Use `{colors.secondary}` and `{colors.secondary-line}` for the alternate hero action. Keep `{colors.menu}` for the compact navigation trigger.

### Checkout marketing illustration

Set `{colors.detail}` on `{colors.order}` in the merchant pane. Return to white for the payment pane with `{colors.label}` above `{colors.field}` borders and a separate `{colors.pay}` action.

### Embedded Checkout demo

On white, use `{colors.demo-ink}` for headings and field text, `{colors.demo-label}` for labels and `{colors.demo-placeholder}` for hints. The resting edge is `{colors.demo-edge}`. Focus combines `{colors.demo-focus}` and `{colors.demo-ring}`. The demo pairs a `{colors.demo-action}` button with white lettering.

## Typography

The sohne-var face uses weight 300 for long runs of text. The desktop home heading and section title both tighten by two percent of the type size. Labels and totals increase to 400. On Pricing the two inner spans carry the 36px text.

| Role | Size | Weight | Line height | Tracking |
|---|---|---|---|---|
| `{typography.heading}` | 48px | 300 | 55.2px | -0.96px |
| `{typography.heading-tablet}` | 40px | 300 | 46px | -0.8px |
| `{typography.heading-mobile}` | 34px | 300 | 35.02px | -0.34px |
| `{typography.section}` | 32px | 300 | 35.2px | -0.64px |
| `{typography.card-title}` | 22px | 300 | 24.2px | -0.22px |
| `{typography.body}` | 18px | 300 | 25.2px | normal |
| `{typography.nav}` | 14px | 400 | 14px | normal |
| `{typography.button}` | 16px | 400 | 16px | normal |
| `{typography.footer}` | 16px | 300 | 20px | normal |
| `{typography.price}` | 16px | 400 | 19.2px | normal |
| `{typography.pricing}` | 36px | 300 | 37.8px | -0.72px |
| `{typography.checkout}` | 32px | 300 | 35.2px | -0.64px |
| `{typography.checkout-copy}` | 20px | 300 | 28px | -0.2px |
| `{typography.amount}` | 24px | 400 | 28.8px | -0.24px |
| `{typography.detail}` | 12px | 300 | 16.8px | normal |
| `{typography.field}` | 14px | 300 | 14px | normal |
| `{typography.label}` | 12px | 300 | 16.8px | normal |
| `{typography.pay}` | 12px | 400 | 12px | normal |
| `{typography.demo-heading}` | 16px | 500 | 20.8px | normal |
| `{typography.demo-label}` | 13px | 500 | 16.9px | normal |
| `{typography.demo-field}` | 16px | 400 | 24px | normal |
| `{typography.demo-pay}` | 16px | 500 | 55px | normal |

The embedded demo uses a system font stack. Set its section headings and payment label at weight 500 and its field contents at 400.

## Layout

At 1440px the header includes a 64px navigation row inside 76px. A 1266px frame starts at x = 87px. The headline begins at x = 208px, well inside the grid. Leave 40px after its last line before the action pair. The customer strip occupies the next 73px.

Start the solutions heading at x = 104px. The first wide feature measures 816px across with its heading inset by 24px. Later sections switch to a centered 56px statistic heading and paired text columns. End on a tinted directory with dashed guides, a newsletter field and a region selector.

## Elevation & Depth

Use thin rules for the page grid. A small cardholder panel inside the product illustration uses two blue shadows, one at 2px down with 8px blur and another at 5px down with 14px blur. Keep the fee rows flat.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.control}` | 4px | Actions, email fields and the compact menu |
| `{rounded.panel}` | 6px | Fee rows and framed product examples |

## Components

### Navigation and actions

The `{components.nav-link}` trigger has a 4px chevron gap. The text and transparent background stay the same on hover. Keep the separate `{components.button-compact}` in the header. The hero uses `{components.button-primary}` with an 8px icon gap and `{components.button-secondary}` alongside it. Hover or press deepens the fill to `{colors.primary-hover}`. The alternate changes to `{colors.secondary-hover}` with the same deep violet border. Use a 300ms transition with cubic-bezier(0.25, 1, 0.5, 1) for the actions. Focus adds a 3px `{colors.focus}` outline offset by 1px.

### Pricing

The 1232px `{components.price-row}` has a 1px border and a 16px illustration strip. Place the title 24px inside the remaining content, with 8px before the explanation. The 395px `{components.price-cell}` has 24px padding on every side.

### Checkout marketing illustration and footer

Center the 32px heading above a 20px introduction. Inside the example, `{components.order-summary}` and the payment pane share a 72px top inset. The 354px `{components.email-field}` is 38px tall. The three payment choices repeat that height above a total and a 36px `{components.payment}`. In the footer, set a 16px group title above lighter `{components.footer-link}` rows.

### Public Checkout demo

The embedded one-time payment form starts its shipping section with a 16px heading. Leave about 6px between the 13px label and the 44px `{components.demo-email}`. The field has a white fill, 6px corners, 8px vertical padding and 12px side padding. The name field begins a joined address group with rounding only at the top. The country selector reserves 32px at the right.

Use shadows to draw the field boundary. At rest, apply a 1px gray spread followed by two black shadows, one 2px down with 4px blur at 7 percent opacity and one 1px down with 1.5px blur at 5 percent. On email, shipping name and card number focus, replace the stack with a solid 1px blue spread, a black shadow 1px down with 1px blur at 7 percent, then a 3px blue spread at 90 percent. The field stays the same size. Transition shadow and color over 80ms with ease-in.

Inset the card group by 16px on each side. Give `{components.demo-number}` a 72px right inset and round only its top corners. Split the next row evenly between `{components.demo-expiry}` and `{components.demo-security}`. Keep their inner corners square and round the two outer bottom corners by 6px. Use the full form width for the 55px `{components.demo-pay}` action.

## Do's and Don'ts

- Keep fees and billing units together when columns stack.
- Preserve the difference between the marketing action and the merchant’s payment color.
- Avoid using the colored hero layers as paragraph colors.

## Responsive Behavior

| Width | Header | Home heading | Main action | Footer tracks |
|---|---|---|---|---|
| 1440px | 76px | 48px | 48px high | 12 |
| 768px | 66px | 40px | 48px high | 8 |
| 390px | 66px | 34px | 44px high | 4 |

The menu replaces desktop links below 940px. At 390px use 16px edges. The long second phrase drops away. Stack the two 358px actions with 8px between them. Pricing and Checkout introductions both reduce to 26px. The newsletter moves to one column.

The public demo embeds the checkout in a narrower frame. At 1440px and 768px the frame measured 958px and 730px respectively. Both held a 378px email field and a 346px card group. At 390px the frame measured 371px, with a 337px email field and a 305px card group. The two bottom card fields stayed side by side.

## Iteration Guide

Test a multi-line fee and a long product name in the same row. Stack the fee first, then check the phone action and its outline against the 16px page edge.

## Known Gaps

Marketing coverage includes the UAE home, Pricing and Checkout pages. The plum payment pane is an illustration. The separate public demo covers empty fields, focus on email, shipping name and card number, and the resting payment action in the default embedded checkout. Validation, payment submission, alternative payment methods, signed-in dashboards, expanded phone menu content and the moving marketing color blend are outside this guide. The home page kept its light palette under both device preferences.
