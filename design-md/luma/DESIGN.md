---
version: "1"
name: Luma
description: Luma introduces creative agents over moving imagery. Its product gallery, subscription cards and video credit tables use the same closely spaced lettering across alternating black and white sections.
colors:
  primary: '#ffffff'
  on-primary: '#000000'
  canvas: '#ffffff'
  ink: '#000000'
  text-secondary: '#737373'
  line: '#0000001a'
  surface: '#ededed'
  primary-hover: '#d9d9d9'
  dark-label: '#8c8c8c'
  announcement: '#f2f2f2'
  prompt: '#a6a6a6'
  divider: '#00000066'
  inverse-line: '#ffffff1a'
  inverse-divider: '#ffffff66'
typography:
  heading:
    fontFamily: Graphik
    fontSize: 52px
    fontWeight: 500
    lineHeight: 62.4px
    letterSpacing: -2.08px
  heading-phone:
    fontFamily: Graphik
    fontSize: 32px
    fontWeight: 500
    lineHeight: 38.4px
    letterSpacing: -1.28px
  subtitle:
    fontFamily: Graphik
    fontSize: 22px
    fontWeight: 500
    lineHeight: 28.6px
    letterSpacing: -0.88px
  subtitle-phone:
    fontFamily: Graphik
    fontSize: 18px
    fontWeight: 500
    lineHeight: 23.4px
    letterSpacing: -0.72px
  body:
    fontFamily: Graphik
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: -0.4px
  nav:
    fontFamily: Graphik
    fontSize: 14px
    fontWeight: 500
    lineHeight: 14px
  button:
    fontFamily: Graphik
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
    letterSpacing: -0.4px
  invitation:
    fontFamily: Graphik
    fontSize: 18px
    fontWeight: 500
    lineHeight: 28px
    letterSpacing: -0.4px
  prompt:
    fontFamily: Graphik
    fontSize: 18px
    fontWeight: 400
    lineHeight: 25.2px
    letterSpacing: -0.54px
  section:
    fontFamily: Graphik
    fontSize: 48px
    fontWeight: 500
    lineHeight: 57.6px
    letterSpacing: -1.92px
  caption:
    fontFamily: Graphik
    fontSize: 18px
    fontWeight: 400
    lineHeight: 25.2px
    letterSpacing: -0.54px
  card:
    fontFamily: Graphik
    fontSize: 18px
    fontWeight: 500
    lineHeight: 25.2px
    letterSpacing: -0.54px
  product-action:
    fontFamily: Graphik
    fontSize: 22px
    fontWeight: 500
    lineHeight: 28.6px
    letterSpacing: -0.4px
  billing:
    fontFamily: Graphik
    fontSize: 16px
    fontWeight: 500
    lineHeight: 22.4px
    letterSpacing: -0.48px
  billing-phone:
    fontFamily: Graphik
    fontSize: 14px
    fontWeight: 500
    lineHeight: 19.6px
    letterSpacing: -0.42px
  plan:
    fontFamily: Graphik
    fontSize: 16px
    fontWeight: 500
    lineHeight: 16px
    letterSpacing: -0.4px
  business-quote:
    fontFamily: Graphik
    fontSize: 32px
    fontWeight: 600
    lineHeight: 38.4px
    letterSpacing: -1.28px
  business-quote-phone:
    fontFamily: Graphik
    fontSize: 22px
    fontWeight: 600
    lineHeight: 26.4px
    letterSpacing: -0.88px
  price:
    fontFamily: Graphik
    fontSize: 32px
    fontWeight: 600
    lineHeight: 42.6667px
    letterSpacing: -0.8px
  price-phone:
    fontFamily: Graphik
    fontSize: 24px
    fontWeight: 600
    lineHeight: 32px
    letterSpacing: -0.6px
  unit:
    fontFamily: Graphik
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
    letterSpacing: -0.4px
  annual:
    fontFamily: Graphik
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: -0.4px
  plan-action:
    fontFamily: Graphik
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
    letterSpacing: -0.4px
  plan-action-phone:
    fontFamily: Graphik
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
    letterSpacing: -0.4px
  feature:
    fontFamily: Graphik
    fontSize: 16px
    fontWeight: 500
    lineHeight: 22.4px
    letterSpacing: -0.48px
  feature-phone:
    fontFamily: Graphik
    fontSize: 14px
    fontWeight: 500
    lineHeight: 19.6px
    letterSpacing: -0.42px
  rate-heading:
    fontFamily: Graphik
    fontSize: 32px
    fontWeight: 500
    lineHeight: 38.4px
    letterSpacing: -1.28px
  column:
    fontFamily: Graphik
    fontSize: 20px
    fontWeight: 500
    lineHeight: 28px
    letterSpacing: -0.4px
  cell:
    fontFamily: Graphik
    fontSize: 18px
    fontWeight: 500
    lineHeight: 28px
    letterSpacing: -0.4px
  column-phone:
    fontFamily: Graphik
    fontSize: 11px
    fontWeight: 500
    lineHeight: 16.5px
    letterSpacing: -0.4px
  footer:
    fontFamily: Graphik
    fontSize: 14px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: -0.4px
