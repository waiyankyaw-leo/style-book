---
version: "1"
name: Reddit Inc.
description: Reddit’s company pages use heavy, rounded headlines, a single orange action and generously curved statistic cards. The newsroom switches to smaller outlined filters and dense article links.
colors:
  primary: '#ff4500'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#000000'
  text-secondary: '#656869'
  line: '#000000'
  surface: '#ffffff'
  inverse: '#000000'
  demo-ink: '#1a1a1b'
  demo-muted: '#57646b'
  demo-line: '#d7dde1'
  demo-badge: '#eef1f3'
  demo-pinned: '#168a5b'
typography:
  heading:
    fontFamily: RedditDisplay-ExtraBold
    fontSize: 70px
    fontWeight: 800
    lineHeight: 70px
  body:
    fontFamily: Reddit Sans
    fontSize: 20px
    fontWeight: 400
    lineHeight: 28.8px
  section:
    fontFamily: Reddit Sans
    fontSize: 40px
    fontWeight: 800
    lineHeight: 50px
  nav:
    fontFamily: RedditSans
    fontSize: 16px
    fontWeight: 500
    lineHeight: 23px
  button:
    fontFamily: Reddit Sans
    fontSize: 16px
    fontWeight: 700
    lineHeight: 23.04px
  action:
    fontFamily: Reddit Sans
    fontSize: 20px
    fontWeight: 700
    lineHeight: 28.8px
  metric:
    fontFamily: RedditSansChocolate
    fontSize: 48px
    fontWeight: 800
    lineHeight: 50px
  caption:
    fontFamily: Reddit Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 23.04px
  news:
    fontFamily: Reddit Sans
    fontSize: 20px
    fontWeight: 700
    lineHeight: 28.8px
  date:
    fontFamily: Reddit Sans
    fontSize: 20px
    fontWeight: 400
    lineHeight: 28.8px
  category:
    fontFamily: Reddit Sans
    fontSize: 16px
    fontWeight: 600
    lineHeight: 24px
  news-title:
    fontFamily: Reddit Sans
    fontSize: 20px
    fontWeight: 600
    lineHeight: 30px
  search:
    fontFamily: RedditSans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 16px
  footer-title:
    fontFamily: Reddit Sans
    fontSize: 24px
    fontWeight: 700
    lineHeight: 32px
  footer:
    fontFamily: RedditSans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 23.04px
  heading-phone:
    fontFamily: RedditDisplay-ExtraBold
    fontSize: 48px
    fontWeight: 800
    lineHeight: 48px
  section-phone:
    fontFamily: Reddit Sans
    fontSize: 28px
    fontWeight: 800
    lineHeight: 35px
  menu-phone:
    fontFamily: RedditSans
    fontSize: 24px
    fontWeight: 500
    lineHeight: 36px
  demo-body:
    fontFamily: system-ui
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  demo-meta:
    fontFamily: system-ui
    fontSize: 13.6px
    fontWeight: 400
    lineHeight: 19.04px
  demo-action:
    fontFamily: system-ui
    fontSize: 13.6px
    fontWeight: 700
    lineHeight: 22.44px
  demo-badge:
    fontFamily: system-ui
    fontSize: 12px
    fontWeight: 700
    lineHeight: 16.8px
rounded:
  square: 0px
  compact: 19.5px
  tile: 24px
  story: 25px
  pill: 50px
  search: 100px
  demo-panel: 8px
  demo-chip: 999px
spacing:
  filter: 4px
  button: 6px
  chip: 20px
  tile: 24px
  top: 30px
  footer-end: 49px
  footer-start: 53px
