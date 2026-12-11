---
version: "1"
name: HeyGen
description: HeyGen pairs a heavy centered headline with cyan actions and a row of tall video frames. Translucent plan
  panels sit on a pale ground, with dark teal names and smaller monthly rates.
colors:
  canvas: '#fafafa'
  ink: '#171717'
  primary: '#00c3ff'
  on-primary: '#033337'
  line: '#e5e5e5'
  surface: '#f2f2f2'
  text-secondary: '#626262'
  nav: '#262626'
  nav-hover: '#dff8ff'
  nav-active: '#171717'
  secondary: '#d9d9d9'
  black: '#000000'
  inverse: '#1a1a1a'
  warm: '#fbfaf9'
  white: '#ffffff'
  pricing: '#f8f8f8'
  card: '#fcfcfc'
  description: '#233717'
  video: '#e8ecee'
  accent: '#00779c'
  field: '#f5f4f4'
  input: '#333333'
  field-edge: '#818181'
typography:
  display:
    fontFamily: ABC Solar Display
    fontSize: 60px
    fontWeight: 400
    lineHeight: 63px
  tablet:
    fontFamily: ABC Solar Display
    fontSize: 32px
    fontWeight: 400
    lineHeight: 33.6px
  phone:
    fontFamily: ABC Solar Display
    fontSize: 31px
    fontWeight: 400
    lineHeight: 32.55px
  section:
    fontFamily: ABC Solar Display
    fontSize: 56px
    fontWeight: 700
    lineHeight: 58.8px
    letterSpacing: -1.4px
  nav:
    fontFamily: TT Norms Pro
    fontSize: 18px
    fontWeight: 500
    lineHeight: 18px
    letterSpacing: -0.18px
  body:
    fontFamily: TT Norms Pro
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  lead:
    fontFamily: TT Norms Pro
    fontSize: 18px
    fontWeight: 500
    lineHeight: 25.2px
    letterSpacing: -0.16px
  compact:
    fontFamily: TT Norms Pro
    fontSize: 16px
    fontWeight: 500
    lineHeight: 22.4px
    letterSpacing: -0.16px
  notice:
    fontFamily: TT Norms Pro
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  button:
    fontFamily: TT Norms Pro
    fontSize: 18px
    fontWeight: 700
    lineHeight: 27px
    letterSpacing: -0.36px
  action:
    fontFamily: TT Norms Pro
    fontSize: 20px
    fontWeight: 700
    lineHeight: 30px
    letterSpacing: -0.4px
  pricing:
    fontFamily: ABC Solar Display
    fontSize: 80px
    fontWeight: 400
    lineHeight: 84px
  narrow:
    fontFamily: ABC Solar Display
    fontSize: 40px
    fontWeight: 400
    lineHeight: 42px
  plan:
    fontFamily: ABC Solar Display
    fontSize: 50px
    fontWeight: 400
    lineHeight: 52.5px
  amount:
    fontFamily: TT Norms Pro
    fontSize: 22px
    fontWeight: 400
    lineHeight: 30.8px
    letterSpacing: -0.22px
  detail:
    fontFamily: TT Norms Pro
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: -0.16px
  benefit:
    fontFamily: TT Norms Pro
    fontSize: 15px
    fontWeight: 400
    lineHeight: 29.25px
    letterSpacing: -0.15px
  group:
    fontFamily: TT Norms Pro
    fontSize: 15px
    fontWeight: 700
    lineHeight: 29.25px
    letterSpacing: -0.16px
  audience:
    fontFamily: TT Norms Pro
    fontSize: 14px
    fontWeight: 500
    lineHeight: 21px
  period:
    fontFamily: TT Norms Pro
    fontSize: 12px
    fontWeight: 500
    lineHeight: 18px
  agent:
    fontFamily: ABC Solar Display
    fontSize: 68px
    fontWeight: 700
    lineHeight: 72px
  prompt:
    fontFamily: ABC Solar Display
    fontSize: 22px
    fontWeight: 400
    lineHeight: 28.6px
  script:
    fontFamily: TT Norms Pro Mono
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
  counter:
    fontFamily: TT Norms Pro
    fontSize: 12px
    fontWeight: 500
    lineHeight: 18px
  setting:
    fontFamily: TT Norms Pro
    fontSize: 14px
    fontWeight: 500
    lineHeight: 21px
