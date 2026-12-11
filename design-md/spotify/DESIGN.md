---
version: "1"
name: Spotify
description: Spotify’s signed-out Web Player pairs a library rail with scrolling music shelves.
colors:
  primary: '#ffffff'
  on-primary: '#000000'
  canvas: '#000000'
  ink: '#ffffff'
  text-secondary: '#b3b3b3'
  line: '#7c7c7c'
  surface: '#121212'
  prompt: '#1f1f1f'
  primary-hover: '#f0f0f0'
  input-hover: '#2a2a2a'
  accent: '#1ed760'
  music: '#dc148c'
  podcasts: '#006450'
  books: '#1e3264'
  home-hover: '#292929'
typography:
  heading:
    fontFamily: SpotifyMixUITitle
    fontSize: 24px
    fontWeight: 700
  heading-mobile:
    fontFamily: SpotifyMixUITitle
    fontSize: 20px
    fontWeight: 700
  body:
    fontFamily: SpotifyMixUI
    fontSize: 16px
    fontWeight: 400
  caption:
    fontFamily: SpotifyMixUI
    fontSize: 14px
    fontWeight: 400
  button:
    fontFamily: SpotifyMixUI
    fontSize: 16px
    fontWeight: 700
  nav:
    fontFamily: SpotifyMixUI
    fontSize: 16px
    fontWeight: 700
  compact:
    fontFamily: SpotifyMixUI
    fontSize: 14px
    fontWeight: 700
  phone-action:
    fontFamily: SpotifyMixUI
    fontSize: 13px
    fontWeight: 700
  legal:
    fontFamily: SpotifyMixUI
    fontSize: 13px
    fontWeight: 400
  dock:
    fontFamily: SpotifyMixUI
    fontSize: 11px
    fontWeight: 400
  campaign:
    fontFamily: SpotifyMixUITitleVariable
    fontSize: 40px
    fontWeight: 900
  campaign-nav:
    fontFamily: SpotifyMixUI
    fontSize: 16px
    fontWeight: 700
    lineHeight: 24px
  episode-title:
    fontFamily: SpotifyMixUITitle
    fontSize: 32px
    fontWeight: 800
rounded:
  sleeve: 6px
  panel: 8px
  pill: 9999px
  search: 500px
  cover: 4px
  offer: 16px
spacing:
  shell: 8px
  card: 12px
  edge: 16px
  prompt: 20px
  gutter: 24px
  action: 32px
  shelf: 40px
components:
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 8px 32px
    height: 48px
  button-primary-hover:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-hover}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 8px 32px
    height: 48px
  nav-link:
    textColor: '{colors.text-secondary}'
    typography: '{typography.nav}'
    rounded: '{rounded.pill}'
    padding: 8px 0px
    height: 48px
  nav-link-hover:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    rounded: '{rounded.pill}'
    padding: 8px 0px
    height: 48px
  home:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.prompt}'
    typography: '{typography.body}'
    padding: 12px
    height: 48px
    width: 48px
  home-hover:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.home-hover}'
    typography: '{typography.body}'
    padding: 12px
    height: 48px
    width: 48px
  search:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.prompt}'
    typography: '{typography.body}'
    rounded: '{rounded.search}'
    padding: 12px 96px 12px 48px
    height: 48px
  search-focus:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.input-hover}'
    typography: '{typography.body}'
    rounded: '{rounded.search}'
    padding: 12px 96px 12px 48px
    height: 48px
  library-action:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.compact}'
    rounded: '{rounded.pill}'
    padding: 4px 16px
    height: 32px
  library-prompt:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.prompt}'
    typography: '{typography.nav}'
    rounded: '{rounded.panel}'
    padding: 16px 20px
  track:
    textColor: '{colors.ink}'
    typography: '{typography.body}'
    rounded: '{rounded.sleeve}'
    padding: 12px
  credit:
    textColor: '{colors.text-secondary}'
    typography: '{typography.caption}'
    padding: 0px
  category:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.music}'
    typography: '{typography.heading}'
    rounded: '{rounded.panel}'
  open-app:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.phone-action}'
    rounded: '{rounded.pill}'
    padding: 4px 16px
    height: 32px
  phone-offer:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.accent}'
    typography: '{typography.phone-action}'
    rounded: '{rounded.pill}'
    padding: 4px 16px
    height: 32px
  premium:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.accent}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 8px 32px
    height: 38px
  play-disc:
    backgroundColor: '{colors.accent}'
    textColor: '{colors.on-primary}'
    rounded: '{rounded.pill}'
    height: 56px
    width: 56px
  playlist-row:
    textColor: '{colors.text-secondary}'
    typography: '{typography.caption}'
    padding: 0px 16px
    rounded: '{rounded.cover}'
    height: 56px
---

## Overview

The Web Player keeps its account controls above two independent work areas. The library suggests a first action while the larger panel presents horizontal collections. Search replaces the collections with a grid. Premium has its own full-width campaign layout.

## Colors

Use `{colors.canvas}` for the outside frame, `{colors.surface}` for both panes and `{colors.prompt}` for the next step inside the library. Track names use `{colors.ink}` while credits and inactive links use `{colors.text-secondary}`. The account pill pairs `{colors.primary}` with `{colors.on-primary}`. Reserve `{colors.accent}` for an offer. The music, podcast and audiobook tiles each have their own fill.

## Typography

