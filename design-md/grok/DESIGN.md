---
version: '1'
name: Grok-design-analysis
description: Grok puts a short question above a warm, rounded message box. Faint suggestions keep the page quiet. The plans view gives more space to prices and uses blue to pick out the featured option.
colors:
  primary: '#2c2c2b'
  on-primary: '#ffffff'
  canvas: '#f9f8f7'
  ink: '#2c2c2b'
  surface: '#fefefc'
  line: '#e6e5e3'
  text-secondary: '#2c2c2b9d'
  attach: '#2b1c0014'
  inactive: '#2c2c2b70'
  send: '#1084fe'
  sheet: '#ffffff'
  plan-ink: '#000000'
  plan: '#f9f8f7'
  plan-note: '#666666'
  toggle: '#0000000a'
  selected: '#ffffff'
  plan-action: '#0000000d'
  plan-hover: '#0000001a'
  badge: '#0890ff'
  badge-fill: '#0890ff1f'
  mobile-track: '#00000014'
  primary-dark: '#e6e5e3'
  on-primary-dark: '#1e1d1d'
  canvas-dark: '#1e1d1d'
  ink-dark: '#e6e5e3'
  surface-dark: '#191919'
  line-dark: '#383836'
  text-secondary-dark: '#e6e5e3a5'
  attach-dark: '#ffffff14'
  inactive-dark: '#e6e5e377'
  sheet-dark: '#141414'
  plan-ink-dark: '#ffffff'
  plan-dark: '#ffffff0a'
  plan-note-dark: '#999999'
  toggle-dark: '#ffffff0d'
  selected-dark: '#ffffff1a'
  plan-action-dark: '#262626'
  mobile-track-dark: '#ffffff14'
  mobile-selected-dark: '#ffffff33'
  send-dark: '#1084fe'
  product: '#0a0a0a'
  product-label: '#fdfdfc'
  column: '#818180'
  row: '#4d4d4c'
  primary-hover: '#40403e'
  outline-hover: '#2b1c000d'
  primary-hover-dark: '#f8f8f7'
  outline-hover-dark: '#ffffff0f'
typography:
  question:
    fontFamily: X-VF Display
    fontSize: 28px
    fontWeight: 525
  body:
    fontFamily: X-VF
    fontSize: 15px
    fontWeight: 425
    lineHeight: 24px
    letterSpacing: 0.0405px
  button:
    fontFamily: X-VF
    fontSize: 15px
    fontWeight: 525
    lineHeight: 22px
    letterSpacing: 0.0405px
  plans-title:
    fontFamily: X-VF
    fontSize: 30px
    fontWeight: 400
    lineHeight: 36px
  tab:
    fontFamily: X-VF
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
  plan-name:
    fontFamily: X-VF
    fontSize: 15px
    fontWeight: 500
    lineHeight: 20px
  price:
    fontFamily: X-VF
    fontSize: 44px
    fontWeight: 400
    lineHeight: 44px
    letterSpacing: -0.176px
  period:
    fontFamily: X-VF
    fontSize: 13px
    fontWeight: 400
    lineHeight: 16px
    letterSpacing: 0.2px
  caption:
    fontFamily: X-VF
    fontSize: 13px
    fontWeight: 400
    lineHeight: 16px
  limit:
    fontFamily: X-VF
    fontSize: 26px
    fontWeight: 500
    lineHeight: 32px
  feature:
    fontFamily: X-VF
    fontSize: 13px
    fontWeight: 400
    lineHeight: 16px
    letterSpacing: -0.4px
  badge:
    fontFamily: X-VF
    fontSize: 12px
    fontWeight: 500
    lineHeight: 20px
  mobile-period:
    fontFamily: X-VF
    fontSize: 14px
    fontWeight: 400
    lineHeight: 16px
  product-nav:
    fontFamily: xVf
    fontSize: 14px
    fontWeight: 550
    lineHeight: 24px
    letterSpacing: -0.2px
  product-title:
    fontFamily: xVf
    fontSize: 68px
    fontWeight: 525
    lineHeight: 69.36px
    letterSpacing: -0.68px
  product-phone:
    fontFamily: xVf
    fontSize: 44px
    fontWeight: 525
    lineHeight: 44.88px
    letterSpacing: -0.44px
  product-action:
    fontFamily: xVf
    fontSize: 14px
    fontWeight: 550
    lineHeight: 19.6px
    letterSpacing: -0.2px
  column:
    fontFamily: xVf
    fontSize: 13px
    fontWeight: 400
    lineHeight: 20.15px
  row:
    fontFamily: xVf
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21.7px
rounded:
  suggestion: 10px
  plan: 20px
  sheet: 24px
  composer: 29px
  pill: 999px
  track: 9999px
