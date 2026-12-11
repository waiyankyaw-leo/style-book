---
version: "1"
name: Netflix
description: Netflix’s membership page places a centered invitation over dark poster artwork.
colors:
  primary: '#e50914'
  on-primary: '#ffffff'
  canvas: '#000000'
  ink: '#ffffff'
  text-secondary: '#ffffffb3'
  line: '#808080b3'
  surface: '#2d2d2d'
  primary-hover: '#c11119'
  primary-pressed: '#99161d'
  field: '#151515b3'
  poster: '#232323'
  rank: '#414141'
  help-paper: '#ffffff'
  help-text: '#221f1f'
  help-muted: '#000000b3'
  contact: '#0f0f0f'
  disclosure: '#ffffff80'
typography:
  heading:
    fontFamily: Netflix Sans
    fontSize: 56px
    fontWeight: 700
    lineHeight: 70px
  heading-mobile:
    fontFamily: Netflix Sans
    fontSize: 32px
    fontWeight: 700
    lineHeight: 40px
  body:
    fontFamily: Netflix Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  nav:
    fontFamily: Netflix Sans
    fontSize: 14px
    fontWeight: 500
    lineHeight: 14px
  button:
    fontFamily: Netflix Sans
    fontSize: 24px
    fontWeight: 500
    lineHeight: 24px
  button-small:
    fontFamily: Netflix Sans
    fontSize: 18px
    fontWeight: 500
    lineHeight: 18px
  price:
    fontFamily: Netflix Sans
    fontSize: 20px
    fontWeight: 500
  section:
    fontFamily: Netflix Sans
    fontSize: 24px
    fontWeight: 500
  rank:
    fontFamily: Netflix Sans
    fontSize: 100px
    fontWeight: 700
    lineHeight: 100px
  question:
    fontFamily: Netflix Sans
    fontSize: 24px
    fontWeight: 400
  footer:
    fontFamily: Netflix Sans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
  login:
    fontFamily: Netflix Sans
    fontSize: 32px
    fontWeight: 700
  help-heading:
    fontFamily: Netflix Sans
    fontSize: 40px
    fontWeight: 800
    lineHeight: 50px
  help-link:
    fontFamily: Netflix Sans
    fontSize: 18px
    fontWeight: 400
    lineHeight: 32px
  contact:
    fontFamily: Netflix Sans
    fontSize: 16px
    fontWeight: 700
    lineHeight: 22px
    letterSpacing: 0.16px
  utility:
    fontFamily: Netflix Sans
    fontSize: 16px
    fontWeight: 400
rounded:
  control: 4px
  poster: 8px
  benefit: 16px
  link: 2px
  square: 0px
spacing:
  small: 4px
  join: 8px
  compact: 12px
  edge: 16px
  account: 20px
  row: 24px
  tablet: 32px
  help: 48px
components:
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.nav}'
    rounded: '{rounded.control}'
    padding: 4px 16px
    height: 32px
  button-primary-hover:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-hover}'
    typography: '{typography.nav}'
    rounded: '{rounded.control}'
    padding: 4px 16px
    height: 32px
  nav-link:
    textColor: '{colors.text-secondary}'
    typography: '{typography.utility}'
    rounded: '{rounded.link}'
    padding: 0px
    height: 20px
  nav-link-hover:
    textColor: '{colors.text-secondary}'
    typography: '{typography.utility}'
    rounded: '{rounded.link}'
    padding: 0px
    height: 20px
  help-link:
    textColor: '{colors.canvas}'
    typography: '{typography.help-link}'
    padding: 0px
    height: 32px
  help-link-hover:
    textColor: '{colors.help-muted}'
    typography: '{typography.help-link}'
    padding: 0px
    height: 32px
  start:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 12px 24px
    height: 56px
  start-hover:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-hover}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 12px 24px
    height: 56px
  start-pressed:
    textColor: '{colors.text-secondary}'
    backgroundColor: '{colors.primary-pressed}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 12px 24px
    height: 56px
  start-mobile:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button-small}'
    rounded: '{rounded.control}'
    padding: 8px 16px
    height: 48px
  field:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.field}'
    typography: '{typography.body}'
    rounded: '{rounded.control}'
    padding: 24px 16px 8px
    height: 56px
  field-mobile:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.field}'
    typography: '{typography.body}'
    rounded: '{rounded.control}'
    padding: 20px 16px 4px
    height: 48px
  poster:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.poster}'
    typography: '{typography.body}'
    rounded: '{rounded.poster}'
    padding: 0px
    height: 252px
    width: 180px
  benefit:
    textColor: '{colors.ink}'
    typography: '{typography.section}'
    rounded: '{rounded.benefit}'
    padding: 0px
  question:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.question}'
    rounded: '{rounded.square}'
    padding: 24px
    height: 84px
  question-hover:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.rank}'
    typography: '{typography.question}'
    rounded: '{rounded.square}'
    padding: 24px
    height: 84px
  continue:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button-small}'
    rounded: '{rounded.control}'
    padding: 8px 16px
    height: 48px
  contact:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.contact}'
    typography: '{typography.contact}'
    rounded: '{rounded.control}'
    padding: 12px 20px
    height: 48px
  footer:
    textColor: '{colors.text-secondary}'
    typography: '{typography.footer}'
    rounded: '{rounded.link}'
    padding: 0px
