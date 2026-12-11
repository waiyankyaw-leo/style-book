---
version: "1"
name: Wikipedia
description: Wikipedia’s language portal arranges short links around a central illustration.
colors:
  primary: '#f8f9fa'
  on-primary: '#3366cc'
  canvas: '#ffffff'
  ink: '#202122'
  text-secondary: '#54595d'
  line: '#a2a9b1'
  surface: '#f8f9fa'
  primary-hover: '#ffffff'
  link: '#3366cc'
  link-hover: '#3056a9'
  selection: '#eaecf0'
  submit: '#3366cc'
  title: '#101418'
  figure-line: '#c8ccd1'
  feature: '#f5fffa'
  feature-bar: '#cef2e0'
  news: '#f5faff'
  news-bar: '#cedff2'
  primary-dark: '#202122'
  on-primary-dark: '#88a3e8'
  canvas-dark: '#101418'
  ink-dark: '#eaecf0'
  text-secondary-dark: '#a2a9b1'
  line-dark: '#72777d'
  surface-dark: '#202122'
  primary-hover-dark: '#101418'
  link-dark: '#88a3e8'
  link-hover-dark: '#a6bbf5'
  selection-dark: '#27292d'
  title-dark: '#f8f9fa'
  figure-line-dark: '#54595d'
typography:
  heading:
    fontFamily: Linux Libertine
    fontSize: 32px
    fontWeight: 700
    lineHeight: 33px
  subtitle:
    fontFamily: Linux Libertine
    fontSize: 15px
    fontWeight: 400
    lineHeight: 33px
  language:
    fontFamily: -apple-system
    fontSize: 16px
    fontWeight: 700
    lineHeight: 24px
  count:
    fontFamily: -apple-system
    fontSize: 13px
    fontWeight: 400
    lineHeight: 20.8px
  body:
    fontFamily: sans-serif
    fontSize: 16px
    fontWeight: 400
    lineHeight: 26px
  nav:
    fontFamily: sans-serif
    fontSize: 14px
    fontWeight: 400
  button:
    fontFamily: -apple-system
    fontSize: 14px
    fontWeight: 700
    lineHeight: 14px
  query:
    fontFamily: -apple-system
    fontSize: 16px
    fontWeight: 400
    lineHeight: 25.6px
  article:
    fontFamily: Linux Libertine
    fontSize: 28.8px
    fontWeight: 400
    lineHeight: 39.6px
  section:
    fontFamily: Linux Libertine
    fontSize: 24px
    fontWeight: 400
    lineHeight: 33px
  feature:
    fontFamily: sans-serif
    fontSize: 19.2px
    fontWeight: 700
    lineHeight: 26.4px
  mobile-title:
    fontFamily: Linux Libertine
    fontSize: 27.2px
    fontWeight: 400
    lineHeight: 37.4px
  mobile-body:
    fontFamily: -apple-system
    fontSize: 16px
    fontWeight: 400
    lineHeight: 26.4px
  project:
    fontFamily: -apple-system
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
  legal:
    fontFamily: sans-serif
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16.8px
rounded:
  small: 2px
  square: 0px
spacing:
  nav: 4px
  vertical: 8px
  button: 12px
  project: 13px
  column: 16px
  gutter: 24px
  edge: 44px
  reserve: 64px
components:
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.small}'
    padding: 6px 12px
    height: 36px
  button-primary-hover:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-hover}'
    typography: '{typography.button}'
    rounded: '{rounded.small}'
    padding: 6px 12px
    height: 36px
  nav-link:
    textColor: '{colors.link}'
    typography: '{typography.nav}'
    rounded: '{rounded.small}'
    padding: 0px 4px
    height: 16px
  nav-link-hover:
    textColor: '{colors.link-hover}'
    typography: '{typography.nav}'
    rounded: '{rounded.small}'
    padding: 0px 4px
    height: 16px
  language:
    textColor: '{colors.link}'
    typography: '{typography.language}'
    rounded: '{rounded.small}'
    padding: 0px
    height: 46px
    width: 156px
  language-hover:
    textColor: '{colors.link}'
    backgroundColor: '{colors.selection}'
    typography: '{typography.language}'
    rounded: '{rounded.small}'
    padding: 0px
    height: 46px
    width: 156px
  search:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.query}'
    padding: 8px 64px 8px 12px
    height: 44px
  submit:
    backgroundColor: '{colors.submit}'
    padding: 8px 16px
    height: 44px
    width: 56px
  contents:
    textColor: '{colors.link}'
    typography: '{typography.nav}'
    rounded: '{rounded.small}'
    padding: 0px
    height: 28px
  figure:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.body}'
    rounded: '{rounded.square}'
    padding: 0px
  project:
    textColor: '{colors.link}'
    typography: '{typography.project}'
    rounded: '{rounded.square}'
    padding: 13px
  feature:
    textColor: '{colors.title}'
    backgroundColor: '{colors.feature-bar}'
    typography: '{typography.feature}'
    rounded: '{rounded.square}'
    padding: 3.84px 7.68px
  news:
    textColor: '{colors.title}'
    backgroundColor: '{colors.news-bar}'
    typography: '{typography.feature}'
    rounded: '{rounded.square}'
    padding: 3.84px 7.68px
