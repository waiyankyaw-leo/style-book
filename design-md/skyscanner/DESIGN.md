---
version: "1"
name: Skyscanner Backpack
description: A navy masthead anchors a white documentation canvas. Heavy headings, a pale blue selection and shadowed shortcuts lead readers from a topic to its guidance.
colors:
  primary: '#05203d'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#161616'
  text-secondary: '#545860'
  line: '#e6e9eb'
  surface: '#e3f0ff'
  header: '#05203c'
  link: '#0062e3'
  copy: '#313f4d'
  nav-hover: '#0000000a'
  footer: '#212529bf'
  widget-action: '#00a698'
  widget-border: '#c1c7cf'
  widget-radio: '#626971'
  widget-placeholder: '#cdcdd7'
  widget-step: '#e0e4e9'
  widget-muted: '#00000033'
  price-low: '#0c838a'
  price-high: '#e70866'
typography:
  heading:
    fontFamily: Skyscanner Relative
    fontSize: 48px
    fontWeight: 900
    lineHeight: 56px
    letterSpacing: -1.2px
  lead:
    fontFamily: Skyscanner Relative
    fontSize: 24px
    fontWeight: 400
    lineHeight: 32px
  section:
    fontFamily: Skyscanner Relative
    fontSize: 32px
    fontWeight: 900
    lineHeight: 40px
    letterSpacing: -1.2px
  body:
    fontFamily: Skyscanner Relative
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  title:
    fontFamily: Skyscanner Relative
    fontSize: 20px
    fontWeight: 700
    lineHeight: 24px
  nav:
    fontFamily: Skyscanner Relative
    fontSize: 14px
    fontWeight: 700
    lineHeight: 19.6px
  button:
    fontFamily: Skyscanner Relative
    fontSize: 14px
    fontWeight: 500
    lineHeight: 18.2px
  caption:
    fontFamily: Skyscanner Relative
    fontSize: 12px
    fontWeight: 500
    lineHeight: 15.6px
  label:
    fontFamily: Skyscanner Relative
    fontSize: 13.2px
    fontWeight: 500
    lineHeight: 19.8px
  footer:
    fontFamily: Skyscanner Relative
    fontSize: 14px
    fontWeight: 400
    lineHeight: 24px
  article:
    fontFamily: Skyscanner Relative
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  nested:
    fontFamily: Skyscanner Relative
    fontSize: 14px
    fontWeight: 500
    lineHeight: 19.6px
  heading-phone:
    fontFamily: Skyscanner Relative
    fontSize: 40px
    fontWeight: 900
    lineHeight: 48px
    letterSpacing: -1.2px
  lead-phone:
    fontFamily: Skyscanner Relative
    fontSize: 20px
    fontWeight: 400
    lineHeight: 28px
  menu-phone:
    fontFamily: Skyscanner Relative
    fontSize: 14px
    fontWeight: 700
    lineHeight: 19.6px
  widget-label:
    fontFamily: Skyscanner Relative
    fontSize: 12px
    fontWeight: 700
    lineHeight: 16px
  widget-field:
    fontFamily: Skyscanner Relative
    fontSize: 16px
    fontWeight: 400
    lineHeight: 20.8px
  widget-action:
    fontFamily: Skyscanner Relative
    fontSize: 16px
    fontWeight: 700
    lineHeight: 24px
  widget-count:
    fontFamily: Skyscanner Relative
    fontSize: 16px
    fontWeight: 700
    lineHeight: 20px
  widget-select:
    fontFamily: Skyscanner Relative
    fontSize: 16px
    fontWeight: 400
    lineHeight: 22px
  widget-weekday:
    fontFamily: Skyscanner Relative
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  price-label:
    fontFamily: Skyscanner Relative
    fontSize: 14px
    fontWeight: 700
    lineHeight: 20px
rounded:
  widget: 8px
  widget-day: 24px
  price: 4px
  flat: 0px
  tab: 6px
  card: 12px
spacing:
  index: 4px
  tab: 8px
  inset: 12px
  gutter: 16px
  grid: 24px
  margin: 32px
