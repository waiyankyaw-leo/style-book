---
version: "1"
name: GitHub
description: GitHub’s public home page centers a green sign-up action beneath a two-line headline.
colors:
  primary: '#08872b'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#000000'
  text-secondary: '#58635b'
  line: '#d2d9d4'
  surface: '#f2f5f3'
  nav-hover: '#e4ebe6'
  primary-hover: '#077124'
  secondary: '#0000000f'
  secondary-hover: '#0000001e'
  secondary-press: '#00000036'
  focus: '#0377ff'
  divider: '#0d6731'
  event: '#f9fbf9'
  violet: '#c898fd'
  pink: '#ff80d2'
  green: '#0fbf3e'
  banner: '#262c28'
  feature: '#000000'
  feature-text: '#a4aea6'
  repository: '#1f2328'
  link: '#0969da'
  topic: '#ddf4ff'
  edge: '#d1d9e0'
typography:
  heading:
    fontFamily: Mona Sans
    fontSize: 56px
    fontWeight: 440
    lineHeight: 61.6px
  heading-tablet:
    fontFamily: Mona Sans
    fontSize: 48px
    fontWeight: 440
    lineHeight: 57.6px
  heading-mobile:
    fontFamily: Mona Sans
    fontSize: 36px
    fontWeight: 440
    lineHeight: 43.2px
  body:
    fontFamily: Mona Sans
    fontSize: 18px
    fontWeight: 400
    lineHeight: 27px
    letterSpacing: 0.18px
  section:
    fontFamily: Mona Sans
    fontSize: 40px
    fontWeight: 400
    lineHeight: 48px
  product:
    fontFamily: Mona Sans
    fontSize: 28px
    fontWeight: 400
    lineHeight: 37.8px
  nav:
    fontFamily: Mona Sans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
    letterSpacing: 0.24px
  button:
    fontFamily: Mona Sans
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
    letterSpacing: 0.16px
  compact:
    fontFamily: Mona Sans
    fontSize: 14px
    fontWeight: 500
    lineHeight: 21px
    letterSpacing: 0.21px
  field:
    fontFamily: Mona Sans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
    letterSpacing: 0.21px
  tab:
    fontFamily: Mona Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  footer-title:
    fontFamily: Mona Sans Mono
    fontSize: 14px
    fontWeight: 480
    lineHeight: 21px
  footer:
    fontFamily: Mona Sans
    fontSize: 14px
    fontWeight: 500
    lineHeight: 21px
    letterSpacing: 0.21px
  menu:
    fontFamily: Mona Sans
    fontSize: 18px
    fontWeight: 600
    lineHeight: 20px
    letterSpacing: 0.24px
  key:
    fontFamily: Mona Sans Mono
    fontSize: 11px
    fontWeight: 400
    lineHeight: 10px
    letterSpacing: 0.21px
  feature:
    fontFamily: Mona Sans
    fontSize: 22px
    fontWeight: 480
    lineHeight: 30.8px
  feature-body:
    fontFamily: Mona Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
    letterSpacing: 0.24px
  repository:
    fontFamily: Mona Sans VF
    fontSize: 20px
    fontWeight: 600
    lineHeight: 30px
  entry:
    fontFamily: Mona Sans VF
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
  topic:
    fontFamily: Mona Sans VF
    fontSize: 12px
    fontWeight: 500
    lineHeight: 22px
rounded:
  key: 4px
  control: 6px
  form: 8px
  tile: 12px
  nav: 24px
  pill: 9999.01px
spacing:
  form: 4px
  button: 6px
  nav: 8px
  icon: 12px
  tab: 16px
  action: 20px
  grid: 24px
  phone: 32px
