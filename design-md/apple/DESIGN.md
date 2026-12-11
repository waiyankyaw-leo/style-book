---
version: "1"
name: Apple
description: Apple centers a short product story over broad artwork and paired blue actions.
colors:
  primary: "#0071e3"  # Main action
  on-primary: "#ffffff"  # Filled button text
  canvas: "#ffffff"  # Page seams
  ink: "#1d1d1f"  # Light panel headings
  text-secondary: "#6e6e73"  # Supporting store title
  line: "#00000029"  # Footer dividers
  surface: "#f5f5f7"  # Product panel and footer
  bar: "#ffffffcc"  # Translucent navigation
  navigation: "#000000cc"  # Menu text
  nav-hover: "#000000"  # Menu hover
  link: "#0066cc"  # Outline button
  primary-hover: "#0076df"  # Hovered action
  press: "#006edb"  # Pressed action
  link-dark: "#2997ff"  # Link on black
  store: "#810831"  # Store introduction
  new: "#b64400"  # Product release label
  legal: "#0000008f"  # Footer notes
  directory: "#000000b8"  # Directory links
  media: "#434345b8"  # Media playback control
typography:
  heading:
    fontFamily: SF Pro Display
    fontSize: 56px
    fontWeight: 600
    lineHeight: 60px
    letterSpacing: -0.28px
  heading-tablet:
    fontFamily: SF Pro Display
    fontSize: 48px
    fontWeight: 600
    lineHeight: 52.0077px
    letterSpacing: -0.096px
  heading-mobile:
    fontFamily: SF Pro Display
    fontSize: 32px
    fontWeight: 600
    lineHeight: 36px
    letterSpacing: 0.064px
  intro:
    fontFamily: SF Pro Display
    fontSize: 28px
    fontWeight: 400
    lineHeight: 32px
    letterSpacing: 0.196px
  intro-tablet:
    fontFamily: SF Pro Display
    fontSize: 24px
    fontWeight: 400
    lineHeight: 28px
    letterSpacing: 0.216px
  intro-mobile:
    fontFamily: SF Pro Display
    fontSize: 19px
    fontWeight: 400
    lineHeight: 23px
    letterSpacing: 0.228px
  body:
    fontFamily: SF Pro Text
    fontSize: 17px
    fontWeight: 400
    lineHeight: 25px
    letterSpacing: -0.374px
  button:
    fontFamily: SF Pro Text
    fontSize: 17px
    fontWeight: 400
    lineHeight: 20.0002px
    letterSpacing: -0.374px
  small:
    fontFamily: SF Pro Text
    fontSize: 14px
    fontWeight: 400
    lineHeight: 18.0008px
    letterSpacing: -0.224px
  nav:
    fontFamily: SF Pro Text
    fontSize: 12px
    fontWeight: 400
    lineHeight: 12px
    letterSpacing: -0.12px
  tile-title:
    fontFamily: SF Pro Display
    fontSize: 40px
    fontWeight: 600
    lineHeight: 44px
  tile-body:
    fontFamily: SF Pro Display
    fontSize: 21px
    fontWeight: 400
    lineHeight: 25px
    letterSpacing: 0.231px
  product-heading:
    fontFamily: SF Pro Display
    fontSize: 80px
    fontWeight: 600
    lineHeight: 84px
    letterSpacing: -1.2px
  store-title:
    fontFamily: SF Pro Display
    fontSize: 28px
    fontWeight: 600
    lineHeight: 32px
    letterSpacing: 0.196px
  new-label:
    fontFamily: SF Pro Text
    fontSize: 12px
    fontWeight: 600
    lineHeight: 16.0005px
    letterSpacing: -0.12px
  footer:
    fontFamily: SF Pro Text
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16.0005px
    letterSpacing: -0.12px
  footer-title:
    fontFamily: SF Pro Text
    fontSize: 12px
    fontWeight: 600
    lineHeight: 16.0005px
    letterSpacing: -0.12px
rounded:
  pill: 980px
  square: 0px
  region: 8px
  selector: 11px
  gallery: 36px
  card: 28px
spacing:
  headline: 6px
  grid: 12px
  compact: 14px
  footer: 16px
  actions: 17px
  card: 28px
  phone: 39px
  lead: 56px
