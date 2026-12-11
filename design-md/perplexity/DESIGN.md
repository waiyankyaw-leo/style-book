---
version: "1"
name: Perplexity
description: Perplexity places a question and a rounded writing area beside a persistent session list.
colors:
  primary: '#252525'
  on-primary: '#fbfbfb'
  canvas: '#fbfbfb'
  ink: '#0b2833'
  text-secondary: '#0b2833bf'
  line: '#0d283626'
  surface: '#ffffff'
  quiet: '#1c1c1c12'
  accent: '#016a71'
  tint: '#006f6f17'
  overlay: '#00000080'
  switch: '#1c1c1c09'
  track: '#0e393912'
  composer: '#ffffff'
  secondary-card: '#1c1c1c09'
  companion: '#1c1c1c09'
  suggestion-label: '#0b2833'
  suggestion-copy: '#0b2833bf'
  primary-dark: '#dbdee3'
  on-primary-dark: '#15171b'
  canvas-dark: '#15171b'
  ink-dark: '#dbdee3'
  text-secondary-dark: '#dcdfe3a6'
  line-dark: '#dcdce324'
  surface-dark: '#1b1d21'
  quiet-dark: '#dddddd0f'
  accent-dark: '#4e99a3'
  tint-dark: '#4e9ba617'
  overlay-dark: '#00000080'
  switch-dark: '#0000002e'
  track-dark: '#00000040'
  composer-dark: '#15171b'
  secondary-card-dark: '#016a71'
  companion-dark: '#081f22'
  suggestion-label-dark: '#ffffff'
  suggestion-copy-dark: '#ffffffb3'
typography:
  heading:
    fontFamily: pplxSans
    fontSize: 26px
    fontWeight: 400
    lineHeight: 39px
    letterSpacing: -0.13px
  body:
    fontFamily: pplxSans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  nav:
    fontFamily: pplxSans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  button:
    fontFamily: pplxSans
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  suggestion:
    fontFamily: pplxSans
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  description:
    fontFamily: pplxSans
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16px
  badge:
    fontFamily: pplxSans
    fontSize: 11px
    fontWeight: 500
    lineHeight: 16.5px
  automation:
    fontFamily: pplxSerif
    fontSize: 20px
    fontWeight: 400
    lineHeight: 28px
  dialog:
    fontFamily: pplxSerif
    fontSize: 24px
    fontWeight: 400
    lineHeight: 31.2px
  tab:
    fontFamily: pplxSans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 18px
  plan:
    fontFamily: pplxSans
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  price:
    fontFamily: pplxSans
    fontSize: 36px
    fontWeight: 400
    lineHeight: 36px
  period:
    fontFamily: pplxSans
    fontSize: 12px
    fontWeight: 400
    lineHeight: 18px
  feature:
    fontFamily: pplxSans
    fontSize: 12px
    fontWeight: 400
    lineHeight: 20px
  bonus:
    fontFamily: pplxSans
    fontSize: 13px
    fontWeight: 600
    lineHeight: 18px
  essential:
    fontFamily: pplxSans
    fontSize: 12px
    fontWeight: 600
    lineHeight: 20px
  legal:
    fontFamily: pplxSans
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
rounded:
  nav: 6px
  button: 8px
  suggestion: 12px
  plan: 16px
  composer: 20px
  frame: 24px
  pill: 9999px
spacing:
  switch: 3px
  rail: 8px
  icon: 10px
  tools: 12px
  suggestion: 16px
  plan: 24px
components:
  nav-link:
    padding: 0px 8px
    height: 32px
    textColor: '{colors.ink}'
    rounded: '{rounded.nav}'
    typography: '{typography.nav}'
  nav-link-hover:
    padding: 0px 8px
    height: 32px
    textColor: '{colors.ink}'
    backgroundColor: '{colors.quiet}'
    rounded: '{rounded.nav}'
    typography: '{typography.nav}'
  button-primary:
    padding: 0px 12px
    height: 40px
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.button}'
    typography: '{typography.button}'
  button-primary-hover:
    padding: 0px 12px
    height: 40px
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.button}'
    typography: '{typography.button}'
  button-secondary:
    padding: 0px 12px
    height: 40px
    textColor: '{colors.ink}'
    backgroundColor: '{colors.quiet}'
    rounded: '{rounded.button}'
    typography: '{typography.button}'
  button-secondary-hover:
    padding: 0px 12px
    height: 40px
    textColor: '{colors.text-secondary}'
    backgroundColor: '{colors.quiet}'
    rounded: '{rounded.button}'
    typography: '{typography.button}'
  plans:
    padding: 0px 8px
    height: 24px
    textColor: '{colors.ink}'
    rounded: '{rounded.pill}'
    typography: '{typography.legal}'
  composer:
    padding: 12px 0px 0px
    textColor: '{colors.ink}'
    backgroundColor: '{colors.composer}'
    rounded: '{rounded.composer}'
    typography: '{typography.body}'
  suggestion:
    padding: 16px
    textColor: '{colors.ink}'
    backgroundColor: '{colors.secondary-card}'
    typography: '{typography.description}'
  badge:
    padding: 3px 6px
    textColor: '{colors.accent}'
    backgroundColor: '{colors.tint}'
    rounded: '{rounded.pill}'
    typography: '{typography.badge}'
  selector:
    padding: 3px
    textColor: '{colors.ink}'
    backgroundColor: '{colors.switch}'
    rounded: '{rounded.pill}'
    typography: '{typography.tab}'
  selected:
    padding: 0px 10px
    height: 32px
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.pill}'
    typography: '{typography.tab}'
  tab:
    padding: 0px 10px
    height: 32px
    textColor: '{colors.text-secondary}'
    rounded: '{rounded.pill}'
    typography: '{typography.tab}'
  plan:
    padding: 24px
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.plan}'
    typography: '{typography.body}'
  highlight:
    padding: 8px
    textColor: '{colors.accent}'
    backgroundColor: '{colors.tint}'
    rounded: '{rounded.frame}'
    typography: '{typography.bonus}'
  offer:
    padding: 4px 8px
    textColor: '{colors.accent}'
    backgroundColor: '{colors.tint}'
    rounded: '{rounded.nav}'
    typography: '{typography.description}'