components:
  nav-link:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    rounded: '{rounded.nav}'
    padding: 0px 8px
    height: 28px
  nav-link-hover:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.nav-hover}'
    typography: '{typography.nav}'
    rounded: '{rounded.nav}'
    padding: 0px 8px
    height: 28px
  menu-row:
    textColor: '{colors.ink}'
    typography: '{typography.menu}'
    padding: 0px 24px
    height: 67px
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 6px 20px
    height: 43px
  button-primary-hover:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-hover}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 6px 20px
    height: 43px
  button-secondary:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.secondary}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 6px 20px
    height: 53px
  button-secondary-hover:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.secondary-hover}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 6px 20px
    height: 53px
  button-compact:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.ink}'
    typography: '{typography.compact}'
    rounded: '{rounded.control}'
    padding: 0px 12px
    height: 32px
  signup:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.secondary}'
    rounded: '{rounded.form}'
    padding: 4px
  field:
    textColor: '{colors.ink}'
    typography: '{typography.field}'
    rounded: '{rounded.form}'
    padding: 16px 12px 0px 16px
    height: 41px
  tab:
    textColor: '{colors.text-secondary}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.tab}'
    rounded: '{rounded.pill}'
    padding: 8px 16px
    height: 42px
  tab-selected:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.event}'
    typography: '{typography.tab}'
    rounded: '{rounded.pill}'
    padding: 8px 16px
    height: 42px
  repository:
    textColor: '{colors.repository}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.entry}'
    rounded: '{rounded.control}'
    padding: 0px
  topic:
    textColor: '{colors.link}'
    backgroundColor: '{colors.topic}'
    typography: '{typography.topic}'
    rounded: '{rounded.nav}'
    padding: 0px 10px
    height: 24px
  footer-link:
    textColor: '{colors.ink}'
    typography: '{typography.footer}'
    padding: 0px
---

## Overview

GitHub’s public home page centers a green sign-up action beneath a two-line headline. The Features page carries the same action into dark sections. Explore uses tighter repository cards, blue topic labels and a separate type scale.

## Colors

### Home

Use `{colors.canvas}` and `{colors.ink}` for the page. Set the invitation on `{colors.event}` and form labels in `{colors.text-secondary}`. Pair `{colors.primary}` with `{colors.on-primary}`. Put `{colors.secondary}` inside `{colors.line}` for grouped actions. Keep `{colors.surface}` for the footer beneath a `{colors.divider}` rule.

### Campaign details

A dark `{colors.banner}` carries the announcement. The segmented rule combines `{colors.focus}`, `{colors.green}`, `{colors.violet}`, `{colors.pink}` and the sign-up green. Features has a `{colors.feature}` opening with `{colors.feature-text}` paragraphs.

### Explore

Give repository summaries `{colors.repository}` text and `{colors.edge}` borders. Use `{colors.link}` both for repository names and for text over `{colors.topic}`.

## Typography

Mona Sans uses weight 440 for the home title. The desktop line height is 110 percent of the type size. At smaller sizes it expands to 120 percent. Keep the slight positive tracking in navigation and action labels. Explore uses Mona Sans VF with semibold titles.

| Role | Size | Weight | Line height | Tracking |
|---|---|---|---|---|
| `{typography.heading}` | 56px | 440 | 61.6px | normal |
| `{typography.heading-tablet}` | 48px | 440 | 57.6px | normal |
| `{typography.heading-mobile}` | 36px | 440 | 43.2px | normal |
| `{typography.body}` | 18px | 400 | 27px | 0.18px |
| `{typography.section}` | 40px | 400 | 48px | normal |
| `{typography.product}` | 28px | 400 | 37.8px | normal |
| `{typography.nav}` | 14px | 400 | 21px | 0.24px |
| `{typography.button}` | 16px | 500 | 24px | 0.16px |
| `{typography.compact}` | 14px | 500 | 21px | 0.21px |
| `{typography.field}` | 14px | 400 | 21px | 0.21px |
| `{typography.tab}` | 16px | 400 | 24px | normal |
| `{typography.footer-title}` | 14px | 480 | 21px | normal |
| `{typography.footer}` | 14px | 500 | 21px | 0.21px |
| `{typography.menu}` | 18px | 600 | 20px | 0.24px |
| `{typography.key}` | 11px | 400 | 10px | 0.21px |
| `{typography.feature}` | 22px | 480 | 30.8px | normal |
| `{typography.feature-body}` | 16px | 400 | 24px | 0.24px |
| `{typography.repository}` | 20px | 600 | 30px | normal |
| `{typography.entry}` | 14px | 400 | 21px | normal |
| `{typography.topic}` | 12px | 500 | 22px | normal |