spacing:
  tight: 2px
  small: 4px
  icon: 6px
  control: 8px
  gutter: 12px
  card: 16px
  action: 20px
  section: 24px
components:
  header:
    backgroundColor: '{colors.canvas}'
    textColor: '{colors.ink}'
    typography: '{typography.body}'
    height: 56px
  button-primary:
    backgroundColor: '{colors.primary}'
    textColor: '{colors.on-primary}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 0px 12px
    height: 36px
  button-outline:
    textColor: '{colors.ink}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 0px 12px
    height: 36px
  question:
    textColor: '{colors.ink}'
    typography: '{typography.question}'
  composer:
    backgroundColor: '{colors.surface}'
    textColor: '{colors.ink}'
    typography: '{typography.body}'
    rounded: '{rounded.composer}'
    padding: 12px
  attach:
    backgroundColor: '{colors.attach}'
    textColor: '{colors.ink}'
    rounded: '{rounded.pill}'
    height: 32px
    width: 32px
  send-empty:
    backgroundColor: '{colors.canvas}'
    textColor: '{colors.inactive}'
    rounded: '{rounded.pill}'
    height: 32px
    width: 32px
  send-ready:
    backgroundColor: '{colors.send}'
    textColor: '{colors.on-primary}'
    rounded: '{rounded.pill}'
    height: 32px
    width: 32px
  suggestion:
    textColor: '{colors.text-secondary}'
    typography: '{typography.body}'
    rounded: '{rounded.suggestion}'
    height: 48px
  plan-sheet:
    backgroundColor: '{colors.sheet}'
    textColor: '{colors.plan-ink}'
    typography: '{typography.plans-title}'
    rounded: '{rounded.sheet}'
  toggle:
    backgroundColor: '{colors.toggle}'
    textColor: '{colors.plan-ink}'
    typography: '{typography.tab}'
    rounded: '{rounded.track}'
    padding: 2px
  toggle-option:
    backgroundColor: '{colors.selected}'
    textColor: '{colors.plan-ink}'
    typography: '{typography.tab}'
    rounded: '{rounded.track}'
    padding: 3px 12px
  plan-card:
    backgroundColor: '{colors.plan}'
    textColor: '{colors.plan-ink}'
    typography: '{typography.plan-name}'
    rounded: '{rounded.plan}'
    padding: 16px
  price:
    textColor: '{colors.plan-ink}'
    typography: '{typography.price}'
  period:
    textColor: '{colors.plan-note}'
    typography: '{typography.period}'
  plan-action:
    backgroundColor: '{colors.plan-action}'
    textColor: '{colors.plan-ink}'
    typography: '{typography.plan-name}'
    rounded: '{rounded.track}'
    padding: 0px 20px
    height: 40px
  plan-action-hover:
    backgroundColor: '{colors.plan-hover}'
    textColor: '{colors.plan-ink}'
    typography: '{typography.plan-name}'
    rounded: '{rounded.track}'
    padding: 0px 20px
    height: 40px
  featured-action:
    textColor: '{colors.on-primary}'
    typography: '{typography.plan-name}'
    rounded: '{rounded.track}'
    padding: 0px 20px
    height: 40px
  badge:
    backgroundColor: '{colors.badge-fill}'
    textColor: '{colors.badge}'
    typography: '{typography.badge}'
    rounded: '{rounded.track}'
    padding: 2px 8px
  allocation:
    textColor: '{colors.plan-ink}'
    typography: '{typography.limit}'
  benefit:
    textColor: '{colors.plan-ink}'
    typography: '{typography.feature}'
  mobile-track:
    backgroundColor: '{colors.mobile-track}'
    textColor: '{colors.plan-ink}'
    typography: '{typography.plan-name}'
    rounded: '{rounded.track}'
    padding: 4px
    height: 44px
  mobile-tab:
    backgroundColor: '{colors.selected}'
    textColor: '{colors.plan-ink}'
    typography: '{typography.plan-name}'
    rounded: '{rounded.track}'
    height: 36px
  mobile-period:
    textColor: '{colors.plan-note}'
    typography: '{typography.mobile-period}'
    rounded: '{rounded.plan}'
    padding: 10px 14px
  send-ready-dark:
    backgroundColor: '{colors.send-dark}'
    textColor: '{colors.on-primary-dark}'
    rounded: '{rounded.pill}'
    height: 32px
    width: 32px
  mobile-tab-dark:
    backgroundColor: '{colors.mobile-selected-dark}'
    textColor: '{colors.plan-ink-dark}'
    typography: '{typography.plan-name}'
    rounded: '{rounded.track}'
    height: 36px
  product-title:
    textColor: '{colors.product}'
    typography: '{typography.product-title}'
  product-link:
    backgroundColor: '{colors.product}'
    textColor: '{colors.product-label}'
    typography: '{typography.product-action}'
    padding: 0px 16px
    height: 36px
  column:
    textColor: '{colors.column}'
    typography: '{typography.column}'
    padding: 12px 16px 10px
  row:
    textColor: '{colors.row}'
    typography: '{typography.row}'
  composer-dark:
    backgroundColor: '{colors.surface-dark}'
    textColor: '{colors.ink-dark}'
    typography: '{typography.body}'
    rounded: '{rounded.composer}'
    padding: 12px
  plan-dark:
    backgroundColor: '{colors.plan-dark}'
    textColor: '{colors.plan-ink-dark}'
    typography: '{typography.plan-name}'
    rounded: '{rounded.plan}'
    padding: 16px
  button-primary-hover:
    backgroundColor: '{colors.primary-hover}'
    textColor: '{colors.on-primary}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 0px 12px
    height: 36px
  button-outline-hover:
    textColor: '{colors.ink}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 0px 12px
    height: 36px
    backgroundColor: '{colors.outline-hover}'
  button-primary-dark:
    backgroundColor: '{colors.primary-dark}'
    textColor: '{colors.on-primary-dark}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 0px 12px
    height: 36px
  button-primary-hover-dark:
    backgroundColor: '{colors.primary-hover-dark}'
    textColor: '{colors.on-primary-dark}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 0px 12px
    height: 36px
  button-outline-dark:
    textColor: '{colors.ink-dark}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 0px 12px
    height: 36px
  button-outline-hover-dark:
    textColor: '{colors.ink-dark}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 0px 12px
    height: 36px
    backgroundColor: '{colors.outline-hover-dark}'
  header-dark:
    backgroundColor: '{colors.canvas-dark}'
    textColor: '{colors.ink-dark}'
    typography: '{typography.body}'
    height: 56px
  attach-dark:
    backgroundColor: '{colors.attach-dark}'
    textColor: '{colors.ink-dark}'
    rounded: '{rounded.pill}'
    height: 32px
    width: 32px
  send-empty-dark:
    backgroundColor: '{colors.canvas-dark}'
    textColor: '{colors.inactive-dark}'
    rounded: '{rounded.pill}'
    height: 32px
    width: 32px
  suggestion-dark:
    textColor: '{colors.text-secondary-dark}'
    typography: '{typography.body}'
    rounded: '{rounded.suggestion}'
    height: 48px
  plan-sheet-dark:
    backgroundColor: '{colors.sheet-dark}'
    textColor: '{colors.plan-ink-dark}'
    typography: '{typography.plans-title}'
    rounded: '{rounded.sheet}'
  toggle-dark:
    backgroundColor: '{colors.toggle-dark}'
    textColor: '{colors.plan-ink-dark}'
    typography: '{typography.tab}'
    rounded: '{rounded.track}'
    padding: 2px
  toggle-option-dark:
    backgroundColor: '{colors.selected-dark}'
    textColor: '{colors.plan-ink-dark}'
    typography: '{typography.tab}'
    rounded: '{rounded.track}'
    padding: 3px 12px
  period-dark:
    textColor: '{colors.plan-note-dark}'
    typography: '{typography.period}'
  plan-action-dark:
    backgroundColor: '{colors.plan-action-dark}'
    textColor: '{colors.plan-ink-dark}'
    typography: '{typography.plan-name}'
    rounded: '{rounded.track}'
    padding: 0px 20px
    height: 40px
  mobile-track-dark:
    backgroundColor: '{colors.mobile-track-dark}'
    textColor: '{colors.plan-ink-dark}'
    typography: '{typography.plan-name}'
    rounded: '{rounded.track}'
    padding: 4px
    height: 44px
  suggestion-hover:
    textColor: '{colors.ink}'
    typography: '{typography.body}'
    rounded: '{rounded.suggestion}'
    height: 48px
  suggestion-hover-dark:
    textColor: '{colors.ink-dark}'
    typography: '{typography.body}'
    rounded: '{rounded.suggestion}'
    height: 48px
