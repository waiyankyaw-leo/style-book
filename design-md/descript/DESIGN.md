---
version: "1"
name: Descript
description: Cream serif headlines sit on a deep wine background. Coral actions lead into a transcript and video, while
  the pricing grid uses pale pink and lavender.
colors:
  canvas: '#fff7fa'
  ink: '#390a1a'
  text-secondary: '#26171d'
  line: '#e4dde0'
  surface: '#f1eaed'
  primary: '#772a4d'
  on-primary: '#ffffff'
  primary-hover: '#5b142e'
  hero-text: '#fff8f4'
  coral: '#f73b3b'
  coral-hover: '#b81b1e'
  on-coral: '#fff7fd'
  lavender: '#ebebff'
  violet: '#0c0b5f'
  on-feature: '#f9f9ff'
  billing: '#1a1a1a'
typography:
  display:
    fontFamily: gamuthDisplay
    fontSize: 88px
    fontWeight: 400
  display-tablet:
    fontFamily: gamuthDisplay
    fontSize: 76.8px
    fontWeight: 400
  display-phone:
    fontFamily: gamuthDisplay
    fontSize: 48px
    fontWeight: 400
  product:
    fontFamily: gamuthDisplay
    fontSize: 72px
    fontWeight: 600
    lineHeight: 79.2px
  product-phone:
    fontFamily: gamuthDisplay
    fontSize: 48px
    fontWeight: 600
    lineHeight: 52.8px
  product-copy:
    fontFamily: booton
    fontSize: 18px
    fontWeight: 400
    lineHeight: 28px
  pricing:
    fontFamily: gamuthDisplay
    fontSize: 56px
    fontWeight: 400
    lineHeight: 61.6px
  pricing-tablet:
    fontFamily: gamuthDisplay
    fontSize: 48px
    fontWeight: 400
    lineHeight: 52.8px
  pricing-phone:
    fontFamily: gamuthDisplay
    fontSize: 40px
    fontWeight: 400
    lineHeight: 44px
  label:
    fontFamily: brett
    fontSize: 18px
    fontWeight: 400
    lineHeight: 18px
    letterSpacing: 0.72px
  nav:
    fontFamily: booton
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
  account:
    fontFamily: booton
    fontSize: 16px
    fontWeight: 600
    lineHeight: 22.08px
  button:
    fontFamily: booton
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
  button-phone:
    fontFamily: booton
    fontSize: 15px
    fontWeight: 600
    lineHeight: 22.5px
  body:
    fontFamily: booton
    fontSize: 18px
    fontWeight: 400
    lineHeight: 27px
  tier:
    fontFamily: booton
    fontSize: 24px
    fontWeight: 600
    lineHeight: 32px
  tier-phone:
    fontFamily: booton
    fontSize: 22.5px
    fontWeight: 600
    lineHeight: 30px
  amount:
    fontFamily: booton
    fontSize: 56px
    fontWeight: 600
    lineHeight: 54px
  custom:
    fontFamily: booton
    fontSize: 40px
    fontWeight: 600
    lineHeight: 44px
  unit:
    fontFamily: booton
    fontSize: 18px
    fontWeight: 400
    lineHeight: 25.2px
  unit-phone:
    fontFamily: booton
    fontSize: 16.875px
    fontWeight: 400
    lineHeight: 23.625px
  benefit:
    fontFamily: booton
    fontSize: 18px
    fontWeight: 600
    lineHeight: 27px
  period:
    fontFamily: booton
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  active:
    fontFamily: booton
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
rounded:
  link: 4px
  control: 12px
  phone: 11.25px
  switch: 42px
spacing:
  link: 4px
  inline: 8px
  feature: 11px
  card: 16px
  grid: 24px
  action: 32px
  phone: 22.5px
  opening: 160px