components:
  masthead:
    backgroundColor: '{colors.canvas}'
    textColor: '{colors.ink}'
    rounded: '{rounded.square}'
    height: 106px
  nav-link:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    rounded: '{rounded.square}'
    height: 23px
  button-primary:
    backgroundColor: '{colors.primary}'
    textColor: '{colors.on-primary}'
    typography: '{typography.button}'
    rounded: '{rounded.compact}'
    padding: 6px 24px
    height: 39px
  button-primary-hover:
    backgroundColor: '{colors.canvas}'
    textColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.compact}'
    padding: 6px 24px
    height: 39px
  button-feature:
    backgroundColor: '{colors.primary}'
    textColor: '{colors.on-primary}'
    typography: '{typography.action}'
    rounded: '{rounded.pill}'
    padding: 6px 24px
    height: 47px
  button-feature-hover:
    backgroundColor: '{colors.canvas}'
    textColor: '{colors.primary}'
    typography: '{typography.action}'
    rounded: '{rounded.pill}'
    padding: 6px 24px
    height: 47px
  headline:
    textColor: '{colors.ink}'
    typography: '{typography.heading}'
    rounded: '{rounded.square}'
  headline-phone:
    textColor: '{colors.ink}'
    typography: '{typography.heading-phone}'
    rounded: '{rounded.square}'
  statistic:
    backgroundColor: '{colors.surface}'
    textColor: '{colors.primary}'
    typography: '{typography.metric}'
    rounded: '{rounded.tile}'
    padding: 30px 24px 24px
  statistic-label:
    textColor: '{colors.ink}'
    typography: '{typography.caption}'
    rounded: '{rounded.square}'
  story:
    backgroundColor: '{colors.canvas}'
    textColor: '{colors.ink}'
    typography: '{typography.news}'
    rounded: '{rounded.story}'
  story-date:
    textColor: '{colors.ink}'
    typography: '{typography.date}'
    rounded: '{rounded.square}'
  filter:
    textColor: '{colors.ink}'
    typography: '{typography.category}'
    rounded: '{rounded.pill}'
    padding: 4px 20px
    height: 34px
  news-link:
    textColor: '{colors.ink}'
    typography: '{typography.news-title}'
    rounded: '{rounded.square}'
  search:
    textColor: '{colors.text-secondary}'
    typography: '{typography.search}'
    rounded: '{rounded.search}'
    padding: 1px 2px
    height: 40px
  footer:
    backgroundColor: '{colors.inverse}'
    textColor: '{colors.on-primary}'
    rounded: '{rounded.square}'
    padding: 53px 0px 49px
  footer-title:
    textColor: '{colors.primary}'
    typography: '{typography.footer-title}'
    rounded: '{rounded.square}'
  footer-link:
    textColor: '{colors.on-primary}'
    typography: '{typography.footer}'
    rounded: '{rounded.square}'
  menu-row:
    typography: '{typography.menu-phone}'
    textColor: '{colors.ink}'
    height: 36px
    padding: 0px
  demo-thread:
    backgroundColor: '{colors.canvas}'
    textColor: '{colors.demo-ink}'
    rounded: '{rounded.demo-panel}'
    padding: 5.6px 16px 16px
  demo-thread-phone:
    backgroundColor: '{colors.canvas}'
    textColor: '{colors.demo-ink}'
    rounded: '{rounded.demo-panel}'
    padding: 4px 12.8px 12.8px
  demo-comment:
    textColor: '{colors.demo-ink}'
    typography: '{typography.demo-body}'
  demo-byline:
    textColor: '{colors.demo-muted}'
    typography: '{typography.demo-meta}'
  demo-badge:
    textColor: '{colors.demo-muted}'
    backgroundColor: '{colors.demo-badge}'
    typography: '{typography.demo-badge}'
    rounded: '{rounded.demo-chip}'
    padding: 1.6px 7.2px
  demo-pin:
    textColor: '{colors.demo-pinned}'
    typography: '{typography.demo-badge}'
    rounded: '{rounded.demo-chip}'
    padding: 1.6px 7.2px
  demo-action:
    textColor: '{colors.demo-muted}'
    typography: '{typography.demo-action}'
    rounded: '{rounded.demo-chip}'
    padding: 4px 5.6px
---

## Overview

The company home, newsroom, brand page and careers area share a public identity. The home introduces the community, then explains participation through short sections and numeric highlights. News entries pair a title with its date.

## Colors

### Foundations