rounded:
  phone: 12px
  plan: 16px
  media: 24px
  pill: 33554400px
spacing:
  switch: 4px
  compact: 8px
  feature: 10px
  small: 12px
  card: 16px
  grid: 20px
  phone: 24px
  page: 32px
  title: 40px
  bottom: 56px
  group: 80px
  section: 160px
components:
  nav-link:
    textColor: '{colors.canvas}'
    typography: '{typography.nav}'
    padding: 0px
  nav-link-hover:
    textColor: '{colors.canvas}'
    typography: '{typography.nav}'
    padding: 0px
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 0px 12px
    height: 32px
  button-primary-hover:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-hover}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 0px 12px
    height: 32px
  invitation:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.invitation}'
    rounded: '{rounded.pill}'
    padding: 0px 32px
    height: 48px
  product-action:
    textColor: '{colors.canvas}'
    backgroundColor: '{colors.ink}'
    typography: '{typography.product-action}'
    rounded: '{rounded.pill}'
    padding: 0px 40px
    height: 64px
  prompt:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.prompt}'
    rounded: '{rounded.plan}'
    padding: 14px 48px 14px 14px
  prompt-phone:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.prompt}'
    rounded: '{rounded.phone}'
    padding: 14px 48px 14px 14px
  suggestion:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 0px 12px
    height: 32px
  media:
    rounded: '{rounded.media}'
    padding: 0px
  billing:
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.pill}'
    padding: 4px
    height: 60px
  billing-active:
    textColor: '{colors.canvas}'
    backgroundColor: '{colors.ink}'
    typography: '{typography.billing}'
    rounded: '{rounded.pill}'
    padding: 14px 36px
    height: 50px
  billing-rest:
    textColor: '{colors.text-secondary}'
    typography: '{typography.billing}'
    rounded: '{rounded.pill}'
    padding: 14px 36px
    height: 50px
  plan:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.plan}'
    padding: 32px 20px 56px
  plan-highlight:
    textColor: '{colors.canvas}'
    backgroundColor: '{colors.ink}'
    rounded: '{rounded.plan}'
    padding: 32px 20px 56px
  plan-phone:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.phone}'
    padding: 20px 16px 32px
  plan-action:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.plan-action}'
    rounded: '{rounded.pill}'
    padding: 0px 24px
    height: 40px
  plan-action-hover:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.announcement}'
    typography: '{typography.plan-action}'
    rounded: '{rounded.pill}'
    padding: 0px 24px
    height: 40px
  plan-action-phone:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.plan-action-phone}'
    rounded: '{rounded.pill}'
    padding: 0px 16px
    height: 32px
  rate-table:
    textColor: '{colors.ink}'
    rounded: '{rounded.plan}'
    padding: 0px
  column:
    textColor: '{colors.canvas}'
    backgroundColor: '{colors.ink}'
    typography: '{typography.column}'
    padding: 20px
  cell:
    textColor: '{colors.text-secondary}'
    typography: '{typography.cell}'
    padding: 20px
  footer:
    textColor: '{colors.ink}'
    typography: '{typography.footer}'
    padding: 0px 32px 160px
