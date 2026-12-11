---
version: "1"
name: Airbnb
description: Airbnb pairs a wide destination search with rounded listing photos and compact price details.
colors:
  primary: "#222222"  # Host information action
  on-primary: "#ffffff"  # Host action lettering
  canvas: "#ffffff"  # Search bar and page
  ink: "#222222"  # Titles and prices
  text-secondary: "#6c6c6c"  # Empty values and place details
  line: "#dddddd"  # Search and filter borders
  surface: "#f7f7f7"  # Destination directory
  accent: "#da1249"  # Search disc
  segment-hover: "#ebebeb"  # Date segment under the pointer
  utility: "#f2f2f2"  # Account control
  badge: "#ffffffec"  # Label over a photo
  credit: "#038026"  # Credit amount
  credit-wash: "#e6f6eabf"  # Credit background
  host-panel: "#f4f2ec"  # Host support panel
  date-disabled: "#c1c1c1"  # Unavailable calendar dates
typography:
  heading:
    fontFamily: Airbnb Cereal VF
    fontSize: 60px
    fontWeight: 700
    lineHeight: 64px
    letterSpacing: -1.8px
  heading-mobile:
    fontFamily: Airbnb Cereal VF
    fontSize: 40px
    fontWeight: 700
    lineHeight: 44px
    letterSpacing: -1.6px
  section:
    fontFamily: Airbnb Cereal VF
    fontSize: 22px
    fontWeight: 500
    lineHeight: 26px
    letterSpacing: -0.44px
  host-title:
    fontFamily: Airbnb Cereal VF
    fontSize: 22px
    fontWeight: 600
    lineHeight: 26px
    letterSpacing: -0.44px
  subtitle:
    fontFamily: Airbnb Cereal VF
    fontSize: 18px
    fontWeight: 400
    lineHeight: 24px
  body:
    fontFamily: Airbnb Cereal VF
    fontSize: 14px
    fontWeight: 400
    lineHeight: 18px
  button:
    fontFamily: Airbnb Cereal VF
    fontSize: 16px
    fontWeight: 500
    lineHeight: 20px
  nav:
    fontFamily: Airbnb Cereal VF
    fontSize: 14px
    fontWeight: 500
    lineHeight: 18px
  field-label:
    fontFamily: Airbnb Cereal VF
    fontSize: 12px
    fontWeight: 500
    lineHeight: 16px
  listing:
    fontFamily: Airbnb Cereal VF
    fontSize: 15px
    fontWeight: 500
    lineHeight: 19px
  filter:
    fontFamily: Airbnb Cereal VF
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16px
  credit:
    fontFamily: Airbnb Cereal VF
    fontSize: 11px
    fontWeight: 500
    lineHeight: 15px
  bottom-tab:
    fontFamily: Airbnb Cereal VF
    fontSize: 10px
    fontWeight: 500
    lineHeight: 12px
    letterSpacing: 0.2px
  calendar-weekday:
    fontFamily: Airbnb Cereal VF
    fontSize: 12px
    fontWeight: 500
    lineHeight: 17.16px
  calendar-day:
    fontFamily: Airbnb Cereal VF
    fontSize: 14px
    fontWeight: 500
rounded:
  pill: 1584px
  utility: 20px
  segment: 32px
  search: 100px
  disc: 50px
  mobile: 9999px
  filter: 24px
  badge: 16px
  credit: 6px
spacing:
  caption: 2px
  detail: 4px
  pair: 8px
  control: 12px
  links: 16px
  rail: 24px
  search: 32px
  rows: 40px
  desktop: 48px