---

## Overview

The chat page aligns the question, composer and suggested prompts in one column. Account controls stay at the top right. Pricing changes the geometry to a horizontal comparison with one continuous price baseline. Product pages use much larger headlines.

## Colors

### Interaction states

- **Outline hover dark** (`{colors.outline-hover-dark}`): Sign in under the pointer in dark mode
- **Primary hover dark** (`{colors.primary-hover-dark}`): Sign up under the pointer in dark mode
- **Outline hover** (`{colors.outline-hover}`): Sign in under the pointer
- **Primary hover** (`{colors.primary-hover}`): Sign up under the pointer

### Conversation

- **Primary** (`{colors.primary}`): Sign-up fill
- **On primary** (`{colors.on-primary}`): Sign-up label
- **Canvas** (`{colors.canvas}`): Chat page
- **Ink** (`{colors.ink}`): Main question and body
- **Surface** (`{colors.surface}`): Message field
- **Line** (`{colors.line}`): Field and sign-in border
- **Text secondary** (`{colors.text-secondary}`): Suggested prompts
- **Attach** (`{colors.attach}`): Attachment disk
- **Inactive** (`{colors.inactive}`): Inactive send arrow
- **Send** (`{colors.send}`): Send button with text entered

### Plans

- **Sheet** (`{colors.sheet}`): Plan chooser
- **Plan ink** (`{colors.plan-ink}`): Titles and prices
- **Plan** (`{colors.plan}`): Plan cards
- **Plan note** (`{colors.plan-note}`): Payment cadence
- **Toggle** (`{colors.toggle}`): Billing track
- **Selected** (`{colors.selected}`): Active cadence
- **Plan action** (`{colors.plan-action}`): Standard upgrade
- **Plan hover** (`{colors.plan-hover}`): Hovered standard upgrade
- **Badge** (`{colors.badge}`): Recommendation
- **Badge fill** (`{colors.badge-fill}`): Recommendation tint
- **Mobile track** (`{colors.mobile-track}`): Phone plan track

