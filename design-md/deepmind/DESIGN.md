---
version: "1"
name: Google DeepMind
description: Research announcements and model pages with expansive media, quiet controls and dense benchmark tables.
colors:
  primary: '#121317'
  primary-dark: '#f8f9fc'
  on-primary: '#ffffff'
  on-primary-dark: '#121317'
  canvas: '#ffffff'
  canvas-dark: '#121317'
  ink: '#121317'
  ink-dark: '#f8f9fc'
  text-secondary: '#45474d'
  text-secondary-dark: '#b2bbc5'
  line: '#2122261f'
  line-dark: '#e6eaf01f'
  surface: '#f8f9fc'
  surface-dark: '#18191d'
  nav-hover: '#ffffffcc'
  nav-hover-dark: '#111316cc'
  wash: '#e6eaf01f'
  wash-dark: '#2122261f'
  card-action: '#ffffff'
  card-paper: '#f8f9fc'
  card-ink: '#121317'
  card-description: '#121318b8'
  benchmark: '#f8f9fc'
  benchmark-dark: '#212226'
  score: '#9dd2ff'
  score-dark: '#2b4fda'
  score-ink: '#1e2867'
  score-ink-dark: '#dcf1ff'
  api-paper: '#ffffff'
  api-paper-dark: '#191919'
  api-ink: '#1b1b1e'
  api-ink-dark: '#d4d4d4'
  api-muted: '#565b61'
  api-muted-dark: '#8c8c8c'
  api-rule: '#d7d7d980'
  api-rule-dark: '#262626'
  api-button: '#ffffff'
  api-button-dark: '#323232'
  api-label: '#2b2d31'
  api-label-dark: '#fcfcfc'
  api-edge: '#d7d8da'
  api-edge-dark: '#333333'
  check: '#3ca059'
  check-dark: '#3ddb85'
typography:
  heading:
    fontFamily: Google Sans Flex
    fontSize: 56px
    fontWeight: 500
    lineHeight: 60.48px
    letterSpacing: -0.19824px
  heading-mobile:
    fontFamily: Google Sans Flex
    fontSize: 48px
    fontWeight: 500
    lineHeight: 51.84px
    letterSpacing: -0.13992px
  display:
    fontFamily: Google Sans Flex
    fontSize: 98px
    fontWeight: 500
    lineHeight: 96.04px
    letterSpacing: -2.66756px
  display-mobile:
    fontFamily: Google Sans Flex
    fontSize: 34px
    fontWeight: 500
    lineHeight: 36.04px
    letterSpacing: -0.32096px
  section:
    fontFamily: Google Sans Flex
    fontSize: 32px
    fontWeight: 500
    lineHeight: 33.92px
    letterSpacing: -0.544px
  body:
    fontFamily: Google Sans Flex
    fontSize: 17.5px
    fontWeight: 400
    lineHeight: 25.375px
    letterSpacing: 0.2079px
  card-title:
    fontFamily: Google Sans Flex
    fontSize: 20px
    fontWeight: 500
    lineHeight: 29px
    letterSpacing: -0.0888px
  nav:
    fontFamily: Google Sans Flex
    fontSize: 14.5px
    fontWeight: 500
    lineHeight: 21.025px
    letterSpacing: 0.132965px
  button:
    fontFamily: Google Sans Flex
    fontSize: 17.5px
    fontWeight: 450
    lineHeight: 24px
    letterSpacing: 0.2079px
  compact:
    fontFamily: Google Sans Flex
    fontSize: 14.5px
    fontWeight: 450
    lineHeight: 18.125px
    letterSpacing: 0.2079px
  footer:
    fontFamily: Google Sans Flex
    fontSize: 17.5px
    fontWeight: 450
    lineHeight: 25.375px
    letterSpacing: 0.2079px
  benchmark:
    fontFamily: Google Sans Flex
    fontSize: 14.5px
    fontWeight: 500
    lineHeight: 21.025px
    letterSpacing: 0.165735px
  score:
    fontFamily: Google Sans Flex
    fontSize: 14.5px
    fontWeight: 400
    lineHeight: 21.025px
    letterSpacing: 0.165735px
  api-title:
    fontFamily: Inter Tight
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
    letterSpacing: -0.16px
  api-feature:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 23.1px
  api-action:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 500
    lineHeight: 21px
  api-tab:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 500
    lineHeight: 14px
  api-head:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: 600
    lineHeight: 18px
    letterSpacing: 0.13px
  api-rate:
    fontFamily: Inter
    fontSize: 13.5px
    fontWeight: 400
    lineHeight: 20.25px
rounded:
  pill: 9999px
  media: 16px
  model: 24px
  api-card: 12px
  footer: 4px
spacing:
  pair: 8px
  cell: 16px
  card: 24px
  gutter: 28px
  actions: 32px
  lead: 60px
  edge: 72px
