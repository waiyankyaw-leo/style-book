---
version: "1"
name: Runway
description: Runway presents creative tools in wide film frames. Its product overview centers the invitation over a scene, while pricing aligns credits and actions across subscription and API options.
colors:
  primary: '#262626'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#0c0c0c'
  text-secondary: '#404040'
  line: '#666e7a66'
  surface: '#eef1f5'
  secondary: '#1a1a1a'
  primary-hover: '#000000'
  secondary-hover: '#e7eaf0'
  media-action: '#f7f7f7'
  label: '#666e7a'
  muted: '#818a9d'
  former: '#7c7c7c'
  accent: '#2c22fa'
  announcement: '#2b22fa'
  tint: '#271df51a'
  switch-off: '#e4e5e6'
typography:
  heading:
    fontFamily: abcNormal
    fontSize: 56px
    fontWeight: 400
    lineHeight: 61.6px
    letterSpacing: -0.84px
  heading-tablet:
    fontFamily: abcNormal
    fontSize: 43.2001px
    fontWeight: 400
    lineHeight: 47.5201px
    letterSpacing: -0.648001px
  heading-phone:
    fontFamily: abcNormal
    fontSize: 36px
    fontWeight: 400
    lineHeight: 39.6px
    letterSpacing: -0.54px
  body:
    fontFamily: abcNormal
    fontSize: 16px
    fontWeight: 400
    lineHeight: 25.6px
  button:
    fontFamily: abcNormal
    fontSize: 14px
    fontWeight: 600
    lineHeight: 20px
  nav:
    fontFamily: abcNormal
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  media-action:
    fontFamily: abcNormal
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
  platform:
    fontFamily: abcNormal
    fontSize: 24px
    fontWeight: 500
    lineHeight: 27.6px
    letterSpacing: -0.18px
  description:
    fontFamily: abcNormal
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21.7px
  product:
    fontFamily: abcNormal
    fontSize: 79.999px
    fontWeight: 400
    lineHeight: 83.999px
    letterSpacing: -1.59998px
  product-tablet:
    fontFamily: abcNormal
    fontSize: 59.5192px
    fontWeight: 400
    lineHeight: 62.4951px
    letterSpacing: -1.19038px
  product-phone:
    fontFamily: abcNormal
    fontSize: 48px
    fontWeight: 400
    lineHeight: 50.4px
    letterSpacing: -0.96px
  pricing:
    fontFamily: abcNormal
    fontSize: 56px
    fontWeight: 400
    lineHeight: 53.76px
    letterSpacing: -2.5px
  pricing-tablet:
    fontFamily: abcNormal
    fontSize: 36px
    fontWeight: 400
    lineHeight: 34.56px
    letterSpacing: -1.6px
  pricing-phone:
    fontFamily: abcNormal
    fontSize: 36px
    fontWeight: 400
    lineHeight: 34.56px
    letterSpacing: -1.6px
  segment:
    fontFamily: abcNormal
    fontSize: 15.0003px
    fontWeight: 500
    lineHeight: 18.0004px
    letterSpacing: -0.0375008px
  badge:
    fontFamily: abcNormal
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
    letterSpacing: -0.0375008px
  plan:
    fontFamily: abcNormal
    fontSize: 29.9994px
    fontWeight: 400
    lineHeight: 35.9992px
    letterSpacing: -0.299994px
  plan-phone:
    fontFamily: abcNormal
    fontSize: 24px
    fontWeight: 400
    lineHeight: 28.8px
    letterSpacing: -0.24px
  billing:
    fontFamily: abcNormal
    fontSize: 14px
    fontWeight: 600
    lineHeight: 19.6px
  summary:
    fontFamily: abcNormal
    fontSize: 14px
    fontWeight: 400
    lineHeight: 19.6px
  team-price:
    fontFamily: abcNormal
    fontSize: 44px
    fontWeight: 400
    lineHeight: 48.4px
    letterSpacing: -0.44px
  team-price-tablet:
    fontFamily: abcNormal
    fontSize: 36.3199px
    fontWeight: 400
    lineHeight: 39.9519px
    letterSpacing: -0.363199px
  team-price-phone:
    fontFamily: abcNormal
    fontSize: 32px
    fontWeight: 400
    lineHeight: 35.2px
    letterSpacing: -0.32px
  price:
    fontFamily: abcNormal
    fontSize: 45px
    fontWeight: 400
    lineHeight: 40.5px
  former:
    fontFamily: abcNormal
    fontSize: 24px
    fontWeight: 400
    lineHeight: 24px
  unit:
    fontFamily: abcNormal
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  credits:
    fontFamily: abcNormal
    fontSize: 20px
    fontWeight: 600
    lineHeight: 28px
  plan-action:
    fontFamily: abcNormal
    fontSize: 14px
    fontWeight: 600
    lineHeight: 13.3px
    letterSpacing: -0.14px
  plan-action-phone:
    fontFamily: abcNormal
    fontSize: 16px
    fontWeight: 600
    lineHeight: 15.2px
    letterSpacing: -0.16px
  feature:
    fontFamily: abcNormal
    fontSize: 13px
    fontWeight: 400
    lineHeight: 16.9px
    letterSpacing: -0.26px
  flag:
    fontFamily: abcNormal
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
  footer:
    fontFamily: abcNormal
    fontSize: 16px
    fontWeight: 400
    lineHeight: 20.8px
    letterSpacing: -0.16px
