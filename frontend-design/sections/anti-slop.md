# Anti-slop catalogue

## Contents
- Clusters
- Concrete tells
- Everything looks like a button
- Content
- Rule of use

Derived from the Anthropic `frontend-design` plugin's calibration list plus tells seen in
review. A hit is a default, not a crime: it must be a choice the brief or brand justifies.

## Clusters
1. Warm cream background (near #F4F1EA), high-contrast serif display, terracotta/clay accent
   (near #D97757).
2. Near-black background with a single acid-green or vermilion accent.
3. Broadsheet: hairline rules, zero radius, dense newspaper columns.
4. SaaS-card kit: identical rounded cards, one radius everywhere, same soft grey shadow
   under each, gradient washes as decoration.
5. Template chrome: tracked ALL-CAPS eyebrow over every heading; meta strings joined by
   middle dots; "WORD - fragment" labels; tinted near-black (#0B0B0B, #111) for black;
   monospace for small labels; "->" appended to link and button text.

## Concrete tells
- Purple/blue-to-pink gradient hero or gradient text on the headline.
- One word of the headline in italic, bold or accent colour.
- Big number + small label + gradient accent as the hero by reflex.
- 01 / 02 / 03 numbering on content that is not a sequence.
- Three equal feature cards with icon, title, one line; the same row repeated per section.
- Fade-and-slide-up on every section, hover lift on every card.
- Glassmorphism / blur panels with no depth reason; decorative blobs, orbs, grids.
- Emoji or generic icon-in-circle as the only visual; stock-looking illustration.
- Subtitle that restates the title; a section header for one sentence; decorative boxes
  carrying no information.
- Fake social proof: invented logos, "10,000+ users", placeholder testimonials, lorem ipsum,
  "John Doe".
- Default font stack for the whole page (Inter/Roboto/Arial) when a brand font exists.
- Everything centred; no alignment decision.
- Buttons: two equal-weight CTAs competing; label "Submit" / "Learn more".
- Mixed-language chrome: English section labels/kickers ("Attention Engine", "First Party Data")
  on a page localized to another language.
- A visual that encodes nothing (concentric arcs, abstract bars) inside a card that claims a
  story; each card visual must show its own mechanism.
- Copy that sells instead of saying what it is; "seamless", "unlock", "supercharge",
  "revolutionize"; headings in Title Case Everywhere.

## Everything looks like a button
The commonest tell on work screens: period, filters, categories, states and page tools are all drawn
as the same outlined or tinted rounded box. Each one passes a consistency check, and together
nothing says where to click. **Shape states the role; equal boxes for unequal roles is a FAIL.**

| It is | It looks like | Not like |
|---|---|---|
| The one main action of the page | the only filled button | one of several filled or tinted buttons |
| A filter or period choice | its current value as text with a small chevron; a box only on hover, focus or open | an outlined box per choice |
| A field to type in | a bordered input | a pill |
| A category (channel, brand, source) | text; its colour only in the chart and legend | a row of coloured pills |
| A state (draft, not final) | small plain text beside what it qualifies, once | a tinted pill that looks pressable, repeated per row |
| A page tool (share, export, refresh) | a bare icon with a tooltip, or one "more" menu | a boxed or tinted button |
| A link, a tab | link style; a text label with an underline | a button |
| A figure | large number and label, separated by space | a bordered tile per figure |

- **One question, one control.** Granularity + from + to + quick pick is one question ("which
  period?"): one control that shows the answer and opens a panel. The same holds for sort + direction.
- **All selected is the resting state**: write "All channels" in one control, not every option lit.
  Show a chip only for what the user changed, with a way to clear it.
- **Rare choices are hidden** behind "More filters"; a choice most users never change does not sit in
  the first row.
- **Budget:** at most 5 shapes that look pressable in page head and filter row together, at most one
  of them filled. Count them on the screenshot.
- **Remove boxes first.** Before adding a border, tint, radius or divider, try space and weight. One
  frame per part: no box inside a box, no grid of tiles around figures that belong together.
- Keep it operable: a quiet control still has hover, visible focus, an accessible name, the open
  state and the touch size of `a11y-audit`. Quiet does not mean hidden: the value stays readable.

## More work-screen tells
- Text that wraps with empty space beside it, or drops one or two words on a last line: a width cap on
  the paragraph. Remove the cap; `text-wrap: pretty` for body, `balance` for headings.
- An empty chart that keeps its legend, axis and full height. Say in one line why it is empty and what
  to do, or show the figures that exist; first check that the data is really missing.
- The same caveat in every tile ("not compared because ..."): one note beside the heading.
- A dash as the largest thing on the page; tiles for values that do not exist.
- Two legends for one chart, or a legend far from its lines; label the lines when there are few.
- A chart type switch, a metric switch and an export button on every chart; keep what is used.
- Codes and long ranges as labels ("W49 (30/11-06/12) (1 day)" three times on an axis).
- Seven equal figures in two rows of tiles: pick the one that answers the title, make it largest.

## Content
Product facts must trace to docs or code. Do not claim capabilities the product lacks (for
example autonomous execution or causal impact). No real-customer names, numbers or logos
without a source. Straight quotes where the project's rules require them.

App screens and chrome: the product-UI tells and the counted rubric live in `design-qa`
(`sections/rubric.md`); this list is weighted toward marketing pages.

## Rule of use
Run the list on the plan (section 2 of SKILL.md) and again on the rendered page. For each
hit, either change it or record the one-line reason it is a deliberate choice.

The builder's own pass is not the gate: builders mark their own page PASS on every line while
eight tracked-caps eyebrows and middot strings are still on screen (observed 2026-10-27). The
gate is a second reader on full-page screenshots (both themes, narrow width) who COUNTS:
shapes that look pressable in head and filter row, uppercase-tracked labels, middot/arrow meta strings, numbered lists that are not sequences,
foreign-language labels, decorative-only visuals. Report the counts, not adjectives. Spend
boldness in one place; remove one accessory before leaving the house.
