---
version: "1"
name: Replit
description: A warm developer workspace pairs a large, closely spaced headline with a quiet prompt field. Orange separates account actions
  from the highlighted subscription tier.
colors:
  canvas: '#faf6f1'
  ink: '#37383c'
  primary: '#ff3c00'
  on-primary: '#ffffff'
  surface: '#f5f5f3'
  line: '#e0ded9'
  input: '#28292c'
  section: '#312e2e'
  pricing: '#f6f5f4'
  body: '#18191b'
  text-secondary: '#55585e'
  yearly: '#36373b'
  nav-hover: '#2c2e31'
  year-fill: '#fefefd'
  plan-line: '#e8e7e3'
  pro: '#f2f5f8'
  pro-ink: '#21364c'
  pro-action: '#1b8dff'
  pro-label: '#fcfcfc'
  enterprise: '#f6f6f4'
  enterprise-ink: '#313337'
  saving: '#f3e2dc'
  saving-text: '#693023'
  monthly: '#edece8'
  core: '#f9f1ee'
  core-edge: '#ff3b00'
  core-ink: '#50241b'
  purchase: '#f03800'
  on-purchase: '#fff9f7'
typography:
  narrow:
    fontFamily: Replit Diatype
    fontSize: 32px
    fontWeight: 400
    lineHeight: 32px
    letterSpacing: -1.92px
  pricing-narrow:
    fontFamily: Replit Diatype
    fontSize: 60px
    fontWeight: 400
    lineHeight: 60px
    letterSpacing: -3.6px
  faq:
    fontFamily: Replit Diatype
    fontSize: 32px
    fontWeight: 460
    lineHeight: 40px
  question:
    fontFamily: Replit Diatype
    fontSize: 20px
    fontWeight: 460
    lineHeight: 28px
  heading:
    fontFamily: Replit Diatype
    fontSize: 64px
    fontWeight: 400
    lineHeight: 64px
    letterSpacing: -3.84px
  section:
    fontFamily: Replit Diatype
    fontSize: 68.92px
    fontWeight: 400
    lineHeight: 68.92px
    letterSpacing: -4.1352px
  plan:
    fontFamily: Replit Diatype
    fontSize: 32px
    fontWeight: 700
    lineHeight: 40px
  body:
    fontFamily: Replit Diatype
    fontSize: 14px
    fontWeight: 400
  nav:
    fontFamily: Replit Diatype
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
  button:
    fontFamily: Replit Diatype
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
    letterSpacing: -0.28px
  login:
    fontFamily: Replit Diatype
    fontSize: 13.3333px
    fontWeight: 400
  frequency:
    fontFamily: Replit Diatype
    fontSize: 14px
    fontWeight: 460
    lineHeight: 21px
  currency:
    fontFamily: Replit Diatype
    fontSize: 12px
    fontWeight: 400
    lineHeight: 18px
rounded:
  small: 6px
  medium: 8px
  large: 16px
  composer: 20px
spacing:
  inline: 2px
  input: 6px
  tab: 8px
  feature-gap: 12px
  grid-gap: 16px
  plan-inset: 20px
  plan-gap: 24px
  toolbar-room: 48px