rounded:
  small: 4px
  control: 6px
  card: 8px
  hero: 12px
  pill: 9999px
spacing:
  switch: 2px
  badge: 6px
  action: 8px
  grid: 12px
  card: 16px
  page: 20px
  paragraph: 24px
  plan: 32px
  title: 44px
  section: 128px
components:
  nav-link:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    padding: 8px 12px
    height: 40px
  nav-link-hover:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    padding: 8px 12px
    height: 40px
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 6px 10px
    height: 32px
  button-primary-hover:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-hover}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 6px 10px
    height: 32px
  button-secondary:
    textColor: '{colors.secondary}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 6px 10px
    height: 32px
  button-secondary-hover:
    textColor: '{colors.secondary}'
    backgroundColor: '{colors.secondary-hover}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 6px 10px
    height: 32px
  hero:
    textColor: '{colors.canvas}'
    backgroundColor: '{colors.ink}'
    rounded: '{rounded.hero}'
    padding: 0px
  media-action:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.media-action}'
    typography: '{typography.media-action}'
    rounded: '{rounded.card}'
    padding: 8px 12px
    height: 40px
  media-action-hover:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.media-action}'
    rounded: '{rounded.card}'
    padding: 8px 12px
    height: 40px
  segment-group:
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.pill}'
    padding: 2px
    height: 42px
  segment-active:
    textColor: '{colors.canvas}'
    backgroundColor: '{colors.ink}'
    typography: '{typography.segment}'
    rounded: '{rounded.pill}'
    padding: 0px 16px
    height: 36px
  segment:
    textColor: '{colors.ink}'
    typography: '{typography.segment}'
    rounded: '{rounded.pill}'
    padding: 0px 16px
    height: 36px
  yearly:
    backgroundColor: '{colors.ink}'
    rounded: '{rounded.pill}'
    padding: 2px
    height: 24px
    width: 40px
  monthly:
    backgroundColor: '{colors.switch-off}'
    rounded: '{rounded.pill}'
    padding: 2px
    height: 24px
    width: 40px
  handle:
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.pill}'
    padding: 0px
    height: 20px
    width: 20px
  discount:
    textColor: '{colors.announcement}'
    backgroundColor: '{colors.tint}'
    typography: '{typography.badge}'
    rounded: '{rounded.control}'
    padding: 2px 6px
    height: 20px
  plan:
    textColor: '{colors.text-secondary}'
    rounded: '{rounded.card}'
    padding: 32px 0px
  flag:
    textColor: '{colors.canvas}'
    backgroundColor: '{colors.ink}'
    typography: '{typography.flag}'
    padding: 8px 16px
    height: 32px
  plan-action:
    textColor: '{colors.ink}'
    typography: '{typography.plan-action}'
    rounded: '{rounded.pill}'
    padding: 10px 16px 11px
    height: 36px
  plan-action-hover:
    textColor: '{colors.canvas}'
    backgroundColor: '{colors.ink}'
    typography: '{typography.plan-action}'
    rounded: '{rounded.pill}'
    padding: 10px 16px 11px
    height: 36px
  plan-action-accent:
    textColor: '{colors.canvas}'
    backgroundColor: '{colors.accent}'
    typography: '{typography.plan-action}'
    rounded: '{rounded.pill}'
    padding: 10px 16px 11px
    height: 34px
  allowance:
    textColor: '{colors.ink}'
    typography: '{typography.credits}'
    padding: 8px 0px
  api-rate:
    textColor: '{colors.text-secondary}'
    rounded: '{rounded.card}'
    padding: 24px 20px
  footer:
    textColor: '{colors.canvas}'
    backgroundColor: '{colors.ink}'
    typography: '{typography.footer}'
    padding: 40px 0px 0px
