---
version: "1"
name: Booking.com
description: Booking.com uses a deep blue masthead and an amber search frame to organize travel queries.
colors:
  primary: "#006ce4"  # Search and hotel links
  on-primary: "#ffffff"  # Action text
  canvas: "#ffffff"  # Search fields
  ink: "#1a1a1a"  # Query values and headings
  text-secondary: "#595959"  # Field labels and review counts
  line: "#e7e7e7"  # Offer and hotel outlines
  surface: "#f5f5f5"  # Benefit panel and footer
  masthead: "#003b95"  # Travel navigation and review score
  frame: "#ffb700"  # Search surround
  primary-hover: "#0057b8"  # Search hover
  nav-hover: "#ffffff1a"  # Tab hover layer
  check: "#868686"  # Checkbox outline
  backdrop: "#1b1b1b99"  # Sign-in overlay
  date-disabled: "#a2a2a2"  # Unavailable calendar dates
  date-band: "#1a1a1a0f"  # Dates between arrival and departure
typography:
  heading:
    fontFamily: Avenir Next
    fontSize: 48px
    fontWeight: 700
    lineHeight: 62px
  heading-mobile:
    fontFamily: Avenir Next
    fontSize: 32px
    fontWeight: 700
    lineHeight: 40px
  intro:
    fontFamily: Avenir Next
    fontSize: 24px
    fontWeight: 400
    lineHeight: 32px
  intro-mobile:
    fontFamily: Avenir Next
    fontSize: 20px
    fontWeight: 400
    lineHeight: 28px
  section:
    fontFamily: Avenir Next
    fontSize: 24px
    fontWeight: 700
    lineHeight: 32px
  offer:
    fontFamily: Avenir Next
    fontSize: 20px
    fontWeight: 700
    lineHeight: 28px
  hotel-name:
    fontFamily: BlinkMacSystemFont
    fontSize: 16px
    fontWeight: 700
    lineHeight: 24px
  body:
    fontFamily: BlinkMacSystemFont
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  button:
    fontFamily: BlinkMacSystemFont
    fontSize: 20px
    fontWeight: 500
    lineHeight: 28px
  nav:
    fontFamily: BlinkMacSystemFont
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  value:
    fontFamily: BlinkMacSystemFont
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  field-label:
    fontFamily: BlinkMacSystemFont
    fontSize: 12px
    fontWeight: 400
    lineHeight: 14px
  score:
    fontFamily: BlinkMacSystemFont
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  caption:
    fontFamily: BlinkMacSystemFont
    fontSize: 12px
    fontWeight: 400
    lineHeight: 18px
  city-mobile:
    fontFamily: Blue Sans
    fontSize: 28px
    fontWeight: 700
    lineHeight: 36px
  calendar-title:
    fontFamily: BlinkMacSystemFont
    fontSize: 16px
    fontWeight: 700
    lineHeight: 48px
  calendar-emphasis:
    fontFamily: BlinkMacSystemFont
    fontSize: 14px
    fontWeight: 700
    lineHeight: 20px
rounded:
  control: 4px
  panel: 8px
  tab: 9999px
  dialog: 16px
spacing:
  frame: 4px
  icon: 8px
  button: 12px
  panel: 16px
  search: 24px
  lead: 64px
