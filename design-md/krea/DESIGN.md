---
version: "1"
name: Krea
description: Krea sets small white labels against dark gray tools and lets a wide image carry the opening view. Pricing
  uses blue behind the Pro plan and puts each action below its price panel.
colors:
  canvas: '#0a0a0a'
  ink: '#ffffff'
  primary: '#ffffff'
  on-primary: '#000000'
  line: '#282828'
  surface: '#262626'
  text-secondary: '#a1a1a1'
  rail-hover: '#343434'
  heading: '#fafafa'
  track: '#2f2f2f'
  blue: '#2b7fff'
  year: '#006eff'
  unit: '#737373'
  previous: '#525252'
  plan: '#151515'
  studio: '#101010'
  paper: '#ffffff'
  prompt: '#1e1e1e'
typography:
  display:
    fontFamily: Krea 3 Suisse Intl
    fontSize: 43.2px
    fontWeight: 500
    lineHeight: 41.472px
    letterSpacing: -1.296px
  tablet:
    fontFamily: Krea 3 Suisse Intl
    fontSize: 28px
    fontWeight: 500
    lineHeight: 26.88px
    letterSpacing: -0.84px
  mobile:
    fontFamily: Krea 3 Suisse Intl
    fontSize: 42px
    fontWeight: 500
    lineHeight: 38.64px
    letterSpacing: -1.26px
  lead:
    fontFamily: Suisse Intl
    fontSize: 16.56px
    fontWeight: 500
    lineHeight: 24.012px
  pricing:
    fontFamily: Suisse Intl
    fontSize: 36px
    fontWeight: 450
    lineHeight: 40px
    letterSpacing: -0.9px
  plan:
    fontFamily: Suisse Intl
    fontSize: 24px
    fontWeight: 500
    lineHeight: 32px
  amount:
    fontFamily: Suisse Intl
    fontSize: 24px
    fontWeight: 400
    lineHeight: 30px
  unit:
    fontFamily: Suisse Intl
    fontSize: 12px
    fontWeight: 500
    lineHeight: 12px
  previous:
    fontFamily: Suisse Intl
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  nav:
    fontFamily: Suisse Intl
    fontSize: 15px
    fontWeight: 400
    lineHeight: 22.5px
    letterSpacing: 0.15px
  action:
    fontFamily: Suisse Intl
    fontSize: 14px
    fontWeight: 450
    lineHeight: 20px
  body:
    fontFamily: Suisse Intl
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  tool:
    fontFamily: Suisse Intl
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  caption:
    fontFamily: Suisse Intl
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16px
  prompt:
    fontFamily: Suisse Intl
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  rail:
    fontFamily: Suisse Intl
    fontSize: 14px
    fontWeight: 450
    lineHeight: 20px
rounded:
  nav: 8px
  rail: 10px
  tile: 16px
  outer: 24px
  prompt: 32px
  pill: 9999px
spacing:
  rim: 2px
  label: 4px
  icon: 6px
  action: 8px
  tool: 12px
  grid: 16px
  plan: 24px
  side: 32px
  gutter: 48px
