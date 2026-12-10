---
version: "1"
name: ElevenLabs
description: A voice platform with light headlines, black pill buttons and textured
  spheres that place listening at the center of the page.
colors:
  primary: '#000000'
  on-primary: '#ffffff'
  canvas: '#fdfcfc'
  ink: '#000000'
  text-secondary: '#777169'
  line: '#ebe8e4'
  surface: '#f5f3f1'
  raised: '#ffffff'
  muted: '#44403b'
  hint: '#a59f97'
  focus: '#2b7fff'
typography:
  display:
    fontFamily: Waldenburg
    fontSize: 44px
    fontWeight: 300
    lineHeight: 48px
  display-mobile:
    fontFamily: Waldenburg
    fontSize: 36px
    fontWeight: 300
    lineHeight: 42px
  heading:
    fontFamily: Waldenburg
    fontSize: 32px
    fontWeight: 300
    lineHeight: 36px
  heading-mobile:
    fontFamily: Waldenburg
    fontSize: 26px
    fontWeight: 300
    lineHeight: 32px
  product-title:
    fontFamily: Waldenburg
    fontSize: 36px
    fontWeight: 300
    lineHeight: 42px
  eyebrow:
    fontFamily: Inter
    fontSize: 15px
    fontWeight: 500
    lineHeight: 22px
  body:
    fontFamily: Inter
    fontSize: 15px
    fontWeight: 400
    lineHeight: 22px
  button:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  button-small:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
  button-medium:
    fontFamily: Inter
    fontSize: 15px
    fontWeight: 400
    lineHeight: 22px
  nav:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 20px
  menu:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 500
    lineHeight: 20px
  tab:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  caption:
    fontFamily: Inter
    fontSize: 13px
    fontWeight: 400
    lineHeight: 18px
  description:
    fontFamily: Inter
    fontSize: 14px
    fontWeight: 400
    lineHeight: 21px
  script:
    fontFamily: Inter
    fontSize: 16px
    fontWeight: 400
    lineHeight: 24px
  selector:
    fontFamily: Inter
    fontSize: 15px
    fontWeight: 500
    lineHeight: 22px
  play:
    fontFamily: Inter
    fontSize: 15px
    fontWeight: 400
    lineHeight: 15px
  step:
    fontFamily: Inter
    fontSize: 18px
    fontWeight: 400
    lineHeight: 26px
rounded:
  link: 2px
  tab-mobile: 8px
  tab: 12px
  panel: 16px
  nav: 18px
  pill: 9999px
spacing:
  list: 4px
  rail: 6px
  pair: 8px
  grid: 12px
  edge: 16px
  action: 20px
  panel: 32px
components:
  button-primary:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 0px 20px
    height: 44px
  button-secondary:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.raised}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 0px 20px
    height: 44px
  button-compact:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button-small}'
    rounded: '{rounded.pill}'
    padding: 0px 14px
    height: 36px
  button-demo:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button-medium}'
    rounded: '{rounded.pill}'
    padding: 0px 16px
    height: 40px
  button-play:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.play}'
    rounded: '{rounded.pill}'
    padding: 0px 14px
    height: 36px
  button-voice:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.raised}'
    typography: '{typography.button-medium}'
    rounded: '{rounded.pill}'
    padding: 0px 16px
    height: 36px
  button-product-mobile:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.primary}'
    typography: '{typography.button-medium}'
    rounded: '{rounded.pill}'
    padding: 0px 16px 0px 14px
    height: 40px
  button-primary-hover:
    textColor: '{colors.on-primary}'
    backgroundColor: '{colors.muted}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 0px 20px
    height: 44px
  button-secondary-hover:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.canvas}'
    typography: '{typography.button}'
    rounded: '{rounded.pill}'
    padding: 0px 20px
    height: 44px
  nav-link:
    textColor: '{colors.ink}'
    typography: '{typography.nav}'
    rounded: '{rounded.nav}'
    padding: 8px 12px
    height: 36px
  menu-row:
    textColor: '{colors.ink}'
    typography: '{typography.menu}'
    rounded: '{rounded.tab-mobile}'
    padding: 12px 12px 12px 16px
    height: 44px
  tab-active:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.raised}'
    typography: '{typography.tab}'
    rounded: '{rounded.tab}'
    padding: 0px
    height: 44px
  tab-active-mobile:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.raised}'
    typography: '{typography.tab}'
    rounded: '{rounded.tab-mobile}'
    padding: 0px
    height: 44px
  feature-active:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.raised}'
    typography: '{typography.body}'
    rounded: '{rounded.pill}'
    padding: 0px
    height: 40px
  play-disc:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.raised}'
    rounded: '{rounded.pill}'
    padding: 0px
    height: 56px
  voice-row-hover:
    textColor: '{colors.ink}'
    backgroundColor: '{colors.surface}'
    typography: '{typography.body}'
    rounded: '{rounded.panel}'
    padding: 10px 12px
    height: 52px
  speech-editor:
    backgroundColor: '{colors.raised}'
    typography: '{typography.script}'
    rounded: '{rounded.panel}'
    padding: 0px
    height: 208px
  speech-editor-mobile:
    backgroundColor: '{colors.raised}'
    typography: '{typography.script}'
    rounded: '{rounded.tab}'
    padding: 0px
    height: 208px
  voice-selector:
    textColor: '{colors.ink}'
    typography: '{typography.selector}'
    rounded: '{rounded.tab}'
    padding: 0px 8px 0px 12px
    height: 36px
  demo-panel:
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.panel}'
    padding: 0px 32px
    height: 558px
  demo-panel-mobile:
    backgroundColor: '{colors.surface}'
    rounded: '{rounded.tab}'
    padding: 0px 16px
    height: 558px
