---
version: "1"
name: ChatGPT
description: The ChatGPT Learn product introduction and use-case library pair tightly spaced headings with pill actions,
  expandable examples and searchable tasks.
colors:
  primary: '#181818'
  on-primary: '#ffffff'
  canvas: '#ffffff'
  ink: '#282828'
  text-secondary: '#5d5d5d'
  line: '#0d0d0d0d'
  shadow: '#0f172a73'
  surface: '#ededed'
  nav: '#0d0d0d'
  secondary: '#0d0d0d14'
  primary-hover: '#303030'
  focus: '#0169cc'
  row-focus: '#101010'
  field: '#ffffff'
  field-border: '#0d0d0d29'
  field-focus: '#5d5d5d'
  chip-hover: '#dfdfdf'
  frame: '#f9f9f9'
  illustration: '#dbe6ff'
  primary-dark: '#f3f3f3'
  on-primary-dark: '#0d0d0d'
  canvas-dark: '#000000'
  ink-dark: '#dcdcdc'
  text-secondary-dark: '#b9b9b9'
  line-dark: '#ffffff14'
  surface-dark: '#303030'
  nav-dark: '#ffffff'
  secondary-dark: '#ffffff1f'
  primary-hover-dark: '#ededed'
  focus-dark: '#0285ff'
  row-focus-dark: '#eeeeee'
  field-dark: '#212121'
  field-border-dark: '#ffffff40'
  field-focus-dark: '#414141'
  chip-hover-dark: '#393939'
  frame-dark: '#181818'
  illustration-dark: '#16203a'
  banner: '#05080a'
  banner-label: '#101c1b'
  banner-action: '#ffffff'
typography:
  heading:
    fontFamily: OpenAI Sans
    fontSize: 88px
    fontWeight: 500
    lineHeight: 84.48px
  section:
    fontFamily: OpenAI Sans
    fontSize: 48px
    fontWeight: 500
    lineHeight: 49.92px
  lead:
    fontFamily: OpenAI Sans
    fontSize: 18px
    fontWeight: 400
    lineHeight: 32px
  body:
    fontFamily: OpenAI Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 28px
  button:
    fontFamily: OpenAI Sans
    fontSize: 16px
    fontWeight: 500
    lineHeight: 16px
  button-small:
    fontFamily: OpenAI Sans
    fontSize: 14px
    fontWeight: 500
    lineHeight: 14px
  nav:
    fontFamily: OpenAI Sans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  row:
    fontFamily: OpenAI Sans
    fontSize: 18px
    fontWeight: 500
    lineHeight: 29px
  banner:
    fontFamily: OpenAI Sans
    fontSize: 44px
    fontWeight: 500
    lineHeight: 44.88px
  banner-action:
    fontFamily: OpenAI Sans
    fontSize: 15px
    fontWeight: 500
    lineHeight: 22.5px
  heading-mobile:
    fontFamily: OpenAI Sans
    fontSize: 48px
    fontWeight: 500
    lineHeight: 46.08px
  section-mobile:
    fontFamily: OpenAI Sans
    fontSize: 30px
    fontWeight: 500
    lineHeight: 31.2px
  body-mobile:
    fontFamily: OpenAI Sans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 24px
  row-mobile:
    fontFamily: OpenAI Sans
    fontSize: 16px
    fontWeight: 500
    lineHeight: 24px
  banner-mobile:
    fontFamily: OpenAI Sans
    fontSize: 30px
    fontWeight: 500
    lineHeight: 30.6px
  search-heading:
    fontFamily: OpenAI Sans
    fontSize: 30px
    fontWeight: 400
    lineHeight: 42px
  input:
    fontFamily: OpenAI Sans
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  chip:
    fontFamily: OpenAI Sans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  card-title:
    fontFamily: OpenAI Sans
    fontSize: 16px
    fontWeight: 500
    lineHeight: 22px
  caption:
    fontFamily: OpenAI Sans
    fontSize: 14px
    fontWeight: 400
    lineHeight: 19.25px
  chip-mobile:
    fontFamily: OpenAI Sans
    fontSize: 12px
    fontWeight: 400
    lineHeight: 18px
rounded:
  square: 0px
  tab: 8px
  frame: 16px
  announcement: 999px
  pill: 9999px
spacing:
  nav: 4px
  icon: 6px
  chip: 8px
  actions: 12px
  edge: 16px
  card: 20px
  header: 24px
  intro: 28px
  section: 32px
  columns: 64px