---

## Overview

The membership page asks for one decision above the fold. The header offers language selection and sign-in. Below the invitation, a curved divider opens onto ranked titles, four benefits, six questions and a second invitation. The login page pares this down to account entry. The Help Center leads with search.

## Colors

Pair `{colors.canvas}` with `{colors.ink}`. Supporting copy and footer links use `{colors.text-secondary}`, a translucent white that picks up the underlying image. Keep `{colors.primary}` for the header and membership actions. The input uses `{colors.field}` and a `{colors.line}` border. Questions rest on `{colors.surface}`.

The Help Center has its own `{colors.help-paper}` background, `{colors.help-text}` body and dark `{colors.contact}` button. Treat it as a separate page family. Changing the system preference left the membership page dark.

## Typography

Netflix Sans sets the invitation in a bold 56px size with 70px leading. Give the price a medium weight. The question and shelf heading share a desktop size but differ in weight.

| Token | Size | Use |
|---|---|---|
| `{typography.heading}` | 56px | Membership headline |
| `{typography.heading-mobile}` | 32px | Tablet and phone headline |
| `{typography.body}` | 16px | Invitation |
| `{typography.nav}` | 14px | Sign in |
| `{typography.button}` | 24px | Membership action |
| `{typography.button-small}` | 18px | Phone and login actions |
| `{typography.price}` | 20px | Starting price |
| `{typography.section}` | 24px | Shelf heading |
| `{typography.rank}` | 100px | Poster number |
| `{typography.question}` | 24px | Question row |
| `{typography.utility}` | 16px | Utility links |
| `{typography.footer}` | 14px | Footer links |
| `{typography.login}` | 32px | Account heading |
| `{typography.help-heading}` | 40px | Help title |
| `{typography.help-link}` | 18px | Help navigation |
| `{typography.contact}` | 16px | Support action |

## Layout

At 1440px center the 1160px header and place the utilities 16px inside its right edge. The 588px offer begins at y = 258. Leave 16px between the title and price. The field and action share a 56px baseline box with 8px between them.

Align the 1144px lower column at x = 148. The first poster begins 22px inside that line to make space for its number. Four 274px benefit panels have 16px gaps. The footer spans the same column with underlined links and a smaller disclosure.

## Elevation & Depth

Dark overlays subdue the poster wall. A curved edge with a 4px border separates it from the shelf. Feature panels blend deep blue into dark plum at 149 degrees. Resting posters and question rows have no box shadow.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.control}` | 4px | Actions and fields |
| `{rounded.poster}` | 8px | Posters and rail arrows |
| `{rounded.benefit}` | 16px | Feature panels |
| `{rounded.link}` | 2px | Footer links |
| `{rounded.square}` | 0px | Questions |

## Components

### Header and invitation

The membership header uses a 32px language selector and `{components.button-primary}`. The header has no general link list. For longer navigation use the underlined utility link treatment from the footer. Its foreground stays the same on hover. The Help Center instead uses `{components.help-link}`, which underlines and fades on hover.

Pair `{components.field}` with `{components.start}`. A 24px top inset leaves space for the label. Both red actions settle on `{colors.primary-hover}` over 250ms. Pressing switches immediately to `{colors.primary-pressed}` with translucent lettering. Keyboard focus draws a 2px white outline 2px outside the button or field wrapper.

### Ranked titles and questions

Use `{components.poster}` at 180px by 252px with a 100px number overlapping the lower left. The poster declares a 200ms transition. A separate 24px by 120px next control occupies the rail edge. Keep `{components.benefit}` copy 16px inside the sides. Give `{components.question}` 24px padding. Hover changes the entire heading background to `{colors.rank}` over 250ms. Focus outlines the inner button in white.

### Account and help

Login uses a 480px column with 20px side insets. Keep the entry field 56px high and `{components.continue}` 48px high. At 390px both span 350px. Help uses a 67px desktop header and a 600px by 46px search surround. At 390px the header grows to 101px and the search narrows to 366px. A centered 216px by 48px `{components.contact}` precedes language and legal links.

## Do's and Don'ts

- Keep the ranked numbers outside the poster crop.
- Leave a clear edge around the focus outline.
- Avoid carrying the poster background onto help pages.

## Responsive Behavior

| Viewport | Header and headline | Invitation | Lower column |
|---|---|---|---|
| 1440px | 88px and 56px | 367px field beside 213px action | 1144px, four benefits across |
| 768px | 80px and 32px | 243px field beside 181px action | 704px, stacked benefits |
| 390px | 80px and 32px | 326px field above 161px action | 342px, stacked benefits |

At 390px use `{components.field-mobile}` and `{components.start-mobile}` with 16px vertical separation. Tablet and phone posters measure 112px by 157px. Closed single-line questions shrink from 84px to 72px.

## Iteration Guide

Check the line break in a two-line title, then place a long question in the narrow column. Let the question grow while keeping its icon clear of the text.

## Known Gaps

This entry covers the public membership, login and help landing pages. It excludes playback, profiles, expanded answers, validation after submission and account recovery. Title artwork and local offers vary.