### Dark conversation

- **Primary dark** (`{colors.primary-dark}`): Sign-up fill at night
- **On primary dark** (`{colors.on-primary-dark}`): Sign-up text at night
- **Canvas dark** (`{colors.canvas-dark}`): Dark chat page
- **Ink dark** (`{colors.ink-dark}`): Light prompt title
- **Surface dark** (`{colors.surface-dark}`): Recessed message field
- **Line dark** (`{colors.line-dark}`): Dark field edge
- **Text secondary dark** (`{colors.text-secondary-dark}`): Dark-mode suggestions
- **Attach dark** (`{colors.attach-dark}`): Attachment on dark
- **Inactive dark** (`{colors.inactive-dark}`): Inactive arrow on dark

### Dark plans

- **Sheet dark** (`{colors.sheet-dark}`): Dark plan chooser
- **Plan ink dark** (`{colors.plan-ink-dark}`): Plan titles on dark
- **Plan dark** (`{colors.plan-dark}`): Translucent plan fill
- **Plan note dark** (`{colors.plan-note-dark}`): Cadence on dark
- **Toggle dark** (`{colors.toggle-dark}`): Dark billing track
- **Selected dark** (`{colors.selected-dark}`): Dark selected cadence
- **Plan action dark** (`{colors.plan-action-dark}`): Dark standard upgrade
- **Mobile track dark** (`{colors.mobile-track-dark}`): Phone plan track in dark mode
- **Mobile selected dark** (`{colors.mobile-selected-dark}`): Phone selection in dark mode
- **Send dark** (`{colors.send-dark}`): Ready send disk on dark

