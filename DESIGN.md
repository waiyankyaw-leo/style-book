---
name: Style Book
description: Real design systems, cut from live websites, sold over a sewing-pattern counter.
colors:
  notch-red: "#b3291f"
  notch-red-deep: "#8f2119"
  grainline-blue: "#2f5d8a"
  tape-yellow: "#f2d35b"
  kraft-counter: "#c9a877"
  envelope-stock: "#efe4cb"
  pattern-tissue: "#f6ecd6"
  print-ink: "#1d1a16"
  print-ink-soft: "#40392f"
  print-ink-lift: "#3a332b"
  placeholder-ink: "#6b6153"
  cutting-white: "#ffffff"
typography:
  display:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "clamp(40px, 4.7vw, 66px)"
    fontWeight: 800
    lineHeight: 1.02
    letterSpacing: "-0.02em"
  headline:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "clamp(28px, 2.6vw, 36px)"
    fontWeight: 800
    lineHeight: 1.1
    letterSpacing: "-0.01em"
  envelope-name:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "clamp(28px, 3vw, 40px)"
    fontWeight: 800
    lineHeight: 1.05
    letterSpacing: "-0.005em"
  title:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "21px"
    fontWeight: 800
    lineHeight: 1.2
  wordmark:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "21px"
    fontWeight: 800
    lineHeight: 1
    letterSpacing: "0.16em"
  body:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "16px"
    fontWeight: 400
    lineHeight: 1.55
  offer:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "19px"
    fontWeight: 400
    lineHeight: 1.55
  control:
    fontFamily: "Archivo, system-ui, sans-serif"
    fontSize: "17px"
    fontWeight: 700
    lineHeight: 1.2
  band:
    fontFamily: "Courier Prime, ui-monospace, Consolas, monospace"
    fontSize: "13.5px"
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: "0.04em"
  label:
    fontFamily: "Courier Prime, ui-monospace, Consolas, monospace"
    fontSize: "14px"
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: "0.06em"
  data:
    fontFamily: "Courier Prime, ui-monospace, Consolas, monospace"
    fontSize: "14.5px"
    fontWeight: 400
    lineHeight: 1.75
rounded:
  none: "0px"
  step-badge: "50%"
spacing:
  gutter: "48px"
  gutter-mobile: "16px"
  section: "96px"
  section-mobile: "72px"
  hero-gap: "56px"
  record-gap: "48px"
  rack-gap: "24px"
  envelope-pad: "20px 24px 24px"
  tissue-pad: "26px 30px 30px"
components:
  button-primary:
    backgroundColor: "{colors.notch-red}"
    textColor: "{colors.cutting-white}"
    typography: "{typography.control}"
    rounded: "{rounded.none}"
    padding: "14px 20px"
  button-primary-hover:
    backgroundColor: "{colors.notch-red-deep}"
  button-ink:
    backgroundColor: "{colors.print-ink}"
    textColor: "{colors.cutting-white}"
    typography: "{typography.control}"
    rounded: "{rounded.none}"
    padding: "14px 20px"
  button-ink-hover:
    backgroundColor: "{colors.print-ink-lift}"
  button-ghost:
    backgroundColor: "transparent"
    textColor: "{colors.print-ink}"
    typography: "{typography.control}"
    rounded: "{rounded.none}"
    padding: "14px 20px"
  button-ghost-hover:
    backgroundColor: "{colors.tape-yellow}"
  envelope:
    backgroundColor: "{colors.envelope-stock}"
    textColor: "{colors.print-ink}"
    rounded: "{rounded.none}"
    padding: "{spacing.envelope-pad}"
  tissue-sheet:
    backgroundColor: "{colors.pattern-tissue}"
    textColor: "{colors.print-ink}"
    rounded: "{rounded.none}"
    padding: "{spacing.tissue-pad}"
  masthead:
    backgroundColor: "{colors.tape-yellow}"
    textColor: "{colors.print-ink}"
    height: "62px"
  wordmark:
    backgroundColor: "{colors.print-ink}"
    textColor: "{colors.tape-yellow}"
    typography: "{typography.wordmark}"
    padding: "9px 14px"
  tab:
    backgroundColor: "{colors.envelope-stock}"
    textColor: "{colors.print-ink}"
    padding: "13px 18px"
  tab-selected:
    backgroundColor: "{colors.print-ink}"
    textColor: "{colors.tape-yellow}"
  command-well:
    backgroundColor: "{colors.cutting-white}"
    textColor: "{colors.print-ink}"
    typography: "{typography.data}"
    padding: "12px 14px"
  search-field:
    backgroundColor: "{colors.pattern-tissue}"
    textColor: "{colors.print-ink}"
    padding: "6px 14px"
