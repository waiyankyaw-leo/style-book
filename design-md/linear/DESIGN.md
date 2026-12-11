---
version: "1"
name: Linear
description: Linear’s public home and Pricing pages combine a dark workspace with compact rounded controls.
colors:
  primary: '#e5e5e6'
  on-primary: '#08090a'
  canvas: '#08090a'
  ink: '#f7f8f8'
  text-secondary: '#8a8f98'
  line: '#ffffff14'
  surface: '#0f1011'
  detail: '#d0d6e0'
  primary-hover: '#ffffff'
  secondary: '#ffffff0d'
  secondary-hover: '#191a1b'
  focus: '#5e69d1'
  frame: '#101112'
  tab: '#1b1c1d'
  tab-label: '#959597'
  selected: '#2d2d2f'
  selected-label: '#ffffff'
  quote: '#e6eeff'
  announcement: '#282a30'
typography:
  heading:
    fontFamily: Inter Variable
    fontSize: 44px
    fontWeight: 590
    lineHeight: 44px
    letterSpacing: -0.44px
  heading-mobile:
    fontFamily: Inter Variable
    fontSize: 24px
    fontWeight: 590
    lineHeight: 31.92px
    letterSpacing: -0.288px
  body:
    fontFamily: Inter Variable
    fontSize: 18px
    fontWeight: 400
    lineHeight: 28px
  lead:
    fontFamily: Inter Variable
    fontSize: 18px
    fontWeight: 510
    lineHeight: 28px
  section:
    fontFamily: Inter Variable
    fontSize: 32px
    fontWeight: 590
    lineHeight: 40px
    letterSpacing: -0.16px
  nav:
    fontFamily: Inter Variable
    fontSize: 13px
    fontWeight: 400
    lineHeight: 19.5px
  button:
    fontFamily: Inter Variable
    fontSize: 15px
    fontWeight: 510
    lineHeight: 40px
  compact:
    fontFamily: Inter Variable
    fontSize: 13px
    fontWeight: 510
    lineHeight: 32px
  project:
    fontFamily: Inter Variable
    fontSize: 24px
    fontWeight: 590
    lineHeight: 32px
  tab:
    fontFamily: Inter Variable
    fontSize: 12px
    fontWeight: 510
  badge:
    fontFamily: Inter Variable
    fontSize: 12px
    fontWeight: 510
    lineHeight: 12px
  side:
    fontFamily: Inter Variable
    fontSize: 13px
    fontWeight: 400
    lineHeight: 16px
    letterSpacing: -0.13px
  detail:
    fontFamily: Inter Variable
    fontSize: 15px
    fontWeight: 510
    lineHeight: 24px
    letterSpacing: -0.165px
  footer:
    fontFamily: Inter Variable
    fontSize: 13px
    fontWeight: 400
    lineHeight: 20px
    letterSpacing: -0.13px
  pricing:
    fontFamily: Inter Variable
    fontSize: 48px
    fontWeight: 510
    lineHeight: 48px
    letterSpacing: -1.056px
  rate:
    fontFamily: Inter Variable
    fontSize: 17px
    fontWeight: 510
    lineHeight: 27.2px
  feature:
    fontFamily: Inter Variable
    fontSize: 13px
    fontWeight: 400
    lineHeight: 19.5px
    letterSpacing: -0.13px
  quote:
    fontFamily: Inter Variable
    fontSize: 32px
    fontWeight: 400
    lineHeight: 36px
    letterSpacing: -0.704px
  closing:
    fontFamily: Inter Variable
    fontSize: 72px
    fontWeight: 510
    lineHeight: 72px
    letterSpacing: -1.44px
  caption:
    fontFamily: Berkeley Mono
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16.8px
rounded:
  tool: 8px
  pane: 12px
  frame: 20px
  pill: 9999px
spacing:
  label: 6px
  frame: 8px
  tab: 10px
  nav: 12px
  button: 16px
  quote: 24px
  plan: 32px
  footer: 64px