rounded:
  control: 12px
  field: 16px
  compact: 20px
  selector: 24px
  header: 28px
  frame: 30px
  plan: 32px
  composer: 40px
  panel: 60px
  pill: 9999px
spacing:
  rim: 3px
  switch: 4px
  arrow: 8px
  actions: 12px
  bar: 16px
  script: 20px
  plan: 24px
  column: 35px
  composer: 40px
  hero: 80px
components:
  header:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.white}'
    rounded: '{rounded.header}'
    height: 82px
    padding: 16px 32px
  nav-link:
    typography: '{typography.nav}'
    textColor: '{colors.nav}'
    rounded: '{rounded.control}'
    height: 38px
    padding: 10px 8px
  nav-link-hover:
    typography: '{typography.nav}'
    textColor: '{colors.nav-active}'
    backgroundColor: '{colors.nav-hover}'
    rounded: '{rounded.control}'
    height: 38px
    padding: 10px 8px
  button-primary:
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.control}'
    height: 40px
    padding: 0px 16px
  button-primary-hover:
    typography: '{typography.button}'
    textColor: '{colors.primary}'
    backgroundColor: '{colors.on-primary}'
    rounded: '{rounded.control}'
    height: 40px
    padding: 0px 16px
  button-secondary:
    typography: '{typography.button}'
    textColor: '{colors.black}'
    backgroundColor: '{colors.secondary}'
    rounded: '{rounded.control}'
    height: 40px
    padding: 0px 16px
  button-secondary-hover:
    typography: '{typography.button}'
    textColor: '{colors.warm}'
    backgroundColor: '{colors.inverse}'
    rounded: '{rounded.control}'
    height: 40px
    padding: 0px 16px
  banner:
    typography: '{typography.notice}'
    textColor: '{colors.black}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.control}'
    padding: 10px 16px
  hero:
    typography: '{typography.display}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    padding: 80px 0px 40px
  hero-action:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.control}'
    height: 44px
    padding: 0px 16px
  portrait:
    backgroundColor: '{colors.video}'
    rounded: '{rounded.frame}'
    padding: 3px
  pricing-page:
    typography: '{typography.pricing}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.pricing}'
    rounded: '{rounded.panel}'
    padding: 160px 0px 44px
  audience:
    textColor: '{colors.black}'
    backgroundColor: '{colors.white}'
    rounded: '{rounded.pill}'
    padding: 4px
    height: 47px
  individual:
    typography: '{typography.audience}'
    textColor: '{colors.black}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    padding: 9px 24px
    height: 39px
  business:
    typography: '{typography.audience}'
    textColor: '{colors.black}'
    rounded: '{rounded.pill}'
    padding: 9px 24px
    height: 39px
  tier-selector:
    textColor: '{colors.on-primary}'
    rounded: '{rounded.selector}'
    height: 53px
    padding: 0px 5px
  tier:
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    rounded: '{rounded.selector}'
    height: 51px
    padding: 12px 22px
  plan-card:
    typography: '{typography.body}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.card}'
    rounded: '{rounded.plan}'
    padding: 35px 24px
  pro:
    typography: '{typography.body}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.white}'
    rounded: '{rounded.plan}'
    padding: 35px 26px
  interval:
    textColor: '{colors.black}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.pill}'
    height: 42px
    padding: 3px
  month:
    typography: '{typography.period}'
    textColor: '{colors.black}'
    backgroundColor: '{colors.white}'
    rounded: '{rounded.pill}'
    height: 36px
    padding: 9px 12px
  year:
    typography: '{typography.period}'
    textColor: '{colors.black}'
    rounded: '{rounded.pill}'
    height: 36px
    padding: 9px 12px
  plan-title:
    typography: '{typography.plan}'
    textColor: '{colors.on-primary}'
  amount:
    typography: '{typography.amount}'
    textColor: '{colors.black}'
  plan-description:
    typography: '{typography.detail}'
    textColor: '{colors.description}'
  benefit:
    typography: '{typography.benefit}'
    textColor: '{colors.black}'
  group:
    typography: '{typography.group}'
    textColor: '{colors.black}'
  agent:
    typography: '{typography.agent}'
    textColor: '{colors.inverse}'
    backgroundColor: '{colors.warm}'
  emphasis:
    typography: '{typography.agent}'
    textColor: '{colors.accent}'
  composer:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.white}'
    rounded: '{rounded.composer}'
    padding: 40px
  compact-composer:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.white}'
    rounded: '{rounded.compact}'
    padding: 16px
  prompt:
    typography: '{typography.prompt}'
    textColor: '{colors.inverse}'
  field:
    textColor: '{colors.input}'
    backgroundColor: '{colors.field}'
    rounded: '{rounded.field}'
    padding: 0px 0px 20px
  script:
    typography: '{typography.script}'
    textColor: '{colors.input}'
    padding: 20px
  counter:
    typography: '{typography.counter}'
    textColor: '{colors.text-secondary}'
  setting:
    typography: '{typography.setting}'
    textColor: '{colors.input}'
    backgroundColor: '{colors.field}'
    rounded: '{rounded.control}'
    height: 36px
    padding: 0px 31px 0px 11px
  divider:
    backgroundColor: '{colors.line}'
  field-outline:
    backgroundColor: '{colors.field-edge}'
