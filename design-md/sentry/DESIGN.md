---
version: "1"
name: Sentry
description: Oversized black lettering and an illustrated character fill the opening. Pink and yellow buttons press
  into thick black backings. Bright plan headers sit above white comparison panels.
colors:
  canvas: '#efefef'
  ink: '#191919'
  line: '#000000'
  surface: '#ffffff'
  primary: '#ff4bc1'
  on-primary: '#000000'
  yellow: '#fabd01'
  lime: '#a3e81c'
  orange: '#ff7d00'
  docs-ink: '#21201c'
  text-secondary: '#63635e'
  docs-edge: '#e9e8e6'
  night: '#111110'
  night-panel: '#191918'
  night-ink: '#eeeeec'
  night-muted: '#b5b3ad'
  night-edge: '#2a2a28'
typography:
  display:
    fontFamily: WonkyChonk
    fontSize: 300.8px
    fontWeight: 400
    lineHeight: 210.56px
  second:
    fontFamily: WonkyChonk
    fontSize: 295.638px
    fontWeight: 400
    lineHeight: 206.946px
  tablet:
    fontFamily: WonkyChonk
    fontSize: 214.724px
    fontWeight: 400
    lineHeight: 150.307px
  phone:
    fontFamily: WonkyChonk
    fontSize: 132.6px
    fontWeight: 400
    lineHeight: 92.82px
  phone-second:
    fontFamily: WonkyChonk
    fontSize: 113.471px
    fontWeight: 400
    lineHeight: 79.4296px
  section:
    fontFamily: WonkyChonk
    fontSize: 116.406px
    fontWeight: 400
    lineHeight: 81.4841px
  lead:
    fontFamily: Rubik
    fontSize: 18px
    fontWeight: 700
    lineHeight: 20.25px
    letterSpacing: -0.594px
  tablet-lead:
    fontFamily: Rubik
    fontSize: 24px
    fontWeight: 700
    lineHeight: 27.6px
    letterSpacing: -0.6px
  phone-lead:
    fontFamily: Rubik
    fontSize: 23.4px
    fontWeight: 700
    lineHeight: 26.91px
    letterSpacing: -0.585px
  nav:
    fontFamily: Rubik
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  compact:
    fontFamily: Rubik
    fontSize: 14px
    fontWeight: 700
    lineHeight: 17.5px
    letterSpacing: 0.7px
  button:
    fontFamily: Rubik
    fontSize: 14.025px
    fontWeight: 700
    lineHeight: 17.5312px
    letterSpacing: 0.70125px
  wide:
    fontFamily: Rubik
    fontSize: 17px
    fontWeight: 700
    lineHeight: 21.25px
    letterSpacing: 0.85px
  price-title:
    fontFamily: WonkyChonk
    fontSize: 147.514px
    fontWeight: 400
    lineHeight: 132.763px
  price-middle:
    fontFamily: WonkyChonk
    fontSize: 119.104px
    fontWeight: 400
    lineHeight: 107.194px
  price-end:
    fontFamily: WonkyChonk
    fontSize: 92.1289px
    fontWeight: 400
    lineHeight: 82.916px
  price-tablet:
    fontFamily: WonkyChonk
    fontSize: 112px
    fontWeight: 400
    lineHeight: 100.8px
  price-phone:
    fontFamily: WonkyChonk
    fontSize: 52.438px
    fontWeight: 400
    lineHeight: 47.1942px
  intro:
    fontFamily: Rubik
    fontSize: 18px
    fontWeight: 700
    lineHeight: 20.7px
    letterSpacing: -0.45px
  billing:
    fontFamily: Rubik
    fontSize: 12px
    fontWeight: 700
    lineHeight: 18px
    letterSpacing: 0.6px
  plan:
    fontFamily: Rubik
    fontSize: 20px
    fontWeight: 500
    lineHeight: 26px
  plan-phone:
    fontFamily: Rubik
    fontSize: 18px
    fontWeight: 500
    lineHeight: 23.4px
  amount:
    fontFamily: Rubik
    fontSize: 36px
    fontWeight: 600
    lineHeight: 43.2px
  amount-wide:
    fontFamily: Rubik
    fontSize: 48px
    fontWeight: 600
    lineHeight: 57.6px
  body:
    fontFamily: Rubik
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  purchase:
    fontFamily: Rubik
    fontSize: 14px
    fontWeight: 500
    lineHeight: 17.5px
    letterSpacing: 0.7px
  docs:
    fontFamily: Rubik
    fontSize: 40px
    fontWeight: 700
    lineHeight: 46px
    letterSpacing: -0.8px
  docs-lead:
    fontFamily: Rubik
    fontSize: 17px
    fontWeight: 400
    lineHeight: 25.5px
  setup:
    fontFamily: Rubik
    fontSize: 20px
    fontWeight: 600
    lineHeight: 30px
  code:
    fontFamily: Roboto Mono
    fontSize: 13px
    fontWeight: 400
    lineHeight: 18.85px