components:
  masthead:
    backgroundColor: '{colors.header}'
    rounded: '{rounded.flat}'
    height: 70px
  nav-link:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    rounded: '{rounded.tab}'
    padding: 8px 12px
    height: 36px
  nav-link-hover:
    backgroundColor: '{colors.nav-hover}'
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    rounded: '{rounded.tab}'
    padding: 8px 12px
    height: 36px
  nav-active:
    backgroundColor: '{colors.surface}'
    textColor: '{colors.link}'
    typography: '{typography.nav}'
    rounded: '{rounded.tab}'
    padding: 8px 12px
    height: 36px
  nested-link:
    backgroundColor: '{colors.surface}'
    textColor: '{colors.link}'
    typography: '{typography.nested}'
    rounded: '{rounded.tab}'
    padding: 8px 12px
    height: 36px
  shortcut:
    backgroundColor: '{colors.canvas}'
    textColor: '{colors.ink}'
    rounded: '{rounded.card}'
  shortcut-hover:
    backgroundColor: '{colors.nav-hover}'
    textColor: '{colors.ink}'
    rounded: '{rounded.card}'
  shortcut-title:
    textColor: '{colors.ink}'
    typography: '{typography.title}'
  shortcut-summary:
    textColor: '{colors.copy}'
    typography: '{typography.body}'
  button-primary:
    backgroundColor: '{colors.primary}'
    textColor: '{colors.on-primary}'
    typography: '{typography.button}'
    rounded: '{rounded.card}'
    padding: 12px 16px
    height: 60px
  eyebrow:
    textColor: '{colors.on-primary}'
    typography: '{typography.caption}'
  index-link:
    textColor: '{colors.link}'
    typography: '{typography.label}'
    padding: 4px 0px
  footer:
    textColor: '{colors.footer}'
    typography: '{typography.footer}'
    padding: 0px 32px
  article-copy:
    textColor: '{colors.ink}'
    typography: '{typography.article}'
  heading-phone:
    textColor: '{colors.ink}'
    typography: '{typography.heading-phone}'
  menu-row:
    typography: '{typography.menu-phone}'
    textColor: '{colors.ink}'
    height: 36px
    padding: 8px 12px
    rounded: '{rounded.tab}'
  widget-label:
    typography: '{typography.widget-label}'
    textColor: '{colors.ink}'
  widget-field:
    typography: '{typography.widget-field}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.widget}'
    height: 36px
    padding: 8px
  widget-return:
    typography: '{typography.widget-field}'
    textColor: '{colors.widget-placeholder}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.widget}'
    height: 36px
    padding: 8px
  widget-cabin:
    typography: '{typography.widget-select}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    rounded: '{rounded.widget}'
    height: 36px
    padding: 6px 32px 6px 8px
  widget-counter:
    typography: '{typography.widget-count}'
    textColor: '{colors.ink}'
    height: 36px
    padding: 8px 0px
    width: 40px
  widget-step:
    typography: '{typography.widget-action}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.widget-step}'
    rounded: '{rounded.widget}'
    height: 36px
    padding: 6px 10px
    width: 36px
  widget-submit:
    typography: '{typography.widget-action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.widget-action}'
    rounded: '{rounded.widget}'
    height: 36px
    padding: 6px 16px
  widget-weekday:
    typography: '{typography.widget-weekday}'
    textColor: '{colors.ink}'
    height: 36px
    padding: 0px 8px
  widget-day:
    typography: '{typography.widget-action}'
    textColor: '{colors.ink}'
    rounded: '{rounded.widget-day}'
    height: 36px
    padding: 0px
    width: 36px
  widget-selected:
    typography: '{typography.widget-action}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.link}'
    rounded: '{rounded.widget-day}'
    height: 36px
    padding: 0px
    width: 36px
  widget-unavailable:
    typography: '{typography.widget-action}'
    textColor: '{colors.widget-muted}'
    rounded: '{rounded.widget-day}'
    height: 36px
    padding: 0px
    width: 36px
  price-bubble:
    typography: '{typography.price-label}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.price-low}'
    rounded: '{rounded.price}'
    height: 24px
    padding: 2px 8px
---

## Overview

The Backpack welcome page and About Backpack article show how Skyscanner teaches its design system. The horizontal masthead carries utilities. A separate vertical rail handles topic selection, while the article uses an on-page index.

## Colors

### Foundations