---

## Overview

The homepage opens with a single wide scene and a short invitation near its lower left corner. Three platform stories follow. The Creative product page moves the title to the center. Pricing keeps the media quiet and gives the comparison grid most of the space.

## Colors

### Page and media

Keep `{colors.canvas}` behind navigation. Use `{colors.ink}` for the links and footer background, `{colors.text-secondary}` for body copy and `{colors.media-action}` for the button on film. A saturated `{colors.announcement}` band precedes the header.

### Decisions

Pair `{colors.primary}` with `{colors.on-primary}`. The neighboring utility uses `{colors.secondary}` on `{colors.surface}`. On hover the fills become `{colors.primary-hover}` and `{colors.secondary-hover}`. Use `{colors.line}` to align the cards, `{colors.label}` for inactive periods, `{colors.muted}` for descriptions and `{colors.former}` for the crossed amount. Reserve `{colors.accent}` for the emphasized plan. A discount sits on `{colors.tint}`. The monthly switch uses `{colors.switch-off}`.

## Typography

abcNormal carries the whole page. Regular weight keeps the oversized titles open. Pricing tightens the 56px heading to 53.76px leading. Use semibold for actions and credit totals, then return to regular weight for the feature list.

| Role | Size | Weight | Line height | Tracking |
|---|---|---|---|---|
| `{typography.heading}` | 56px | 400 | 61.6px | -0.84px |
| `{typography.heading-tablet}` | 43.2001px | 400 | 47.5201px | -0.648001px |
| `{typography.heading-phone}` | 36px | 400 | 39.6px | -0.54px |
| `{typography.body}` | 16px | 400 | 25.6px | normal |
| `{typography.button}` | 14px | 600 | 20px | normal |
| `{typography.nav}` | 16px | 500 | 24px | normal |
| `{typography.media-action}` | 16px | 600 | 24px | normal |
| `{typography.platform}` | 24px | 500 | 27.6px | -0.18px |
| `{typography.description}` | 14px | 400 | 21.7px | normal |
| `{typography.product}` | 79.999px | 400 | 83.999px | -1.59998px |
| `{typography.product-tablet}` | 59.5192px | 400 | 62.4951px | -1.19038px |
| `{typography.product-phone}` | 48px | 400 | 50.4px | -0.96px |
| `{typography.pricing}` | 56px | 400 | 53.76px | -2.5px |
| `{typography.pricing-tablet}` | 36px | 400 | 34.56px | -1.6px |
| `{typography.pricing-phone}` | 36px | 400 | 34.56px | -1.6px |
| `{typography.segment}` | 15.0003px | 500 | 18.0004px | -0.0375008px |
| `{typography.badge}` | 12px | 500 | 16px | -0.0375008px |
| `{typography.plan}` | 29.9994px | 400 | 35.9992px | -0.299994px |
| `{typography.plan-phone}` | 24px | 400 | 28.8px | -0.24px |
| `{typography.billing}` | 14px | 600 | 19.6px | normal |
| `{typography.summary}` | 14px | 400 | 19.6px | normal |
| `{typography.team-price}` | 44px | 400 | 48.4px | -0.44px |
| `{typography.team-price-tablet}` | 36.3199px | 400 | 39.9519px | -0.363199px |
| `{typography.team-price-phone}` | 32px | 400 | 35.2px | -0.32px |
| `{typography.price}` | 45px | 400 | 40.5px | normal |
| `{typography.former}` | 24px | 400 | 24px | normal |
| `{typography.unit}` | 16px | 400 | 24px | normal |
| `{typography.credits}` | 20px | 600 | 28px | normal |
| `{typography.plan-action}` | 14px | 600 | 13.3px | -0.14px |
| `{typography.plan-action-phone}` | 16px | 600 | 15.2px | -0.16px |
| `{typography.feature}` | 13px | 400 | 16.9px | -0.26px |
| `{typography.flag}` | 12px | 500 | 16px | normal |
| `{typography.footer}` | 16px | 400 | 20.8px | -0.16px |

## Layout

At 1440px keep 20px margins around a 1400 × 600px frame. Align the heading 44px inside it. Leave 16px before the paragraph and 24px before the action. Three 456px stories share 16px gutters and 456 × 257px pictures. The Creative page centers a 736px title over 746px of media and leaves 128px above the next section.

