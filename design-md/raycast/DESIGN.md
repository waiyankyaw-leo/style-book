---
version: "1"
name: Raycast
description: Red light cuts diagonally across a near-black canvas. White type, softly lit keys and a raised center plan
  bring the launcher’s controls into the page.
colors:
  canvas: '#07080a'
  ink: '#ffffff'
  primary: '#e6e6e6'
  line: '#2f3031'
  surface: '#111214'
  shade: '#0c0d0f'
  raised: '#222326'
  lower: '#151619'
  previous: '#6a6b6c'
  shine: '#5a5a5a'
  base: '#1a1a1a'
  accent: '#ff6363'
  ice: '#aae1ff'
  sky: '#56c2ff'
  update: '#130d0e'
  text-secondary: '#9c9c9d'
  on-primary: '#2f3031'
  action-hover: '#ffffff'
  nav-hover: '#ffffff'
typography:
  heading:
    fontFamily: Inter
    fontWeight: 600
    fontSize: 64px
    lineHeight: 64px
    letterSpacing: -1.28px
  body:
    fontFamily: Inter
    fontWeight: 400
    fontSize: 18px
    letterSpacing: 0.2px
  phone:
    fontFamily: Inter
    fontWeight: 600
    fontSize: 36px
    lineHeight: 36px
    letterSpacing: -0.72px
  compact:
    fontFamily: Inter
    fontWeight: 400
    fontSize: 14px
    letterSpacing: 0.2px
  nav:
    fontFamily: Inter
    fontWeight: 500
    fontSize: 14px
    letterSpacing: 0.2px
  button:
    fontFamily: Inter
    fontWeight: 500
    fontSize: 14px
    lineHeight: 16px
    letterSpacing: 0.2px
  install:
    fontFamily: GeistMono
    fontWeight: 400
    fontSize: 12px
    lineHeight: 19.2px
    letterSpacing: 0.2px
  update:
    fontFamily: Inter
    fontWeight: 500
    fontSize: 14px
    lineHeight: 16.1px
    letterSpacing: 0.2px
  interval:
    fontFamily: Inter
    fontWeight: 500
    fontSize: 14px
    lineHeight: 22.4px
    letterSpacing: 0.2px
  tier:
    fontFamily: Inter
    fontWeight: 500
    fontSize: 14px
    lineHeight: 16.1px
  plan:
    fontFamily: Inter
    fontWeight: 700
    fontSize: 20px
    letterSpacing: 0.2px
  featured:
    fontFamily: Inter
    fontWeight: 700
    fontSize: 24px
    letterSpacing: 0.2px
  detail:
    fontFamily: Inter
    fontWeight: 500
    fontSize: 14px
    lineHeight: 19.6px
    letterSpacing: 0.2px
  lead:
    fontFamily: Inter
    fontWeight: 500
    fontSize: 18px
    lineHeight: 25.2px
    letterSpacing: 0.2px
  amount:
    fontFamily: Inter
    fontWeight: 600
    fontSize: 64px
    lineHeight: 64px
    letterSpacing: 0.3px
  period:
    fontFamily: GeistMono
    fontWeight: 500
    fontSize: 14px
    lineHeight: 14px
    letterSpacing: 0.3px
  feature:
    fontFamily: Inter
    fontWeight: 500
    fontSize: 14px
    lineHeight: 22.4px
    letterSpacing: 0.2px
  product:
    fontFamily: Inter
    fontWeight: 600
    fontSize: 48px
  subtitle:
    fontFamily: Inter
    fontWeight: 500
    fontSize: 18px
    letterSpacing: 0.2px
  rate:
    fontFamily: GeistMono
    fontWeight: 500
    fontSize: 14px
    lineHeight: 22.4px
    letterSpacing: 0.3px
  section:
    fontFamily: Inter
    fontWeight: 500
    fontSize: 32px
    lineHeight: 38.4px
    letterSpacing: -0.8px
  description:
    fontFamily: Inter
    fontWeight: 400
    fontSize: 18px
    lineHeight: 27px
    letterSpacing: 0.18px
  label:
    fontFamily: jetBrainsMono
    fontWeight: 500
    fontSize: 12px
    lineHeight: 16px
    letterSpacing: 1.44px
  search:
    fontFamily: Segoe UI Variable
    fontWeight: 350
    fontSize: 18px
    lineHeight: 32px
  key:
    fontFamily: Segoe UI Variable
    fontWeight: 400
    fontSize: 11px
    lineHeight: 11px
  tool:
    fontFamily: Segoe UI Variable
    fontWeight: 400
    fontSize: 12px
    lineHeight: 16px
