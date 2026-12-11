---
version: "1"
name: Slack
description: A centered introduction, violet actions and illustrated update cards for a collaboration platform.
colors:
  primary: '#730394'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#181818'
  text-secondary: '#5c5c5c'
  line: '#e5e5e5'
  surface: '#f9f0ff'
  nav: '#1d1d1d'
  black: '#000000'
  primary-hover: '#481a54'
  link: '#0b5cab'
  highlight: '#9602c7'
  lilac: '#efd5ff'
  wash: '#e5b9fe'
  comparison: '#f5f4f5'
  featured: '#a350af'
  sky: '#eaf5fe'
typography:
  heading:
    fontFamily: Salesforce-Avant-Garde
    fontSize: 64px
    fontWeight: 700
    lineHeight: 68px
    letterSpacing: -0.768px
  heading-medium:
    fontFamily: Salesforce-Avant-Garde
    fontSize: 48px
    fontWeight: 700
    lineHeight: 53.76px
    letterSpacing: -0.576px
  rotating-tablet:
    fontFamily: Salesforce-Avant-Garde
    fontSize: 40px
    fontWeight: 700
    lineHeight: 54px
    letterSpacing: -0.48px
  rotating-small:
    fontFamily: Salesforce-Avant-Garde
    fontSize: 32px
    fontWeight: 700
    lineHeight: 43.2px
    letterSpacing: -0.384px
  rotating-phone:
    fontFamily: Salesforce-Avant-Garde
    fontSize: 32px
    fontWeight: 700
    lineHeight: 40px
    letterSpacing: -0.256px
  heading-mobile:
    fontFamily: Salesforce-Avant-Garde
    fontSize: 32px
    fontWeight: 700
    lineHeight: 35.84px
    letterSpacing: -0.384px
  section:
    fontFamily: Salesforce-Avant-Garde
    fontSize: 50px
    fontWeight: 600
    lineHeight: 56px
    letterSpacing: -0.6px
  collection:
    fontFamily: Salesforce-Avant-Garde
    fontSize: 32px
    fontWeight: 700
    lineHeight: 40px
    letterSpacing: -0.384px
  subtitle:
    fontFamily: Salesforce-Sans
    fontSize: 18px
    fontWeight: 400
    lineHeight: 27.99px
    letterSpacing: -0.0216px
  body:
    fontFamily: Salesforce-Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 28px
    letterSpacing: -0.0192px
  nav:
    fontFamily: Salesforce-Sans
    fontSize: 15px
    fontWeight: 700
    lineHeight: 23.325px
    letterSpacing: -0.0216px
  account:
    fontFamily: Salesforce-Sans
    fontSize: 15px
    fontWeight: 700
    lineHeight: 24px
  button:
    fontFamily: Salesforce-Sans
    fontSize: 14px
    fontWeight: 700
    lineHeight: 18.004px
    letterSpacing: 0.798px
  chip:
    fontFamily: Salesforce-Sans
    fontSize: 12px
    fontWeight: 700
    lineHeight: 16px
  card-title:
    fontFamily: Salesforce-Avant-Garde
    fontSize: 24px
    fontWeight: 600
    lineHeight: 32px
    letterSpacing: -0.096px
  detail:
    fontFamily: Salesforce-Sans
    fontSize: 14px
    fontWeight: 700
    lineHeight: 20px
    letterSpacing: 0.1px
  footer:
    fontFamily: Salesforce-Sans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21.77px
    letterSpacing: -0.0216px
  plan:
    fontFamily: Salesforce-Avant-Garde
    fontSize: 18px
    fontWeight: 700
    lineHeight: 28.008px
    letterSpacing: -0.072px
  plan-copy:
    fontFamily: Salesforce-Sans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20.006px
  question:
    fontFamily: Salesforce-Sans
    fontSize: 18px
    fontWeight: 700
    lineHeight: 27.99px
    letterSpacing: -0.0216px
  quote:
    fontFamily: Salesforce-Sans
    fontSize: 28px
    fontWeight: 200
    lineHeight: 42px
    letterSpacing: -0.252px
  page-title:
    fontFamily: Salesforce-Avant-Garde
    fontSize: 50px
    fontWeight: 700
    lineHeight: 56px
    letterSpacing: -0.6px
rounded:
  action: 4px
  demo: 8px
  plan: 12px
  story: 16px
  card: 24px
  badge: 999px
spacing:
  pair: 8px
  nav: 12px
  plan: 16px
  lead: 20px
  card: 24px
  grid: 32px
  action: 40px
  proof: 48px
  features: 64px
  band: 72px
  close: 80px