components:
  page:
    padding: 0px
    typography: '{typography.body}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
  page-dark:
    padding: 0px
    typography: '{typography.body}'
    textColor: '{colors.ink-dark}'
    backgroundColor: '{colors.canvas-dark}'
  model-caption:
    padding: 0px
    typography: '{typography.body}'
    textColor: '{colors.card-description}'
  nav-link-hover-dark:
    padding: 8px 16px
    typography: '{typography.nav}'
    textColor: '{colors.ink-dark}'
    backgroundColor: '{colors.nav-hover-dark}'
    rounded: '{rounded.pill}'
    height: 37px
  button-primary-dark:
    padding: 12px 24px
    typography: '{typography.button}'
    textColor: '{colors.on-primary-dark}'
    backgroundColor: '{colors.primary-dark}'
    rounded: '{rounded.pill}'
    height: 48px
  newsletter-dark:
    padding: 4px 4px 4px 24px
    typography: '{typography.body}'
    textColor: '{colors.text-secondary-dark}'
    backgroundColor: '{colors.surface-dark}'
    rounded: '{rounded.pill}'
    height: 44px
  benchmark-heading-dark:
    padding: 8px 16px 8px 0px
    typography: '{typography.benchmark}'
    textColor: '{colors.ink-dark}'
    backgroundColor: '{colors.benchmark-dark}'
  score-cell-dark:
    padding: 8px 16px
    typography: '{typography.score}'
    textColor: '{colors.score-ink-dark}'
    backgroundColor: '{colors.score-dark}'
  api-card-dark:
    padding: 20px 22px
    typography: '{typography.api-feature}'
    textColor: '{colors.api-ink-dark}'
    backgroundColor: '{colors.api-paper-dark}'
    rounded: '{rounded.api-card}'
  api-action-dark:
    padding: 0px 12px
    typography: '{typography.api-action}'
    textColor: '{colors.api-label-dark}'
    backgroundColor: '{colors.api-button-dark}'
    rounded: '{rounded.api-card}'
    height: 32px
  api-feature:
    padding: 0px
    typography: '{typography.api-feature}'
    textColor: '{colors.api-muted}'
  api-feature-dark:
    padding: 0px
    typography: '{typography.api-feature}'
    textColor: '{colors.api-muted-dark}'
  api-check:
    padding: 0px
    textColor: '{colors.check}'
  api-check-dark:
    padding: 0px
    textColor: '{colors.check-dark}'
  nav-link:
    padding: 8px 16px
    typography: '{typography.nav}'
    textColor: '{colors.ink}'
    rounded: '{rounded.pill}'
    height: 37px
  nav-link-hover:
    padding: 8px 16px
    typography: '{typography.nav}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.nav-hover}'
    rounded: '{rounded.pill}'
    height: 37px
  button-primary:
    padding: 12px 24px
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    height: 48px
  button-primary-hover:
    padding: 12px 24px
    typography: '{typography.button}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    rounded: '{rounded.pill}'
    height: 48px
  button-secondary:
    padding: 12px 24px
    typography: '{typography.button}'
    textColor: '{colors.ink}'
    rounded: '{rounded.pill}'
    height: 48px
  button-compact:
    padding: 8px 16px
    typography: '{typography.compact}'
    textColor: '{colors.card-action}'
    backgroundColor: '{colors.card-ink}'
    rounded: '{rounded.pill}'
    height: 34px
  media:
    padding: 0px
    rounded: '{rounded.media}'
  model-card:
    padding: 0px
    typography: '{typography.card-title}'
    textColor: '{colors.card-ink}'
    backgroundColor: '{colors.card-paper}'
    rounded: '{rounded.model}'
  newsletter:
    padding: 4px 4px 4px 24px
    typography: '{typography.body}'
    textColor: '{colors.text-secondary}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.pill}'
    height: 44px
  footer-link:
    padding: 0px
    typography: '{typography.footer}'
    textColor: '{colors.ink}'
    rounded: '{rounded.footer}'
  benchmark-heading:
    padding: 8px 16px 8px 0px
    typography: '{typography.benchmark}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.benchmark}'
  score-cell:
    padding: 8px 16px
    typography: '{typography.score}'
    textColor: '{colors.score-ink}'
    backgroundColor: '{colors.score}'
  api-card:
    padding: 20px 22px
    typography: '{typography.api-feature}'
    textColor: '{colors.api-ink}'
    backgroundColor: '{colors.api-paper}'
    rounded: '{rounded.api-card}'
  api-action:
    padding: 0px 12px
    typography: '{typography.api-action}'
    textColor: '{colors.api-label}'
    backgroundColor: '{colors.api-button}'
    rounded: '{rounded.api-card}'
    height: 32px
  api-tab:
    padding: 0px
    typography: '{typography.api-tab}'
    textColor: '{colors.api-ink}'
  api-head:
    padding: 12px 16px
    typography: '{typography.api-head}'
    textColor: '{colors.api-ink}'
  api-rate:
    padding: 12px 16px
    typography: '{typography.api-rate}'
    textColor: '{colors.api-ink}'
  outline-ring:
    backgroundColor: '{colors.line}'
  outline-ring-dark:
    backgroundColor: '{colors.line-dark}'
  primary-overlay:
    backgroundColor: '{colors.wash}'
  primary-overlay-dark:
    backgroundColor: '{colors.wash-dark}'
  api-card-border:
    backgroundColor: '{colors.api-rule}'
  api-card-border-dark:
    backgroundColor: '{colors.api-rule-dark}'
  api-action-border:
    backgroundColor: '{colors.api-edge}'
  api-action-border-dark:
    backgroundColor: '{colors.api-edge-dark}'