---

# Design System: Style Book

## Overview

**Creative North Star: "The Pattern Counter"**

Style Book is a fabric-store pattern counter. Every measured brand is a sewing pattern: an envelope on the rack, banded with its pattern number, the date it was collected and how many colours it holds, its colours cut as pinked fabric swatches, and its DESIGN.md unfolded as tissue pieces on a faint blue grid. A visitor browses the rack, opens one envelope, holds a test strip of the brand's button and type up to the light, and cuts the pattern by copying one real command.

The whole world is printed matter on paper stock. Kraft counter underneath, cream envelope stock and paler pattern tissue on top, everything drawn with one 2px print-ink outline and no cast shadow. Depth is state, not lighting: the envelope you point at lifts toward you and its outline thickens. A tape measure runs along the top of every page and holds the numbered navigation. Two faces do all the talking: Archivo Heavy for names and headlines, Courier Prime for anything printed as pattern data.

The frame stays out of the brands' way. Style Book's own colours sit in warm paper and ink so a brand's palette, shown as swatches and chips, reads as the fabric on the counter, not as decoration of the counter.

**Key Characteristics:**
- One construction rule: flat paper fill, 2px print-ink outline, square corners, no cast shadow.
- Three paper layers (kraft counter, envelope stock, pattern tissue) carry all hierarchy.
- Notch red is the one action colour and the pattern mark; grainline blue is for guides and focus.
- Archivo 800 for names, Courier Prime for printed data, uppercase only where the paper is printed.
- Every value on screen is real: measured brand colours, real commands, real counts.
- Light only; there is no dark mode.

## Colors

Warm paper and print ink, with three pattern-maker's marks: a red notch, a blue grainline and a yellow tape.

### Primary
- **Notch Red** (notch-red): the single action colour. Fills the primary button ("Browse patterns"), marks the pattern number in each envelope band, numbers the steps, colours list markers, the search label and the FAQ disclosure triangle, and draws the dotted centre fold on the tissue sheet. Its hover is **Deep Notch** (notch-red-deep).

### Secondary
- **Grainline Blue** (grainline-blue): guides, never actions. The grainline arrow under the tissue sheet, the 3px focus ring on every interactive element, the focused search underline, and (at 11% alpha) the tissue sheet's 24px grid.

### Tertiary
- **Tape Yellow** (tape-yellow): the tape-measure masthead, the wordmark's lettering, the selected tab's lettering, the ghost button's hover fill and text selection. It belongs to the ruler; it never fills a content surface.

### Neutral
- **Kraft Counter** (kraft-counter): the page ground, overlaid with a 5px dot weave of rgba(60,40,10,.09).
- **Envelope Stock** (envelope-stock): pattern envelopes, unselected tabs and segmented buttons.
- **Pattern Tissue** (pattern-tissue): tissue sheets, the instruction sheet (steps), the apply sheet, viewer chrome, FAQ rows and the search field. Pattern pieces sit on it at envelope stock with 90% opacity.
- **Print Ink** (print-ink): all text, every outline, the ink button, the wordmark block and the selected tab.
- **Soft Ink** (print-ink-soft): secondary text (meta lines, help, step copy, colour names under chips) and nav numerals.
- **Lifted Ink** (print-ink-lift): the ink button's hover only.
- **Placeholder Ink** (placeholder-ink): search placeholder text only.
- **Cutting White** (cutting-white): command wells, the preview frame, the rendered DESIGN.md and text on red or ink buttons. White means "this is the thing you copy or the brand's own page".

### Named Rules
**The One Notch Rule.** Notch red marks the one action per view and the pattern's printed marks. It never fills a surface larger than a button, and no second action colour exists.

**The Paper Stack Rule.** Hierarchy is which paper something is printed on (counter, envelope, tissue, white for copyable text), never a tint, gradient or translucent glass.

**The Brand Fabric Rule.** Brand colours appear only as swatches, chips and the test strip, always outlined in print ink. Style Book never borrows a brand colour for its own frame.

## Typography

**Display Font:** Archivo (with system-ui, sans-serif), self-hosted at 400, 600 and 800
**Body Font:** Archivo
**Label/Mono Font:** Courier Prime (with ui-monospace, Consolas, monospace), self-hosted at 400 and 700

**Character:** a heavy grotesque printed on a pattern envelope, set against a typewriter face that reads like the sizing table on the back. The contrast between them is the whole type system.