components:
  header:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.on-primary}'
    height: 79.5px
    padding: 16px 64px
  nav-link:
    typography: '{typography.nav}'
    textColor: '{colors.ink}'
    rounded: '{rounded.nav}'
    height: 46.5px
    padding: 12px
  button-primary:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    height: 36px
    padding: 8px 16px
  login:
    typography: '{typography.action}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.pill}'
    height: 36px
    padding: 8px 16px
  sidebar:
    typography: '{typography.rail}'
    textColor: '{colors.text-secondary}'
    rounded: '{rounded.rail}'
    width: 36px
    height: 36px
  sidebar-hover:
    typography: '{typography.rail}'
    textColor: '{colors.heading}'
    backgroundColor: '{colors.rail-hover}'
    rounded: '{rounded.rail}'
    width: 36px
    height: 36px
  current:
    typography: '{typography.body}'
    textColor: '{colors.heading}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.rail}'
    height: 40px
    padding: 8px 10px
  workspace:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.studio}'
  media:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.on-primary}'
    rounded: '{rounded.tile}'
  shortcut:
    typography: '{typography.tool}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.tile}'
    padding: 16px
  detail:
    typography: '{typography.caption}'
    textColor: '{colors.text-secondary}'
  business:
    typography: '{typography.body}'
    textColor: '{colors.ink}'
    rounded: '{rounded.tile}'
    padding: 24px 32px
  enterprise:
    typography: '{typography.body}'
    textColor: '{colors.ink}'
    rounded: '{rounded.tile}'
    padding: 24px 32px
  sales:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    height: 40px
    padding: 0px 32px
  pricing-page:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
  pricing-title:
    typography: '{typography.pricing}'
    textColor: '{colors.heading}'
  notice:
    typography: '{typography.body}'
    textColor: '{colors.ink}'
    rounded: '{rounded.tile}'
    padding: 24px
  offer:
    typography: '{typography.action}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.blue}'
    rounded: '{rounded.pill}'
    height: 36px
    padding: 8px 16px
  interval:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.track}'
    rounded: '{rounded.pill}'
    height: 42px
    padding: 2px
  monthly:
    typography: '{typography.tool}'
    textColor: '{colors.ink}'
    rounded: '{rounded.pill}'
    height: 36px
    padding: 0px 12px
  yearly:
    typography: '{typography.tool}'
    textColor: '{colors.year}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    height: 36px
    padding: 0px 12px
  plan-card:
    typography: '{typography.body}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.plan}'
    rounded: '{rounded.tile}'
    padding: 24px 32px
  plan-name:
    typography: '{typography.plan}'
    textColor: '{colors.heading}'
  price:
    typography: '{typography.amount}'
    textColor: '{colors.ink}'
  unit:
    typography: '{typography.unit}'
    textColor: '{colors.unit}'
  previous:
    typography: '{typography.previous}'
    textColor: '{colors.previous}'
  plan-action:
    typography: '{typography.action}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.track}'
    rounded: '{rounded.pill}'
    height: 40px
    padding: 0px 32px
  upgrade:
    typography: '{typography.action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    height: 40px
    padding: 0px 32px
  mobile-shell:
    backgroundColor: '{colors.plan}'
    rounded: '{rounded.outer}'
    padding: 0px
  product-title:
    typography: '{typography.display}'
    textColor: '{colors.ink}'
  product-mobile:
    typography: '{typography.mobile}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.paper}'
  prompt:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.prompt}'
    rounded: '{rounded.prompt}'
    padding: 12px
  prompt-copy:
    typography: '{typography.prompt}'
    textColor: '{colors.ink}'
    padding: 6px 10px
  divider:
    backgroundColor: '{colors.line}'
---

## Overview

The studio puts a large moving image above a compact set of tools. Two navigation areas share the left edge on desktop. The image generator uses a separate composition with an overlaid headline and a centered prompt. Pricing brings the user back to a dark comparison with four aligned rates.

## Colors

### Workspace
Use `{colors.studio}` around the application, `{colors.surface}` on shortcuts and `{colors.ink}` on their names. Pair secondary captions with `{colors.text-secondary}`. Hover changes the sidebar button to `{colors.rail-hover}` with `{colors.heading}` text.

### Pricing
Use `{colors.canvas}` behind the comparison. The neutral plan starts with 72% opaque RGB 25, 25, 25 under a white wash that fades from 6% to transparent. Its composite base is `{colors.plan}`. The interval track is white at 15% with a 12% white edge. The selected face uses `{colors.primary}` with `{colors.year}`. A separate offer uses `{colors.blue}`.

### Image generation
On wide images the second headline line uses white at 62%, followed by supporting text at 72%. The narrow layout moves to `{colors.paper}` with `{colors.on-primary}` type. Use `{colors.prompt}` as the dark-ground equivalent of the translucent composer.