rounded:
  link: 6px
  button: 8px
  panel: 16px
  track: 31px
  selection: 22.5px
  tier: 999px
  update: 1000px
spacing:
  tier: 2px
  inset: 4px
  icon: 6px
  control: 8px
  label: 12px
  gutter: 16px
  phone: 24px
  column: 32px
  tablet: 40px
  featured: 48px
  lead: 32px
components:
  header:
    textColor: '{colors.ink}'
    rounded: '{rounded.panel}'
    padding: 16px 32px
    height: 76px
  compact-header:
    textColor: '{colors.ink}'
    rounded: '{rounded.panel}'
    padding: 16px
    height: 58px
  nav-link:
    typography: '{typography.nav}'
    textColor: '{colors.text-secondary}'
    rounded: '{rounded.link}'
    padding: 12px 8px
  nav-link-hover:
    typography: '{typography.nav}'
    textColor: '{colors.nav-hover}'
    rounded: '{rounded.link}'
    padding: 12px 8px
  button-primary:
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.button}'
    height: 36px
    padding: 8px 12px
  button-primary-hover:
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.action-hover}'
    rounded: '{rounded.button}'
    height: 36px
    padding: 8px 12px
  button-secondary:
    typography: '{typography.button}'
    textColor: '{colors.ink}'
    rounded: '{rounded.button}'
    height: 36px
    padding: 8px 12px
  headline:
    typography: '{typography.heading}'
    textColor: '{colors.ink}'
  lead:
    typography: '{typography.body}'
    textColor: '{colors.ink}'
  update:
    typography: '{typography.update}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.update}'
    rounded: '{rounded.update}'
    padding: 4px 12px
    height: 30px
  interval:
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.track}'
    padding: 8px
    height: 62px
  monthly:
    typography: '{typography.interval}'
    textColor: '{colors.text-secondary}'
    height: 45px
  yearly:
    typography: '{typography.interval}'
    textColor: '{colors.ink}'
    rounded: '{rounded.selection}'
    height: 45px
  plan-group:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.panel}'
  standard:
    textColor: '{colors.ink}'
    padding: 32px
  featured:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.raised}'
    rounded: '{rounded.panel}'
    padding: 48px 32px
  plan-name:
    typography: '{typography.plan}'
    textColor: '{colors.ink}'
  featured-name:
    typography: '{typography.featured}'
    textColor: '{colors.ink}'
  picker:
    rounded: '{rounded.tier}'
    padding: 4px
    height: 40px
  tier:
    typography: '{typography.tier}'
    textColor: '{colors.text-secondary}'
    rounded: '{rounded.tier}'
    height: 30px
  tier-selected:
    typography: '{typography.tier}'
    textColor: '{colors.ink}'
    rounded: '{rounded.tier}'
    height: 30px
  amount:
    typography: '{typography.amount}'
    textColor: '{colors.ink}'
  period:
    typography: '{typography.period}'
    textColor: '{colors.text-secondary}'
  previous:
    typography: '{typography.period}'
    textColor: '{colors.previous}'
  benefit:
    typography: '{typography.feature}'
    textColor: '{colors.ink}'
  description:
    typography: '{typography.feature}'
    textColor: '{colors.text-secondary}'
  product-title:
    typography: '{typography.product}'
    textColor: '{colors.ink}'
  product-label:
    typography: '{typography.label}'
    textColor: '{colors.accent}'
  shortcut:
    typography: '{typography.key}'
    rounded: '{rounded.link}'
    height: 18px