### Product and developer pages

- **Product** (`{colors.product}`): Product headline
- **Product label** (`{colors.product-label}`): Product action label
- **Column** (`{colors.column}`): Technical table heading
- **Row** (`{colors.row}`): Technical table body

Use `{colors.line-dark}` around the dark field and outline action. The suggestion and attachment colors include alpha. Composite them over the local surface. Keep the chat canvas separate from the comparison sheet in both themes.

## Typography

| Token | Family | Size | Weight | Leading | Tracking | Role |
|---|---|---|---|---|---|---|
| `{typography.question}` | X-VF Display | 28px | 525 | normal | normal | Opening question |
| `{typography.body}` | X-VF | 15px | 425 | 24px | 0.0405px | Composer and suggestions |
| `{typography.button}` | X-VF | 15px | 525 | 22px | 0.0405px | Account actions |
| `{typography.plans-title}` | X-VF | 30px | 400 | 36px | normal | Plan chooser |
| `{typography.tab}` | X-VF | 12px | 500 | 16px | normal | Billing cadence |
| `{typography.plan-name}` | X-VF | 15px | 500 | 20px | normal | Plan title and upgrade |
| `{typography.price}` | X-VF | 44px | 400 | 44px | -0.176px | Amount |
| `{typography.period}` | X-VF | 13px | 400 | 16px | 0.2px | Billing unit |
| `{typography.caption}` | X-VF | 13px | 400 | 16px | normal | Plan explanation |
| `{typography.limit}` | X-VF | 26px | 500 | 32px | normal | Usage allocation |
| `{typography.feature}` | X-VF | 13px | 400 | 16px | -0.4px | Benefit |
| `{typography.badge}` | X-VF | 12px | 500 | 20px | normal | Recommendation |
| `{typography.mobile-period}` | X-VF | 14px | 400 | 16px | normal | Phone billing period |
| `{typography.product-nav}` | xVf | 14px | 550 | 24px | -0.2px | Product menu |
| `{typography.product-title}` | xVf | 68px | 525 | 69.36px | -0.68px | Product hero |
| `{typography.product-phone}` | xVf | 44px | 525 | 44.88px | -0.44px | Phone hero |
| `{typography.product-action}` | xVf | 14px | 550 | 19.6px | -0.2px | Product link |
| `{typography.column}` | xVf | 13px | 400 | 20.15px | normal | Table headers |
| `{typography.row}` | xVf | 14px | 400 | 21.7px | normal | Model comparison |

Keep the fractional tracking and intermediate weights when the face supports them. A system fallback can change the wrap of the opening question.

## Layout

`{spacing.tight}` 2px · `{spacing.small}` 4px · `{spacing.icon}` 6px · `{spacing.control}` 8px · `{spacing.gutter}` 12px · `{spacing.card}` 16px · `{spacing.action}` 20px · `{spacing.section}` 24px

At 1440px the top row is 56px tall. The chat field begins at x338 and spans 764px. The first suggestion uses the same left edge, then indents its icon and text. The plans sheet sits 18px in from either side. Its rail uses 12px padding and gaps. Each 401px card reserves 16px inside, leaving 369px for its action.

## Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| Inline | 1px solid `{colors.line}` | Message field and sign-in |
| Selected | `{colors.selected}` over `{colors.toggle}` | Cadence thumb |
| Sheet | 1px black outline at 15% and 0 8px 24px black at 12% | Light plan chooser |
| Dark sheet | 0 8px 24px black at 20% | Dark plan chooser |

## Shapes