components:
  button-primary:
    textColor: "{colors.on-primary}"
    backgroundColor: "{colors.primary}"
    typography: "{typography.button}"
    rounded: "{rounded.control}"
    padding: 4px 24px
    height: 51px
  button-primary-hover:
    textColor: "{colors.on-primary}"
    backgroundColor: "{colors.primary-hover}"
    typography: "{typography.button}"
    rounded: "{rounded.control}"
    padding: 4px 24px
    height: 51px
  button-mobile:
    textColor: "{colors.on-primary}"
    backgroundColor: "{colors.primary}"
    typography: "{typography.button}"
    rounded: "{rounded.control}"
    padding: 4px 24px
    height: 50px
  button-account:
    textColor: "{colors.primary}"
    backgroundColor: "{colors.canvas}"
    typography: "{typography.value}"
    rounded: "{rounded.control}"
    padding: 4px 12px
    height: 36px
  nav-link:
    textColor: "{colors.on-primary}"
    typography: "{typography.nav}"
    rounded: "{rounded.tab}"
    padding: 11px 16px
    height: 44px
  nav-link-hover:
    backgroundColor: "{colors.nav-hover}"
    typography: "{typography.nav}"
    rounded: "{rounded.tab}"
    padding: 11px 16px
    height: 44px
  nav-current:
    textColor: "{colors.on-primary}"
    typography: "{typography.nav}"
    rounded: "{rounded.tab}"
    padding: 11px 16px
    height: 44px
  search-frame:
    backgroundColor: "{colors.frame}"
    rounded: "{rounded.panel}"
    padding: 4px
  search-field:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.canvas}"
    typography: "{typography.value}"
    rounded: "{rounded.control}"
    padding: 0px
    height: 51px
  checkbox:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.control}"
    padding: 0px
    height: 20px
    width: 20px
  benefit:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.surface}"
    typography: "{typography.body}"
    rounded: "{rounded.panel}"
    padding: 16px
  hotel:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.canvas}"
    typography: "{typography.body}"
    rounded: "{rounded.panel}"
    padding: 16px
  score:
    textColor: "{colors.on-primary}"
    backgroundColor: "{colors.masthead}"
    typography: "{typography.score}"
    padding: 0px
    height: 32px
    width: 32px
  flight-field:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.canvas}"
    typography: "{typography.body}"
    rounded: "{rounded.control}"
    padding: 4px 8px
    height: 48px
  flight-arrow:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.canvas}"
    typography: "{typography.value}"
    padding: 4px 12px
    height: 36px
    width: 36px
  dialog:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.canvas}"
    typography: "{typography.body}"
    rounded: "{rounded.dialog}"
    padding: 0px
  field-label:
    textColor: "{colors.text-secondary}"
    typography: "{typography.field-label}"
    padding: 0px
  overlay:
    backgroundColor: "{colors.backdrop}"
    padding: 0px
  calendar-panel:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    padding: 0px 16px
    rounded: '{rounded.panel}'
  calendar-month:
    typography: '{typography.calendar-title}'
    textColor: '{colors.ink}'
    height: 48px
  calendar-weekday:
    typography: '{typography.body}'
    textColor: '{colors.text-secondary}'
    height: 32px
  calendar-day:
    typography: '{typography.body}'
    textColor: '{colors.ink}'
    height: 44px
    padding: 0px 4px
  calendar-disabled:
    typography: '{typography.body}'
    textColor: '{colors.date-disabled}'
    height: 44px
    padding: 0px 4px
  calendar-today:
    typography: '{typography.calendar-emphasis}'
    textColor: '{colors.primary}'
    height: 44px
    padding: 0px 4px
  calendar-selected:
    typography: '{typography.calendar-emphasis}'
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    height: 44px
    padding: 0px 4px
  calendar-range:
    typography: '{typography.calendar-emphasis}'
    backgroundColor: '{colors.date-band}'
    height: 44px
    padding: 0px 4px
---

## Overview

Booking.com starts a stay search in a blue masthead. A yellow frame ties the destination, dates, party size and submission into one group that crosses onto the white page. The flights page adapts the group for two airports. London results make room for a row of sorting choices, a filter column and comparable hotel summaries.

## Colors

### Search

Use `{colors.masthead}` behind travel categories and in the review score. The current tab has a white line. Its neighbor gains a `{colors.nav-hover}` overlay on hover. Surround the white `{colors.canvas}` fields with `{colors.frame}`. Pair `{colors.primary}` with `{colors.on-primary}` and use `{colors.primary-hover}` for the hovered submission.

### Content

Place `{colors.ink}` values below `{colors.text-secondary}` captions. Outline white offers and pale `{colors.surface}` benefit panels with `{colors.line}`. Use the stronger `{colors.check}` for empty checkboxes and flight inputs. The sign-in prompt uses `{colors.backdrop}` behind a white dialog.

### Calendar

Use `{colors.date-disabled}` for unavailable dates. Between the blue endpoints, `{colors.date-band}` adds a translucent wash.

## Typography

The opening line requests Avenir Next first. Segoe UI rendered the heading on Windows. The text stack begins with BlinkMacSystemFont and follows Apple system fonts with Segoe UI, Roboto and Helvetica. Use `{typography.heading}` for the 48px invitation and `{typography.intro}` for the 24px line beneath it. Section titles use `{typography.section}` at the same size in bold. Pair `{typography.field-label}` with `{typography.value}` and keep `{typography.body}` for descriptions. Reserve `{typography.caption}` for counts.

## Layout

At 1440px the content spans 1108px from x = 166px. The 124px site header includes a 60px utility navigation and a 56px category area. The blue introduction starts below it. Place the 59px search group at y = 380px, crossing the blue boundary at 420px. Leave 16px to the work travel option. Four 265px benefit panels use 16px gaps. The next row pairs two 546px offers.