rounded:
  panel: 16px
  inner: 14px
  plan: 18px
  pill: 999px
spacing:
  divider: 3px
  outline: 4px
  backing: 8px
  actions: 12px
  band: 16px
  page: 24px
  compact: 28px
  grid: 32px
  rate-gap: 48px
  section: 64px
components:
  header:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    height: 80px
    padding: 8px 24px
  nav-link:
    typography: '{typography.nav}'
    textColor: '{colors.ink}'
    height: 40px
    padding: 10px 6px
  header-action:
    typography: '{typography.compact}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    height: 39.5px
    padding: 7px 14px
  button-primary:
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    height: 45.16px
    padding: 9.8175px 22.44px
  button-secondary:
    typography: '{typography.button}'
    textColor: '{colors.line}'
    backgroundColor: '{colors.yellow}'
    rounded: '{rounded.pill}'
    height: 45.16px
    padding: 9.8175px 22.44px
  action-wide:
    typography: '{typography.wide}'
    textColor: '{colors.line}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    height: 53.03px
    padding: 11.9px 27.2px
  headline:
    typography: '{typography.display}'
    textColor: '{colors.ink}'
  summary:
    typography: '{typography.lead}'
    textColor: '{colors.ink}'
  pricing-title:
    typography: '{typography.price-title}'
    textColor: '{colors.ink}'
  pricing-intro:
    typography: '{typography.intro}'
    textColor: '{colors.ink}'
  interval:
    typography: '{typography.billing}'
    textColor: '{colors.line}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.pill}'
    height: 30px
  selected:
    typography: '{typography.billing}'
    textColor: '{colors.surface}'
    backgroundColor: '{colors.line}'
    rounded: '{rounded.pill}'
    height: 24px
    padding: 3px 8.35px 3px 9.65px
  alternative:
    typography: '{typography.billing}'
    textColor: '{colors.line}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.pill}'
    height: 24px
    padding: 3px 9.65px 3px 8.35px
  plan-card:
    typography: '{typography.body}'
    textColor: '{colors.line}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.plan}'
  plan-free:
    typography: '{typography.plan}'
    textColor: '{colors.line}'
    backgroundColor: '{colors.lime}'
    rounded: '{rounded.inner}'
    padding: 16px 32px
  plan-team:
    typography: '{typography.plan}'
    textColor: '{colors.line}'
    backgroundColor: '{colors.yellow}'
    rounded: '{rounded.inner}'
    padding: 16px 32px
  plan-business:
    typography: '{typography.plan}'
    textColor: '{colors.line}'
    backgroundColor: '{colors.orange}'
    rounded: '{rounded.inner}'
    padding: 16px 32px
  plan-custom:
    typography: '{typography.plan}'
    textColor: '{colors.line}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.inner}'
    padding: 16px 32px
  plan-body:
    typography: '{typography.body}'
    textColor: '{colors.line}'
    backgroundColor: '{colors.surface}'
    padding: 16px 32px 32px
  price:
    typography: '{typography.amount}'
    textColor: '{colors.line}'
  price-wide:
    typography: '{typography.amount-wide}'
    textColor: '{colors.line}'
  plan-action:
    typography: '{typography.purchase}'
    textColor: '{colors.surface}'
    backgroundColor: '{colors.line}'
    rounded: '{rounded.pill}'
    height: 39.5px
    padding: 7px 14px
  docs-title:
    typography: '{typography.docs}'
    textColor: '{colors.docs-ink}'
    backgroundColor: '{colors.surface}'
  docs-summary:
    typography: '{typography.docs-lead}'
    textColor: '{colors.text-secondary}'
  docs-panel:
    typography: '{typography.setup}'
    textColor: '{colors.docs-ink}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.panel}'
    padding: 24px 28px
  docs-line:
    backgroundColor: '{colors.docs-edge}'
  docs-night:
    typography: '{typography.docs}'
    textColor: '{colors.surface}'
    backgroundColor: '{colors.night}'
  docs-night-summary:
    typography: '{typography.docs-lead}'
    textColor: '{colors.night-muted}'
  docs-night-panel:
    typography: '{typography.setup}'
    textColor: '{colors.night-ink}'
    backgroundColor: '{colors.night-panel}'
    rounded: '{rounded.panel}'
    padding: 24px 28px
  docs-night-line:
    backgroundColor: '{colors.night-edge}'
  command:
    typography: '{typography.code}'
    textColor: '{colors.docs-ink}'
    padding: 7.2px 12px
---

## Overview