components:
  nav-link:
    textColor: "{colors.navigation}"
    typography: "{typography.nav}"
    rounded: "{rounded.square}"
    padding: 0px 8px
    height: 44px
  nav-link-hover:
    textColor: "{colors.nav-hover}"
    typography: "{typography.nav}"
    rounded: "{rounded.square}"
    padding: 0px 8px
    height: 44px
  button-primary:
    textColor: "{colors.on-primary}"
    backgroundColor: "{colors.primary}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 11px 21px
    height: 44px
  button-primary-hover:
    textColor: "{colors.on-primary}"
    backgroundColor: "{colors.primary-hover}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 11px 21px
    height: 44px
  button-primary-press:
    textColor: "{colors.on-primary}"
    backgroundColor: "{colors.press}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 11px 21px
    height: 44px
  button-secondary:
    textColor: "{colors.link}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 11px 21px
    height: 44px
  button-small:
    textColor: "{colors.on-primary}"
    backgroundColor: "{colors.primary}"
    typography: "{typography.small}"
    rounded: "{rounded.pill}"
    padding: 8px 15px
    height: 36px
  button-small-hover:
    textColor: "{colors.on-primary}"
    backgroundColor: "{colors.primary-hover}"
    typography: "{typography.small}"
    rounded: "{rounded.pill}"
    padding: 8px 15px
    height: 36px
  button-outline-small:
    textColor: "{colors.link}"
    typography: "{typography.small}"
    rounded: "{rounded.pill}"
    padding: 8px 15px
    height: 36px
  button-dark:
    textColor: "{colors.link-dark}"
    typography: "{typography.small}"
    rounded: "{rounded.pill}"
    padding: 8px 15px
    height: 36px
  button-buy:
    textColor: "{colors.on-primary}"
    backgroundColor: "{colors.primary}"
    typography: "{typography.footer}"
    rounded: "{rounded.pill}"
    padding: 3px 10px
    height: 24px
  campaign:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.surface}"
    typography: "{typography.heading}"
    rounded: "{rounded.square}"
    padding: 56px 0px 63px
  tile:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.surface}"
    typography: "{typography.tile-title}"
    rounded: "{rounded.square}"
    padding: 53px 0px 60px
  model:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.canvas}"
    typography: "{typography.store-title}"
    rounded: "{rounded.card}"
    padding: 0px
  region:
    textColor: "{colors.canvas}"
    backgroundColor: "{colors.ink}"
    typography: "{typography.small}"
    rounded: "{rounded.region}"
    padding: 8px 15px
    height: 36px
  footer-link:
    textColor: "{colors.directory}"
    typography: "{typography.footer}"
    rounded: "{rounded.square}"
    padding: 4px 20px 4px 0px
  footer-row:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.surface}"
    typography: "{typography.footer}"
    rounded: "{rounded.square}"
    padding: 10px 0px
    height: 36px
  media-control:
    backgroundColor: "{colors.media}"
    padding: 0px
    height: 36px
    width: 36px
  global-nav:
    textColor: "{colors.navigation}"
    backgroundColor: "{colors.bar}"
    typography: "{typography.nav}"
    rounded: "{rounded.square}"
    padding: 0px
    height: 44px
  store-heading:
    textColor: "{colors.store}"
    typography: "{typography.product-heading}"
    padding: 0px
  store-subtitle:
    textColor: "{colors.text-secondary}"
    typography: "{typography.store-title}"
    padding: 0px
  release-label:
    textColor: "{colors.new}"
    typography: "{typography.new-label}"
    padding: 0px
  notes:
    textColor: "{colors.legal}"
    backgroundColor: "{colors.surface}"
    typography: "{typography.footer}"
    padding: 0px
---

## Overview

The homepage gives each product a wide panel, a short promise and two actions. The iPhone overview enlarges the page title and uses a horizontal product lineup. The buying page places models in white cards with a release label, product art and pricing.

## Colors

### Panels and links

Separate `{colors.surface}` campaigns with `{colors.canvas}` seams. Use `{colors.ink}` for titles and `{colors.text-secondary}` for supporting store copy. Pair `{colors.primary}` with `{colors.on-primary}`. Outline actions use `{colors.link}` on light panels and `{colors.link-dark}` on black. Both filled and outlined actions share `{colors.primary-hover}` and `{colors.press}` once engaged.

