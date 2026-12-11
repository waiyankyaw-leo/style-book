---
version: "1"
name: The New York Times Games
description: A crossword-blue feature band gives way to a grid of individually colored puzzles. Condensed slab titles, narrow labels and black or outlined play controls keep the collection recognizable.
colors:
  primary: '#121212'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#000000'
  text-secondary: '#6f6f6f'
  line: '#dcdcdc'
  surface: '#fafafa'
  daily: '#4d88f9'
  ledge: '#2860d8'
  bonus: '#fdf3c3'
  label: '#363636'
  action-line: '#cccccc'
  action-ink: '#333333'
  word: '#e3e3e1'
  bee: '#f7da21'
  pips: '#daa8d0'
  strands: '#c0ddd9'
  connections: '#b4a8ff'
  tiles: '#b5e352'
  hover: '#fafafa'
  mobile: '#f4f4f4'
  mobile-line: '#c5c5c5'
  focus: '#005fcc'
  wordle-ink: '#f8f8f8'
  help-link: '#346eb7'
  help-contact: '#eeedec'
typography:
  heading:
    fontFamily: nyt-karnakcondensed
    fontSize: 32px
    fontWeight: 500
    lineHeight: 45.5px
  body:
    fontFamily: nyt-franklin
    fontSize: 16px
    fontWeight: 500
    lineHeight: 17.6px
  section:
    fontFamily: nyt-stymie
    fontSize: 18px
    fontWeight: 700
    lineHeight: 23.4px
  nav:
    fontFamily: nyt-franklin
    fontSize: 12px
    fontWeight: 700
    lineHeight: 12px
    letterSpacing: 0.564px
  button:
    fontFamily: nyt-franklin
    fontSize: 16px
    fontWeight: 700
    lineHeight: 20.8px
    letterSpacing: 0.25px
  play:
    fontFamily: nyt-franklin
    fontSize: 16px
    fontWeight: 700
    lineHeight: 20.8px
    letterSpacing: 0.25px
  title:
    fontFamily: nyt-karnakcondensed
    fontSize: 28px
    fontWeight: 500
    lineHeight: 32.2px
  caption:
    fontFamily: nyt-franklin
    fontSize: 14px
    fontWeight: 200
    lineHeight: 18.2px
  date:
    fontFamily: nyt-franklin
    fontSize: 16px
    fontWeight: 200
    lineHeight: 20.8px
  badge:
    fontFamily: nyt-franklin
    fontSize: 10px
    fontWeight: 700
    lineHeight: 12px
    letterSpacing: 0.8px
  link:
    fontFamily: nyt-franklin
    fontSize: 12.5px
    fontWeight: 700
    lineHeight: 27px
  footer-title:
    fontFamily: nyt-franklin
    fontSize: 12px
    fontWeight: 700
    lineHeight: 14px
    letterSpacing: 0.75px
  footer:
    fontFamily: nyt-cheltenham
    fontSize: 20px
    fontWeight: 300
    lineHeight: 28px
    letterSpacing: 0.5px
  utility:
    fontFamily: nyt-franklin
    fontSize: 15px
    fontWeight: 500
    lineHeight: 20px
    letterSpacing: 0.5px
  wordle:
    fontFamily: nyt-karnakcondensed
    fontSize: 50px
    fontWeight: 700
    lineHeight: 52px
  invitation:
    fontFamily: nyt-karnak
    fontSize: 38px
    fontWeight: 400
    lineHeight: 44px
  wordle-button:
    fontFamily: nyt-franklin
    fontSize: 16px
    fontWeight: 600
    letterSpacing: 0.64px
  heading-phone:
    fontFamily: nyt-karnakcondensed
    fontSize: 22px
    fontWeight: 500
    lineHeight: 22px
  play-phone:
    fontFamily: nyt-franklin
    fontSize: 14px
    fontWeight: 700
    lineHeight: 18.2px
    letterSpacing: 0.25px
  help-title:
    fontFamily: nyt-cheltenham
    fontSize: 40px
    fontWeight: 200
    lineHeight: 60px
  help-section:
    fontFamily: nyt-cheltenham
    fontSize: 30px
    fontWeight: 200
    lineHeight: 45px
  help-topic:
    fontFamily: nyt-cheltenham
    fontSize: 24px
    fontWeight: 200
    lineHeight: 36px
  help-body:
    fontFamily: nyt-franklin
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  help-emphasis:
    fontFamily: nyt-franklin
    fontSize: 16px
    fontWeight: 700
    lineHeight: 24px
  help-question:
    fontFamily: nyt-franklin
    fontSize: 24px
    fontWeight: 300
    lineHeight: 36px
  help-action:
    fontFamily: nyt-franklin
    fontSize: 16px
    fontWeight: 700
    lineHeight: 24px