components:
  header:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    height: 80px
  nav-link-hover:
    typography: '{typography.nav}'
    textColor: '{colors.nav-hover}'
    rounded: '{rounded.small}'
    height: 36px
    padding: 8px 12px
  nav-link:
    typography: '{typography.nav}'
    textColor: '{colors.ink}'
    rounded: '{rounded.small}'
    height: 36px
    padding: 8px 12px
  button-primary:
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.medium}'
    height: 38px
    padding: 8px 12px
  login:
    typography: '{typography.login}'
    textColor: '{colors.ink}'
    rounded: '{rounded.medium}'
    height: 38px
    padding: 0px 12px
  page-title:
    typography: '{typography.heading}'
    textColor: '{colors.ink}'
  section-title:
    typography: '{typography.section}'
    textColor: '{colors.section}'
  composer:
    textColor: '{colors.input}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.composer}'
    padding: 12px 12px 48px
  prompt:
    typography: '{typography.body}'
    textColor: '{colors.input}'
    padding: 6px 6px 0px
  pricing-page:
    typography: '{typography.body}'
    textColor: '{colors.body}'
    backgroundColor: '{colors.pricing}'
  interval-group:
    rounded: '{rounded.medium}'
    height: 32px
  month:
    typography: '{typography.frequency}'
    textColor: '{colors.text-secondary}'
    backgroundColor: '{colors.monthly}'
    rounded: '{rounded.small}'
    height: 32px
    padding: 0px 8px
  year:
    typography: '{typography.frequency}'
    textColor: '{colors.yearly}'
    backgroundColor: '{colors.year-fill}'
    rounded: '{rounded.small}'
    height: 32px
    padding: 0px 8px
  plan-card:
    textColor: '{colors.core-ink}'
    backgroundColor: '{colors.core}'
    rounded: '{rounded.large}'
    padding: 20px
  plan-heading:
    typography: '{typography.plan}'
    textColor: '{colors.core-ink}'
  price-context:
    typography: '{typography.currency}'
    textColor: '{colors.core-ink}'
  plan-pro:
    textColor: '{colors.pro-ink}'
    backgroundColor: '{colors.pro}'
    rounded: '{rounded.large}'
    padding: 20px
  plan-enterprise:
    textColor: '{colors.enterprise-ink}'
    backgroundColor: '{colors.enterprise}'
    rounded: '{rounded.large}'
    padding: 20px
  pro-action:
    typography: '{typography.frequency}'
    textColor: '{colors.pro-label}'
    backgroundColor: '{colors.pro-action}'
    rounded: '{rounded.small}'
    height: 32px
    padding: 0px 8px
  enterprise-action:
    typography: '{typography.frequency}'
    textColor: '{colors.enterprise}'
    backgroundColor: '{colors.enterprise-ink}'
    rounded: '{rounded.small}'
    height: 32px
    padding: 0px 8px
  contact-action:
    typography: '{typography.frequency}'
    textColor: '{colors.enterprise-ink}'
    rounded: '{rounded.small}'
    height: 32px
    padding: 0px 8px
  credit-picker:
    typography: '{typography.nav}'
    textColor: '{colors.yearly}'
    rounded: '{rounded.small}'
    height: 32px
    padding: 8px 10px
  credit-discount:
    typography: '{typography.currency}'
    textColor: '{colors.saving-text}'
    backgroundColor: '{colors.saving}'
    rounded: '{rounded.small}'
    padding: 0px 4px
  faq-title:
    typography: '{typography.faq}'
    textColor: '{colors.ink}'
  faq-row:
    typography: '{typography.question}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.pricing}'
    rounded: '{rounded.small}'
    padding: 16px 24px
  plan-action:
    typography: '{typography.frequency}'
    textColor: '{colors.on-purchase}'
    backgroundColor: '{colors.purchase}'
    rounded: '{rounded.small}'
    height: 32px
    padding: 0px 8px
---

## Overview

The home page introduces an idea with a large regular-weight title and a shallow prompt field. Pricing repeats the display treatment above a much denser comparison. The highlighted Core plan uses a warm fill, darker copy and a stronger action color than the surrounding header.

## Colors

### Homepage

- **Canvas** (`{colors.canvas}`): Warm background of the top bar.
- **Ink** (`{colors.ink}`): Navigation and large display text.
- **Primary** (`{colors.primary}`): Sign-up fill.
- **On primary** (`{colors.on-primary}`): Sign-up text.
- **Surface** (`{colors.surface}`): Prompt field surface.
- **Line** (`{colors.line}`): Hairline around the composer.
- **Input** (`{colors.input}`): Prompt text.
- **Section** (`{colors.section}`): Large secondary headings.

### Plans