---

## Overview

Lead with one research finding. Center the announcement above a wide image, then give the reader a direct route to the publication. The model directory uses repeated portraits for browsing. A model detail page trades that repetition for a large name and comparable results.

## Colors

Use ink on canvas for the editorial frame. Both reverse with system appearance. Keep the featured Gemini portrait pale with a dark caption in both themes. Other model tiles follow the page surface. Reserve the blue fill for a benchmark result and pair it with score ink. The developer comparison has its own paper, rules and green checks.

## Typography

Google Sans Flex sets the home title at 56px with 60.48px leading and weight 500. The product name reaches 98px with slightly tighter leading than its type size. Use 17.5px for descriptions and large actions, changing weight from 400 to 450 for the action. Keep table text at 14.5px. Use Inter Tight for developer tier names and Inter for their details.

## Layout

At 1440px, leave 72px at the outside of the editorial grid. Center the 848 × 477 media frame 60px below the title. Leave another 32px to the action pair and 8px between actions. For model discovery, use tall 400 × 600 portraits with a 24px text inset. Return to the wider grid for newsletter and footer links.

## Elevation & Depth

The editorial page uses open space and pale surfaces. Draw the secondary pill with a one-pixel outer shadow in the line color. The developer tier panel adds a 1px border and a soft black shadow at 4% opacity, 1px below with 3px blur.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.pill}` | 9999px | Pill |
| `{rounded.media}` | 16px | Media |
| `{rounded.model}` | 24px | Model |
| `{rounded.api-card}` | 12px | Api card |
| `{rounded.footer}` | 4px | Footer |

Clip the image itself. Keep numeric cells square so a highlighted value meets its row rules.

## Components

### Editorial controls

The 65px header holds 37px navigation pills with 8px by 16px padding. On hover, add a translucent surface and a one-pixel ring over 200ms. The 48px primary keeps its base color and gains a 12% overlay over 300ms. Use a 4% overlay on the outlined alternative in light mode. A 34px compact pill fits below a portrait caption. Give the 44px newsletter field a 24px leading inset and 4px around its trailing action.

### Model comparisons

Set the category label flush left. Inset numeric cells 8px vertically and 16px horizontally. Highlight only the selected result, keeping the same type size as its peers.

### Pricing on Google AI Studio

The Gemini Developer API pricing page is a related developer surface. Put three tier panels in an 823px row with 16px gaps and 20px by 22px padding. Follow each 16px semibold tier name with 14px benefits, green checks and a 32px bordered action. In light mode the white action turns pale gray over 150ms on hover.

Standard and Batch change the processing mode and displayed rates. Use 14px medium tab labels above feature, free and paid columns. State the unit per million tokens near the comparison. Give 13px semibold headings and 13.5px regular prices the same 12px by 16px padding. Keep unavailable entries distinct from zero cost.

## Do's and Don'ts

- Do keep each release title close to its supporting visual.
- Do repeat units whenever the basis of comparison changes.
- Don't turn every action into a filled pill.
- Don't apply developer typography to a research article.

## Responsive Behavior

| Viewport | Home media | Model portrait | Developer pricing |
|---|---|---|---|
| 1440px | 848 × 477 | 400 × 600 | Three tiers across |
| 768px | 712 × 401 | 435 × 652 | Two 294px tiers across |
| 390px | 334 × 188 | 244 × 365 | 304px tier with next tier visible |

At tablet and phone widths keep 28px side margins on the home media and a 48px title. Stack the phone actions. The product name contracts to 34px on phone. Let the 420px rate table scroll within its 358px region.

## Iteration Guide

Start with the media ratio and title wrap. Add the paired actions, then check portrait captions against the light artwork in dark mode. Compare a long feature label with a short price at phone width. Scrolling the table must leave the page edge fixed.

## Known Gaps

The public research pages provide no standalone DeepMind plan comparison. The related API page showed processing modes without a monthly or annual selector. Account billing, checkout, newsletter submission and signed-in developer tools remain outside this scope.