### Hierarchy
- **Display** (800, clamp(40px, 4.7vw, 66px), 1.02, -0.02em, balanced wrap): the one page headline; the home headline and each brand page's "<Brand> DESIGN.md".
- **Headline** (800, clamp(28px, 2.6vw, 36px), 1.1): section headings, 96px above (72px on phones).
- **Envelope Name** (800, clamp(28px, 3vw, 40px), 1.05, uppercase): the brand name printed on an envelope; 30px on the brand page.
- **Title** (800, 21px): step headings; FAQ questions run at 17px, tissue piece headings at 20px uppercase.
- **Body** (400, 16px, 1.55): running text; the hero offer at 19px held to 32ch, lead paragraphs at 18px, line length 62 to 78ch.
- **Control** (700, 15 to 17px): buttons, nav links, tabs and links that act.
- **Band** (Courier Prime 700, 13.5px, 0.04em, uppercase): the envelope band; 12px under 900px.
- **Label** (Courier Prime 700, 13 to 14px, 0.06 to 0.08em, uppercase): printed captions on a sheet (the tissue sheet caption, test strip caption, the grainline, the search label).
- **Data** (Courier Prime 400, 12.5 to 16px): measured values, colour hex codes, commands, the search input, piece rows at 14.5px/1.75.

### Named Rules
**The Printed Data Rule.** Anything that is a value, a code, a command or a printed mark is set in Courier Prime; anything that is a name or a sentence is Archivo. Never swap them.

**The Plain Label Rule.** Labels say what the thing is in everyday words ("Search", "View design", "Copy file", "How to use"). The pattern metaphor lives in the materials, not in vocabulary the visitor has to decode.

## Layout

A centred column of 1344px max with 48px gutters (16px on phones). The home page opens with a two-column hero (1fr : 1.2fr, 56px gap): headline, offer and the Style Book envelope on the left, the tissue sheet of DESIGN.md pieces on the right, its grainline pinned to the bottom. Below sit the rack (an auto-fill grid of envelopes, min 300px, 24px gap), then the three-step instruction sheet. Brand pages use a crumb, a lead block (max 78ch), then a record row (1fr : 1.15fr, 48px gap) of envelope and colour tissue, then full-width apply sheet, viewer and FAQ.

Section rhythm is 96px between sections (72px on phones), 22px from a heading to its content, and 110px before the footer. The tape masthead is sticky, 62px tall (92px when it wraps on phones), and anchors offset by it plus 22px.

Responsive steps: at 1200px the band drops its "Collected" word; at 1100px the tissue pieces stack to one column and lose the centre fold; at 960px hero and record stack and the steps sheet turns its dashed column dividers into row dividers; at 900px the band drops to 12px; at 600px gutters shrink to 16px, nav numerals hide, the masthead wraps, swatches shrink to 46 x 56px and command rows stack; at 420px nav and wordmark shrink.

## Elevation & Depth

Flat. No surface casts a shadow. Depth is conveyed by the paper stack (counter, envelope, tissue, white) and by state: a hovered or focused envelope rises 8px and its outline thickens with a 1px inset ink ring, over 0.45s on the expo-out curve. The tissue sheet arrives by unfolding top to bottom (a 1s clip-path reveal); brand pages cross-fade through a view transition that carries the envelope by its pattern number.

### Shadow Vocabulary
- **Outline thicken** (`box-shadow: inset 0 0 0 1px #1d1a16`): the only box-shadow in the system; doubles an envelope's outline on hover and focus. It is an outline, not a shadow.

### Named Rules
**The Outline, Not Shadow Rule.** Every object is a printed outline. State steps forward and thickens the line; nothing ever floats on a blur.

**The Still Counter Rule.** Under reduced motion the tissue does not unfold, envelopes do not lift and scrolling is instant.

## Shapes

Square corners everywhere (0px). Outlines are 2px solid print ink for objects you can hold (envelopes, sheets, buttons, swatches) and 2px dashed print ink for things you cut or copy (pattern pieces, command wells, the empty "Add a pattern" envelope, step dividers). Fine 1px dotted rules divide pattern-piece rows.

Two pattern-maker's silhouettes recur: pinked edges (a zigzag clip-path along the bottom of every fabric swatch and colour chip) and the notch triangle (a small solid triangle on each pattern piece's left edge, the FAQ disclosure marker, the grainline arrowhead). The only round shape is the numbered step badge (50%).

## Components