components:
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 0px 21.28px
    height: 48px
  button-primary-hover:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary-hover}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 0px 21.28px
    height: 48px
  button-secondary:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.secondary}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 0px 21.28px
    height: 48px
  button-banner:
    textColor: '{colors.banner-label}'
    backgroundColor: '{colors.banner-action}'
    typography: '{typography.banner-action}'
    rounded: '{rounded.announcement}'
    padding: 9.6px 17.6px
    height: 44px
  nav-current:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.nav}'
    rounded: '{rounded.tab}'
    padding: 4px 10px
    height: 28px
  nav-link:
    textColor: '{colors.nav}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.nav}'
    rounded: '{rounded.tab}'
    padding: 4px 10px
    height: 28px
  feature-row:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.row}'
    rounded: '{rounded.square}'
    padding: 16px 0px
    height: 64px
  feature-row-mobile:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.row-mobile}'
    rounded: '{rounded.square}'
    padding: 16px 0px
    height: 64px
  search:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.field}'
    typography: '{typography.input}'
    rounded: '{rounded.pill}'
    padding: 0px 8px 0px 20px
    height: 48px
  suggestion:
    textColor: '{colors.text-secondary}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.chip}'
    rounded: '{rounded.pill}'
    padding: 8px 16px
    height: 36px
  suggestion-hover:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.chip-hover}'
    typography: '{typography.chip}'
    rounded: '{rounded.pill}'
    padding: 8px 16px
    height: 36px
  suggestion-mobile:
    textColor: '{colors.text-secondary}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.chip-mobile}'
    rounded: '{rounded.pill}'
    padding: 8px 10px
    height: 34px
---

## Overview

ChatGPT introduces the product with a short centered promise, a paragraph and a pair of actions. Below the introduction, the page changes pace. A reader can open one example at a time beside a large illustration. The use-case library starts with a different question, giving people a search field and a set of concrete tasks to choose from.

## Colors

The light canvas is white. Headings and expanded row labels use `{colors.ink}`, while paragraphs, search hints and resting suggestion labels use `{colors.text-secondary}`. Reserve the deeper `{colors.primary}` for the main action. Its white label gives the button more contrast than the surrounding type.

| Role | Light | Dark |
|---|---|---|
| Page | `{colors.canvas}` | `{colors.canvas-dark}` |
| Main action | `{colors.primary}` | `{colors.primary-dark}` |
| Main action label | `{colors.on-primary}` | `{colors.on-primary-dark}` |
| Selected tab and suggestions | `{colors.surface}` | `{colors.surface-dark}` |
| Keyboard ring on hero actions | `{colors.focus}` | `{colors.focus-dark}` |

Dark mode puts light gray headings on black. The search field has its own charcoal fill. Keep the announcement on `{colors.banner}` in both themes. Its white action and image-filled lettering belong to the announcement.

The secondary action uses an 8% near-black overlay on white and a 12% white overlay on black. The header line uses 5% near-black in light mode and 8% white in dark mode. The field border uses 16% near-black over white and 25% white over charcoal. The eight-digit tokens include opacity, so apply each one once.

## Typography

OpenAI Sans carries the interface. Give the main heading medium weight and close spacing. The 88px letters sit on an 84.48px line with −4.84px tracking. The phone heading preserves those proportions at 48px with −2.64px tracking. Leave the introductory paragraph at 18px on a 32px line in both layouts.

| Role | Desktop | Phone |
|---|---|---|
| Product introduction | `{typography.heading}` | `{typography.heading-mobile}` |
| Feature heading | `{typography.section}` | `{typography.section-mobile}` |
| Feature summary | `{typography.lead}` | `{typography.lead}` |
| Expandable label | `{typography.row}` | `{typography.row-mobile}` |
| Expanded explanation | `{typography.body}` | `{typography.body-mobile}` |
| Suggested task | `{typography.chip}` | `{typography.chip-mobile}` |

The library question uses regular `{typography.search-heading}` at both widths. Pair medium `{typography.card-title}` with regular `{typography.caption}` for each example. Keep the title close to the description so the pair reads as a single link.

## Layout

At 1440px, center the introduction in a 1024px column. Limit the paragraph to 672px. Allow 48px above the heading, 28px between heading and paragraph, then 32px before the actions. Center the buttons with a 12px gap. Leave 96px between the action row and the announcement.

The announcement and feature sections span 1120px. Split the first feature into two 528px columns with a 64px gap. Align the heading, summary, disclosure rules and compact action to the same left edge. The adjacent square illustration fills its column.

The desktop library reserves the left side for collections. Center the 672px search field within the remaining content area. Start the suggestions 16px below it, with 8px gaps. The opening gallery uses 360px cards separated by 20px.

## Elevation & Depth