Sentry puts a large illustrated scene directly under a tightly spaced title. At desktop width the short description fits beside the first line of lettering. Pricing keeps the same heavy outlines and bright fills. The documentation page trades those outlines for quiet hairlines.

## Colors

### Marketing

- **Canvas** (`{colors.canvas}`): Background of the homepage and pricing.
- **Ink** (`{colors.ink}`): Display lettering and navigation.
- **Line** (`{colors.line}`): Outlines, backing plates and plan text.
- **Surface** (`{colors.surface}`): Cards and unselected billing option.
- **Primary** (`{colors.primary}`): Main action face.
- **On primary** (`{colors.on-primary}`): Action label.
- **Yellow** (`{colors.yellow}`): Secondary action and second tier.
- **Lime** (`{colors.lime}`): First plan header.
- **Orange** (`{colors.orange}`): Third plan header.

### Documentation

- **Docs ink** (`{colors.docs-ink}`): Light documentation title.
- **Text secondary** (`{colors.text-secondary}`): Documentation summary.
- **Docs edge** (`{colors.docs-edge}`): Light setup panel border.
- **Night** (`{colors.night}`): Dark documentation background.
- **Night panel** (`{colors.night-panel}`): Dark setup panel.
- **Night ink** (`{colors.night-ink}`): Dark setup text.
- **Night muted** (`{colors.night-muted}`): Dark documentation summary.
- **Night edge** (`{colors.night-edge}`): Dark panel border.

## Typography

Set the poster lettering in uppercase WonkyChonk at weight 400. Size lines independently to fill their allotted width. The homepage uses 70% leading and the pricing title uses 90%. Keep the second homepage line slightly tilted. Rubik provides the bold description, tracked uppercase controls and regular feature copy. Roboto Mono appears in documentation commands.

| Role | Family | Size / line | Weight | Tracking | Use |
|---|---|---|---|---|---|
| `{typography.display}` | WonkyChonk | 300.8px / 210.56px | 400 | normal | First line |
| `{typography.second}` | WonkyChonk | 295.638px / 206.946px | 400 | normal | Tilted second line |
| `{typography.tablet}` | WonkyChonk | 214.724px / 150.307px | 400 | normal | Tablet first line |
| `{typography.phone}` | WonkyChonk | 132.6px / 92.82px | 400 | normal | Compact first line |
| `{typography.phone-second}` | WonkyChonk | 113.471px / 79.4296px | 400 | normal | Compact second line |
| `{typography.section}` | WonkyChonk | 116.406px / 81.4841px | 400 | normal | Supporting title |
| `{typography.lead}` | Rubik | 18px / 20.25px | 700 | -0.594px | Hero summary |
| `{typography.tablet-lead}` | Rubik | 24px / 27.6px | 700 | -0.6px | Tablet summary |
| `{typography.phone-lead}` | Rubik | 23.4px / 26.91px | 700 | -0.585px | Phone summary |
| `{typography.nav}` | Rubik | 14px / 20px | 500 | normal | Navigation |
| `{typography.compact}` | Rubik | 14px / 17.5px | 700 | 0.7px | Header action |
| `{typography.button}` | Rubik | 14.025px / 17.5312px | 700 | 0.70125px | Hero action |
| `{typography.wide}` | Rubik | 17px / 21.25px | 700 | 0.85px | Stacked action |
| `{typography.price-title}` | WonkyChonk | 147.514px / 132.763px | 400 | normal | First pricing line |
| `{typography.price-middle}` | WonkyChonk | 119.104px / 107.194px | 400 | normal | Second pricing line |
| `{typography.price-end}` | WonkyChonk | 92.1289px / 82.916px | 400 | normal | Third pricing line |
| `{typography.price-tablet}` | WonkyChonk | 112px / 100.8px | 400 | normal | Tablet pricing |
| `{typography.price-phone}` | WonkyChonk | 52.438px / 47.1942px | 400 | normal | Phone pricing |
| `{typography.intro}` | Rubik | 18px / 20.7px | 700 | -0.45px | Pricing summary |
| `{typography.billing}` | Rubik | 12px / 18px | 700 | 0.6px | Interval labels |
| `{typography.plan}` | Rubik | 20px / 26px | 500 | normal | Plan name |
| `{typography.plan-phone}` | Rubik | 18px / 23.4px | 500 | normal | Compact plan |
| `{typography.amount}` | Rubik | 36px / 43.2px | 600 | normal | Monthly rate |
| `{typography.amount-wide}` | Rubik | 48px / 57.6px | 600 | normal | Rate in wider cards |
| `{typography.body}` | Rubik | 16px / 24px | 400 | normal | Plan description and benefits |
| `{typography.purchase}` | Rubik | 14px / 17.5px | 500 | 0.7px | Plan action |
| `{typography.docs}` | Rubik | 40px / 46px | 700 | -0.8px | Documentation heading |
| `{typography.docs-lead}` | Rubik | 17px / 25.5px | 400 | normal | Documentation summary |
| `{typography.setup}` | Rubik | 20px / 30px | 600 | normal | Setup card title |
| `{typography.code}` | Roboto Mono | 13px / 18.85px | 400 | normal | Command |