## Typography

Use Suisse Intl for tool labels, amounts and navigation. A 24px plan name has a 32px line box while the same size amount has a 30px line box and lighter weight. The product headline uses Krea 3 Suisse Intl with tracking equal to −3% of its size.

| Role | Family | Size / line | Weight | Tracking |
|---|---|---|---|---|
| Display | Krea 3 Suisse Intl | 43.2px / 41.472px | 500 | -1.296px |
| Tablet | Krea 3 Suisse Intl | 28px / 26.88px | 500 | -0.84px |
| Mobile | Krea 3 Suisse Intl | 42px / 38.64px | 500 | -1.26px |
| Lead | Suisse Intl | 16.56px / 24.012px | 500 | normal |
| Pricing | Suisse Intl | 36px / 40px | 450 | -0.9px |
| Plan | Suisse Intl | 24px / 32px | 500 | normal |
| Amount | Suisse Intl | 24px / 30px | 400 | normal |
| Unit | Suisse Intl | 12px / 12px | 500 | normal |
| Previous | Suisse Intl | 16px / 24px | 500 | normal |
| Nav | Suisse Intl | 15px / 22.5px | 400 | 0.15px |
| Action | Suisse Intl | 14px / 20px | 450 | normal |
| Body | Suisse Intl | 14px / 20px | 400 | normal |
| Tool | Suisse Intl | 14px / 20px | 500 | normal |
| Caption | Suisse Intl | 12px / 16px | 400 | normal |
| Prompt | Suisse Intl | 16px / 24px | 400 | normal |
| Rail | Suisse Intl | 14px / 20px | 450 | normal |

## Layout

The desktop studio reserves 52px for its icon rail. The wider sidebar ends at x=340px. The main area has 48px insets. Within the 996px media frame a centered 797px video occupies four fifths of the width. Keep a 16px gutter before the tools and between their columns.

Pricing centers a 1280px wrapper with 48px side padding. The title and introduction occupy 68px, followed by 48px of space and a 96px offer. The billing row begins 32px below that offer.

- `{spacing.rim}` (2px)
- `{spacing.label}` (4px)
- `{spacing.icon}` (6px)
- `{spacing.action}` (8px)
- `{spacing.tool}` (12px)
- `{spacing.grid}` (16px)
- `{spacing.plan}` (24px)
- `{spacing.side}` (32px)
- `{spacing.gutter}` (48px)

## Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| Media | 0px 0px 32px rgba(0,0,0,.85) | Feature frame and tool surfaces |
| Prompt | 0px 0px 32px rgba(0,0,0,.45) | Text over imagery |
| Pro | Blue behind translucent black | Highlighted plan |

The blue backing runs at 42.59 degrees from #4c9eff at 22.5% toward #155dfc at 114.13%. A black layer at 45% darkens the face under the type.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.nav}` | 8px | Navigation link |
| `{rounded.rail}` | 10px | Sidebar tool |
| `{rounded.tile}` | 16px | Media, shortcuts and plan faces |
| `{rounded.outer}` | 24px | Mobile plan wrapper |
| `{rounded.prompt}` | 32px | Prompt shell |
| `{rounded.pill}` | 9999px | Fully rounded billing and account actions |

The pill uses a radius larger than either dimension so the browser rounds each end to half the control height.

## Components

### Navigation and shortcuts
The pricing header uses 16px vertical and 64px horizontal padding. Its links have 12px padding. The sidebar toggle is a 36px square and changes foreground and fill over 150ms. Tool surfaces use a 28px image above a bottom-aligned label. Leave 4px before the caption. The tile transition covers background and transform over 150ms.

### Pricing
The interval control measures 300 × 42px. A 1px edge and 2px inset surround the 36px choices. The annual choice has more room than the monthly choice. Plan summaries use 24px vertical and 32px horizontal padding. Set the allowance directly under the name. Keep a 16px crossed-out rate beside the 24px effective rate, followed by a 12px period. The largest allowance has four stops above the amount. Place 40px actions 12px below the summaries. Free and Basic use translucent white, while Pro and Max use opaque white.