components:
  header:
    typography: '{typography.nav}'
    textColor: '{colors.text-secondary}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.control}'
    padding: 24px
  nav-link:
    typography: '{typography.nav}'
    textColor: '{colors.text-secondary}'
    rounded: '{rounded.link}'
    padding: 4px 8px
    height: 32px
  nav-link-hover:
    typography: '{typography.nav}'
    textColor: '{colors.text-secondary}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.link}'
    padding: 4px 8px
    height: 32px
  button-primary:
    typography: '{typography.account}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.control}'
    padding: 16px 24px
    height: 54.08px
  button-primary-hover:
    typography: '{typography.account}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-hover}'
    rounded: '{rounded.control}'
    padding: 16px 24px
    height: 54.08px
  hero:
    typography: '{typography.display}'
    textColor: '{colors.hero-text}'
    backgroundColor: '{colors.ink}'
  hero-action:
    typography: '{typography.button}'
    textColor: '{colors.on-coral}'
    backgroundColor: '{colors.coral}'
    rounded: '{rounded.control}'
    padding: 16px 32px
    height: 56px
  hero-hover:
    typography: '{typography.button}'
    textColor: '{colors.on-coral}'
    backgroundColor: '{colors.coral-hover}'
    rounded: '{rounded.control}'
    padding: 16px 32px
    height: 56px
  hero-phone:
    typography: '{typography.button-phone}'
    textColor: '{colors.on-coral}'
    backgroundColor: '{colors.coral}'
    rounded: '{rounded.phone}'
    padding: 11.25px 30px
    height: 45px
  rule:
    backgroundColor: '{colors.line}'
  product-heading:
    typography: '{typography.product}'
    textColor: '{colors.ink}'
  pricing-heading:
    typography: '{typography.pricing}'
    textColor: '{colors.ink}'
  billing:
    typography: '{typography.period}'
    textColor: '{colors.billing}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.switch}'
    padding: 8px
  monthly:
    typography: '{typography.period}'
    textColor: '{colors.billing}'
    padding: 5px 20px
    height: 34px
  annual:
    typography: '{typography.active}'
    textColor: '{colors.billing}'
    padding: 5px 20px
    height: 34px
  plan:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.control}'
    padding: 16px 24px
  plan-phone:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.phone}'
    padding: 15px 22.5px
  featured:
    textColor: '{colors.violet}'
    backgroundColor: '{colors.lavender}'
    rounded: '{rounded.control}'
    padding: 16px 24px
  plan-action:
    typography: '{typography.button}'
    textColor: '{colors.canvas}'
    backgroundColor: '{colors.ink}'
    rounded: '{rounded.control}'
    padding: 16px 32px
    height: 56px
  featured-action:
    typography: '{typography.button}'
    textColor: '{colors.on-feature}'
    backgroundColor: '{colors.coral}'
    rounded: '{rounded.control}'
    padding: 16px 32px
    height: 56px
  plan-price:
    typography: '{typography.amount}'
    textColor: '{colors.ink}'
  featured-price:
    typography: '{typography.amount}'
    textColor: '{colors.violet}'
  custom-price:
    typography: '{typography.custom}'
    textColor: '{colors.ink}'
---

## Overview

Descript opens on a wine-colored field. The light navigation floats above a centered cream headline, short paragraph and coral action. A transcript sits alongside a video still, with an editing suggestion overlapping the frame. The video editing page and pricing view switch back to light backgrounds.

## Colors

### Opening frame

Use `{colors.ink}` as the opening field and `{colors.hero-text}` for the title and description. Pair `{colors.coral}` with `{colors.on-coral}`. Hover deepens the fill to `{colors.coral-hover}`. The pale label against the resting coral has about 3.54 to 1 contrast, below the 4.5 to 1 target for normal text. For accessible variants, use the deeper hover fill or the wine action.

### Navigation

Set `{colors.text-secondary}` on `{colors.canvas}`. The account action pairs `{colors.primary}` with `{colors.on-primary}` and changes to `{colors.primary-hover}`. Use `{colors.line}` for subtle separation.

### Pricing

Use `{colors.surface}` for neutral plans and `{colors.billing}` for the billing labels. The second plan switches to `{colors.lavender}` with `{colors.violet}` text and a coral action with `{colors.on-feature}` lettering.

## Typography

Gamuth Display carries the homepage statement at regular weight. Its two lines occupy about 210px at 1440px. The video editing title is smaller and heavier. Booton carries narration and pricing, including the large amounts. Brett uses 0.72px tracking for uppercase labels.

### Hierarchy

| Role | Family | Size | Weight | Line height | Tracking |
|---|---|---|---|---|---|
| display | gamuthDisplay | 88px | 400 | normal | normal |
| display-tablet | gamuthDisplay | 76.8px | 400 | normal | normal |
| display-phone | gamuthDisplay | 48px | 400 | normal | normal |
| product | gamuthDisplay | 72px | 600 | 79.2px | normal |
| product-phone | gamuthDisplay | 48px | 600 | 52.8px | normal |
| product-copy | booton | 18px | 400 | 28px | normal |
| pricing | gamuthDisplay | 56px | 400 | 61.6px | normal |
| pricing-tablet | gamuthDisplay | 48px | 400 | 52.8px | normal |
| pricing-phone | gamuthDisplay | 40px | 400 | 44px | normal |
| label | brett | 18px | 400 | 18px | 0.72px |
| nav | booton | 16px | 600 | 24px | normal |
| account | booton | 16px | 600 | 22.08px | normal |
| button | booton | 16px | 600 | 24px | normal |
| button-phone | booton | 15px | 600 | 22.5px | normal |
| body | booton | 18px | 400 | 27px | normal |
| tier | booton | 24px | 600 | 32px | normal |
| tier-phone | booton | 22.5px | 600 | 30px | normal |
| amount | booton | 56px | 600 | 54px | normal |
| custom | booton | 40px | 600 | 44px | normal |
| unit | booton | 18px | 400 | 25.2px | normal |
| unit-phone | booton | 16.875px | 400 | 23.625px | normal |
| benefit | booton | 18px | 600 | 27px | normal |
| period | booton | 16px | 400 | 24px | normal |
| active | booton | 16px | 600 | 24px | normal |