components:
  nav-link:
    textColor: "{colors.ink}"
    typography: "{typography.nav}"
    rounded: "{rounded.utility}"
    padding: 11px 12px
    height: 40px
  nav-link-hover:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.surface}"
    typography: "{typography.nav}"
    rounded: "{rounded.utility}"
    padding: 11px 12px
    height: 40px
  button-primary:
    textColor: "{colors.on-primary}"
    backgroundColor: "{colors.primary}"
    typography: "{typography.button}"
    rounded: "{rounded.pill}"
    padding: 14px 24px
    height: 48px
  search-shell:
    backgroundColor: "{colors.canvas}"
    rounded: "{rounded.search}"
    padding: 0px
    height: 66px
  date:
    textColor: "{colors.ink}"
    typography: "{typography.nav}"
    rounded: "{rounded.segment}"
    padding: 0px
    height: 66px
  date-hover:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.segment-hover}"
    typography: "{typography.nav}"
    rounded: "{rounded.segment}"
    padding: 0px
    height: 66px
  search-disc:
    textColor: "{colors.on-primary}"
    backgroundColor: "{colors.accent}"
    rounded: "{rounded.disc}"
    padding: 10px
    height: 48px
    width: 48px
  phone-search:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.canvas}"
    typography: "{typography.nav}"
    rounded: "{rounded.mobile}"
    padding: 10px 19px
    height: 56px
  filter:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.canvas}"
    typography: "{typography.filter}"
    rounded: "{rounded.filter}"
    padding: 8px 12px
    height: 34px
  photo:
    rounded: "{rounded.utility}"
  photo-label:
    textColor: "{colors.ink}"
    backgroundColor: "{colors.badge}"
    typography: "{typography.nav}"
    rounded: "{rounded.badge}"
    padding: 7px 14px
    height: 32px
  credit:
    textColor: "{colors.credit}"
    backgroundColor: "{colors.credit-wash}"
    typography: "{typography.credit}"
    rounded: "{rounded.credit}"
    padding: 2.5px 4px
    height: 20px
  directory-link:
    textColor: "{colors.ink}"
    typography: "{typography.body}"
    padding: 0px
  search-hint:
    textColor: "{colors.text-secondary}"
    typography: "{typography.body}"
    padding: 0px
  host-support:
    backgroundColor: "{colors.host-panel}"
    rounded: "{rounded.filter}"
    padding: 0px 40px 0px 0px
  calendar-panel:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    padding: 34px 32px
    rounded: '{rounded.segment}'
  calendar-month:
    typography: '{typography.button}'
    textColor: '{colors.ink}'
    height: 64px
  calendar-weekday:
    typography: '{typography.calendar-weekday}'
    textColor: '{colors.text-secondary}'
  calendar-day:
    typography: '{typography.calendar-day}'
    textColor: '{colors.ink}'
    height: 51.5px
  calendar-disabled:
    typography: '{typography.calendar-day}'
    textColor: '{colors.date-disabled}'
    height: 51.5px
  calendar-selected:
    typography: '{typography.calendar-day}'
    textColor: '{colors.canvas}'
    backgroundColor: '{colors.ink}'
    height: 51.5px
  calendar-range:
    typography: '{typography.calendar-day}'
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    height: 51.5px
---

## Overview

A guest starts with a place, dates and a party size. The search bar gives each question its own area while keeping a single submission point. London results trade some of that width for a map. The host introduction switches to a much larger headline beside an earnings map.

## Colors

### Search and navigation

Use `{colors.canvas}` for the page, `{colors.ink}` for selected values and `{colors.text-secondary}` for pending choices. A narrow `{colors.line}` edge contains the search bar. Reserve `{colors.accent}` for the search disc and the current bottom tab. Use `{colors.segment-hover}` inside the hovered segment and `{colors.utility}` behind the account shortcut.

### Stays and hosting

The translucent `{colors.badge}` keeps photo labels legible. Pair `{colors.credit}` with `{colors.credit-wash}` for the small credit note. The directory sits on `{colors.surface}`. Place the dark `{colors.primary}` host action with `{colors.on-primary}` lettering beside the warm `{colors.host-panel}` support area.

### Calendar

Use `{colors.date-disabled}` for unavailable days. Selected dates reverse to white on ink.

## Typography

Airbnb Cereal VF carries the interface. Use `{typography.field-label}` for the 12px prompt over a 14px `{typography.body}` value. Switch to `{typography.nav}` for a selected value or shortcut. Listing information uses `{typography.listing}` at 15px with 19px leading. Let the 60px `{typography.heading}` carry a host estimate, then drop to `{typography.host-title}` for support and `{typography.subtitle}` for its explanation.

## Layout

At 1440px the 96px header has 48px side insets. Center the 850px search bar below it at y = 102px. Leave 32px inside the first segment. The London list spans 631px with two 303px photo columns, 24px between them and a 40px row gap. The hosting view puts a 454px heading beside a 624px wide map area.

## Elevation & Depth