components:
  nav-link:
    textColor: '{colors.text-secondary}'
    typography: '{typography.nav}'
    rounded: '{rounded.pill}'
    padding: 0px 12px
    height: 32px
  nav-link-hover:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.line}'
    typography: '{typography.nav}'
    rounded: '{rounded.pill}'
    padding: 0px 12px
    height: 32px
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 0px 16px
    height: 40px
  button-primary-hover:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-hover}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 0px 16px
    height: 40px
  button-secondary:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.secondary}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 0px 16px
    height: 40px
  button-secondary-hover:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.secondary-hover}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 0px 16px
    height: 40px
  button-compact:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.compact}'
    rounded: '{rounded.pill}'
    padding: 0px 12px
    height: 32px
  badge:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.secondary}'
    typography: '{typography.badge}'
    rounded: '{rounded.pill}'
    padding: 6px 8px
    height: 24px
  workspace:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.frame}'
    rounded: '{rounded.frame}'
    padding: 0px
  pane:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.pane}'
    padding: 0px
  tab:
    textColor: '{colors.tab-label}'
    backgroundColor: '{colors.tab}'
    typography: '{typography.tab}'
    rounded: '{rounded.pill}'
    padding: 0px 10px
    height: 28px
  tab-selected:
    textColor: '{colors.selected-label}'
    backgroundColor: '{colors.selected}'
    typography: '{typography.tab}'
    rounded: '{rounded.pill}'
    padding: 0px 10px
    height: 28px
  quote:
    textColor: '{colors.canvas}'
    backgroundColor: '{colors.quote}'
    typography: '{typography.quote}'
    rounded: '{rounded.tool}'
    padding: 24px 32px
  plan:
    textColor: '{colors.ink}'
    padding: 0px 32px
  plan-action:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.secondary}'
    typography: '{typography.compact}'
    rounded: '{rounded.pill}'
    padding: 0px 14px
    height: 40px
  footer-link:
    textColor: '{colors.text-secondary}'
    typography: '{typography.footer}'
    padding: 0px
    height: 28px
---

## Overview

Linear’s public home and Pricing pages combine a dark workspace with compact rounded controls. Light announcement and customer panels interrupt the dark sections. Project tabs, sidebar labels and plan comparisons show how to fit several levels of information into a small area.

## Colors

### Workspace

Put `{colors.frame}` around `{colors.surface}` over `{colors.canvas}`. Use `{colors.line}` for a translucent boundary and `{colors.ink}` for headings. Pair `{colors.detail}` with `{colors.text-secondary}` inside a feature sentence. A pale `{colors.quote}` customer panel reverses the text. The announcement uses dark `{colors.announcement}` lettering.

### Controls

Set `{colors.on-primary}` on `{colors.primary}`. The second action layers `{colors.secondary}` over charcoal. Use `{colors.tab}` with `{colors.tab-label}` in the project view and `{colors.selected}` with `{colors.selected-label}` for its current tab.

## Typography

Inter Variable uses 590 for the main statement and 510 for actions. Keep the 44px home title on a 44px line. Use the more generous 32px line for a 24px project heading. Berkeley Mono carries the small uppercase caption beneath the demonstration.

| Role | Size | Weight | Line height | Tracking |
|---|---|---|---|---|
| `{typography.heading}` | 44px | 590 | 44px | -0.44px |
| `{typography.heading-mobile}` | 24px | 590 | 31.92px | -0.288px |
| `{typography.body}` | 18px | 400 | 28px | normal |
| `{typography.lead}` | 18px | 510 | 28px | normal |
| `{typography.section}` | 32px | 590 | 40px | -0.16px |
| `{typography.nav}` | 13px | 400 | 19.5px | normal |
| `{typography.button}` | 15px | 510 | 40px | normal |
| `{typography.compact}` | 13px | 510 | 32px | normal |
| `{typography.project}` | 24px | 590 | 32px | normal |
| `{typography.tab}` | 12px | 510 | normal | normal |
| `{typography.badge}` | 12px | 510 | 12px | normal |
| `{typography.side}` | 13px | 400 | 16px | -0.13px |
| `{typography.detail}` | 15px | 510 | 24px | -0.165px |
| `{typography.footer}` | 13px | 400 | 20px | -0.13px |
| `{typography.pricing}` | 48px | 510 | 48px | -1.056px |
| `{typography.rate}` | 17px | 510 | 27.2px | normal |
| `{typography.feature}` | 13px | 400 | 19.5px | -0.13px |
| `{typography.quote}` | 32px | 400 | 36px | -0.704px |
| `{typography.closing}` | 72px | 510 | 72px | -1.44px |
| `{typography.caption}` | 12px | 400 | 16.8px | normal |