## Elevation & Depth

The opening film carries a black veil at 20% opacity. Resting plans use rules instead of shadows. A faint violet wash fades from 20% opacity to clear inside the blue plan. The switch handle casts a black shadow at 5% opacity, 1px down with 2px blur.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.small}` | 4px | Announcement action |
| `{rounded.control}` | 6px | Header actions and discount tag |
| `{rounded.card}` | 8px | Platform images and plans |
| `{rounded.hero}` | 12px | Opening frame |
| `{rounded.pill}` | 9999px | Segment selector and plan actions |

## Components

### Header and scene

The fixed 68px header follows a separate 48px announcement on desktop. A 40px `{components.nav-link}` keeps its ink on hover. The two 32px actions change fill over 150ms. `{components.media-action}` is 40px tall and becomes white on hover. In the footer, group white links beneath gray 13px captions with 24px between columns.

### Individual plans

Center the 42px `{components.segment-group}` above the grid. A 36px dark `{components.segment-active}` sits inside 2px padding and a 1px edge. Place billing on the right. The 40 × 24px `{components.yearly}` holds a white 20px `{components.handle}` on the right. Selecting monthly moves it 16px left in 150ms and removes the crossed annual comparison. Keep the current price at 45px and the unit at 16px.

Use four 341px cards with 12px gaps. The 32px `{components.flag}` sits above promoted plans. Use a 2px matching outline on these and a 1px rule on the others. Inset text 16px inside the border. Align the credit rows and the 36px outlined `{components.plan-action}`. Hover reverses its colors in 200ms. Features use a 22px hanging inset and 10px between short lines.

### Team and Enterprise

In the annual view, center two 434px cards in an 880px row with a 12px gap. Both use the same 8px corners and 16px side insets as the individual cards. The Enterprise background fades from a 10% wash of `{colors.label}` to white.

Pair the Team name with a 27px blue rollover badge. Set the crossed monthly rate at 24px and the annual equivalent in `{typography.team-price}`. Stack the 12px seat unit and billing period beside it. Align the Enterprise contact invitation with the rate and the two credit rows with each other. A black 36px action sits 12px above a 42px seat selector with two 28px circles. The other card stacks two outlined actions. Start each feature group with a 13px uppercase heading.

At 768px the cards are 358px wide and the rate uses `{typography.team-price-tablet}`. At 390px stack 350px cards, use `{typography.team-price-phone}` and keep the seat control at 42px. Actions are 38px tall at both compact widths.

### Team billing and seats

Switching to monthly keeps the seat count, moves the white handle 16px left and clears the discount badge fill. Remove the crossed rate and annual savings line. Keep the 44px rate on desktop and 32px on phone. Show monthly credits for Team while Enterprise retains its custom annual allocation.

At two seats, disable the minus button and set it to 30% opacity. At three, both buttons are fully opaque. Moving from two to three seats increases pooled credits by half in both periods and raises the annual savings by the same proportion. The unit price stays fixed within each period. The selector measures 400 × 42px at 1440px and 316 × 42px at 390px.

### API pricing

The API tab replaces subscriptions with two 404px cards inside an 820px row. Three `{components.api-rate}` boxes below use 24px vertical and 20px side padding. Pair a 13px media label with a 20px semibold starting rate and its billing unit.

## Do's and Don'ts

- Keep the price baseline stable when the old amount disappears.
- Reserve the bright cap for one plan.
- Avoid reusing the small header action inside the comparison grid.

## Responsive Behavior

| Width | Home title | Creative title | Plans per row |
|---|---|---|---|
| 1440px | 56px | 80px | Four at 341px |
| 768px | 43.2px | 59.52px | Two at 358px |
| 390px | 36px | 48px | One at 350px |

The full header appears at 1024px. Both compact widths keep a 64px row. The phone scene is 350px wide and its copy spans 289px. Billing moves below the category selector. The phone plan name shrinks to 24px while the action grows to 38px high.

## Iteration Guide

Check an annual comparison with a long feature label. Switch billing periods and confirm that the credit rule and action stay aligned across columns. Then test two columns before stacking.

## Known Gaps

The public homepage, Creative overview, individual pricing, monthly and annual Team pricing at two and three seats, Enterprise comparison and API overview are covered. Higher seat counts, the complete developer rate catalog, signed-in creation and checkout are outside this entry. The device preference did not produce a second page theme.