### Navigation and store

Layer `{colors.bar}` over the page and move `{colors.navigation}` to `{colors.nav-hover}` on hover. The buying page pairs a seasonal `{colors.store}` title with small `{colors.new}` release labels. Use `{colors.legal}` for notes, `{colors.directory}` for links and `{colors.line}` between footer sections.

## Typography

SF Pro Display sets the 56/60px `{typography.heading}` and 28/32px `{typography.intro}`. The product overview starts with `{typography.product-heading}` at 80/84px. In a half-width tile use `{typography.tile-title}` and `{typography.tile-body}` at 40px and 21px. SF Pro Text handles `{typography.body}`, `{typography.button}` and the 12px `{typography.nav}`. Preserve each role’s tracking when reducing sizes.

## Layout

The global navigation is 44px high. A region prompt can add 70px above it. The first 1440px wide campaign is 692px high with 56px top padding. Center a 508px text area, leave 6px from heading to description and 17px from description to actions. After three full-width panels the layout divides into 702px tiles with 12px seams and outer insets.

## Elevation & Depth

| Level | Shadow | Use |
|---|---|---|
| Model | 2px 4px 12px rgb(0 0 0 / 8%) | White buying card |

Keep the campaign edges flat. The translucent navigation separates the menu from underlying artwork. The buying cards lift slightly off their background.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.pill}` | 980px | Product actions |
| `{rounded.square}` | 0px | Campaign panels |
| `{rounded.region}` | 8px | Region confirmation |
| `{rounded.selector}` | 11px | Region selector |
| `{rounded.gallery}` | 36px | Gallery arrows |
| `{rounded.card}` | 28px | Model cards |

Media playback uses a 50% radius on a 36px square control.

## Components

### Global navigation

Use `{components.nav-link}` with 8px horizontal padding. Settle into `{components.nav-link-hover}` over 320ms with cubic-bezier(0.4, 0, 0.6, 1). A 2px blue focus outline sits 7px inside the link. The `{colors.media}` playback surface sits over the campaign. The optional location prompt uses the smaller rectangular `{components.region}`.

### Campaign actions

Inside `{components.campaign}` pair `{components.button-primary}` and `{components.button-secondary}` with 17px between them. Reserve a 1px edge in both. On hover the outlined action becomes white on blue and drops its visible edge. Both use `{components.button-primary-hover}`, then `{components.button-primary-press}`. Keyboard focus draws a 2px blue line with a 3px offset. The 580px tall `{components.tile}` uses `{components.button-small}` and `{components.button-outline-small}` with a 14px gap.

### Model selection

The iPhone overview title begins 90px from the left at desktop width. In the store the first `{components.model}` starts at x = 140px. Allow 400 by 500px, with 28px to the release label and a 341 by 265px image. Keep pricing and the 36px purchase action in the bottom row.

### Footer

Fit the desktop legal notes and directory into 980px. Use 12px `{typography.footer}` for notes and `{typography.footer-title}` for category labels. Give `{components.footer-link}` 4px vertical padding. On phones use 36px `{components.footer-row}` controls between fine rules.

## Do's and Don'ts

- Write a heading short enough to sit above the product silhouette.
- Match both action heights even when only one has a visible border.
- Avoid carrying the store card shadow into full-width campaigns.

## Responsive Behavior

| Viewport | Navigation | Campaign height | Title | Intro |
|---|---|---|---|---|
| 1440px | 44px | 692px | 56px | 28px |
| 768px | 48px | 650px | 48px | 24px |
| 390px | 48px | 500px | 32px | 19px |

The menu collapses between 834px and 833px. Phone campaign copy has a 250px measure, 39px top padding and 36px actions. The product overview heading drops to 48px. Store cards narrow to 309 by 450px with a 24px `{components.button-buy}`. The phone footer leaves 16px on each side.

## Iteration Guide

Try the longest action pair in the 250px phone measure. Check the outline at rest and on focus. Reposition the product artwork after the introduction wraps so the image clears both actions.

## Known Gaps

The guide covers the US homepage, iPhone overview and model shopping page. Regional prompts and seasonal colors can vary. Open store menus, product configuration, checkout, native interfaces and media playback sequences are outside this entry. The homepage kept its mix of pale and black panels under a dark device preference. No page theme switch appeared.
