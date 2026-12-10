---
version: "1"
name: Claude
description: Claude is an AI assistant for writing, research and coding. Its public pages pair warm neutrals and serif headlines with
  a terracotta prompt button.
colors:
  primary: '#141413'
  primary-dark: '#faf9f5'
  on-primary: '#faf9f5'
  on-primary-dark: '#141413'
  canvas: '#faf9f5'
  canvas-dark: '#141413'
  ink: '#141413'
  ink-dark: '#faf9f5'
  text-secondary: '#5e5d59'
  text-secondary-dark: '#87867f'
  line: '#d1cfc5'
  line-dark: '#3d3d3a'
  surface: '#ffffff'
  surface-dark: '#262624'
  navigation: '#30302e'
  navigation-dark: '#b0aea5'
  notice: '#faf9f5'
  notice-dark: '#1a1918'
  notice-line: '#e8e6dc'
  notice-line-dark: '#30302e'
  secondary-label: '#5e5d59'
  secondary-label-dark: '#faf9f5'
  download: '#e8e6dc'
  download-dark: '#30302e'
  download-label: '#4d4c48'
  download-label-dark: '#faf9f5'
  send: '#c6613f'
  on-send: '#ffffff'
  focus: '#c46849'
  footer-field: '#262624'
  footer-ink: '#faf9f5'
  footer-line: '#3d3d3a'
  footer-hint: '#87867f'
typography:
  heading:
    fontFamily: anthropicSerif
    fontSize: 72px
    fontWeight: 500
    lineHeight: 79.2px
  heading-tablet:
    fontFamily: anthropicSerif
    fontSize: 54px
    fontWeight: 500
    lineHeight: 59.4px
  heading-mobile:
    fontFamily: anthropicSerif
    fontSize: 35.1012px
    fontWeight: 500
    lineHeight: 38.6113px
  section:
    fontFamily: anthropicSerif
    fontSize: 52px
    fontWeight: 500
    lineHeight: 62.4px
  section-mobile:
    fontFamily: anthropicSerif
    fontSize: 35.125px
    fontWeight: 500
    lineHeight: 42.15px
  lead:
    fontFamily: anthropicSans
    fontSize: 20px
    fontWeight: 400
    lineHeight: 32px
  lead-tablet:
    fontFamily: anthropicSans
    fontSize: 19.4px
    fontWeight: 400
    lineHeight: 31.04px
  lead-mobile:
    fontFamily: anthropicSans
    fontSize: 19.0625px
    fontWeight: 400
    lineHeight: 30.5px
  body:
    fontFamily: anthropicSans
    fontSize: 17px
    fontWeight: 400
    lineHeight: 27.2px
  button:
    fontFamily: anthropicSans
    fontSize: 15px
    fontWeight: 500
    lineHeight: 15px
  nav:
    fontFamily: anthropicSans
    fontSize: 15px
    fontWeight: 400
    lineHeight: 24px
  prompt:
    fontFamily: anthropicSans
    fontSize: 15px
    fontWeight: 400
    lineHeight: 21px
  footer-prompt:
    fontFamily: anthropicSans
    fontSize: 12px
    fontWeight: 400
    lineHeight: 16.8px
  compact:
    fontFamily: anthropicSans
    fontSize: 12px
    fontWeight: 500
    lineHeight: 12px
  caption:
    fontFamily: anthropicSans
    fontSize: 12px
    fontWeight: 400
    lineHeight: 19.2px
  notice:
    fontFamily: anthropicSerif
    fontSize: 19px
    fontWeight: 500
    lineHeight: 22.8px
rounded:
  square: 0px
  compact: 6px
  control: 8px
  field: 12px
  panel: 16px
spacing:
  icon: 4px
  inline: 8px
  actions: 12px
  panel: 16px
  edge: 24px
  stack: 32px
  hero: 48px
components:
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 8px 16px
    height: 36px
  button-hero:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 8px 12px
    height: 36px
  button-secondary:
    textColor: '{colors.secondary-label}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 8px 16px
    height: 36px
  button-download:
    textColor: '{colors.download-label}'
    backgroundColor: '{colors.download}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 8px 16px 8px 12px
    height: 36px
  button-send:
    textColor: '{colors.on-send}'
    backgroundColor: '{colors.send}'
    typography: '{typography.button}'
    rounded: '{rounded.control}'
    padding: 8px 12px 8px 16px
    height: 36px
  button-compact:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.compact}'
    rounded: '{rounded.compact}'
    padding: 4px 12px
    height: 28px
  prompt:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.prompt}'
    rounded: '{rounded.panel}'
    padding: 8px 8px 8px 24px
    height: 54px
  prompt-mobile:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.prompt}'
    rounded: '{rounded.panel}'
    padding: 12px 16px
    height: 110px
  footer-prompt:
    textColor: '{colors.footer-ink}'
    backgroundColor: '{colors.footer-field}'
    typography: '{typography.footer-prompt}'
    rounded: '{rounded.field}'
    padding: 8px 8px 8px 12px
    height: 46px
  footer-send:
    textColor: '{colors.on-send}'
    backgroundColor: '{colors.send}'
    typography: '{typography.compact}'
    rounded: '{rounded.control}'
    padding: 4px
    height: 28px
  notice:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.notice}'
    typography: '{typography.notice}'
    rounded: '{rounded.panel}'
    padding: 16px