## Layout

The home page starts with a 64px light announcement above a dark inset shell. The desktop navigation row is 72px before its dividing rule. At 1440px the heading starts around x = 85px, with the two actions roughly 40px below the copy and a release note on the right.

A wide workspace occupies the next band. Follow with a 32px section title and three linked panels divided by 1px gaps. Customer stories alternate wide and narrow rectangles. A centered 72px closing statement and two actions lead to the directory.

## Elevation & Depth

The workspace uses a fine outer edge and a second rule around the inner pane. The selected tab adds a translucent white 1px ring. Two inset highlights, a dark outline and a 4px downward blur distinguish the secondary action from the page.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.tool}` | 8px | Toolbar selection and story panels |
| `{rounded.pane}` | 12px | Project interior |
| `{rounded.frame}` | 20px | Outer workspace |
| `{rounded.pill}` | 9999px | Navigation, actions and tabs |

## Components

### Header and actions

Use `{components.nav-link}` with 12px side insets. Hover brings `{components.nav-link-hover}` to the heading color over a translucent fill in 100ms. Pair `{components.button-primary}` and `{components.button-secondary}` with 12px between them. Their fills change to `{colors.primary-hover}` and `{colors.secondary-hover}` over 160ms with cubic-bezier(0.25, 0.46, 0.45, 0.94). A press scales both to 97 percent. Focus uses a 1px `{colors.focus}` outline with a 2px offset.

### Project demonstration

An 8px inset surrounds the contents of `{components.workspace}`. Place the rail before the sidebar and `{components.pane}`. Keep `{components.tab}` and `{components.tab-selected}` at 28px with 10px horizontal padding. A project heading sits below the tabs. Use the small `{components.badge}` for a release label outside the demonstration.

### Plans and directory

Pricing opens with a 48px title. Each desktop `{components.plan}` spans 336px with 32px side padding. Align 24px names above 17px rates and a ruled description. Use `{components.plan-action}` at the bottom. Allow 64px above the footer groups and 28px per `{components.footer-link}`.

## Do's and Don'ts

- Reserve white for selected labels and the main hover state.
- Keep descriptions readable beside brighter lead words.
- Avoid shrinking the live controls to the scale of the product illustration.

## Responsive Behavior

| Width | Navigation | Home title | Action type | Footer tracks |
|---|---|---|---|---|
| 1440px | Full | 44px | 15px | 6 |
| 768px | Compact | 44px | 15px | 4 |
| 390px | Compact | 24px | 13px | 2 |

Desktop links start at 769px. At 390px the unscaled navigation row is 64px. Keep account actions beside the menu. Use `{components.button-compact}` and move the release note below the action row. The demonstration crops horizontally. Plans stack at 358px wide with 8px side padding.

## Iteration Guide

Try a long issue name next to the selected tab. At phone width keep the real actions readable while cropping only the workspace illustration. Recheck the final pair of sections after wrapping feature descriptions.

## Known Gaps

The Features destination returned the home page. This guide covers that page and Pricing. Workspace controls are part of a product demonstration. Signed-in behavior, the open phone menu and plan changes remain unverified. The inset announcement treatment scales the visible shell slightly. The dark shell stayed in place under both device preferences.
