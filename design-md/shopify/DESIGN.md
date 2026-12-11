---
version: "1"
name: Shopify
description: Shopify places large, light lettering over campaign media and follows it with dark product demonstrations.
colors:
  primary: "#ffffff"  # Filled actions
  on-primary: "#000000"  # Filled action label
  canvas: "#02090a"  # Home page foundation
  ink: "#ffffff"  # Titles and navigation
  text-secondary: "#9dabad"  # Feature descriptions
  line: "#1e2c31"  # Product frame
  surface: "#061a1c"  # Product demonstrations
  hover: "#d4d4d8"  # Hovered action
  pressed: "#a1a1aa"  # Pressed action
  focus: "#751be9"  # Keyboard outline
  value: "#36f4a4"  # Metric labels
  growth: "#041e18"  # Results section
  plan: "#141a1a"  # Pricing cards
  audience: "#95bf47"  # Plan audience
  store: "#050917"  # Online store opening
  feature: "#1e212c"  # Store feature tiles
  footer: "#000000"  # Closing directory
  footer-link: "#a1a1aa"  # Directory links
  polaris-ink: '#101010'
  polaris-focus: '#5083f0'
  polaris-error: '#eb0014'
  polaris-message: '#ce1f18'
  polaris-field-hover: '#f7f7f7'
  polaris-secondary: '#ebebeb'
  polaris-secondary-hover: '#dddddd'
typography:
  menu-mobile:
    fontFamily: Shopify-Inter
    fontSize: 24px
    fontWeight: 330
    lineHeight: 32px
  heading:
    fontFamily: Shopify-Inter
    fontSize: 96px
    fontWeight: 300
    lineHeight: 103.68px
    letterSpacing: -1.92px
  heading-mobile:
    fontFamily: Shopify-Inter
    fontSize: 56px
    fontWeight: 330
    lineHeight: 60.48px
    letterSpacing: -1.12px
  lead:
    fontFamily: Shopify-Inter
    fontSize: 24px
    fontWeight: 400
    lineHeight: 31.2px
    letterSpacing: -0.48px
  lead-mobile:
    fontFamily: Shopify-Inter
    fontSize: 18px
    fontWeight: 420
    lineHeight: 23.4px
    letterSpacing: -0.36px
  section:
    fontFamily: Shopify-Inter
    fontSize: 56px
    fontWeight: 330
    lineHeight: 60.48px
    letterSpacing: -1.68px
  section-mobile:
    fontFamily: Shopify-Inter
    fontSize: 36px
    fontWeight: 330
    lineHeight: 36px
    letterSpacing: -0.72px
  body:
    fontFamily: Shopify-Inter
    fontSize: 18px
    fontWeight: 400
    lineHeight: 25.2px
  button:
    fontFamily: Shopify-Inter
    fontSize: 16px
    fontWeight: 550
    lineHeight: 24px
  button-large:
    fontFamily: Shopify-Inter
    fontSize: 18px
    fontWeight: 550
    lineHeight: 28px
  nav:
    fontFamily: Shopify-Inter
    fontSize: 16px
    fontWeight: 420
    lineHeight: 24px
  metric:
    fontFamily: ui-monospace
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16px
  plan:
    fontFamily: Shopify-Inter
    fontSize: 20px
    fontWeight: 450
    lineHeight: 26px
  audience:
    fontFamily: Shopify-Inter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  store:
    fontFamily: Shopify-Inter
    fontSize: 28px
    fontWeight: 360
    lineHeight: 33.6px
    letterSpacing: -0.28px
  footer-title:
    fontFamily: Shopify-Inter
    fontSize: 20px
    fontWeight: 450
    lineHeight: 20px
  footer:
    fontFamily: Shopify-Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  polaris-label:
    fontFamily: ShopifyInter
    fontSize: 13px
    fontWeight: 500
    lineHeight: 20px
    letterSpacing: -0.13px
  polaris-field:
    fontFamily: ShopifyInter
    fontSize: 13px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: -0.13px
  polaris-button:
    fontFamily: ShopifyInter
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
    letterSpacing: -0.12px
  polaris-message:
    fontFamily: ShopifyInter
    fontSize: 12px
    fontWeight: 400
    lineHeight: 18px
    letterSpacing: -0.06px
rounded:
  product: 12px
  feature: 16px
  plan: 24px
  pill: 9999px
  polaris-check: 4px
  polaris-checked: 5px
spacing:
  copy: 8px
  icon: 12px
  edge: 16px
  control: 20px
  card: 24px
  columns: 32px
  section: 64px
  footer: 80px
  margin: 90px