### Buttons
Printed slabs: flat fill, 2px ink outline, square, an optional 18px inline scissors icon.
- **Shape:** square (0px), 2px print-ink outline.
- **Primary:** notch red fill, white Archivo 700 17px, 14px 20px padding. One per view ("Browse patterns").
- **Ink:** print-ink fill, white text; used for "Copy" beside every command well (min-width 88px).
- **Ghost:** transparent with ink text; hover fills tape yellow ("Add a brand").
- **Hover / Focus:** fill darkens over 0.2s; focus is the 3px grainline-blue ring, 3px offset.

### Envelope (signature)
The pattern envelope is the card.
- **Background:** envelope stock; 2px ink outline; padding 20px 24px 24px (16px 16px 20px on phones).
- **Band:** a Courier Prime uppercase row with a 2px ink rule under it: pattern number in notch red, collected date, colour count. All three are real fields.
- **Body:** brand name (Envelope Name), category and site in soft ink, six or seven pinked swatches (62 x 74px) of measured colours, then "View design" underlined 2px.
- **State:** on hover or focus the envelope lifts 8px and thickens its outline; "View design" turns notch red.
- **Empty envelope:** transparent with a dashed outline, inviting a new brand.

### Tissue Sheet (signature)
- **Background:** pattern tissue with a 24px grainline-blue grid at 11% alpha; 2px ink outline; padding 26px 30px 30px.
- **Caption:** Courier Prime 700 uppercase, plain words.
- **Pieces:** dashed-outline blocks on envelope stock, set in Courier Prime with dotted rules between rows and a notch triangle on the left edge, laid out two-up with staggered offsets and a dotted notch-red centre fold. A full-width piece closes the set.
- **Grainline:** a grainline-blue caption with a 2px arrow running off the right edge.

### Chips
Colour chips on the brand page: a 54px pinked swatch outlined in ink, then the token name and its hex in Courier Prime 12.5px, the hex in soft ink. Auto-fill grid, min 112px.

### Inputs / Fields
- **Search:** a tissue strip with an ink outline holding a notch-red uppercase "Search" label and an underlined Courier Prime input on transparent ground.
- **Focus:** the underline turns 2px grainline blue.
- **Command well:** white with a 2px dashed ink outline, Courier Prime 13.5 to 14px; it truncates on one line in the hero and wraps in apply panes.

### Navigation
- **Masthead:** sticky tape-yellow bar with tape-measure ticks (1px every 12px, 2px every 60px) across its top edge and a 2px ink rule beneath.
- **Wordmark:** "STYLE BOOK" in tape yellow on an ink block, Archivo 800 uppercase, 0.16em.
- **Links:** Archivo 700 15.5px, each preceded by a tape numeral (10, 20, 30, 40) in Courier Prime soft ink; hover draws a 2px ink underline. On phones the numerals hide and links wrap.

### Tabs and Segmented Controls
Tabs for "Choose your tool" and the viewer's segmented buttons share one rule: envelope-stock fill, ink text, ink dividers; the selected one inverts to ink with tape-yellow text. Segmented buttons hover to tape yellow.

### Instruction Sheet
Three columns on tissue divided by dashed ink lines, each with a 34px notch-red circular step number in Courier Prime, a Title heading and soft-ink copy.

### FAQ
Stacked tissue rows sharing outlines (−2px overlap), Archivo 800 17px questions led by a notch-red triangle that rotates 90° open over 0.25s.

## Do's and Don'ts

### Do:
- **Do** draw every object with the 2px print-ink outline on a flat paper fill and square corners.
- **Do** keep notch red to one action per view plus the printed marks (pattern number, step numbers, list markers, notches).
- **Do** set every measured value, hex code, command and band in Courier Prime, and every name and sentence in Archivo.
- **Do** show only real values: measured brand colours, the real copy command, true counts and dates from the pattern's own data.
- **Do** express state as depth: lift 8px and thicken the outline, on the expo-out curve (cubic-bezier(.16,1,.3,1)).
- **Do** pink the bottom edge of every fabric swatch and colour chip.
- **Do** use grainline blue for focus rings and guides only.
- **Do** honour reduced motion: no unfold, no lift, instant scroll.

### Don't:
- **Don't** cast shadows, blur backgrounds or add gradients beyond the counter's dot weave, the tissue's grid and the tape's ticks.
- **Don't** round corners; the step badge is the only circle.
- **Don't** add verification stamps, check counts, badges or seals; the band carries pattern number, collected date and colour count, nothing else.
- **Don't** use archive or museum jargon in labels; say what the thing is.
- **Don't** let brand colours tint Style Book's own frame, buttons or text.
- **Don't** ship a dark mode; the counter is printed paper under daylight.
- **Don't** add raster imagery, stock photos or brand assets; the world is drawn in CSS and inline SVG.