rounded:
  square: 0px
  small: 3px
  badge: 6px
  daily: 7px
  game: 8px
  welcome: 24px
  pill: 44px
  help-action: 4px
spacing:
  tag: 5px
  label: 8px
  action: 16px
  inset: 20px
  mobile: 30px
  band: 40px
  help-phone: 15px
  help-text: 16px
  help-topic: 60px
components:
  masthead:
    backgroundColor: '{colors.canvas}'
    textColor: '{colors.ink}'
    rounded: '{rounded.square}'
    padding: 0px 16px 0px 0px
    height: 56px
  nav-link:
    textColor: '{colors.on-primary}'
    typography: '{typography.link}'
    rounded: '{rounded.square}'
    padding: 0px 25px
  account:
    backgroundColor: '{colors.canvas}'
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    rounded: '{rounded.small}'
    padding: 1px 33px 0px
    height: 36px
  account-hover:
    backgroundColor: '{colors.ink}'
    textColor: '{colors.canvas}'
    typography: '{typography.nav}'
    rounded: '{rounded.small}'
    padding: 1px 33px 0px
    height: 36px
  feature:
    backgroundColor: '{colors.daily}'
    textColor: '{colors.ink}'
    rounded: '{rounded.square}'
    padding: 40px 0px
  daily-card:
    backgroundColor: '{colors.canvas}'
    textColor: '{colors.ink}'
    typography: '{typography.heading}'
    rounded: '{rounded.daily}'
    padding: 20px 16px
  daily-phone:
    backgroundColor: '{colors.canvas}'
    textColor: '{colors.ink}'
    typography: '{typography.heading-phone}'
    rounded: '{rounded.game}'
    padding: 20px 16px
  date:
    textColor: '{colors.ink}'
    typography: '{typography.date}'
    rounded: '{rounded.square}'
  byline:
    textColor: '{colors.text-secondary}'
    typography: '{typography.caption}'
    rounded: '{rounded.square}'
  bonus:
    backgroundColor: '{colors.bonus}'
    textColor: '{colors.ink}'
    typography: '{typography.title}'
    rounded: '{rounded.game}'
  game:
    backgroundColor: '{colors.canvas}'
    textColor: '{colors.ink}'
    typography: '{typography.title}'
    rounded: '{rounded.game}'
  badge:
    backgroundColor: '{colors.label}'
    textColor: '{colors.on-primary}'
    typography: '{typography.badge}'
    rounded: '{rounded.badge}'
    padding: 5px 8px
    height: 24px
  button-primary:
    backgroundColor: '{colors.primary}'
    textColor: '{colors.on-primary}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    height: 44px
  button-outline:
    backgroundColor: '{colors.canvas}'
    textColor: '{colors.action-ink}'
    typography: '{typography.play}'
    rounded: '{rounded.pill}'
    height: 44px
  button-outline-hover:
    backgroundColor: '{colors.hover}'
    textColor: '{colors.action-ink}'
    typography: '{typography.play}'
    rounded: '{rounded.pill}'
    height: 44px
  wordle-heading:
    textColor: '{colors.ink}'
    typography: '{typography.wordle}'
    rounded: '{rounded.square}'
  wordle-button:
    backgroundColor: '{colors.primary}'
    textColor: '{colors.wordle-ink}'
    typography: '{typography.wordle-button}'
    rounded: '{rounded.welcome}'
    padding: 1px 16px
    height: 44px
  wordle-login:
    textColor: '{colors.primary}'
    typography: '{typography.wordle-button}'
    rounded: '{rounded.welcome}'
    padding: 1px 16px
    height: 44px
  footer:
    backgroundColor: '{colors.surface}'
    textColor: '{colors.ink}'
    rounded: '{rounded.square}'
    padding: 20px 0px 42px
  footer-text:
    textColor: '{colors.ink}'
    typography: '{typography.footer}'
    rounded: '{rounded.square}'
  help-title:
    typography: '{typography.help-title}'
    textColor: '{colors.label}'
    padding: 0px
  help-topic:
    typography: '{typography.help-topic}'
    textColor: '{colors.primary}'
    padding: 40px 60px
    backgroundColor: '{colors.canvas}'
  help-copy:
    typography: '{typography.help-body}'
    textColor: '{colors.label}'
    padding: 0px
  help-link:
    typography: '{typography.help-body}'
    textColor: '{colors.help-link}'
    padding: 0px
  help-question:
    typography: '{typography.help-question}'
    textColor: '{colors.label}'
    padding: 20px 60px 20px 20px
  help-contact:
    typography: '{typography.help-topic}'
    textColor: '{colors.label}'
    padding: 40px 60px
    backgroundColor: '{colors.help-contact}'
  help-action:
    typography: '{typography.help-action}'
    textColor: '{colors.wordle-ink}'
    padding: 10px 16px
    backgroundColor: '{colors.ink}'
    height: 44px
    rounded: '{rounded.help-action}'