---

## Overview

HeyGen gives the opening statement a centered, two-line measure. A bright horizontal announcement leads to a short description and an action row. Portrait videos run across the page with the active one in full color. The pricing page uses broader display lettering above a comparison of personal plans.

## Colors

### Navigation
Use `{colors.canvas}` for the main stage and `{colors.ink}` for headlines. Menu text changes from `{colors.nav}` to `{colors.nav-active}` on `{colors.nav-hover}`. The main action swaps `{colors.primary}` and `{colors.on-primary}`. Its neighbor changes from `{colors.secondary}` and black to `{colors.inverse}` and `{colors.warm}`.

### Plans and video
Place the white comparison faces over `{colors.pricing}`. The ordinary plan uses 60% white, giving `{colors.card}` over the base. Use `{colors.description}` for the one-line purpose and deep teal for plan names. The portrait fallback is `{colors.video}`. The active rim runs from #f3a6ff through #32bdff to cyan toward the lower left.

### Video Agent
Use `{colors.accent}` for the emphasized end of the headline. The writing area pairs `{colors.input}` and `{colors.field}`. Its thin border reads as `{colors.field-edge}` over that fill.

## Typography

ABC Solar Display has substantial strokes at its regular weight. The visible title lines use 105% leading. The larger Video Agent title uses a separate 700 weight. Keep the rate smaller than the plan title. Only the script area uses TT Norms Pro Mono.