## Elevation & Depth

| Level | Shadow | Use |
|---|---|---|
| Search | 0 2px 8px rgb(26 26 26 / 16%) | Search frame across the blue boundary |

Use a fine border on result rows. Keep the solid review marker flush with its surrounding copy.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.control}` | 4px | Fields and buttons |
| `{rounded.panel}` | 8px | Search frame and hotel cards |
| `{rounded.tab}` | 9999px | Travel category tabs |
| `{rounded.dialog}` | 16px | Sign-in dialog |

Give the flight carousel arrows a 50% radius. On a 32px review score the four radii are 5.81818px 5.81818px 5.81818px 0px, leaving the bottom left square.

## Components

### Navigation and states

Set `{components.nav-link}` on a transparent 1px edge. Give `{components.nav-current}` a white edge without changing the 44px height. A white layer at 10% opacity creates `{components.nav-link-hover}`. The 36px `{components.button-account}` takes a 6% blue overlay on hover.

### Trip search

Inset `{components.search-field}` by 4px within `{components.search-frame}`. Captions have 14px leading and values use 20px. Paint the fill of `{components.button-primary}` on a separate layer. The `{components.button-primary-hover}` fill changes over 120ms with cubic-bezier(0.2, 0, 0.4, 0.8). Press scales the button to 98%. Keep the 20px `{components.checkbox}` separate from this group.

### Date picker

At a 1440px viewport the date field opens a 642 by 522px white `{components.calendar-panel}` with 8px corners. Use a 2px downward shadow with 16px blur and 24% ink opacity. The mode tabs take 52px above two 281px months with 16px between them. Two layers of 16px side padding bring the first date column 32px inside the panel. Below the grid the active exact-date pill is 36px high with a 1px blue outline and a 0.5px inset stroke.

Center the bold 16px `{components.calendar-month}` in a 48px row. Set `{components.calendar-weekday}` in regular 14/20px text within a 32px header. Each `{components.calendar-day}` has a 44px face in a 48px row. Keep disabled values gray using `{components.calendar-disabled}`. Give `{components.calendar-today}` bold blue text on white. The day immediately before today remained available in this calendar, so use the supplied availability state.

Hover adds a 6% ink overlay. Clicking a start date changes it to bold white on blue with 4px left corners. Hovering a potential departure previews a pale `{components.calendar-range}` in bold. The second click produces a blue `{components.calendar-selected}` end with 4px right corners. The selected range continues across the week break with square edges.

### Flights and hotels

Use a 48px `{components.flight-field}` for each airport with a 36px wide swap control. Route suggestions have a circular `{components.flight-arrow}`. In London, an 819px `{components.hotel}` row starts at x = 455px. Place a 200px square picture beside a 428px text area. Align the 32px `{components.score}` with its rating and count. Reserve space below for availability.

### Support

The footer starts with a white strip of destination links in 12px text. Follow with a pale directory, 14px bold headings, language and currency controls. The phone sign-in `{components.dialog}` occupies 342px with 24px side margins.

## Do's and Don'ts

- Keep the yellow frame continuous between adjacent fields.
- Place review volume next to the score so a precise number has context.
- Avoid using the large search action for secondary account choices.

## Responsive Behavior

| Viewport | Utility row | Search group | Lead type |
|---|---|---|---|
| 1440px | 60px | 1108 × 59px | 48/62px |
| 768px | 56px | 736 × 221px | 48/62px |
| 390px | 56px | 358 × 221px | 32/40px |

The account menu replaces full utilities at 1023px. At 768px the form has already stacked. At 390px use the full 350px inner width for `{components.button-mobile}`. Benefit panels become white horizontal rows with a 64px image. The London heading drops from 32px to 28px, while the flight introduction drops from 48px to 32px.

## Iteration Guide

Try a long airport name next to a short code. Check that the swap action still fits and captions stay aligned. On phone, compare the stacked query with two hotel rows and confirm that review counts stay beside their scores.

## Known Gaps

These public pages cover the stays landing page, flights introduction and London hotel directory. Checkout, account screens and live price changes are outside the guide. Keyboard focus styling for search was inconclusive. Home colors stayed consistent under a dark device preference and no theme switch appeared. The date picker covers desktop pointer selection on the signed-out homepage. Mobile calendars, keyboard navigation and flexible-date searches remain untested.