## Layout

### Opening
The 1024px desktop wrapper contains a 976px stage. The first word occupies a 698px box beside a 240px text column. Start the text just above the lettering. Stack the two actions with a 12px gap. The second line spans roughly 974px after rotation. Bring the drawing in front of its lower edge.

### Pricing
Begin 16px below the header. Fit the three title lines to 669px beside an illustration. Leave 32px before the summary and another 32px before the plans. Four 220px cards with 32px gaps fill the 976px interior. Each card has a 148px text measure. The first row reaches about 715px high.

### Spacing

- `{spacing.divider}` (3px)
- `{spacing.outline}` (4px)
- `{spacing.backing}` (8px)
- `{spacing.actions}` (12px)
- `{spacing.band}` (16px)
- `{spacing.page}` (24px)
- `{spacing.compact}` (28px)
- `{spacing.grid}` (32px)
- `{spacing.rate-gap}` (48px)
- `{spacing.section}` (64px)

## Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| Billing | 4px 4px 0 #000 | Backing under the interval switch |
| Actions | 8px 8px 0 #000 | Fixed backing under the colored face |
| Plans | 8px 8px 0 #000 | Black plate behind each plan |
| Documentation | Fine outline | Setup instructions |

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.panel}` | 16px | Setup panel |
| `{rounded.inner}` | 14px | Top corners inside plan border |
| `{rounded.plan}` | 18px | Plan shell |
| `{rounded.pill}` | 999px | Actions and billing switch |

## Components

### Navigation and actions
An 80px header holds 40px navigation links. A 4px outline encloses the compact pink action with 7px by 14px padding. The hero pair uses larger internal space and a 999px radius. Its black backing stays at an 8px offset while the face travels 4px right and down on hover. Use a 300ms translate transition with cubic-bezier(.34,1.7,.5,1). The pricing link retains its dark text on hover.

### Focus and press
Keyboard focus draws a 4px solid #724eff outline around the action and billing switch. Navigation links have the same outline with a 2px offset. Holding the primary action down moves its face 8px in both directions and changes pink to #e5e5e5. Releasing outside the link restores its resting position and fill. At 390px Escape closes the menu and returns to the page.

### Billing
The 172px by 30px switch has a 3px outline and a 4px backing offset. A black slider under the selected monthly label reverses the text to white. Place it to the right of the summary on desktop and beneath the copy at narrower widths.

The switch face moves 2px down and right on hover. Choosing annual billing moves the black selection to the right and widens it from about 85px to 92px. The monthly label turns black and paid rates update. Selecting monthly billing reverses these changes.

### Plan comparison
Give each 18px corner a 4px outline around a 14px inner curve. Use a colored heading band with 16px by 32px padding and a 3px divider above the white body. Set the rate 16px below the rule. Leave 48px between rate and description. An 84px by 3px rule separates the description from the benefits with 24px on either side. Leave 8px between bullets. On phones repeat the amount at the end of the title band.

### Documentation
The 64px documentation header precedes a centered heading and summary. A 960px setup panel uses 24px by 28px padding and a 16px gap. Both themes retain the 1px border and the same font sizes. The documentation title keeps its 40px size at 390px and wraps to two lines.

## Do's and Don'ts

### Do
- Fit the title lines to the scene and preserve the large silhouette at phone width.
- Keep the dark backing stationary while the action face moves.
### Don't
- Avoid softening the outlines or shading the white plan bodies.
- Avoid reusing poster lettering for long descriptions.

## Responsive Behavior

### Breakpoints

| Viewport | Layout | Details |
|---|---|---|
| 1440px | Copy beside the first line | Four 220px plans with 36px rates. |
| 1280px | Four plans | At 1279px two 472px plans share the row with a 32px gap. |
| 1023px | Menu and centered introduction | At 1024px the links and side column return. |
| 768px | Copy below the illustration | Center the two actions in one row. Two 340px plan columns use 48px rates. |
| 640px | Two 276px plans | At 639px the actions stack, only the first plan body is open and the other bands are about 63px tall with 16px gaps. |
| 390px | Stacked 334px actions | Use 28px side margins, one plan per row and 18px plan titles. |

## Iteration Guide

1. Fit the display silhouette around the copy.
2. Check the offset plates at rest and on hover.
3. Test the largest amount in the phone header and in the smaller desktop body.

## Known Gaps

- The marketing pages retain their light background with a dark preference. Documentation supports both themes.
- Animation sequences, personalized dashboards, checkout and calculated usage charges are outside this guide.