## Layout

The desktop announcement occupies 43px above the 68px header. Center a rounded event link 60px below the header. At 1440px the 526px title is followed by a 32px gap before the form. Leave 12px to the adjacent download action.

A 4px multicolor rule spans the page in six equal segments. Product demonstration tabs, an activity strip, product summaries and customer material follow. In the footer, align the newsletter and four groups of links to a 1216px grid with 24px gaps.

## Elevation & Depth

Use 1px boundaries around the form and active demonstration tab. Explore articles add two dark blue shadows with a 1px vertical offset, 1px and 2px blur and very low opacity. The footer starts with a solid 2px green rule.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.key}` | 4px | Shortcut key |
| `{rounded.control}` | 6px | Actions and repository cards |
| `{rounded.form}` | 8px | Email group |
| `{rounded.tile}` | 12px | Quotation mark tile |
| `{rounded.nav}` | 24px | Navigation and topic tags |
| `{rounded.pill}` | 9999.01px | Event and demonstration tabs |

## Components

### Header

Give `{components.nav-link}` a 28px hit area and 8px side insets. Hover fills the rounded area with `{colors.nav-hover}`. Focus outlines it in black at 2px. The separate account action uses `{components.button-compact}`. In the open phone menu, `{components.menu-row}` spans 390px with 24px side padding and an 18px semibold label.

### Email and download

The `{components.signup}` group has 4px padding, a 1px border and a 4px gap. Center the label in the field before entry. Use `{components.button-primary}` inside the group and `{components.button-secondary}` alongside it. Transition fills and borders over 200ms. Hover changes the primary to `{colors.primary-hover}` and the alternate to `{colors.secondary-hover}`. Pressing the alternate uses `{colors.secondary-press}`. The pressed primary gains a dark green edge. Keyboard focus draws a 4px `{colors.focus}` outline 2px away.

### Feature and repository entries

Use `{components.tab-selected}` and `{components.tab}` at 42px above the demonstration. On Features, keep the 43px green action beside a translucent light alternative. Use 22px headings and 16px copy inside dark feature groups. In Explore the central `{components.repository}` spans 608px at desktop width. Place `{components.topic}` labels beneath the summary. Footer groups return to 14px `{components.footer-link}` text beneath uppercase captions.

## Do's and Don'ts

- Center the title on the full form and download row.
- Leave room for the blue focus outline outside the sign-up frame.
- Avoid applying the dark Features treatment to the entire home page.

## Responsive Behavior

| Width | Header | Home title | Email group | Footer groups |
|---|---|---|---|---|
| 1440px | 68px | 56px | 455 × 53px | 4 |
| 768px | 52px | 48px | 480 × 53px | 2 |
| 390px | 52px | 36px | 358 × 106px | 2 |

The full navigation appears at 1012px. The announcement wraps separately. At 390px the email action spans 348px within its frame. The download action follows 12px below. Explore articles span 358px with 16px outer gutters.

## Iteration Guide

Try a longer email address and a repository name containing several hyphens. Check the form at tablet width before stacking it. Verify that topic labels wrap without stretching the article.

## Known Gaps

The public home page stayed light under both device preferences. The dark Features sections are page-specific. Explore coverage is limited to its signed-out feed. Account creation, validation messages, authenticated repository tools and the demonstration playback sequence were not measured.