| Role | Family | Size / line | Weight | Tracking |
|---|---|---|---|---|
| Display | ABC Solar Display | 60px / 63px | 400 | normal |
| Tablet | ABC Solar Display | 32px / 33.6px | 400 | normal |
| Phone | ABC Solar Display | 31px / 32.55px | 400 | normal |
| Section | ABC Solar Display | 56px / 58.8px | 700 | -1.4px |
| Nav | TT Norms Pro | 18px / 18px | 500 | -0.18px |
| Body | TT Norms Pro | 16px / 24px | 400 | normal |
| Lead | TT Norms Pro | 18px / 25.2px | 500 | -0.16px |
| Compact | TT Norms Pro | 16px / 22.4px | 500 | -0.16px |
| Notice | TT Norms Pro | 14px / 20px | 500 | normal |
| Button | TT Norms Pro | 18px / 27px | 700 | -0.36px |
| Action | TT Norms Pro | 20px / 30px | 700 | -0.4px |
| Pricing | ABC Solar Display | 80px / 84px | 400 | normal |
| Narrow | ABC Solar Display | 40px / 42px | 400 | normal |
| Plan | ABC Solar Display | 50px / 52.5px | 400 | normal |
| Amount | TT Norms Pro | 22px / 30.8px | 400 | -0.22px |
| Detail | TT Norms Pro | 16px / 24px | 400 | -0.16px |
| Benefit | TT Norms Pro | 15px / 29.25px | 400 | -0.15px |
| Group | TT Norms Pro | 15px / 29.25px | 700 | -0.16px |
| Audience | TT Norms Pro | 14px / 21px | 500 | normal |
| Period | TT Norms Pro | 12px / 18px | 500 | normal |
| Agent | ABC Solar Display | 68px / 72px | 700 | normal |
| Prompt | ABC Solar Display | 22px / 28.6px | 400 | normal |
| Script | TT Norms Pro Mono | 14px / 21px | 400 | normal |
| Counter | TT Norms Pro | 12px / 18px | 500 | normal |
| Setting | TT Norms Pro | 14px / 21px | 500 | normal |

## Layout

A 1280px header begins 16px below the top edge. The glass surface measures 1272 × 82px within the 84px row. Use 32px horizontal insets and 16px vertical padding. Place the 44px announcement at y=110px, then give the headline 80px of space. The title has an 860px measure, with 20px before the supporting line and 24px before the action row.

Pricing uses a centered 1000px heading and a 600px paragraph. The three plan columns occupy 450px each, with 35px gaps and 10px outer margins at desktop width.

- `{spacing.rim}` (3px)
- `{spacing.switch}` (4px)
- `{spacing.arrow}` (8px)
- `{spacing.actions}` (12px)
- `{spacing.bar}` (16px)
- `{spacing.script}` (20px)
- `{spacing.plan}` (24px)
- `{spacing.column}` (35px)
- `{spacing.composer}` (40px)
- `{spacing.hero}` (80px)

## Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| Navigation | 70% white with 24px blur | Floating header |
| Plan | 0px 4px 24px rgba(0,0,0,.07) | Subscription summaries |
| Composer | 0px 12px 12px -6px rgba(0,0,0,.08) | Video brief |