| Level | Shadow | Use |
|---|---|---|
| Search | 0 0 0 1px rgb(0 0 0 / 2%), 0 8px 24px rgb(0 0 0 / 10%) | Desktop search edge and lift |
| Phone | 0 6px 20px rgb(0 0 0 / 10%) | Single search trigger |
| Label | 0 0 0 1px rgb(0 0 0 / 1%), 0 2px 4px rgb(0 0 0 / 8%) | Featured stay label |

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.pill}` | 1584px | Large host link |
| `{rounded.utility}` | 20px | Host shortcut and photos |
| `{rounded.segment}` | 32px | Search segments |
| `{rounded.search}` | 100px | Desktop search bar |
| `{rounded.disc}` | 50px | Search icon |
| `{rounded.mobile}` | 9999px | Phone search |
| `{rounded.filter}` | 24px | Filter buttons |
| `{rounded.badge}` | 16px | Photo label |
| `{rounded.credit}` | 6px | Credit note |

## Components

### Header and search

Use `{components.nav-link}` for the host shortcut. Its `{components.nav-link-hover}` fill changes over 300ms with cubic-bezier(0.2, 0, 0, 1). Press scales width to 98% and height to 96% over 250ms. Focus adds a 2px ink ring. Category links use a 2px outline with a 4px offset.

Fit `{components.date}` inside the 66px `{components.search-shell}`. Use `{components.date-hover}` across the whole segment. The 48px `{components.search-disc}` takes a 2px white ring inside a 4px ink ring on keyboard focus. Reduce the disc to 32px in the compact results bar.

### Date picker

Opening the date segment places an 850px wide `{components.calendar-panel}` 12px below the bar at a 1440px viewport. The two-month panel stood about 597px tall. Clip the white surface to 32px corners, then apply a black drop shadow at 14% opacity with a 2px vertical offset and 6px blur. Use 34px vertical and 32px horizontal insets. Center the 36px date mode inside a 44px pale track. The exact-date option below the grid is 34px tall with a 1px ink border.

Center `{components.calendar-month}` in a 64px row. Use 16/20px medium text and single-letter `{components.calendar-weekday}` labels. Each `{components.calendar-day}` occupies a 51.5px square with a 2px vertical gap. Today has the same visual treatment as an available date, with its identity in the accessible name. Past days use `{components.calendar-disabled}`.

Hover draws a 1.5px inset ink circle. Clicking arrival makes a `{components.calendar-selected}` disc with a 50% radius. Hovering a departure previews the pale `{components.calendar-range}` and a dark checkout disc with a gray inset ring. The second click removes that ring. At a week boundary, round the exposed end of the range by 8px.

### Results

Place `{components.filter}` above the grid. Clip `{components.photo}` to a 303 by 228px window on desktop. Inset `{components.photo-label}` by 12px from the side. Bring the title 4px inside the photo edge. Keep `{components.credit}` below the price so it can wrap separately.

### Hosting and footer

The 48px `{components.button-primary}` takes 24px side padding on the coverage link. Follow the guest directory with three support columns on desktop and tablet. Use 16px vertical gaps between `{components.directory-link}` rows. Separate language and currency from the link groups with a fine rule.

## Do's and Don'ts

- Keep the date caption visible while its value changes.
- Give the rating space before truncating the place name.
- Avoid adding a border or shadow around the entire listing.

## Responsive Behavior

| Viewport | Search | Header | Host title |
|---|---|---|---|
| 1440px | 850 × 66px | 96px | 60/64px |
| 768px | 705 × 66px | 80px | — |
| 390px | 327 × 56px | 68px search row | 40/44px |

At 744px the segmented search remains. At 743px it becomes `{components.phone-search}` with a category row beneath it. Phone results place a 223px query summary between back and filter controls. A bottom sheet with 24px top corners covers the lower map. The footer groups stack.

## Iteration Guide

Try a long neighborhood name and a multi-night total together. Check that the rating remains visible, then test the focus ring against the white bar and the gray date segment.

## Known Gaps

The guest homepage supplied the search header, destination directory and footer. Its personalized feed stayed empty. Listing geometry comes from London results. The phone results sheet did not expose a complete listing grid. Host estimates, checkout, signed-in screens and native apps are outside this entry. The home controls retained their light palette under a dark device preference. No separate theme switch appeared. The date picker covers desktop pointer selection on the signed-out homepage. Mobile calendars, keyboard navigation and flexible-date searches remain untested.