SpotifyMixUITitle gives the collection name more weight than the tracks. Allow two lines for a long track name before its credits. The player uses normal line height. At desktop width the shelf heading occupies 29px and a single artist line occupies 20px.

| Token | Size | Use |
|---|---|---|
| `{typography.heading}` | 24px | Shelf title |
| `{typography.heading-mobile}` | 20px | Mobile shelf |
| `{typography.body}` | 16px | Track name |
| `{typography.caption}` | 14px | Artist credit |
| `{typography.button}` | 16px | Account action |
| `{typography.nav}` | 16px | Header destination |
| `{typography.compact}` | 14px | Library action |
| `{typography.phone-action}` | 13px | Open app |
| `{typography.legal}` | 13px | Mobile legal links |
| `{typography.dock}` | 11px | Bottom destinations |
| `{typography.campaign}` | 40px | Premium phone headline |
| `{typography.campaign-nav}` | 16px | Premium links |
| `{typography.episode-title}` | 32px | Episode headline |

## Layout

At 1440px the black 64px header sits above a 331px library at x = 8 and a 1045px main pane at x = 347. Both are 754px high in a 900px viewport. A 66px invitation sits below them with an 8px gap. Keep the header and invitation outside the scrolling collection.

Start the first shelf 40px inside the pane. A 196px card with 12px padding puts its square cover on this same line. The search page uses a tighter 24px outside margin and four 231px tiles across with 24px gaps.

## Elevation & Depth

Cover art casts a black shadow at half opacity, 8px below the sleeve with a 24px blur. The panels rely on the black gutter. The invitation blends magenta into blue from left to right.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.sleeve}` | 6px | Track cards |
| `{rounded.panel}` | 8px | Library and browse tiles |
| `{rounded.pill}` | 9999px | Account actions |
| `{rounded.search}` | 500px | Search field |
| `{rounded.cover}` | 4px | Phone covers |
| `{rounded.offer}` | 16px | Mobile offer |

Use a 50% radius on the square artist portrait and the 48px Home button. Keep the album cover corners at 6px.

## Components

### Player header

Use `{components.home}` beside `{components.search}`. The search field spans 474px on desktop, reserving 48px on the left and 96px on the right. Hover adds a faint white inset and `{colors.input-hover}`. Focus strengthens the inset to 2px white. Allow 220ms for the field transition.

The `{components.nav-link}` changes from gray to white on hover. Both the link and `{components.button-primary}` grow to 104%. The account fill becomes `{colors.primary-hover}`. The transition shortens from 150ms to 50ms on entry. A pressed navigation link returns to its original scale at 70% opacity. Keyboard focus gives the account button a 1px automatic outline.

### Library and shelves

Give `{components.library-prompt}` 16px vertical and 20px horizontal padding. Place the 32px `{components.library-action}` below the copy with a 20px gap. The language control near the foot of the library has a 1px `{colors.line}` border. Leave 8px between the artwork and the name on `{components.track}`. Keep `{components.credit}` below the name.

### Search and Premium

Crop the artwork against the bottom right of `{components.category}`. Inset the category label 16px from the top and left. Premium uses a 72px black desktop header, a green `{components.premium}` and a 128px, weight 900 campaign title. Its black footer has 80px above the links and 50px below. On a narrow page these insets drop to 32px and 20px.

### Episode actions and playlist rows

At 1440px the episode title uses `{typography.episode-title}`. A 24px show name follows. Place date and duration in 14px gray text with 16px between the metadata line and the action row. Start the 997px row at x = 371. A green `{components.play-disc}` leads two 32px wide actions for adding the episode and opening more options. Both occupy the full 56px row height. Use 24px gaps. The play button declares 150ms transitions for background and scale. Below the actions the description wraps at 672px.

The playlist adds a 32px shuffle control after Play and a list selector at the far right. Leave 24px below the actions before the 36px table header. Align position, title, album, date and duration in each `{components.playlist-row}`. Give the 40px square cover 4px corners and leave 12px before the 16px title and 14px artist line. Separate columns by 16px.

At 768px the desktop episode and playlist action rows narrow to 384px. Play shrinks to 48px, the secondary controls to 24px wide and the gaps to 16px. The episode title drops to 24px. The playlist keeps 56px tracks and omits the album and date columns.

## Do's and Don'ts

- Align the shelf heading with the artwork inside the first card.
- Keep circular portraits separate from square release covers.
- Avoid using green for every account or library action.

## Responsive Behavior

| Viewport | Header | Collection |
|---|---|---|
| 1440px | 64px, full search | 172px covers in the main pane |
| 768px | 64px, search reduced to 48px | Desktop shell stays 800px wide |
| 390px desktop layout | 64px, clipped right edge | 320px library and 416px main pane |
| 393px mobile layout | 56px with a 32px app action | 152px covers and 16px page insets |

The 393px offer panel uses a 16px radius and a 32px green action. The mobile layout uses a fixed 70px bottom bar with four equal destinations. Leave room for it after the legal links. Premium uses a 54px phone header and a 40px headline at 390px.

## Iteration Guide

Try a two-line title beside a one-line title and check the artwork alignment. Then switch to the phone layout and check the last footer link clears the dock.

## Known Gaps

The desktop player retained an 800px minimum layout when narrowed. Phone measurements cover the separate mobile home page. Both system color preferences showed a dark player. Episode and playlist measurements cover visible signed-out controls in the desktop layout. Active audio, queue changes, saved content and purchase flows are outside this entry.