---

## Overview

The portal lets a reader choose a language or search directly. The English article view adds a contents column, reading tools and figures. The Main Page gives several stories equal entry points using paired editorial columns.

## Colors

Use `{colors.link}` for destinations, `{colors.ink}` for reading and `{colors.text-secondary}` for counts. The portal follows the system preference. On `{colors.canvas-dark}`, links use `{colors.link-dark}` and counts use `{colors.text-secondary-dark}`. Selecting Dark in article appearance changes the reading surface and figure background separately.

On the light Main Page the first column uses `{colors.feature}` under `{colors.feature-bar}`. The adjacent column uses `{colors.news}` under `{colors.news-bar}`. Keep these colors local to the editorial groups.

## Typography

Linux Libertine leads both the portal and article. Set the article title at regular weight. A system sans serif handles body text, language links, tools and captions. Use the count line to separate edition size from the language name.

| Token | Size | Use |
|---|---|---|
| `{typography.heading}` | 32px | Portal title |
| `{typography.subtitle}` | 15px | Portal subtitle |
| `{typography.language}` | 16px | Language name |
| `{typography.count}` | 13px | Article count |
| `{typography.body}` | 16px | Article text |
| `{typography.nav}` | 14px | Account navigation |
| `{typography.button}` | 14px | Language selector |
| `{typography.query}` | 16px | Portal search |
| `{typography.article}` | 28.8px | Article name |
| `{typography.section}` | 24px | Article heading |
| `{typography.feature}` | 19.2px | Main Page section |
| `{typography.mobile-title}` | 27.2px | Mobile article title |
| `{typography.mobile-body}` | 16px | Mobile article copy |
| `{typography.project}` | 14px | Project name |
| `{typography.legal}` | 12px | Article footer |

## Layout

At 1440px the portal places ten links around a 200px by 183px illustration in a 546px wide navigation area. A 450px search group follows. The language selector sits 31px below it. The footer begins at y = 620 and places a 350px support column beside a 919px project directory.

In an English article the 66px header includes a 474px by 32px search form. Use 44px outer margins. The article starts at x = 264 with a 912px measure between side columns. A 260px figure floats against its right edge. The footer returns to the full 1352px width with a 1px top rule and 12px text.

## Elevation & Depth

Use thin rules to separate the title, page tabs, figures and footer. A focused search field pairs the border with a 1px inset in the same color. Keep the reading surface flat.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.small}` | 2px | Links and buttons |
| `{rounded.square}` | 0px | Figures |

The appearance panel uses 18px radio controls with a 50% radius. The selected control increases its border from 1px to 6px.

## Components

### Language portal

Center `{components.language}` above its count in a 156px by 46px link. Hover fills the pair with `{colors.selection}` and underlines the name. Focus draws a 1px outline with a 1px offset. The 300px wide `{components.button-primary}` changes to the canvas color on hover. Focus strengthens the edge with a blue inset. Allow 100ms for its transition.

Join `{components.search}` to `{components.submit}` with square inner corners and 2px outer corners. Leave 64px to the right of the query for the language code. The blue submit fill darkens on hover and deepens again when pressed. Keep the icon centered in the 56px end cap.

### Article tools

The account `{components.nav-link}` has 4px horizontal padding. Hover underlines the text and changes its color to `{colors.link-hover}`. Keyboard focus adds a 2px blue outline with a 1px offset. Stack `{components.contents}` links on 28px rows. Put each caption inside `{components.figure}` and retain the 1px `{colors.figure-line}` border when switching themes.

### Main Page and footer

The first two Main Page columns measure 520px and 608px at 1440px with a 4px gap. Give the colored headings 3.84px vertical and 7.68px horizontal padding. Portal footer links use `{components.project}` with 13px padding and a leading illustration.

## Do's and Don'ts

- Keep counts smaller and quieter than their language links.
- Keep the linked name underlined on hover even when the background changes.
- Avoid stretching article text across the side columns.

## Responsive Behavior

| Viewport | Portal | Project directory |
|---|---|---|
| 1440px | 546px language group above search | 919px beside support |
| 768px | Same group and 450px search | 742px below support |
| 390px | 57px illustration beside the title, search first | 377px wide below support |

At 390px a narrowed desktop article keeps its 66px header and a 342px reading column. The separate 393px mobile view uses a 55px header with 44px controls, 16px page insets and 26.4px body leading.

## Iteration Guide

Use a long language name and a count that wraps. Then narrow an article with a figure and check that the caption stays inside its border.

## Known Gaps

The article and Main Page measurements cover English reading views. Main Page color groups were checked in light mode. Editing, account tools, other writing directions and search suggestions are outside this entry.