---

## Overview

Perplexity places a question and a rounded writing area beside a persistent session list. The signed-out workspace, Automations page and plan comparison share compact controls, with a serif heading reserved for the plan dialog.

## Colors

### Workspace

Place `{colors.ink}` and `{colors.text-secondary}` over `{colors.canvas}`. Give the writing area `{colors.composer}` and its mode switch `{colors.track}`. Use `{colors.line}` for quiet boundaries. Reserve `{colors.accent}` and `{colors.tint}` for small notices and selected offers.

### Plans

Pair `{colors.primary}` and `{colors.on-primary}` for a paid plan. Use `{colors.quiet}` for the free option. Set `{colors.surface}` panels over the `{colors.overlay}` backdrop. In the dark theme the workspace shifts to deep charcoal, the cards sit a step lighter and the paid action becomes pale.

## Typography

Use pplxSans for the 26px question, 14px sidebar items and 16px actions. The regular weight changes from 400 to 350 in dark mode. Medium changes from 500 to 450. The 24px `{typography.dialog}` uses pplxSerif. Align the 36px `{typography.price}` with two 18px lines of billing detail.

## Layout

At 1440px a 280px rail leaves 1160px for the workspace. Center the 640px composer in that area. The question ends 37px above it. Two 314px suggestions share a row with 12px between them. Small legal links sit at the bottom. Automations uses a 20px heading above a 40px creation action and a separate 720px writing area.

## Elevation & Depth

A translucent edge defines suggestions. The plan comparison dims the workspace behind a 1080px dialog. Keep the subtle card shadows inside that layer. A tinted surround distinguishes the featured offer.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.nav}` | 6px | Nav |
| `{rounded.button}` | 8px | Button |
| `{rounded.suggestion}` | 12px | Suggestion |
| `{rounded.plan}` | 16px | Plan |
| `{rounded.composer}` | 20px | Composer |
| `{rounded.frame}` | 24px | Frame |
| `{rounded.pill}` | 9999px | Pill |

## Components

### Workspace controls

The 32px `{components.nav-link}` has 8px side padding and a 10px icon gap. Its `{components.nav-link-hover}` fill arrives over 150ms. The compact `{components.plans}` link sits next to sign-in. The preview adapts the rail controls to a horizontal row, using the 56px band occupied by the workspace tools.

The `{components.composer}` is 120px high inside a 6px surround. Place a 36px mode track and a 32px round voice action along its lower edge. Use 16px padding inside each `{components.suggestion}`. In dark mode the first suggestion uses teal, the second deep green, and both use white titles.

### Plan comparison

A 38px `{components.selector}` surrounds 32px audience tabs. The personal view presents three columns. On desktop, Education and Business each use two 360px columns with a 16px gap. Education pairs a free option with a paid card that stacks separate student and educator actions. Both Business cards place the per-seat monthly unit above the annual billing note. The audience switch changes the plans. The displayed paid rates use monthly units billed yearly.

Each `{components.plan}` has 24px padding. The paid cards sit within 8px frames. Use `{components.highlight}` for the featured surround and `{components.offer}` for the small status tag. Give 12px feature lines 20px leading. Anchor the 40px actions at the bottom. Hover reduces `{components.button-primary}` opacity to 80 percent in 300ms. The `{components.button-secondary}` label shifts to the secondary text tone.

## Do's and Don'ts

- Keep the amount and billing terms together.
- Leave space above unfeatured cards so their actions align.
- Avoid treating the audience tabs as a billing toggle.

## Responsive Behavior

| Width | Writing area | Personal plans |
|---|---|---|
| 1440px | 640px | Three across |
| 768px | 630px | Two then one |
| 390px | 348px | One per row |

The full sidebar appears at 769px. At compact widths the writing area moves toward the bottom. At 390px the field measures 348 × 120px, the mode track shrinks to 76px with icons only, and the two suggestions disappear. The phone plan cards span 358px and retain a 16px gap.

## Iteration Guide

Check the longest feature at tablet width. Let the last card move below its neighbors and keep the price note together when the card narrows.

## Known Gaps

Coverage includes the public workspace, Automations introduction and signed-out plan dialog. Personal and Business showed annual billing text without a separate monthly switch. Account tools, generated results, checkout and paid workflows are outside this entry. The preview uses local font fallbacks and sample amounts.