The business comparison below uses two 582px panels separated by 20px. Both have 24px vertical and 32px horizontal insets. Business presents ten allowance positions over a 3px rail with a 16px thumb. Enterprise uses a custom rate beside a 225 × 40px sales action.

### Generator
Keep the description within 620px. The 640 × 128px form has a 12px inset, 616 × 60px writing area and 36px toolbar. The aspect selector sits opposite the model and submit action. At small widths the title changes ground and grows relative to the tablet composition.

### Keyboard and pointer states

The sidebar toggle keeps its hover fill while pressed and returns to transparent after release outside. Keyboard focus adds a 3px ring at 50% opacity. The underlying outline is `oklab(0.556 0 0 / 0.5) none 2px`. The Monthly radio uses `oklab(0.556 0 0 / 0.5) solid 2px` with zero offset. Its transparent surface stays unchanged on hover and press. Releasing outside leaves Yearly selected.

Space selects the focused billing option. Monthly moves the white selection to the left and removes the crossed-out rates and annual savings lines. Returning to Yearly restores the comparison. On Max, moving from 60k to 80k advances the thumb from the second stop to the third and updates the allowance and price. Selecting 60k restores the earlier allowance.

## Do's and Don'ts

### Do
- Keep the shortcut name close to its caption and far from the artwork.
- Align the amounts across plans with different allowance descriptions.

### Don't
- Avoid blue fills across every action.
- Avoid squeezing the desktop rails onto a phone.

## Responsive Behavior

### Breakpoints

| Width | Studio | Pricing | Image title |
|---|---|---|---|
| 1440px | 996 × 560px media, three 321px tools per row | Four 280 × 290px summaries with 16px gaps | 43.2px over imagery |
| 768px | Open sidebar, 324 × 182px media and two 154px tools per row | Two 320px summaries per row and a 69px header | 28px over imagery |
| 390px | 64px top bar, two 171 × 128px tools per row, captions hidden | Horizontal sequence of 320px faces, bottom plan picker and action | 42px on white |

### Layout transitions

| Width | Home | Plans |
|---|---|---|
| 1280px | Three tools per row, captions, sidebar | Four columns, 36px title |
| 1279px | Three tools per row, captions, sidebar | Four columns, 36px title |
| 1024px | Three tools per row, captions, sidebar | Four columns, 36px title |
| 1023px | Three tools per row, captions, sidebar | Two columns, 36px title |
| 768px | Two tools per row, captions, sidebar | Two columns, 36px title |
| 767px | Three tools per row, captions, top bar | Two columns, 36px title |
| 640px | Three tools per row, captions, top bar | Two columns, 36px title |
| 639px | Three tools per row, names only, top bar | Two columns, 36px title |
| 576px | Two tools per row, names only, top bar | Two columns, 36px title |
| 575px | Two tools per row, names only, top bar | Horizontal comparison, 36px title |

With the sidebar open, three tools fit at 1020px and two at 1019px. The 64px top bar at 767px frees space for a third column. Shortcuts precede the media there. Captions disappear at 639px. The grid still has three columns at 608px and two at 607px. The pricing header changes from 79.5px at 1280px to 69px at 1279px.

## Iteration Guide

1. Establish the media ratio and align the shortcut columns with both edges.
2. Compare the selected billing face to the white plan actions.
3. Check the phone view with long names, then verify the rate and period remain together.

## Known Gaps

- The studio and pricing keep their dark surfaces under both device preferences. The light mobile product header belongs to its layout.
- The full feature film, authenticated projects, generation and purchasing are outside these examples. Other allowance combinations remain unconfirmed.
- The preview uses still art and a scrollable phone comparison. Fixed purchase controls are omitted. Local font substitutions can change text width.