---

## Overview

Raycast centers a two-line headline over diagonal streaks of red. A floating navigation bar and a bright download key frame the composition. The Pro page trades the red for cold blue light. Pricing brings the controls forward with a continuous dark comparison and a slightly taller middle column.

## Colors

### Page and actions

Place `{colors.ink}` on `{colors.canvas}`. Navigation links use `{colors.text-secondary}` until hover brings them to `{colors.nav-hover}`. Pair `{colors.primary}` with `{colors.on-primary}`. The fill changes to `{colors.action-hover}` without changing the text. The small announcement link has a warm `{colors.update}` fill.

### Comparison

The outer gradient runs from `{colors.surface}` to `{colors.shade}`. The center rises from `{colors.raised}` to `{colors.lower}`. Both gradients run at 137 degrees with stops at 4.87% and 75.88%. Outline the group and center with `{colors.line}`. Use `{colors.previous}` for the crossed annual total. The selected interval has a radial highlight from `{colors.shine}` to `{colors.base}`.

### Product accents

The Pro section labels use `{colors.accent}`. Small highlights range from `{colors.sky}` on pricing to `{colors.ice}` on Pro. Keep the primary action neutral even on a colorful background.

## Typography

Inter carries headings and controls. Set the desktop headline at 64px on a 64px line with weight 600 and −1.28px tracking. Amounts keep the size and weight but open tracking to 0.3px. The 18px home introduction uses weight 400 and the Pro introduction uses 500. Both have 0.2px tracking. Use normal leading for the introduction, navigation, plan names and 48px Pro heading.

GeistMono (Geist Mono) sets the installation notes and billing units. Place the 14px monthly unit beside the amount, with a 14px line and 0.3px tracking. The original and discounted yearly totals share this face. Pro also uses jetBrainsMono (JetBrains Mono) with 1.44px tracking at 12px. The Windows launcher switches to Segoe UI Variable for the query and shortcut keys.

## Layout

At 1440px the navigation begins at x=118, y=16 and measures 1204px by 76px. Its internal padding is 16px by 32px. Leave 16px between links. The 540px headline starts at y=370 and the explanation follows 32px later. The download action starts at y=784. Its platform note follows after 16px.

Center the interval switch at y=156. Leave 48px between its lower edge and the main 1110px comparison row. Use three equal columns of about 369px inside the outer border. The middle column begins 15px above the frame. Its negative 16px block margins and 48px vertical padding keep the amounts and actions aligned within a pixel of their neighbors.

## Elevation & Depth

| Level | Treatment | Use |
|---|---|---|
| Header | 0 1px 1px rgba(255,255,255,.15) inset | Light along the upper edge |
| Tier | 0 1px 0 rgba(255,255,255,.06) inset | Selected option |
| Shortcut | 0 0 0 1px rgba(255,255,255,.2) inset | Outline around a key |
| Primary | 0 0 0 2px rgba(0,0,0,.5), 0 0 14px rgba(255,255,255,.19) | Dark rim and soft light |