- **Primary** (`{colors.primary}` — #05203d): Button primary.
- **On primary** (`{colors.on-primary}` — #ffffff): Button primary, eyebrow.
- **Canvas** (`{colors.canvas}` — #ffffff): Shortcut.
- **Ink** (`{colors.ink}` — #161616): Nav link, nav link hover, shortcut, shortcut hover, shortcut title, article copy, heading phone.
- **Text secondary** (`{colors.text-secondary}` — #545860): Secondary reading detail.
- **Line** (`{colors.line}` — #e6e9eb): Dividing rule or control edge.

### Details and states

- **Surface** (`{colors.surface}` — #e3f0ff): Nav active, nested link.
- **Header** (`{colors.header}` — #05203c): Masthead.
- **Link** (`{colors.link}` — #0062e3): Nav active, nested link, index link.
- **Copy** (`{colors.copy}` — #313f4d): Shortcut summary.
- **Nav hover** (`{colors.nav-hover}` — #0000000a): Nav link hover, shortcut hover.
- **Footer** (`{colors.footer}` — #212529bf): Footer.

### Partner widgets and Backpack demos

Use `{colors.widget-border}` on the field edge and `{colors.widget-radio}` on unselected trip options. The one-way return hint uses `{colors.widget-placeholder}`. Pair `{colors.widget-step}` with `{colors.widget-muted}` for an unavailable decrement. Reserve `{colors.widget-action}` for the embedded search action. The separate price example runs from `{colors.price-low}` through navy to `{colors.price-high}`.

## Typography

Skyscanner Relative uses a dense 900 weight for the article headings. Weight 700 separates topic links from supporting copy at 400. The next-topic label drops to 500 for small text on navy.

| Role | Family | Size | Weight | Line height | Tracking |
|---|---|---|---|---|---|
| `{typography.heading}` | Skyscanner Relative | 48px | 900 | 56px | -1.2px |
| `{typography.lead}` | Skyscanner Relative | 24px | 400 | 32px | normal |
| `{typography.section}` | Skyscanner Relative | 32px | 900 | 40px | -1.2px |
| `{typography.body}` | Skyscanner Relative | 16px | 400 | 24px | normal |
| `{typography.title}` | Skyscanner Relative | 20px | 700 | 24px | normal |
| `{typography.nav}` | Skyscanner Relative | 14px | 700 | 19.6px | normal |
| `{typography.button}` | Skyscanner Relative | 14px | 500 | 18.2px | normal |
| `{typography.caption}` | Skyscanner Relative | 12px | 500 | 15.6px | normal |
| `{typography.label}` | Skyscanner Relative | 13.2px | 500 | 19.8px | normal |
| `{typography.footer}` | Skyscanner Relative | 14px | 400 | 24px | normal |
| `{typography.article}` | Skyscanner Relative | 16px | 400 | 24px | normal |
| `{typography.nested}` | Skyscanner Relative | 14px | 500 | 19.6px | normal |
| `{typography.heading-phone}` | Skyscanner Relative | 40px | 900 | 48px | -1.2px |
| `{typography.lead-phone}` | Skyscanner Relative | 20px | 400 | 28px | normal |

## Layout

The article column is 800px wide at the desktop sample. Two 388px shortcut cards leave a 24px gutter. The sidebar uses 267px rows with 12px horizontal padding. Nested rows narrow to 251px. Leave the large intro paragraph at 680px or less.

### Spacing

`{spacing.index}` 4px · `{spacing.tab}` 8px · `{spacing.inset}` 12px · `{spacing.gutter}` 16px · `{spacing.grid}` 24px · `{spacing.margin}` 32px

## Elevation & Depth

| Element | Treatment | Purpose |
|---|---|---|
| Header | rgba(30, 41, 59, 0.05) 0px 5px 8px 0px | Separates sticky navigation |
| Shortcut | rgba(0, 0, 0, 0.08) 0px 4px 8px 0px, rgb(230, 233, 235) 0px 0px 0px 1px | Defines each white shortcut on white |

## Shapes

| Token | Value | Use |
|---|---|---|
| `{rounded.flat}` | 0px | masthead |
| `{rounded.tab}` | 6px | nav link, nav link hover, nav active, nested link |
| `{rounded.card}` | 12px | shortcut, shortcut hover, button primary |

## Components

Fill only the current topic with the selection tint. The dark next-topic panel has a smaller caption above its label. Keep the title and explanation in a shortcut separate from its illustration.

| Component | Construction |
|---|---|
| `{components.masthead}` | 70px high |
| `{components.nav-link}` | 36px high, `{typography.nav}`, inset 8px 12px, transition 0.2s |
| `{components.nav-link-hover}` | 36px high, `{typography.nav}`, inset 8px 12px, transition 0.2s |
| `{components.nav-active}` | 36px high, `{typography.nav}`, inset 8px 12px, transition 0.2s |
| `{components.nested-link}` | 36px high, `{typography.nested}`, inset 8px 12px, transition 0.2s |
| `{components.shortcut}` | transition 0.2s |
| `{components.shortcut-hover}` | transition 0.2s |
| `{components.shortcut-title}` | `{typography.title}` |
| `{components.shortcut-summary}` | `{typography.body}` |
| `{components.button-primary}` | 60px high, `{typography.button}`, inset 12px 16px, gap 12px, transition 0.2s |
| `{components.eyebrow}` | `{typography.caption}`, transition 0.2s |
| `{components.index-link}` | `{typography.label}`, inset 4px 0px, transition 0.05s, 0.2s |
| `{components.footer}` | `{typography.footer}`, inset 0px 32px, edge 1px solid #e6e9eb |
| `{components.article-copy}` | `{typography.article}` |
| `{components.heading-phone}` | `{typography.heading-phone}` |

### Open navigation

The phone menu opens a 300px white rail with a 1px gray edge. The 267px topic row keeps the 36px height, 8px by 12px padding and 6px corners. The active topic retains its blue text and pale blue fill.

### Interaction states

The rail link and shortcut gain a translucent black fill and underline on hover. The pressed combination retained both changes. Keyboard focus adds a four-pixel blue halo. The background transition lasts 0.2s.

### Skyscanner Partners flight search demos

In the Flight Search widget, trip type comes first. The selected radio has a 3px blue rim and an 8px dot in a 20px circle. Both airports and dates sit in pairs with 16px gutters. At 1440px the 631px embed gives each field about 308px. At 390px the 314px embed retains two 149px fields. The Simple Flight Search widget stacks the airports above the trip options and keeps only the dates paired.

Place a 12/16px bold `{components.widget-label}` directly above each 36px `{components.widget-field}`. Give the white input a 1px border, 8px corners and 8px padding. Use `{components.widget-return}` for the pale one-way hint. The full widget pairs a 40px wide `{components.widget-counter}` with 36px square `{components.widget-step}` buttons. The `{components.widget-cabin}` selector leaves 32px for its arrow. Center `{components.widget-submit}` below the form. Its white text on teal has low contrast.

Opening departure shows a 396px wide desktop panel with a 364px calendar, 8px corners and a 4px downward shadow with 14px blur at 25% opacity. At phone width a 350px wide sheet has a 57px title bar and a 318px calendar. Center 36px `{components.widget-day}` buttons under Monday-first `{components.widget-weekday}` labels. Use `{components.widget-selected}` for the blue disc and `{components.widget-unavailable}` for faded dates.

### Backpack web component examples

The Scrollable Calendar range demo uses 36px day targets with 24px radii and a pale blue band between selections. The Price Range bubble demo uses a 24px high `{components.price-bubble}` above an 8px segmented track. Its three colored segments measure 47px, 142px and 47px at both viewport widths. These examples illustrate individual components without implying live fare data.

## Do's and Don'ts

- Pair each shortcut title with a short explanation and a diagram.
- Keep selected topics visible when expanding a group.
- Avoid using the large display weight in article paragraphs.

## Responsive Behavior

| Viewport | Layout |
|---|---|
| 1440px | 70px masthead and topic rail. Two 388px cards. Heading 48px. |
| 768px | 60px masthead and menu button. Two 340px cards. Heading 48px. |
| 390px | 60px masthead. Single 326px card column. Heading 40px and lead 20px. |

## Iteration Guide

Start with the two-column shortcut row. Check that the sidebar can collapse independently and that each topic still fits with its full description on a phone.

## Known Gaps

- The main scope is Backpack documentation. Public consumer search pages presented a bot check. The partner widgets and Backpack web demos are separate examples. Consumer search, live results, fare calendars, provider handoff and booking remain unverified. The widget widths describe desktop and phone viewports, without a native app or completed search.
- The table describes viewport samples. Intermediate widths can vary. The device color preference check did not establish an alternate palette for this layout.
- State examples describe visual CSS responses. Disabled controls and post-submit behavior are undocumented where unavailable.