- **Primary** (`{colors.primary}` — #ff4500): Button primary, button primary hover, button feature, button feature hover, statistic, footer title.
- **On primary** (`{colors.on-primary}` — #ffffff): Button primary, button feature, footer, footer link.
- **Canvas** (`{colors.canvas}` — #ffffff): Masthead, button primary hover, button feature hover, story.
- **Ink** (`{colors.ink}` — #000000): Masthead, nav link, headline, headline phone, statistic label, story, story date, filter, news link.
- **Text secondary** (`{colors.text-secondary}` — #656869): Search.
- **Line** (`{colors.line}` — #000000): Dividing rule or control edge.

### Details and states

- **Surface** (`{colors.surface}` — #ffffff): Statistic.
- **Inverse** (`{colors.inverse}` — #000000): Footer.

## Typography

Retain the declared distinction between RedditSans and Reddit Sans when matching the navigation and paragraphs. The large heading uses RedditDisplay-ExtraBold. The numbers use RedditSansChocolate with a 50px line box.

| Role | Family | Size | Weight | Line height | Tracking |
|---|---|---|---|---|---|
| `{typography.heading}` | RedditDisplay-ExtraBold | 70px | 800 | 70px | normal |
| `{typography.body}` | Reddit Sans | 20px | 400 | 28.8px | normal |
| `{typography.section}` | Reddit Sans | 40px | 800 | 50px | normal |
| `{typography.nav}` | RedditSans | 16px | 500 | 23px | normal |
| `{typography.button}` | Reddit Sans | 16px | 700 | 23.04px | normal |
| `{typography.action}` | Reddit Sans | 20px | 700 | 28.8px | normal |
| `{typography.metric}` | RedditSansChocolate | 48px | 800 | 50px | normal |
| `{typography.caption}` | Reddit Sans | 16px | 400 | 23.04px | normal |
| `{typography.news}` | Reddit Sans | 20px | 700 | 28.8px | normal |
| `{typography.date}` | Reddit Sans | 20px | 400 | 28.8px | normal |
| `{typography.category}` | Reddit Sans | 16px | 600 | 24px | normal |
| `{typography.news-title}` | Reddit Sans | 20px | 600 | 30px | normal |
| `{typography.search}` | RedditSans | 16px | 400 | 16px | normal |
| `{typography.footer-title}` | Reddit Sans | 24px | 700 | 32px | normal |
| `{typography.footer}` | RedditSans | 16px | 400 | 23.04px | normal |
| `{typography.heading-phone}` | RedditDisplay-ExtraBold | 48px | 800 | 48px | normal |
| `{typography.section-phone}` | Reddit Sans | 28px | 800 | 35px | normal |

## Layout

The opening text occupies a 474px column in the large layout. A compact header action uses a 2px edge, while the larger body action uses 3px. Numeric tiles reserve 30px at the top and 24px on the other sides. The company footer places orange labels on black.

### Spacing

`{spacing.filter}` 4px · `{spacing.button}` 6px · `{spacing.chip}` 20px · `{spacing.tile}` 24px · `{spacing.top}` 30px · `{spacing.footer-end}` 49px · `{spacing.footer-start}` 53px

## Elevation & Depth

| Element | Treatment | Purpose |
|---|---|---|
| Header | rgba(89, 89, 89, 0.1) 0px 4px 10px 0px | Floats above the opening content |
| Metric | No shadow | A plain white tile carries the number |
| Filter | 1px solid #000000 | A thin boundary defines the category |

## Shapes

| Token | Value | Use |
|---|---|---|
| `{rounded.square}` | 0px | masthead, nav link, headline, headline phone, statistic label, story date, news link, footer, footer title, footer link |
| `{rounded.compact}` | 19.5px | button primary, button primary hover |
| `{rounded.tile}` | 24px | statistic |
| `{rounded.story}` | 25px | story |
| `{rounded.pill}` | 50px | button feature, button feature hover, filter |
| `{rounded.search}` | 100px | search |

## Components

Use the display face for the opening line, the Chocolate cut for numeric emphasis and the text face for explanations. The newsroom has its own outlined category chips, separate from the orange link shape.

| Component | Construction |
|---|---|
| `{components.masthead}` | 106px high |
| `{components.nav-link}` | 23px high, `{typography.nav}` |
| `{components.button-primary}` | 39px high, `{typography.button}`, inset 6px 24px, edge 2px solid #ff4500 |
| `{components.button-primary-hover}` | 39px high, `{typography.button}`, inset 6px 24px, edge 2px solid #ff4500 |
| `{components.button-feature}` | 47px high, `{typography.action}`, inset 6px 24px, edge 3px solid #ff4500 |
| `{components.button-feature-hover}` | 47px high, `{typography.action}`, inset 6px 24px, edge 3px solid #ff4500 |
| `{components.headline}` | `{typography.heading}` |
| `{components.headline-phone}` | `{typography.heading-phone}` |
| `{components.statistic}` | `{typography.metric}`, inset 30px 24px 24px |
| `{components.statistic-label}` | `{typography.caption}` |
| `{components.story}` | `{typography.news}` |
| `{components.story-date}` | `{typography.date}` |
| `{components.filter}` | 34px high, `{typography.category}`, inset 4px 20px, edge 1px solid #000000 |
| `{components.news-link}` | `{typography.news-title}` |
| `{components.search}` | 40px high, `{typography.search}`, inset 1px 2px |
| `{components.footer}` | inset 53px 0px 49px |
| `{components.footer-title}` | `{typography.footer-title}`, transition 0.25s, 0.25s, 0.25s |
| `{components.footer-link}` | `{typography.footer}`, transition 0.25s, 0.25s, 0.25s |

### Open navigation

The compact header opens a white menu. At 390px, its 350px-wide links use a 24px medium face in a 36px line box. A 16px gap separates the links. The opening control uses the smaller 16px semibold style.

### Interaction states

Both orange actions reverse to white with orange text on hover and press. Their edge stays orange. Category filters use a 2px solid black focus outline with a 2px offset. The Company anchor retained its computed text color in the CSS states tested.

### Reddit for Developers · Devvit score comment demo

The Devvit guide illustrates a pinned app comment with a player reply. Its `{components.demo-thread}` panel uses a white surface, an 8px radius and a 1px `{colors.demo-line}` border. It spans 740px at 1440px and 702px at 768px. At 390px the 332px `{components.demo-thread-phone}` panel reduces side padding from 16px to 12.8px. The guide’s green outline marks its recommended example.

In the `{components.demo-byline}` row, allow 5.6px between the avatar, bold name, app badge, pin label and time. Let the time wrap. Align the 16px system text and action row 35.2px inside the comment. Use 24px leading and 9.6px gaps between the vote, reply and share labels. The reply starts 13.6px farther in with a 2px vertical rule and 16px left padding. The optional player comment example initially shows the pinned comment alone.

## Do's and Don'ts

- Keep a short label directly beneath each large number.
- Use dates and compact categories to help readers scan headlines.
- Avoid giving every filter the emphasis of the primary action.

## Responsive Behavior

| Viewport | Layout |
|---|---|
| 1440px | 106px header. Title 70px. Statistic cards are 228px wide and 160px high. |
| 768px | 116px header with 14px company links. Statistic cards widen to 359px. |
| 390px | 62px menu header. Title 48px. Statistic cards measure 220px by 140px. |

## Iteration Guide

Test the header and body actions separately. Check the text reversal with the correct border on each and allow the numeric cards to reflow at the tablet width.

## Known Gaps

- Reddit restricted access to the public community feeds and post page. The primary scope remains the corporate site. The Devvit example covers only a simulated comment thread in developer documentation. Production feed cards, post layouts, voting behavior, nested discussions, moderation and account features remain unverified.
- The table describes viewport samples. Intermediate widths can vary. The device color preference check did not establish an alternate palette for this layout.
- State examples describe visual CSS responses. Disabled controls and post-submit behavior are undocumented where unavailable.