---

## Overview

The homepage places a centered invitation over a dark scene. A prompt panel bridges the opening and the work below. The product page opens on white and uses pictures to explain the different creative tasks. Pricing keeps the same typography but divides plans by tone.

## Colors

### Sections

Alternate `{colors.canvas}` and `{colors.ink}` in broad sections. Use `{colors.text-secondary}` on white and `{colors.dark-label}` on black. The announcement uses `{colors.announcement}` and the prompt suggestion uses `{colors.prompt}`.

### Plans and actions

The white `{colors.primary}` button carries `{colors.on-primary}` type and turns `{colors.primary-hover}` over film. Place light cards on `{colors.surface}` with `{colors.line}` at the edge. Reverse the promoted plan with `{colors.inverse-line}`. Use stronger `{colors.divider}` and `{colors.inverse-divider}` rules for rate cells.

## Typography

Graphik uses medium weight for the large headings, compact uppercase navigation and billing choices. The opening title tracks at −2.08px. The price rises to semibold with a smaller, quieter monthly unit on its baseline.

| Role | Size | Weight | Line height | Tracking |
|---|---|---|---|---|
| `{typography.heading}` | 52px | 500 | 62.4px | -2.08px |
| `{typography.heading-phone}` | 32px | 500 | 38.4px | -1.28px |
| `{typography.subtitle}` | 22px | 500 | 28.6px | -0.88px |
| `{typography.subtitle-phone}` | 18px | 500 | 23.4px | -0.72px |
| `{typography.body}` | 16px | 400 | 24px | -0.4px |
| `{typography.nav}` | 14px | 500 | 14px | normal |
| `{typography.button}` | 14px | 500 | 20px | -0.4px |
| `{typography.invitation}` | 18px | 500 | 28px | -0.4px |
| `{typography.prompt}` | 18px | 400 | 25.2px | -0.54px |
| `{typography.section}` | 48px | 500 | 57.6px | -1.92px |
| `{typography.caption}` | 18px | 400 | 25.2px | -0.54px |
| `{typography.card}` | 18px | 500 | 25.2px | -0.54px |
| `{typography.product-action}` | 22px | 500 | 28.6px | -0.4px |
| `{typography.billing}` | 16px | 500 | 22.4px | -0.48px |
| `{typography.billing-phone}` | 14px | 500 | 19.6px | -0.42px |
| `{typography.plan}` | 16px | 500 | 16px | -0.4px |
| `{typography.business-quote}` | 32px | 600 | 38.4px | -1.28px |
| `{typography.business-quote-phone}` | 22px | 600 | 26.4px | -0.88px |
| `{typography.price}` | 32px | 600 | 42.6667px | -0.8px |
| `{typography.price-phone}` | 24px | 600 | 32px | -0.6px |
| `{typography.unit}` | 16px | 500 | 24px | -0.4px |
| `{typography.annual}` | 14px | 400 | 20px | -0.4px |
| `{typography.plan-action}` | 16px | 500 | 24px | -0.4px |
| `{typography.plan-action-phone}` | 14px | 500 | 20px | -0.4px |
| `{typography.feature}` | 16px | 500 | 22.4px | -0.48px |
| `{typography.feature-phone}` | 14px | 500 | 19.6px | -0.42px |
| `{typography.rate-heading}` | 32px | 500 | 38.4px | -1.28px |
| `{typography.column}` | 20px | 500 | 28px | -0.4px |
| `{typography.cell}` | 18px | 500 | 28px | -0.4px |
| `{typography.column-phone}` | 11px | 500 | 16.5px | -0.4px |
| `{typography.footer}` | 14px | 400 | 24px | -0.4px |