The navigation backdrop increases saturation by a factor of 1.4. Plans use an 8px backdrop blur, a 1px white border and a second inset white shadow at −10px, −60px with 80px blur and 66% opacity.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.control}` | 12px | Menu links, announcement and buttons |
| `{rounded.field}` | 16px | Video script |
| `{rounded.compact}` | 20px | Phone composer |
| `{rounded.selector}` | 24px | Compact tier switch |
| `{rounded.header}` | 28px | Floating desktop header |
| `{rounded.frame}` | 30px | Portrait videos |
| `{rounded.plan}` | 32px | Plan faces |
| `{rounded.composer}` | 40px | Desktop composer |
| `{rounded.panel}` | 60px | Pricing background |
| `{rounded.pill}` | 9999px | Audience and interval switches |

## Components

### Navigation and video
Menu triggers use 10px vertical and 8px horizontal padding. The 40px account action and 44px hero action both use 16px side padding. Hover changes fill and text over 150ms with a cubic Bézier of 0.4, 0, 0.2, 1. In the portrait row, separate films by 12px and reserve 3px around the active image inside the 30px outer radius. The inner clip has a 27px radius.

### Pricing
The audience switch measures about 347 × 47px with a 4px inset and a cyan selected face. Within each paid plan a second 42px switch has a 3px inset and 36px choices. Preserve that row above the free plan title for alignment. Standard panels use 35px vertical padding with 24px sides. The featured plan increases the sides to 26px and uses solid white. The name precedes the rate by 20px, then come the purpose and the 40px action. Leave 48px before the first group of benefits. Each list item has a 3px bullet and 29.25px leading.

### Video Agent
Set a 582px prompt panel opposite the introduction. Its 40px padding frames a 500 × 174px writing surface. Inset script text by 20px. Keep the count at the lower right and the 36px duration and format controls below a divider. A 500-character limit is indicated in the field.

### Keyboard and pointer states

The Platform trigger opens on hover and keeps the same pale cyan while pressed. Releasing away from it and pressing Escape returns it to transparent. Enter opens the menu from the keyboard. Escape returns focus to the closed trigger. Both the trigger and Yearly use `rgb(3, 51, 55) solid 2px` with a 2px offset and a 4px white surround.

The Yearly label remains dark on a transparent surface while hovered or held. Releasing outside preserves the monthly amounts. Selecting Yearly in Creator also updates Pro. Both display the monthly equivalent, the earlier price and the annual total. Selecting Monthly restores the shorter price row.

## Do's and Don'ts

### Do
- Reserve the saturated rim for the active portrait.
- Use the same baseline for the first price in each column.

### Don't
- Avoid a full-width pricing action where a compact 40px action fits.
- Avoid carrying the script face into ordinary navigation.

## Responsive Behavior

### Breakpoints

| Width | Home | Pricing | Video Agent |
|---|---|---|---|
| 1440px | 60px title and 280 × 498px films | 80px title, three 450px plans | 68px title beside the composer |
| 768px | 64px header, 32px title and 240 × 427px films | 40px title and a centered 320px plan | 40px title above a 664px writing area |
| 390px | 31px title, 30px top inset and 292.5 × 520px films | 40px title and 275 × 53px tier selector over the 320px plan | 32px title and a 350px panel with 16px padding |

### Layout transitions

| Width | Home | Plans |
|---|---|---|
| 1280px | 60px title, 84px header | Three columns, 80px title |
| 1279px | 60px title, 84px header | Horizontal comparison, 80px title |
| 1024px | 60px title, 84px header | Horizontal comparison, 80px title |
| 1023px | 60px title, 72px header | Horizontal comparison, 80px title |
| 1000px | 60px title, 72px header | Horizontal comparison, 80px title |
| 996px | 60px title, 72px header with links | Horizontal comparison, 80px title |
| 995px | 60px title, 64px header with menu | Horizontal comparison, 80px title |
| 992px | 60px title, 64px header | Horizontal comparison, 80px title |
| 769px | 60px title, 64px header | Horizontal comparison, 80px title |
| 768px | 32px title, 64px header | Horizontal comparison, 40px title |
| 640px | 32px title, 64px header | Horizontal comparison, 40px title |
| 639px | 31px title, 64px header | Horizontal comparison, 40px title |

The compact tier selector appears with the horizontal plan comparison. The featured face is about 420px wide at 1279px, 335px at 1024px and 320px at 960px. At 390px, set the plan description at 13px with 19.5px leading and the benefits at 14px with 27.3px leading.

The floating header is 84px tall from 1024px up. From 996px through 1023px, keep the full links in a 72px row. At 995px and below, use a 64px row with a compact menu.

## Iteration Guide

1. Balance the title within its measure before positioning the portrait strip.
2. Align monthly choices, plan names and prices. Check the visible size of the display face with the chosen fallback.
3. Test the tier comparison and a multiline script at narrow widths.

## Known Gaps

- Home, pricing and Video Agent retain light backgrounds with a dark device preference.
- Portraits are original still illustrations. Playback, third-party sign-in, business quotes, payment and video rendering are outside these examples.
- The compact comparison uses native horizontal scrolling. The timing of panel changes remains unconfirmed.