## Layout

Inset the desktop bar 20px horizontally and 10px from the top. The homepage title spans an 892px area. Limit the 18px paragraph to 680px and leave 32px on each side vertically. The editor image starts below the action, with the suggestion panel rising above its right edge.

### Pricing

Center the heading and a 220px billing switch above a 1400px grid. At 1440px the four 332px plans have 24px gaps. Their actions align at y805 even with unequal descriptions. The title row begins 44px below each card top.

### Spacing

| Token | Distance |
|---|---|
| link | 4px |
| inline | 8px |
| feature | 11px |
| card | 16px |
| grid | 24px |
| action | 32px |
| phone | 22.5px |
| opening | 160px |

## Elevation & Depth

| Level | Shadow | Use |
|---|---|---|
| Raised | 0px 2px 4px rgba(0,0,0,0.16) | Account action |
| Flat | none | Coral action and pricing panels |

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.link}` | 4px | Menu hover |
| `{rounded.control}` | 12px | Desktop navigation, actions and plans |
| `{rounded.phone}` | 11.25px | Narrow plan and main action |
| `{rounded.switch}` | 42px | Billing track |

## Components

### Header

The 102px desktop bar has 24px internal padding. Links sit in 32px boxes with 4px vertical and 8px horizontal padding. A hovered link gains a pale pink fill. The account action holds its shadow when the plum background darkens. Keyboard focus uses a 1px automatic outline.

### Editing

Use a 56px main action with 32px side padding. Place the transcript to the left of the video. The dedicated editing page centers a 500px title over a 768px introduction with 28px leading.

### Plan comparison

Inset each plan 16px vertically and 24px horizontally. Set the 56px amount on a compact 54px line. Use a smaller 40px custom quote. The unit line uses 18px regular type and the description shifts to 600 weight. Set the plan action across the full 284px interior. Space features 11px apart. The billing track uses 8px padding around two 34px choices, with heavier type on the annual option.

### Interaction states

The Pricing link gains a #f1eaed background on hover and keeps it while pressed. Releasing outside cancels navigation. Keyboard focus draws a 1px automatic outline with a 1px offset. The phone menu button measures 26 by 20px. At 360px the expanded menu stays visible after Escape.

The selected billing option sits on a #fffafc fill with 28px corners. Pressing Monthly and releasing outside leaves Annual selected. With keyboard focus on Monthly, Space increases its label weight from 400 to 600. Selecting Annual restores the regular monthly label. The billing button has a 1px automatic outline with zero offset.

## Do's and Don'ts

- Keep the title and transcript in distinct families.
- Keep plan prices and actions aligned across the row.
- Avoid placing the suggestion over the narration on a narrow screen.

## Responsive Behavior

### Breakpoints

| Width | Navigation and home | Pricing |
|---|---|---|
| 1440px | Inset 102px bar and 88px title | 56px heading and four columns |
| 768px | Full-width 90px bar and 76.8px title | 48px heading and two 352px columns |
| 390px | 84px bar and 48px title | 40px heading and a 352.5px single column |

### Layout transitions

At 1280px four plans fit across the page. At 1279px the grid drops to two columns. The inset navigation at 1200px gives way to a 90px bar at 1199px. The pricing title steps from 56px to 48px at 1023px and to 40px at 767px, where the plans stack. The compact bar changes from 90px at 640px to 84px at 639px. The home action measures 52.5px tall at 640px and 45px at 639px.

## Iteration Guide

Check the full headline in the serif face before positioning the media. Recheck the annual control and the longest plan description at tablet width. Keep the price at 56px when the plan name shrinks to 22.5px.

## Known Gaps

The dark opening and pale pricing surface coexist under either system preference. The illustration, narration and plan prices are examples. Authenticated editing, exports, checkout and subscription changes are outside this guide. Font substitution can change line breaks and the exact intermediate transitions are unspecified.