components:
  menu-row:
    textColor: '{colors.ink}'
    typography: '{typography.menu-mobile}'
    padding: 16px 0px
    height: 64px
  nav-link:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    padding: 0px
    height: 72px
  nav-link-hover:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    padding: 0px
    height: 72px
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 8px 20px
    height: 44px
  button-primary-hover:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.hover}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 8px 20px
    height: 44px
  button-primary-active:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.pressed}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 8px 20px
    height: 44px
  button-large:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button-large}'
    rounded: '{rounded.pill}'
    padding: 12px 24px
    height: 56px
  button-outline:
    textColor: '{colors.ink}'
    typography: '{typography.button-large}'
    rounded: '{rounded.pill}'
    padding: 12px 24px
    height: 56px
  product:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.body}'
    rounded: '{rounded.product}'
    padding: 24px 32px 32px
  plan:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.plan}'
    typography: '{typography.plan}'
    rounded: '{rounded.plan}'
    padding: 24px 24px 32px
  plan-action:
    textColor: '{colors.ink}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 8px 20px
    height: 44px
  store-feature:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.feature}'
    typography: '{typography.store}'
    rounded: '{rounded.product}'
    padding: 32px
  footer-link:
    textColor: '{colors.footer-link}'
    typography: '{typography.footer}'
    padding: 0px
  polaris-field:
    backgroundColor: '{colors.primary}'
    height: 30px
    padding: 0px 12px
    textColor: '{colors.polaris-ink}'
    typography: '{typography.polaris-field}'
    rounded: '{rounded.product}'
  polaris-field-hover:
    backgroundColor: '{colors.polaris-field-hover}'
    height: 30px
    padding: 0px 12px
    textColor: '{colors.polaris-ink}'
    typography: '{typography.polaris-field}'
    rounded: '{rounded.product}'
  polaris-field-focus:
    backgroundColor: '{colors.primary}'
    height: 30px
    padding: 0px 12px
    textColor: '{colors.polaris-ink}'
    typography: '{typography.polaris-field}'
    rounded: '{rounded.product}'
  polaris-field-error:
    backgroundColor: '{colors.primary}'
    height: 30px
    padding: 0px 12px
    textColor: '{colors.polaris-ink}'
    typography: '{typography.polaris-field}'
    rounded: '{rounded.product}'
  polaris-primary:
    backgroundColor: '{colors.polaris-ink}'
    height: 28px
    padding: 6px 12px
    textColor: '{colors.primary}'
    typography: '{typography.polaris-button}'
    rounded: '{rounded.pill}'
  polaris-secondary:
    backgroundColor: '{colors.polaris-secondary}'
    height: 28px
    padding: 6px 12px
    textColor: '{colors.polaris-ink}'
    typography: '{typography.polaris-button}'
    rounded: '{rounded.pill}'
  polaris-secondary-hover:
    backgroundColor: '{colors.polaris-secondary-hover}'
    height: 28px
    padding: 6px 12px
    textColor: '{colors.polaris-ink}'
    typography: '{typography.polaris-button}'
    rounded: '{rounded.pill}'
  polaris-check:
    backgroundColor: '{colors.primary}'
    height: 14px
    padding: 0px
    rounded: '{rounded.polaris-check}'
    width: 14px
  polaris-checked:
    backgroundColor: '{colors.polaris-ink}'
    height: 16px
    padding: 0px
    rounded: '{rounded.polaris-checked}'
    width: 16px
---

## Overview

The home page gives a short sales pitch over moving imagery. Its next section starts a much longer sequence of product examples. Pricing moves the choices up front, while the online store page gives a full row to each group of capabilities.

## Colors

Start with `{colors.canvas}` and white `{colors.ink}`. Use `{colors.surface}` behind checkout examples and `{colors.text-secondary}` for the detail beneath their headings. A later band uses `{colors.growth}` with `{colors.value}` for small labels. Pricing uses the quieter `{colors.audience}` on `{colors.plan}`.

On the store page pair `{colors.feature}` with `{colors.store}`. Finish the home page on `{colors.footer}` with `{colors.footer-link}` for the directory.

The Polaris app examples use `{colors.polaris-ink}` on white. The neutral button changes from `{colors.polaris-secondary}` to `{colors.polaris-secondary-hover}`. Field hover uses `{colors.polaris-field-hover}`. The focus ring uses `{colors.polaris-focus}`, the error ring uses `{colors.polaris-error}` and its message uses `{colors.polaris-message}`.

## Typography

Shopify-Inter gives the 96px `{typography.heading}` a weight of 300 and tracking of −1.92px. Its 103.68px line accommodates two stacked phrases. Set `{typography.lead}` at 24px on 31.2px. The 56px `{typography.section}` tightens tracking to −1.68px.