- **Pricing** (`{colors.pricing}`): Pricing page background.
- **Body** (`{colors.body}`): Pricing page text.
- **Text secondary** (`{colors.text-secondary}`): Monthly option in the yearly view.
- **Yearly** (`{colors.yearly}`): Selected yearly option.
- **Nav hover** (`{colors.nav-hover}`): Hovered pricing link.
- **Year fill** (`{colors.year-fill}`): Selected yearly chip.
- **Plan line** (`{colors.plan-line}`): Thin edge on the adjacent tiers.
- **Pro** (`{colors.pro}`): Cool background for Pro.
- **Pro ink** (`{colors.pro-ink}`): Pro headings and feature text.
- **Pro action** (`{colors.pro-action}`): Pro upgrade action.
- **Pro label** (`{colors.pro-label}`): Text on the blue upgrade action.
- **Enterprise** (`{colors.enterprise}`): Enterprise background and primary button label.
- **Enterprise ink** (`{colors.enterprise-ink}`): Enterprise copy and action fill.
- **Saving** (`{colors.saving}`): Savings tag fill.
- **Saving text** (`{colors.saving-text}`): Savings tag label.
- **Monthly** (`{colors.monthly}`): Monthly option fill.
- **Core** (`{colors.core}`): Warm background of the highlighted plan.
- **Core edge** (`{colors.core-edge}`): Highlighted plan border.
- **Core ink** (`{colors.core-ink}`): Plan copy on the tinted panel.
- **Purchase** (`{colors.purchase}`): Filled action inside the highlighted tier.
- **On purchase** (`{colors.on-purchase}`): Warm white label on that action.

## Typography

Use Replit Diatype for the display and utility tiers. The main title has negative tracking equal to six percent of the font size. The secondary home heading follows that proportion at the observed desktop width. The interval label uses 460, between a regular nav label and a medium sign-up label. Preserve the browser’s normal line height where the token omits a value.

### Hierarchy

| Role | Size | Weight | Line height | Use |
|---|---|---|---|---|
| `{typography.narrow}` | 32px | 400 | 32px | Compact home title. |
| `{typography.pricing-narrow}` | 60px | 400 | 60px | Compact pricing title. |
| `{typography.faq}` | 32px | 460 | 40px | FAQ heading. |
| `{typography.question}` | 20px | 460 | 28px | Disclosure label. |
| `{typography.heading}` | 64px | 400 | 64px | Page title. |
| `{typography.section}` | 68.92px | 400 | 68.92px | Home section heading at desktop width. |
| `{typography.plan}` | 32px | 700 | 40px | Highlighted plan name. |
| `{typography.body}` | 14px | 400 | normal | Pricing body. |
| `{typography.nav}` | 14px | 400 | 21px | Header links. |
| `{typography.button}` | 14px | 500 | 20px | Sign-up label. |
| `{typography.login}` | 13.3333px | 400 | normal | Log-in label. |
| `{typography.frequency}` | 14px | 460 | 21px | Billing choices. |
| `{typography.currency}` | 12px | 400 | 18px | Currency and small price information. |

## Layout

### Prompt area
The desktop composer measures 650 × 86px including a one-pixel outline. Its 648 × 84px interior reserves 48px at the bottom. Horizontal padding of 12px leaves 624px for a 24px text area. Each category occupies a 96px slot with 4px between slots. Center a 48px square with a 16px radius and a one-pixel outline above a 12/18 label. Five categories fit across the desktop opening. Three are visible at phone width. On desktop, example prompts sit below in a row of 32px-high buttons with 6px corners.

The empty composer has a plus on the left and a faded, circular forward arrow on the right. Both controls measure 32px and sit 8px above the inside edge. Leave 16px between the composer and the category shortcuts.

### Pricing grid
Three approximately 423px columns share a 1300px strip with 16px gutters. The highlighted card measured 458px tall. Its border and 20px horizontal insets leave about 381px for the action. Internal groups have 24px gaps. Related features are separated by 12px.

### Spacing

- `{spacing.inline}` (2px)
- `{spacing.input}` (6px)
- `{spacing.tab}` (8px)
- `{spacing.feature-gap}` (12px)
- `{spacing.grid-gap}` (16px)
- `{spacing.plan-inset}` (20px)
- `{spacing.plan-gap}` (24px)
- `{spacing.toolbar-room}` (48px)

## Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| Header | Warm cream | Navigation and account actions |
| Prompt | Thin neutral outline | Writing surface |
| Core | Orange edge and peach fill | Highlighted subscription |

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.small}` | 6px | Navigation, interval options and the plan action |
| `{rounded.medium}` | 8px | Header actions and the billing group |
| `{rounded.large}` | 16px | Highlighted plan |
| `{rounded.composer}` | 20px | Prompt container |

## Components

### Navigation and account
An 80px header contains 36px-high links. The 38px account pair uses matching corner radii. Log in has a transparent background and 12px horizontal padding. Sign up adds 8px of vertical padding and an orange fill. Their desktop widths were approximately 70px and 71px.

On the pricing link, hover shifts the text from `{colors.ink}` to `{colors.nav-hover}` without an underline. Its transparent background has a 120ms ease-out transition. Menu triggers use a separate 200ms color transition.

### Composer
Use `{components.composer}` for the shell and `{components.prompt}` for the typing area. The shell border is `oklab(0.900509 -0.000313044 0.0074262)`. Keep the extra lower area available for tools even with one line of text.

### Pricing and billing
The interval field measures 238 × 32px. The observed yearly state pairs the selected label with a savings message 8px away. The monthly alternative occupies 78px and uses a soft neutral fill.

The highlighted plan uses a 16px corner radius, a one-pixel `{colors.core-edge}` boundary and `color(srgb 0.975316 0.944288 0.933006)` behind the copy. The original amount is struck through. Keep the reduced figure, currency and annual billing explanation together. Preserve the small context line when the value wraps.

The Pro card has a blue-grey surface and a blue action. Its 32px credit picker sits directly above the action. The yearly selection adds a small savings tag with 4px horizontal padding. Selecting Monthly removes the annual wording, original-price strike and savings tag. Changing the allowance in the yearly view updates the credit label, savings tag, original rate and discounted rate in the same card. Each menu option groups the allowance, effective monthly amount and savings. The Enterprise card replaces the rate with a custom quote and pairs an outlined contact action with a solid charcoal action.

The quoted price and benefits both use the small 12px text. Rows reserve 28px before the feature label. Keep the call to action at the bottom across equal-height cards.

The plan action spans the inner width. Use a 32px height, 8px inline padding and a 2px content gap. This variant has a smaller radius and deeper orange than the sign-up control.

### FAQ
The 32px heading precedes rows with a 20px question and 16px by 24px padding. Opening the credits question revealed its answer and expanded the row from 60px to 153px in the desktop view.

## Do's and Don'ts

### Do

- Keep the original and discounted amounts adjacent and label the billing period explicitly.
- Preserve the separate colors of the account action, plan edge and purchase action.

### Don't

- Avoid using the heavy plan name weight on page titles.
- Avoid filling the reserved tool area with placeholder text.

## Responsive Behavior

### Breakpoints

| Viewport | Layout | Details |
|---|---|---|
| 1920px home | Centered composer | 650px shell and a large tightly set title. |
| 1440px and 1920px pricing | Three plan columns | The billing control sits above the comparison. |
| 768px | Single column, 64px header | The home title drops to 32px and the pricing title to 60px. The composer retains its 650px width. |
| 390px | Single column with 16px margins | With a 15px scrollbar the 343px composer has a 317px text area. Core shortens to 388px while Pro and Enterprise remain 458px. |

## Iteration Guide

1. Start with the regular display style and test line breaks with the intended font.
2. Fit the account pair to the header, then check the independent plan action against the inner width.
3. Test multiline prices and longer feature descriptions. Check that the bottom actions stay aligned across the desktop row.

## Known Gaps

- Checkout, payment confirmation and the authenticated workspace remain outside this guide.
- The homepage and pricing page kept their light surfaces with a dark device preference. The exact transition widths between the observed layouts remain unconfirmed.