---

## Overview

The Games directory, Wordle opening screen and Mini Crossword entry each use distinct title and button roles. The directory separates daily crosswords from a broader puzzle collection. Wordle centers a single game on a pale neutral page.

## Colors

### Foundations

- **Primary** (`{colors.primary}` — #121212): Button primary, wordle button, wordle login.
- **On primary** (`{colors.on-primary}` — #ffffff): Nav link, badge, button primary.
- **Canvas** (`{colors.canvas}` — #ffffff): Masthead, account, account hover, daily card, daily phone, game, button outline.
- **Ink** (`{colors.ink}` — #000000): Masthead, account, account hover, feature, daily card, daily phone, date, bonus, game, wordle heading, footer, footer text.
- **Text secondary** (`{colors.text-secondary}` — #6f6f6f): Byline.
- **Line** (`{colors.line}` — #dcdcdc): Dividing rule or control edge.

### Details and states

- **Surface** (`{colors.surface}` — #fafafa): Footer.
- **Daily** (`{colors.daily}` — #4d88f9): Feature.
- **Ledge** (`{colors.ledge}` — #2860d8): Solid blue crossword shadow and editorial link.
- **Bonus** (`{colors.bonus}` — #fdf3c3): Bonus.
- **Label** (`{colors.label}` — #363636): Badge.
- **Action line** (`{colors.action-line}` — #cccccc): Play link border.
- **Action ink** (`{colors.action-ink}` — #333333): Button outline, button outline hover.
- **Word** (`{colors.word}` — #e3e3e1): Word puzzle header.
- **Bee** (`{colors.bee}` — #f7da21): Spelling game header.
- **Pips** (`{colors.pips}` — #daa8d0): Domino game header.
- **Strands** (`{colors.strands}` — #c0ddd9): Letter search header.
- **Connections** (`{colors.connections}` — #b4a8ff): Grouping game header.
- **Tiles** (`{colors.tiles}` — #b5e352): Tile game header.
- **Hover** (`{colors.hover}` — #fafafa): Button outline hover.
- **Mobile** (`{colors.mobile}` — #f4f4f4): Phone daily background.
- **Mobile line** (`{colors.mobile-line}` — #c5c5c5): Phone puzzle outline.
- **Focus** (`{colors.focus}` — #005fcc): Wordle focus outline.
- **Wordle ink** (`{colors.wordle-ink}` — #f8f8f8): Wordle button.

## Typography

The daily and catalog names share a condensed Karnak face. The Wordle invitation uses the wider Karnak cut. Franklin handles dates, bylines, controls and small labels. Cheltenham appears in the longer footer introduction.

| Role | Family | Size | Weight | Line height | Tracking |
|---|---|---|---|---|---|
| `{typography.heading}` | nyt-karnakcondensed | 32px | 500 | 45.5px | normal |
| `{typography.body}` | nyt-franklin | 16px | 500 | 17.6px | normal |
| `{typography.section}` | nyt-stymie | 18px | 700 | 23.4px | normal |
| `{typography.nav}` | nyt-franklin | 12px | 700 | 12px | 0.564px |
| `{typography.button}` | nyt-franklin | 16px | 700 | 20.8px | 0.25px |
| `{typography.play}` | nyt-franklin | 16px | 700 | 20.8px | 0.25px |
| `{typography.title}` | nyt-karnakcondensed | 28px | 500 | 32.2px | normal |
| `{typography.caption}` | nyt-franklin | 14px | 200 | 18.2px | normal |
| `{typography.date}` | nyt-franklin | 16px | 200 | 20.8px | normal |
| `{typography.badge}` | nyt-franklin | 10px | 700 | 12px | 0.8px |
| `{typography.link}` | nyt-franklin | 12.5px | 700 | 27px | normal |
| `{typography.footer-title}` | nyt-franklin | 12px | 700 | 14px | 0.75px |
| `{typography.footer}` | nyt-cheltenham | 20px | 300 | 28px | 0.5px |
| `{typography.utility}` | nyt-franklin | 15px | 500 | 20px | 0.5px |
| `{typography.wordle}` | nyt-karnakcondensed | 50px | 700 | 52px | normal |
| `{typography.invitation}` | nyt-karnak | 38px | 400 | 44px | normal |
| `{typography.wordle-button}` | nyt-franklin | 16px | 600 | normal | 0.64px |
| `{typography.heading-phone}` | nyt-karnakcondensed | 22px | 500 | 22px | normal |
| `{typography.play-phone}` | nyt-franklin | 14px | 700 | 18.2px | 0.25px |

## Layout

The 56px white utility bar ends in a fine shadow. The blue feature band has 40px vertical padding. Daily cards use 20px vertical and 16px horizontal insets. In the game catalog, 281px cards separate a colored identity area from the controls below.

### Spacing

`{spacing.tag}` 5px · `{spacing.label}` 8px · `{spacing.action}` 16px · `{spacing.inset}` 20px · `{spacing.mobile}` 30px · `{spacing.band}` 40px

## Elevation & Depth

| Element | Treatment | Purpose |
|---|---|---|
| Utility bar | rgb(223, 223, 223) 0px 1px 0px 0px | Edges the account row |
| Daily card | rgb(40, 96, 216) 0px 7px 0px 0px | Creates a hard blue shelf beneath the white card |
| Catalog card | 1px solid #dcdcdc | Keeps the game grid flat |

## Shapes

| Token | Value | Use |
|---|---|---|
| `{rounded.square}` | 0px | masthead, nav link, feature, date, byline, wordle heading, footer, footer text |
| `{rounded.small}` | 3px | account, account hover |
| `{rounded.badge}` | 6px | badge |
| `{rounded.daily}` | 7px | daily card |
| `{rounded.game}` | 8px | daily phone, bonus, game |
| `{rounded.welcome}` | 24px | wordle button, wordle login |
| `{rounded.pill}` | 44px | button primary, button outline, button outline hover |

## Components

Keep the blue ledge beneath the white daily card. Give the bonus tile a pale yellow surface with a dark compact label. On Wordle, use the separate welcome type and slimmer paired controls, with no catalog grid around them.

| Component | Construction |
|---|---|
| `{components.masthead}` | 56px high, inset 0px 16px 0px 0px |
| `{components.nav-link}` | `{typography.link}`, inset 0px 25px |
| `{components.account}` | 36px high, `{typography.nav}`, inset 1px 33px 0px, edge 1px solid #000000 |
| `{components.account-hover}` | 36px high, `{typography.nav}`, inset 1px 33px 0px, edge 1px solid #000000 |
| `{components.feature}` | inset 40px 0px |
| `{components.daily-card}` | `{typography.heading}`, inset 20px 16px |
| `{components.daily-phone}` | `{typography.heading-phone}`, inset 20px 16px, edge 1px solid #c5c5c5 |
| `{components.date}` | `{typography.date}` |
| `{components.byline}` | `{typography.caption}` |
| `{components.bonus}` | `{typography.title}`, edge 1px solid #dfdfdf |
| `{components.game}` | `{typography.title}`, edge 1px solid #dcdcdc |
| `{components.badge}` | 24px high, `{typography.badge}`, inset 5px 8px |
| `{components.button-primary}` | 44px high, `{typography.button}` |
| `{components.button-outline}` | 44px high, `{typography.play}`, edge 1px solid #cccccc |
| `{components.button-outline-hover}` | 44px high, `{typography.play}`, edge 1px solid #cccccc |
| `{components.wordle-heading}` | `{typography.wordle}`, transition 0.1s |
| `{components.wordle-button}` | 44px high, `{typography.wordle-button}`, inset 1px 16px, transition 0.1s |
| `{components.wordle-login}` | 44px high, `{typography.wordle-button}`, inset 1px 16px, edge 1px solid #121212, transition 0.1s |
| `{components.footer}` | inset 20px 0px 42px |
| `{components.footer-text}` | `{typography.footer}` |

### Interaction states

Hover and press invert the account link. The outlined play link moves to a pale gray fill. The primary directory link keeps its color. Wordle uses a solid blue 2px focus outline with a 2px offset and a translucent white halo.

### Help Center supplement

The Newsroom and Editorial help category and its linked guide to comments share a 40px Cheltenham title with 60px leading and weight 200. Keep the same size on phones and let the heading wrap. The category uses 30px section headings and 24px `{components.help-topic}` links in white rows with 40px vertical and 60px horizontal padding. The list reaches 700px wide.

In the help article, leave 35px after `{components.help-title}`. Set `{components.help-copy}` in 16px Franklin at weight 500 with 24px leading and 16px paragraph margins. Use weight 700 for emphasis and `{colors.help-link}` for inline links. The `{components.help-question}` heading uses lighter Franklin with 36px leading and reserves 60px at the right.

At 1440px the reading column spans 580px and begins 60px inside the title edge. At 390px the title has 15px outer gutters and the text spans 328px with another 16px inset. The closing `{components.help-contact}` band changes from 40px by 60px padding to 20px all around. Its black `{components.help-action}` moves below the prompt and spans 320px at phone width.

## Do's and Don'ts

- Keep dates and bylines quieter than the game title.
- Use each puzzle color in its identity panel above the actions.
- Avoid transferring the daily puzzle shadow to every catalog item.

## Responsive Behavior

| Viewport | Layout |
|---|---|
| 1440px | 56px utility row. Three daily cards on a blue band. Titles use 32px type. |
| 768px | 48px utility row below the offer. Daily titles reduce to 22px. |
| 390px | 48px utility row. A wide lead puzzle precedes two smaller puzzles on gray. Play text uses 14px. |

## Iteration Guide

Check the identity panel and the lower actions as a pair. Compare the wide phone feature to the smaller puzzles and check the title line height in both layouts.

## Known Gaps

- The news homepage and World section returned no readable content. Access to a linked theater review was denied. News section layouts and news articles remain unmeasured. The Help Center supplement covers only the Newsroom and Editorial category and its linked article about comments.
- The Games privacy prompt covered the mobile menu trigger. Open navigation, paid puzzles, subscription steps, completed boards and account statistics are outside this entry.
- The table describes viewport samples. Intermediate widths can vary. The device color preference check did not establish an alternate palette for this layout.
- State examples describe visual CSS responses. Disabled controls and post-submit behavior are undocumented where unavailable.