---

## Overview

ElevenLabs gives each voice a visual identity. A large, grainy sphere sits at the center of a warm gray panel, with smaller spheres fading toward the edges. A white play disc makes the artwork usable. Above it, a light headline and a pair of compact actions leave room for the demonstration.

The speech page takes a different approach to the same choice. Visitors can compare voice names and categories in aligned rows, listen to a sample, then choose a voice.

## Colors

| Role | Token | Use |
|---|---|---|
| Main action | `{colors.primary}` and `{colors.on-primary}` | Black fill and white label on the main pill |
| Page | `{colors.canvas}` | Warm white behind the headline and navigation |
| Panel | `{colors.surface}` | Product demonstration, selected voice and hovered voice row |
| Raised surface | `{colors.raised}` | Secondary action, selected tab, play disc and speech editor |
| Main text | `{colors.ink}` | Headings, script and selected labels |
| Quiet controls | `{colors.muted}` | Inactive product tabs and the hovered primary fill |
| Supporting copy | `{colors.text-secondary}` | Voice categories, active sample description and product captions |
| Hints | `{colors.hint}` | Bracketed delivery cues and neighboring sample descriptions |
| Fine edges | `{colors.line}` | Editor inset edge and the fill behind a hovered product tab |
| Keyboard focus | `{colors.focus}` | Blue outline around focused actions and the voice sample |

Use the saturated orange, violet and blue of the voice artwork inside the spheres. The surrounding controls retain their neutral fills as the artwork changes.

## Typography

Waldenburg at weight 300 gives the large headings their light strokes. Inter handles descriptive copy, controls and navigation. The product page uses a small, medium-weight category label above the larger message.

| Role | Token | Detail |
|---|---|---|
| Homepage title | `{typography.display}` | 44px on 48px with −0.88px tracking |
| Phone title | `{typography.display-mobile}` | 36px on 42px with −0.72px tracking |
| Section title | `{typography.heading}` | 32px on 36px, falling to `{typography.heading-mobile}` at 26px on 32px |
| Product introduction | `{typography.product-title}` | 36px on 42px with −0.36px tracking |
| Product label | `{typography.eyebrow}` | 15px medium with 0.15px tracking |
| Introductory copy | `{typography.body}` | 15px on 22px with 0.15px tracking |
| Product tabs | `{typography.tab}` | 16px on 24px with 0.16px tracking |
| Main actions | `{typography.button}` | 16px on 24px with normal tracking |
| Card details | `{typography.description}` | 14px on 21px with 0.14px tracking |
| Sample description | `{typography.caption}` | 13px on 18px with 0.13px tracking |

Keep the short headline break deliberate. On desktop the introductory paragraph ends level with the bottom of the title, leaving the action row below it.

## Layout

At 1440px the homepage header and introduction share a centered 1178px width. The navigation occupies 64px below a separate 48px announcement strip. Leave 120px from the navigation's lower edge to the title. The title and supporting copy each occupy 563px with 52px between them. Place the action row 32px below the title and leave 36px before the product tabs.

The demonstration extends 1px beyond the content on each side. Its 1180px base uses `{spacing.panel}` horizontal padding. The tab rail above it has `{spacing.rail}` insets. Farther down, the creative tools occupy two 570px columns separated by `{spacing.grid}`. The speech editor sits inside the right card with 20px on each side.

The speech page uses two 524px columns beginning at 164px and 752px. The left column holds the introduction and categories. The right column starts with the voice selection and generation steps in `{typography.step}`, then a list with `{spacing.list}` between rows.

## Elevation & Depth

| Element | Treatment |
|---|---|
| Main action | Flat black with no shadow |
| White action and selected product tab | A 0.5px black edge at 12.5% opacity and two black shadows at 4% opacity, offset down 1px and 2px with 1px and 4px blur respectively |
| Speech editor | A 0.5px inset edge in `{colors.line}` |
| Desktop product menu | A 0.5px black edge at 12.5% opacity and three 4% black shadows. Vertical offset, blur and spread are 3px / 6px / −1.5px, 12px / 12px / −6px and 48px / 48px / −24px |

The carousel creates depth through scale and fading. The central sphere spans 256px, the nearest neighbors about 202px and the next pair about 145px. Keep the play disc sharply defined against the texture.

## Shapes