| Token | Value | Use |
|---|---|---|
| `{rounded.suggestion}` | 10px | Suggested prompt |
| `{rounded.plan}` | 20px | Plan card |
| `{rounded.sheet}` | 24px | Comparison window |
| `{rounded.composer}` | 29px | Message shell |
| `{rounded.pill}` | 999px | Account actions and chat icons |
| `{rounded.track}` | 9999px | Cadence selector and plan actions |

On light, the field uses a pseudo-element with two warm shadows in lab(18.5992 14.5443 28.198 / 0.03), offset 2px and 8px downward with blur radii of 6px and 12px. The 29px radius follows half the resting field height. Keep that radius when the message grows.

## Components

### Conversation

Pair the outlined sign-in with a filled 36px sign-up action. Center the question above the composer. A single line occupies 24px between two 32px icon targets inside the 58px shell. The empty arrow uses `{colors.inactive}`. Entering text gives the send disk `{colors.send}` in both themes. The arrow inverts from white to dark. Stack three suggestions in 48px rows.

### Pointer and keyboard

The account buttons transition background, text and opacity over 120ms with `cubic-bezier(.2, 0, 0, 1)`. The light sign-in outline keeps its border and gains `{colors.outline-hover}`. The filled sign-up changes to `{colors.primary-hover}`. The dark equivalents use `{colors.outline-hover-dark}` and `{colors.primary-hover-dark}`. Holding the pointer down retained the light hover fills. Suggested rows transition their text to the main ink over 120ms without a new background.

Keyboard focus draws a 1px solid blue outline on account actions and suggestions. Its color is `#1084fe` at 90% opacity on light and 80% on dark. The light plan actions use a 2px solid black keyboard outline and a 150ms color transition with `cubic-bezier(.4, 0, .2, 1)`. The empty send arrow looks inactive but its control still accepted focus.

### Plans

At 1280px and 1440px, center the title and align the billing switch to the right on the same row. At 768px, center the switch below the title. The transition depends on the locale and the space the labels need. In the measured layout, the switch sat below the title at 969px, moved beside it at 970px and reached the right edge at 971px.

The selected interval sits inside the track. Selecting Annual keeps a monthly equivalent beside the full yearly charge. Keep plan name, price, cadence, action, allowance and benefit rows in that order. Place the blue recommendation beside the featured name. For the featured action use a vertical gradient from `#141414` to `#3a3a3a` with white type. On dark the gradient runs from white to `#d6d6d6` with black type. Standard light actions deepen to `{colors.plan-hover}` on hover.

At 390px, put a four-way plan selector above a single benefits list and billing choices below it. Use a 44px track with 4px inset. The raised phone panel rounds only its top corners at 32px. The two billing options sit in 20px-radius boxes with 10px by 14px padding.

### Product and reference

The product header uses a compact link style with 14px side padding. The primary product link is 36px tall with a fully rounded end. The model reference pairs muted headers with a darker text row. Technical tables use a separate type scale from the large price figure.

## Do's and Don'ts

- Align the message and suggestions. Let the question wrap on a phone.
- Keep price and period together. Limit recommendation blue to the short label.
- Avoid using the large product heading for a conversation prompt.
- Avoid opaque replacements for translucent controls on dark surfaces.

## Responsive Behavior

### Breakpoints

| Viewport | Conversation | Plans |
|---|---|---|
| 1440px | 764px composer, single-line question | Billing switch at right of title row, fourth card partially visible |
| 768px | 720px composer | Billing switch centered under the title above the card rail |
| 666px and wider | Field caps at 764px with at least 24px on each side | 401px plan cards in a horizontal rail |
| 512–665px | 24px side gutters | A card spans the available rail width. Its action is 112px narrower than the viewport |
| Below 512px | Question wraps as needed | Four tabs, one plan and billing options |
| 390px | 342px composer, two-line question | 334px track with a 36px selected tab |

These widths describe observed layouts. The product headline also changes from 68px to 44px between desktop and phone.

## Iteration Guide

Start with a one-line prompt, add a longer suggestion and check both themes. Compare the empty and ready arrows. Test wide and narrow plan views with a long currency label, then inspect the gradient and benefit baselines.

## Known Gaps

Signed-in conversations, account history, paid checkout and post-purchase states are outside this guide. Product and reference styles cover the listed elements only. Prices and plan availability vary by region.