The header uses 5px backdrop blur behind a translucent gradient and a 1px white edge at 6% opacity. The bright button has two inset highlights, white at the top and black at 20% below. Both sit 1px inside with a 0.4px blur.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.link}` | 6px | Navigation and keyboard shortcuts |
| `{rounded.button}` | 8px | Download and plan actions |
| `{rounded.panel}` | 16px | Header and plan frames |
| `{rounded.track}` | 31px | Billing control |
| `{rounded.selection}` | 22.5px | Active interval |
| `{rounded.tier}` | 999px | Tier options |
| `{rounded.update}` | 1000px | Announcement link |

## Components

### Navigation and actions

Give links 12px vertical and 8px horizontal padding. Hover changes gray text to white over 200ms. The download key has 8px by 12px padding and an 8px internal gap. Keep the 36px height on hover. The secondary action uses a vertical gradient from 3% to 10% white and a 1px rim of 25% white.

### Pricing

The billing switch measures about 280px by 62px with 8px padding and a 4px gap. The 45px selection moves between equally wide slots. Monthly changes the bright label, updates both paid rates and removes the annual comparison lines. The actions stay aligned. In yearly mode, cross out the original annual amount before the reduced total.

Use 20px bold names for the outer plans and 24px bold for the center. Their descriptions use 14px and 18px respectively. The individual picker has three options and the team picker has four. Both use a 40px track with 4px padding, a 1px border, a 2px gap and 30px options. Layer 9% white over a 4% white track for the selection. Choosing Max in the individual column changes that rate, name and action and leaves the team selection alone.

Start benefits 32px below the action. Give a 16px outlined check 6px of breathing room before the text. Space entries by 8px. Use 14px on 22.4px for both the bright benefit and its muted explanation.

### Product and launcher

Center the 48px product heading over an 18px introduction. Leave 56px between the paragraph and comparison action. The next section uses a 32px title on 38.4px lines. In the launcher, use 18px on 32px for the search query and 11px for keys in an 18px box.

### Interaction states

Keyboard focus on the Pricing link shows a 1px automatic outline in `#eeeeee` with a 1px offset. The inactive Max option uses a 2px solid white focus outline at 70% opacity with the same offset. Hover and press turn the option text white while leaving its background transparent. Dragging away and releasing returns the text to `#9c9c9d` and leaves the previous tier selected.

The monthly interval label stays gray during hover and press. Selecting it turns the text white at weight 500. Returning to annual restores the gray text. The selected tier has its own translucent fill, separate from these interval states.

## Do's and Don'ts

### Do

- Keep the brightest part of the artwork localized behind the heading.
- Preserve the unit beside every price and reserve the annual line across columns.

### Don't

- Avoid using the headline’s negative tracking on amounts.
- Avoid a colored primary button or a separate floating card for every feature.

## Responsive Behavior

### Breakpoints

| Viewport | Introduction | Comparison |
|---|---|---|
| 1440px | 76px navigation and 64px title. | Three joined columns. Outer padding is 32px. |
| 768px | 58px compact navigation with 16px gutters. The title remains 64px. | Free spans 736px with benefits alongside. Two 368px paid columns sit below with 40px side padding. |
| 390px | 358px bar. Title starts at y=260 with 36px type, 36px leading and −0.72px tracking. Copy drops to 14px. | Stack 358px panels with 24px padding and 16px gaps. Free reduces to its summary and amount. Prices stay 64px. |

The phone introduction omits the desktop installation group. The Pro title remains 48px and wraps to two lines.

### Layout changes

- At 1063px and 1064px the free plan moves from a full-width row to the first of three columns.
- At 879px and 880px the compact menu gives way to the full navigation.
- At 719px and 720px the single column changes to the free row above two paid columns. The desktop installation group returns and the title grows from 48px to 64px.
- At 419px and 420px the title grows from 36px to 48px. The 48px title uses a 48px line and −0.96px tracking through 719px. The supporting text stays at 14px.

## Iteration Guide

1. Center the headline before placing the streaks. Check both lines against the brightest red.
2. Align the price baselines and purchase keys with and without the annual amounts.
3. Check the four-option picker at phone width and preserve room for the per-user unit.

## Known Gaps

- Home, pricing and Pro retained dark surfaces under both device preferences.
- The launcher example covers Windows styling. Native app behavior, checkout, authenticated settings and other operating systems remain outside this guide. The decorative light patterns are original approximations.