Use `{typography.body}` at 18px on 25.2px. Reserve the monospaced `{typography.metric}` for short uppercase labels over much larger figures.

The Polaris examples use ShopifyInter. Labels and field values share a 13px size and 20px line height. Labels use weight 500 and values use 400. Buttons use 12px on a 16px line, and an error message uses 12px on an 18px line.

## Layout

At 1440px a 1260px column leaves 90px on either side. The 72px header shares the opening media. Space its desktop navigation items 32px apart. Align the title, 420px description and large white pill to the left edge. Allow the media to extend beyond that column.

Leave a 64px row gap in the early product sections. A wide feature uses a 16px radius. Later results sit on a separate green band. Give the final black directory 80px above and below and align its outer columns with the opening.

## Elevation & Depth

Use a 1px `{colors.line}` border on `{components.product}`. The broad feature behind it shifts from deep teal toward green. Pricing separates cards from the page with a lighter flat fill. Keep the white action free of a resting shadow.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.product}` | 12px | Product examples and store features |
| `{rounded.feature}` | 16px | Wide feature panel |
| `{rounded.plan}` | 24px | Pricing card |
| `{rounded.pill}` | 9999px | Actions |
| `{rounded.polaris-check}` | 4px | Empty Polaris checkbox |
| `{rounded.polaris-checked}` | 5px | Selected Polaris checkbox |

## Components

### Header and actions

Keep `{components.nav-link}` as tall as the header. The pricing link keeps white text and a transparent background on hover. Its opacity transition is 300ms. The compact `{components.button-primary}` is 44px high with 20px at each side. The fill changes to `{colors.hover}` and then `{colors.pressed}` in 150ms. A 3px violet focus outline sits 2px outside the compact pill.

The opening `{components.button-large}` uses an 18px label on a 28px line with 24px horizontal padding. Match its height with `{components.button-outline}` and a 2px white stroke.

### Product and store panels

Inset the checkout scene 24px above and 32px elsewhere. A white purchase card inside uses an 8px radius and 16px padding. The online store uses a 404px `{components.store-feature}` with 32px padding, a 24px gap and a 28px title.

### Pricing

The first desktop `{components.plan}` is 316px wide. Give it 24px above and at the sides, then 32px below. Set a short audience line under the name. Place a 44px `{components.plan-action}` across the available 268px.

### Desktop Products menu

At 1440px, hovering over Products opens a full-width panel directly below the 72px header. Leave 40px above the first group and 90px at each side. A 915px group of product links sits 40px from a 305px feature column. Use 12px uppercase group headings and 40px link rows with 14px text on 20px lines.

### Phone menu

Inside the phone menu, use a 64px `{components.menu-row}` with 24px type and 16px above and below. Leave 16px along the page edges. Stack the account actions in a lower band.

At 390px, selecting Products replaces the main choices with a single column. Place Back 16px from the left and 24px below the header. The product links span 358px and grow to 44px tall, with 16px text on 24px lines.

### Polaris app forms

These public App Home examples show how compact controls fit together in an embedded app. A `{typography.polaris-label}` sits above a 30px tall `{components.polaris-field}` with 12px horizontal padding. Its white surface turns pale gray on hover. The focused field uses a 1px blue ring with a translucent outer edge. A field with an error uses a red ring and a separate `{typography.polaris-message}` below it. These edges come from shadows.

The 28px `{components.polaris-primary}` and `{components.polaris-secondary}` use 6px vertical and 12px horizontal padding. The secondary button paints its fill on a separate layer. A checkbox reserves 16px across. The empty square occupies 14px and the checked square occupies 16px. Leave 8px before the text.

## Do's and Don'ts

- Keep the brightest fill for a single action within a group.
- Leave a clear area behind the opening copy when changing media.
- Avoid carrying metric typography into feature descriptions.

## Responsive Behavior

| Width | Home margins | Heading | Action | Header |
|---|---|---|---|---|
| 1440px | 90px | 96px | 160 × 56px | Expanded |
| 768px | 30px | 56px | 141 × 44px | Compact |
| 390px | 16px | 56px | 358 × 44px | Compact |

The full navigation appears at 1200px. Its row stays 72px tall. On phones both opening actions fill the column on separate lines. The first pricing card is 332px wide with part of the next one visible. Store features instead fill the 358px column. The home footer uses 32px side insets.

## Iteration Guide

Try a long second line in the opening, then a phone width. Keep the action below the description, check its outline against the media and make sure a neighboring plan is still visible in the pricing row.

## Known Gaps

The page sections keep their dark palette under both device preferences. The theme links describe shop templates. This guide covers public marketing pages and the Polaris App Home component examples. It excludes the signed-in merchant dashboard, live checkout, plan purchase, account states or the timing of campaign videos.