| Token | Radius | Use |
|---|---|---|
| `{rounded.link}` | 2px | Voice category link |
| `{rounded.tab-mobile}` | 8px | Phone product tabs and menu rows |
| `{rounded.tab}` | 12px | Desktop product tabs, phone panel and phone editor |
| `{rounded.panel}` | 16px | Desktop panel, speech editor and voice rows |
| `{rounded.nav}` | 18px | Desktop navigation label background |
| `{rounded.pill}` | 9999px | Fully rounded actions, feature tabs and circular playback controls |

## Components

### Action pairs

Pair `{components.button-primary}` with `{components.button-secondary}` using `{spacing.pair}` between them. Both are 44px tall with `{spacing.action}` horizontal padding. The navigation uses the smaller 36px `{components.button-compact}`. The 40px `{components.button-demo}` sits alongside the feature choices on wide screens.

Hover changes the black fill to `{components.button-primary-hover}` and the white fill to `{components.button-secondary-hover}` over 150ms. The labels stay fixed. Keyboard focus draws a solid 1px `{colors.focus}` outline with a 2px offset around both hero actions, the account actions and the circular voice target.

### Navigation

The desktop `{components.nav-link}` has 8px vertical and 12px horizontal padding. Hovering the product trigger adds a 5% tint of warm charcoal and opens a white menu 940px wide, aligned with the left edge of the trigger.

At 390px the menu opens below the header in a 382px white panel inset 4px from the screen edges. Each `{components.menu-row}` is 44px high. The close control occupies the same 36px square as the menu trigger. Two 40px account actions sit along the bottom.

### Product and feature selection

Divide the top rail into equal tracks. The selected background in `{components.tab-active}` is a white 44px plate behind the centered label. A small textured dot precedes each desktop label. Inactive labels use `{colors.muted}`. Hovering an inactive tab changes its text to black and reveals a 40px-high `{colors.line}` inset, leaving the selected plate in place.

Inside `{components.demo-panel}`, the feature choices use pills. The selected background in `{components.feature-active}` is 40px high. On desktop the choices sit below the sample description. On phones they move above the spheres in a horizontal strip.

### Listening and choosing

Center the 56px `{components.play-disc}` over the largest sphere. Place the category link above a short description in a 204px column. Previous and next controls flank this text in 40px circles.

On the speech page each desktop voice row measures 516 × 52px. Use a 28px circular sample control, an 8px gap and a name. Align the category at the far right. Hovering another row applies `{components.voice-row-hover}` and replaces its category with `{components.button-voice}`. The first row keeps its highlight. The list stays in place during the swap.

### Speech editor

The homepage `{components.speech-editor}` is 530px wide and 208px tall. The script uses `{typography.script}` with 16px above it and 20px on either side. Bracketed delivery cues appear in a lighter gray within the same line. A 48px toolbar holds the language and `{components.voice-selector}` controls on the left and the black `{components.button-play}` on the right. The selectors use weight 500 and a 22px line height. Play uses weight 400 and a 15px line height.

## Do's and Don'ts

- Keep the white play disc centered as the voice artwork scales. Avoid shrinking the disc with the sphere.
- Give selected tabs a white surface and hovered tabs a smaller gray inset. Keep the selected state visible during exploration.
- Use black for the main decision and white for its companion. Leave bright color to the voice artwork and keyboard focus.
- Keep category text and the voice action in the same space so a hover never shifts the name.

## Responsive Behavior

| Width | Navigation and introduction | Demonstration |
|---|---|---|
| 1440px | Full navigation and paired columns | Long product labels and feature pills below the carousel |
| 1024px | Full navigation, 40px margins and two 446px columns | Full product labels and lower feature strip |
| 1023px | Menu trigger and stacked introduction with the 44px title | Feature strip still below the carousel |
| 848px | Stacked introduction | Feature strip below the carousel |
| 847px | Stacked introduction | Feature strip above the carousel |
| 768px | 40px margins and stacked copy | Feature strip above the carousel |
| 640px | 44px title, 32px section headings and 40px margins | Full labels and 12px tab corners |
| 639px | 36px title, 26px section headings and 20px margins | Short labels and 8px tab corners |
| 390px | 350px content width and 80px above the title | 352px panel and a 200px central sphere |

The phone homepage keeps both 44px actions on one line below the paragraph. The `{components.demo-panel-mobile}` uses `{spacing.edge}` horizontal padding. The top rail uses `{components.tab-active-mobile}` and drops the colored dots. The creative cards stack at 332px wide with 8px gaps. The `{components.speech-editor-mobile}` narrows to 300px while retaining its height.

The speech page takes its own approach at 390px. The title uses `{typography.heading-mobile}`. The introductory actions wrap onto separate lines at 40px high, with `{components.button-product-mobile}` allowing slightly less space before its icon. A compact category selector replaces the left column. The list shows five rows above text entry, language and paging controls.

## Iteration Guide

Start with the title, supporting paragraph and action pair. Check the reading order after stacking. Then size the panel around the centered sample and place the two rows of choices independently. Try a long category beside a short voice name and check that the hover action fits without moving the sample control. Tab through the action pair to check that the outline clears the pill edges.

## Known Gaps

This entry covers the light public homepage and speech selection page. A separate dark palette, signed-in workspace, audio generation and playback progress states are outside its scope.