---

## Overview

Claude opens with a short, centered invitation. Small task labels sit around the perimeter, leaving the middle clear for a serif headline, a sentence of explanation and a row of actions. Farther down, the visitor can write a request directly into the page. A smaller field in the footer keeps that option available after the product examples.

## Colors

Use `{colors.canvas}` as the uninterrupted background behind the navigation and hero. The primary button exchanges the page’s ink and paper colors. Supporting copy and the prompt hint share `{colors.text-secondary}`. The download action sits between the filled and outlined buttons in contrast.

In dark mode, switch the main field from white to charcoal and the page from cream to nearly black. Keep the footer field charcoal in either theme. Reserve `{colors.send}` for the prompt action and `{colors.focus}` for the slightly lighter outline around the active control.

## Typography

Set the opening line in the medium serif at 72px with 79.2px leading. Section titles step down to 52px with 62.4px leading. Pair the hero with a 20px sans serif introduction on a 32px line. Later explanations use 17px on 27.2px lines.

Keep 15px controls distinct through weight and leading. Navigation uses regular text on 24px lines, the prompt uses regular text on 21px lines and buttons use medium text on 15px lines. The compact footer field uses 12px text with 16.8px leading.

## Layout

At 1440px, inset the main navigation by 64px on each side and give its first row 84px of height. Center the lead in a 550px column. Use a 12px gap between actions. A subsequent section pairs its title with a 600px paragraph and a horizontal band of task examples.

Center the main prompt in a 560px row. Align the compact footer form to the left edge of the navigation grid. Its desktop width is 280px. Let the surrounding footer columns use the remaining space.

## Elevation & Depth

Keep the hero flat. Draw the outlined header action with a 1px outer ring. Hover adds a canvas-colored inner spread and moves the outer edge to 2px. The floating news panel uses a 1px edge and a black shadow with 12px vertical offset, 24px blur and 15% opacity. Dark mode reduces these to 4px, 16px and 10%.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.square}` | 0px | Navigation triggers and the inner text area |
| `{rounded.compact}` | 6px | Small announcement action |
| `{rounded.control}` | 8px | Header, download and send buttons |
| `{rounded.field}` | 12px | Footer prompt |
| `{rounded.panel}` | 16px | Main prompt and floating news panel |

## Components

| Component | Edge color |
|---|---|
| `{components.button-secondary}` | `{colors.line}` |
| `{components.button-download}` | `{colors.line}` |
| `{components.prompt}` | `{colors.line}` |
| `{components.prompt-mobile}` | `{colors.line}` |
| `{components.footer-prompt}` | `{colors.footer-line}` |
| `{components.notice}` | `{colors.notice-line}` |

- **Navigation.** Pair regular labels with small indicators and a 4px gap. Hover brings the label up to full ink. Keyboard focus adds a 2px terracotta outline with 2px offset.
- **Start action.** Keep the header button 36px high with 16px side padding. The hero version trims the sides to 12px. On header hover extend the fill by 2px without moving its neighbors. Give both header actions a 2px focus outline at a 4px offset.
- **Main prompt.** Place a transparent text area and a labeled send action inside a shared 1px border. At desktop size the 54px shell has a 24px leading inset, 8px on the other sides and an 8px gap. The text area and button each occupy 36px vertically. Give the button an 18px icon and an 8px gap from its label.
- **Editing.** Focus changes the shell border to terracotta and adds a matching 1px outline. Hold that treatment while typing. Hovering the send button extends its own fill by 2px. Keep the draft in the foreground color and the hint quieter.
- **Footer.** Use a 46px shell with an 8px gap and a 28px square send control. Keep the input borderless so the entire shell carries the focus cue.
- **News panel.** On desktop, anchor a 384px panel 24px from the bottom and right. Use 16px padding, a small serif title and a 28px action.

## Do's and Don'ts

- Do keep the opening sentence short enough to leave space around the headline.
- Do group the prompt and its action within a single perimeter.
- Don't use the send color for every entry point.
- Don't reverse the compact footer field when the page switches to light mode.

## Responsive Behavior

At 768px the first navigation row is 72px high. The headline scales to 54px on 59.4px lines and the lead to 19.4px on 31.04px lines. At 390px the headline is about 35.1px on 38.6px lines. The lead spans 342px and wraps to three lines. The start and mobile download actions fit side by side.

At 390px the main prompt becomes a 342px by 110px stack. Use 12px vertical and 16px horizontal padding. Give the field and button 308px each in width and separate them by 12px. The footer prompt stays in one row at 322px wide. The news panel leaves 16px around its outer edges.

## Iteration Guide

Start with a short task and its desired result. Check the center column before adding peripheral examples. Try a longer request in the stacked field, then move focus between the field and its action. Check the footer independently in both themes so its hint remains visible.

## Known Gaps

White on the terracotta send action falls below the usual contrast target for small text. Check the foreground and fill together before adapting this pair.

These patterns cover the public product introduction and editable prompts. Submission, sign-in handoff, generated replies, attachments and the private conversation layout are outside this entry.
