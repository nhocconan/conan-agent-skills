# App and dashboard page path

For utilitarian surfaces: dashboards, settings, admin, list/detail, tools. The user is here to
do a job repeatedly; the design serves scanning and acting.

- **No hero.** No marketing eyebrow, tagline or decorative banner. The page title says what
  the page is; the first screen is the work.
- **Hierarchy by job**: the primary answer or action first, filters in one predictable
  place (consistent across pages), secondary detail below or on demand.
- **Few things look pressable**: at most 5 in page head and filter row together, one filled. Filters
  are quiet text with a chevron, one control per question; states and categories are text, not pills
  ([role and look table](anti-slop.md#everything-looks-like-a-button)).
- **Density**: tables and KPI rows are compact but breathing; one spacing scale; numbers
  right-aligned, tabular figures, units and period always shown.
- **KPI cards**: few, each answers a question; no card without a number or a state; do not
  give one-sentence content its own section header.
- **Charts**: one idea per chart, labelled, no collisions with legends, honest axes; use the
  project's chart package and theme.
- **Tables/lists**: pagination, search, filters, empty/loading/error states per
  `admin-crud-standards`.
- **Consistency over novelty**: same component, same padding, same placement across pages.
  Spend boldness only where it helps comprehension.
- **Copy**: user's vocabulary, sentence case, a verb on every action, the same name for an
  action through the whole flow, errors say what happened and how to fix it.
- **Numbers must be right**: any displayed metric goes through `metric-integrity`.
- Verify by operating it (filters, pickers, popovers), at 390px and in both themes.
- **Motion is feedback** on work screens (press, hover, menu open, a row arriving), not
  entrances, unless the project's design system specifies otherwise.
- **Chrome** (top bar, nav, launcher, account menu) is one system: one control height, one icon
  size, one gap per cluster; nothing boxed or coloured alone unless it is an alert or the primary
  action. Panels group their items under labels and give each item an icon and a line of meaning.
- **Help and guide pages** lead with a picture of the screen, then numbered steps; links go at
  the end, not inside every sentence.