## Layout

A 58px announcement precedes the 64px navigation. The 576px wide opening title sits above a supporting line and an action with 20px between each. The next content bands use a 1280px container with 32px side padding. The product introduction centers an 896px headline, followed by a 64px action and three 392 × 221px scenes with 20px gaps.

## Elevation & Depth

| Level | Shadow | Use |
|---|---|---|
| Prompt | 0 20px 25px -5px rgba(0,0,0,.1), 0 8px 10px -6px rgba(0,0,0,.1) | White writing area over the scene |

The prompt surround blends translucent white into translucent black. Plan cards sit flat with a 1px edge at 10% opacity.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.phone}` | 12px | Phone prompt and plans |
| `{rounded.plan}` | 16px | Desktop prompt and plans |
| `{rounded.media}` | 24px | Product imagery and prompt surround |
| `{rounded.pill}` | 33554400px | Fully rounded actions and billing |

## Components

### Navigation and prompt

Use 14px uppercase `{components.nav-link}` labels. Hover reduces opacity to 70%. The 32px white action and the 48px `{components.invitation}` turn gray over 150ms. The desktop prompt surround measures 652 × 288px with 32px vertical and 40px horizontal padding. Inside, `{components.prompt}` leaves 48px on the right for submission. The 32px suggestion pills sit below. The footer uses 14px links with 24px leading and 160px bottom padding on desktop.

### Billing periods

The 257 × 60px `{components.billing}` shell has 4px padding and a 1px rule. Its selected black layer sits behind a white label. The other label is gray and turns black on hover. Changing to annual billing moves the black layer to the right and adds a 14px annual total below the monthly equivalent.

### Plans and rates

Set three 392px wide individual plans and two 598px business plans in separate rows. Each `{components.plan}` uses 32px top, 20px side and 56px bottom padding. `{components.plan-highlight}` reverses the middle card. Keep the 40px white `{components.plan-action}` full width on both surfaces. It turns pale gray on hover. Below the rule, allow 26px for check marks and 10px between features.

### Business plans

Keep both cards pale gray. A 16px gray plan name sits 16px above the contact invitation in `{typography.business-quote}`. Align the two white actions before the feature lists. At 768px, two 342px cards share a 20px gap. At 390px, stack the same widths with 12px between them. Use `{typography.business-quote-phone}` and a 32px action. Let each feature list determine its own height.

### Video credits

The video credit table spans 1216px. Give its five columns equal width. A black header pairs white 20px labels with 20px padding. Group related resolution rows beside a shared model cell and alternate white and gray model bands.

## Do's and Don'ts

- Keep the period quieter than the price.
- Preserve a white action on the black plan.
- Avoid applying the prompt shadow to plan cards.

## Responsive Behavior

| Width | Title | Individual plans | Price |
|---|---|---|---|
| 1440px | 52px | Three at 392px | 32px |
| 768px | 52px | Two at 342px | 32px |
| 390px | 32px | One at 342px | 24px |

The full navigation appears at 768px. At 390px the row is 56px high, the period control measures 180 × 46px and `{components.plan-phone}` uses 20px top, 16px side and 32px bottom padding. Actions shrink to 32px. The table keeps five columns with 11px labels and 6px padding.

## Iteration Guide

Try the annual total and a two-line feature in the middle card. Check the tablet wrap, then confirm the phone action clears its rule and the rate labels stay inside their cells.

## Known Gaps

Coverage includes the public homepage, product overview, subscription choices, business cards and video credit table. The black and white sections coexist under either device preference. The signed-in agent, submitted prompts, checkout and separate API billing are outside this entry.