components:
  nav-link:
    textColor: '{colors.nav}'
    typography: '{typography.nav}'
    padding: 0px
  nav-link-hover:
    textColor: '{colors.nav}'
    typography: '{typography.nav}'
    padding: 0px
  sign-in:
    textColor: '{colors.nav}'
    typography: '{typography.account}'
    padding: 8px 0px
    height: 42px
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.action}'
    padding: 12px 16px
    height: 42px
  button-primary-hover:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-hover}'
    typography: '{typography.button}'
    rounded: '{rounded.action}'
    padding: 12px 16px
    height: 42px
  button-phone:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.action}'
    padding: 8px
    height: 34px
  button-demo:
    textColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.action}'
    padding: 12px 16px
    height: 42px
  hero-action:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.action}'
    padding: 19px 40px 20px
    height: 57px
  hero-outline:
    textColor: '{colors.primary}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.button}'
    rounded: '{rounded.action}'
    padding: 19px 40px 20px
    height: 57px
  inverse:
    textColor: '{colors.primary}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.button}'
    rounded: '{rounded.action}'
    padding: 19px 40px 20px
    height: 57px
  badge:
    textColor: '{colors.primary}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.chip}'
    rounded: '{rounded.badge}'
    padding: 4px 10px
    height: 24px
  update:
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.card}'
    padding: 0px
  update-copy:
    padding: 24px 24px 56px
  feature:
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.card}'
    padding: 0px
  plan-action:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.action}'
    padding: 20px 16px
    height: 58px
  question:
    typography: '{typography.question}'
    rounded: '{rounded.action}'
    padding: 32px 48px 32px 0px
  footer-link:
    textColor: '{colors.text-secondary}'
    typography: '{typography.footer}'
    padding: 0px
---

## Overview

Slack sets the promise in the center of the homepage and gives the product demonstration the next full row. The features page splits the same introduction across copy and media. Pricing puts the plans side by side so the action in each column sits on a common baseline.

## Colors

### Actions and reading

Use `{colors.primary}` with `{colors.on-primary}` for the next step. The hover shade `{colors.primary-hover}` also anchors large sections. Keep navigation in `{colors.nav}`, titles in `{colors.ink}`, descriptions in the footer in `{colors.text-secondary}` and resource links in `{colors.link}`. The account link underlines in `{colors.black}`.

### Sections and cards

The introduction starts with `{colors.canvas}` through 46.382%, passes through `{colors.lilac}` at 71.215% and ends in `{colors.wash}`. Use `{colors.surface}` behind announcements and small tags. Reserve `{colors.highlight}` for the selected feature and `{colors.sky}` for the partner band. `{colors.line}` separates cards, `{colors.comparison}` distinguishes comparison cells and `{colors.featured}` frames the promoted plan.

## Typography

Salesforce-Avant-Garde carries the 64px opening line with tight tracking and 68px leading. Salesforce-Sans gives the 14px actions a much looser 0.798px letter spacing. Set those labels in capitals. Let update descriptions breathe on 28px lines.

| Role | Typeface | Size and line height | Weight |
|---|---|---|---|
| `{typography.heading}` | Salesforce-Avant-Garde | 64px / 68px | 700 |
| `{typography.heading-medium}` | Salesforce-Avant-Garde | 48px / 53.76px | 700 |
| `{typography.rotating-tablet}` | Salesforce-Avant-Garde | 40px / 54px | 700 |
| `{typography.rotating-small}` | Salesforce-Avant-Garde | 32px / 43.2px | 700 |
| `{typography.rotating-phone}` | Salesforce-Avant-Garde | 32px / 40px | 700 |
| `{typography.heading-mobile}` | Salesforce-Avant-Garde | 32px / 35.84px | 700 |
| `{typography.section}` | Salesforce-Avant-Garde | 50px / 56px | 600 |
| `{typography.collection}` | Salesforce-Avant-Garde | 32px / 40px | 700 |
| `{typography.subtitle}` | Salesforce-Sans | 18px / 27.99px | 400 |
| `{typography.body}` | Salesforce-Sans | 16px / 28px | 400 |
| `{typography.nav}` | Salesforce-Sans | 15px / 23.325px | 700 |
| `{typography.account}` | Salesforce-Sans | 15px / 24px | 700 |
| `{typography.button}` | Salesforce-Sans | 14px / 18.004px | 700 |
| `{typography.chip}` | Salesforce-Sans | 12px / 16px | 700 |
| `{typography.card-title}` | Salesforce-Avant-Garde | 24px / 32px | 600 |
| `{typography.detail}` | Salesforce-Sans | 14px / 20px | 700 |
| `{typography.footer}` | Salesforce-Sans | 14px / 21.77px | 400 |
| `{typography.plan}` | Salesforce-Avant-Garde | 18px / 28.008px | 700 |
| `{typography.plan-copy}` | Salesforce-Sans | 14px / 20.006px | 400 |
| `{typography.question}` | Salesforce-Sans | 18px / 27.99px | 700 |
| `{typography.quote}` | Salesforce-Sans | 28px / 42px | 200 |
| `{typography.page-title}` | Salesforce-Avant-Garde | 50px / 56px | 700 |