The header, hero actions and search field sit flat. A 1px `{colors.line}` rule marks the bottom of the header. Feature rows use 1px dividers with 5% near-black in light mode and 6% white in dark mode.

The illustration frame carries the shadow. Use a horizontal offset of 0px, vertical offset of 22px, 60px blur and −46px spread with `{colors.shadow}` at its included 45% opacity. A thin border encloses the image. The negative spread keeps the shadow close to the lower edge.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.square}` | 0px | Expandable feature rows |
| `{rounded.tab}` | 8px | Header navigation links |
| `{rounded.frame}` | 16px | Announcement and illustration frame |
| `{rounded.announcement}` | 999px | White announcement action |
| `{rounded.pill}` | 9999px | Hero actions, search field and suggested tasks |

Both large radii produce fully round ends. Keep the illustration corners on the outer frame so the image meets the border cleanly.

## Components

### Header

Keep the header 64px tall. On desktop the brand target is 44px square with a 24px left inset. Center the navigation links with 4px gaps. Use `{components.nav-current}` for the current section and `{components.nav-link}` for its neighbors. Hover adds a translucent background and changes the label to ink. Keyboard focus uses a 1px automatic outline with a 1px offset.

### Hero actions

The download action uses `{components.button-primary}`. Pair it with `{components.button-secondary}` at the same height and weight. Both use a 20px icon and a 6px gap. Keep each pill as wide as its contents and padding require.

Hover changes the main fill to `{components.button-primary-hover}` over 150ms. The secondary overlay increases to 12% in light mode and 16% in dark mode. Keyboard focus adds a 2px solid `{colors.focus}` outline with a 2px offset around either pill.

### Announcement

Set the title in `{typography.banner}`, with a short white description underneath. Position `{components.button-banner}` at the opposite end. On phones use `{typography.banner-mobile}`, inset the contents by 20px and place the action below the description. Keep the text left aligned.

### Feature examples

Use `{components.feature-row}` for each 64px disclosure. Leave 24px between the label and its indicator. Hover softens the label to secondary text. Keyboard focus draws a 2px `{colors.row-focus}` outline 4px outside the row.

Opening the next example collapses the preceding explanation. On desktop the expanded copy has 40px of right padding and 24px below. On phones use 32px on the right and retain the bottom space. The first illustration has a pale blue `{colors.illustration}` background that shifts to deep blue in dark mode.

### Task search

Use `{components.search}` with a 1px `{colors.field-border}` edge. Allow 20px on the left, 8px on the right and 12px between the leading icon and input. The border stays steady on hover and changes to `{colors.field-focus}` when the input receives keyboard focus.

Use `{components.suggestion}` for short task phrases. Hover moves the label to ink and the fill to `{colors.chip-hover}`. Keyboard focus adds a 1px automatic outline with a 1px offset. Let the group wrap around the center of the field.

## Do's and Don'ts

- Start with a concise outcome. Give the paragraph room to explain what the visitor can do.
- Keep the main and secondary actions visually distinct even when they stack.
- Use a plain verb phrase for each suggested task so readers can anticipate the example.
- Avoid putting a separate shadow around each expandable row or suggestion.
- Keep the blue keyboard ring clear of neighboring controls and clipping edges.

## Responsive Behavior

| Viewport | Hero type | Navigation and feature layout |
|---|---|---|
| 1440px | 88px | Centered navigation and paired 528px columns |
| 1024px | 84px | Centered navigation and paired 427px columns |
| 1023px | 60px | Compact header and illustration below the examples |
| 768px | 60px | Stacked feature with a 576px heading area |
| 390px | 48px | Menu trigger, 326px content width and stacked actions |

The hero actions wrap according to available space. The download and introductory actions together require about 377px including the gap. They fit in a 377px column and wrap in a 376px column. Keep the 12px gap after wrapping.

At 390px, use 32px page insets and a 16px left inset for the header mark. The full navigation and header action give way to compact controls. The illustration follows the feature text and measures 326px square including its border.

The phone search field spans 326px and retains its 48px height. Use `{components.suggestion-mobile}` for 34px pills with 10px horizontal padding. The gallery keeps its horizontal sequence, showing a 267px card and part of the next across a 20px gap.

## Iteration Guide

Start with the longest heading and the widest action pair. Check the line breaks on a narrow screen, then widen the layout until the actions share a row. Keep the paragraph centered through the change. Open successive examples and check that only the active explanation occupies space. Tab through the actions and search controls in both themes, checking each outline against its local background.

## Known Gaps

This entry covers the ChatGPT Learn product introduction and use-case library. The conversation composer, message history, signed-in workspace, account settings and download flow are outside its scope. The action wrapping width depends on the labels and icons.