## Layout

The fixed desktop navigation occupies 80px. Its content and the four-column updates share 1280px between 80px margins. The title spans 960px with a 20px gap before the supporting line. Leave 16px to the actions, then 48px to the trust caption. Center an 800px wide demonstration below. The dark feature band uses 72px vertical padding and the closing band uses 80px.

On Features, fit 512px of headline beside 704px of media. On Pricing, start the four columns at x = 80px. The first plan measures 319px wide and the highlighted one 322px. The comparison table below uses 45px rows for individual entries.

## Elevation & Depth

| Level | Shadow | Use |
|---|---|---|
| Media | 0 0 32px rgba(24,24,24,0.1) | Video in the dark feature band |

A 1px rule encloses a resting update. The secondary action uses an inset stroke so its width holds as the stroke thickens.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.action}` | 4px | Header and hero buttons |
| `{rounded.demo}` | 8px | Opening video |
| `{rounded.plan}` | 12px | Featured plan |
| `{rounded.story}` | 16px | Customer video |
| `{rounded.card}` | 24px | Update and feature cards |
| `{rounded.badge}` | 999px | Update tags |

## Components

### Header and actions

`{components.nav-link}` keeps its foreground on hover. The separate `{components.sign-in}` link turns black and underlines. Pair the 42px `{components.button-primary}` and `{components.button-demo}` in the header. Use `{components.hero-action}` and `{components.hero-outline}` at 57px with 8px between them. The primary fill reaches `{components.button-primary-hover}` after 420ms. The outline grows from 1px to 2px. Focus squares the action corners and draws a 2px dotted violet ring 5px outside. Pressing the primary keeps its dark fill and brings the dotted outline to the edge.

### Open Product menu

At 1440px the white Product panel spans the viewport and extends 576px below the header. Center four 216px link columns and a 240px column of illustrated cards in a 1230px area with 32px gutters. Give each destination an 18px name and a 14px description, separated by 4px. At 390px the menu fills the screen with 16px side insets. Use bold 18px labels for the main choices and leave 8px between the two 358px wide actions near the bottom. Opening Product replaces those choices with one column below a 53px bar containing Back and Close. Leave 16px between links and 32px between groups.

### Updates and features

Start `{components.update}` with 294 × 180px of artwork inside a 296px frame. The `{components.update-copy}` block leaves 24px on each side. Place `{components.badge}` 16px above the title, then allow 8px to the description. The shorter `{components.feature}` uses a 32px icon and has a 258px outer height in the first desktop row.

### Plans and footer

Give the highlighted column a 2px edge and a 50px cap. Its `{components.plan-action}` is 58px tall. The `{components.question}` rows have 32px vertical padding. Below the final band, a region selector precedes 176px wide groups of `{components.footer-link}` entries and a separate legal row.

## Do's and Don'ts

- Save the dark band for a change in subject or the final invitation.
- Keep the badge, title and description on one left edge.
- Avoid carrying the desktop action width into the phone header.

## Responsive Behavior

Slack serves a fixed headline and a rotating headline. Both place the two actions side by side from 1024px up and stack them below that width. The fixed headline uses `{typography.heading}` at 1280px and above, `{typography.heading-medium}` from 1024px to 1279px and `{typography.heading-mobile}` on narrower screens.

| Width | Fixed headline | Header | Hero actions |
|---|---|---|---|
| 1440px | 64px | 80px | Side by side |
| 768px | 32px | 80px | 288px stack |
| 390px | 32px | 55px | 288px stack |

The rotating headline uses the same desktop size at 1440px and 1024px. It scales fluidly between the observed 900px and 1023px widths. At 768px it uses `{typography.rotating-tablet}`, at 640px `{typography.rotating-small}` and at 390px `{typography.rotating-phone}`. At 390px both versions use 32px letters, but the rotating line occupies 40px vertically and the fixed line occupies 35.84px.

Desktop category links appear at 1085px. At 390px `{components.button-phone}` is 34px high and the stacked hero actions have a 16px gap. Pricing leads with a 359px wide plan. The feature page actions use the full 359px column. The footer groups collapse to a 358px navigation area.

## Iteration Guide

Try a two-line update title and three lines of supporting copy. Confirm the action pair stays centered and the inset edge never moves the label. Check the phone menu beside the compact action.

## Known Gaps

Coverage includes the public homepage, pricing and features. The homepage retained its light surfaces with a dark system preference. Menu coverage is limited to the signed-out homepage navigation and its Product panel. Workspace conversations, video playback and checkout are outside this entry.
