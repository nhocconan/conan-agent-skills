---
name: interactive-course-builder
description: >-
  Use when creating, reviewing, redesigning, or unifying the style of ANY
  interactive/self-paced learning course, lesson, curriculum, or training module
  rendered as HTML — "interactive course", "training course", "make a course", "làm khoá
  học", "lesson HTML", "course style", "unify course design", "add
  takeaways/quizzes/diagrams to a course". House standard for standalone single-file
  HTML courses (LMS-embedded or independent): design system, component kit, leveled
  lessons, quizzes, accessibility, validator.
---

# Interactive Course Builder — house standard

Build (and review) interactive training courses that are **self-contained,
visually consistent, and held to the §9 bar** — every course the owner ships,
whether it lives in an LMS or stands alone.

**The owner's style contract (every course, always):** modern & clean UI ·
fully responsive (375px → desktop) · **light mode default, dark via persisted
toggle** (never `prefers-color-scheme`) · rich in concrete examples, images,
and diagrams — walls of text fail the standard.

**One-line philosophy:** *unify the system, theme the surface.* One structure,
one component kit, one engine, one accessibility bar for every course — a
per-course accent (`data-theme`) is the only thing that changes, so each course
**stands alone** yet clearly belongs to the family.

## The kit (same folder)

| File | Role |
|---|---|
| **`template.html`** | The executable standard. A complete, working, accessible reference course. **Start every new course by copying it.** Every reusable block is marked `COMPONENT:`. |
| **`reference.md`** | The full spec: tokens, component vocabulary, leveled pedagogy, a11y, the LMS engine contract, the quality bar (§9), the ship checklist, and splitting rules. **Read it before authoring or reviewing.** |
| **`PLAYBOOK.md`** | The model-agnostic authoring pipeline: source digests → curriculum contract → (parallel) lesson fragments → scripted assembly → scripted validation → human pass. **Follow its phases for every build** — sequence + artifacts + mechanical gates are what make the result identical no matter which model does the work. Also holds the retrofit protocol for existing courses. |
| **`examples.md`** | The few-shot pack: GOLD vs FAIL pairs (felt-problem openings, quiz distractors, takeaways, analogies, diagram forms, formula treatment), each annotated with the load-bearing difference. **Every builder prompt includes it** — rules tell a strong model what to do; examples are what weaker models actually imitate. |
| **`scripts/validate_course.py`** | The ship checklist as executable checks (structure, per-lesson mandates, a11y, hex, slop lexicon, chrome localization, LMS contract). **Loop until 0 errors.** |
| **`scripts/assemble_course.py`** | Deterministic assembly for fan-out builds: JSON contract + module fragments → finished course (auto-runs the validator). Nobody hand-edits a 400KB HTML file. |
| `SKILL.md` | This loader. |

If template and reference ever disagree, the **template wins** (it's tested).

## When to use

- Creating a new interactive course / curriculum / training module as HTML.
- Reviewing or redesigning an existing course to the standard.
- Unifying the visual style across multiple courses.
- Adding the mandatory pieces (levels, takeaways, quizzes, SVG diagrams) a
  course is missing.

Sibling skills: `anti-slop-review` fact-checks the prose; `a11y-audit`
deep-checks accessibility. This skill owns the **house design system +
pedagogy** those plug into.

## Non-negotiables (full spec in `reference.md`)

- **System:** Copy `template.html`; single offline HTML file, no external JS/CDN frameworks (Google Fonts only, with system fallbacks). Semantic color tokens only (raw hex only inside `:root`/theme blocks); **light default + persisted dark toggle** (never `prefers-color-scheme`); derive nav/progress/resume solely from `LESSONS`; preserve LMS `postMessage` (`lms:progress`, `lms:lesson-change`).
- **Pedagogy:** Monotonic Parts (L1→L5) → Modules → Lessons. Rhythm: **felt problem → name it → show it (visual) → apply it → Takeaway → Quiz**. Every lesson needs objectives, a Takeaway, and a scenario Quiz (`data-explain` reinforcing the takeaway; plausible misconceptions as distractors; coherence triangle in `reference.md §4` / `examples.md §4`). Max 3 new terms per L1–L2 lesson, explained at first use.
- **Visual density:** ≥1 figure/comparison/steps/table per lesson; never >~2 screens of unbroken prose; inline `<svg>` with `dgm-*` classes, `role="img"`, `aria-label`, `<figcaption>` (or data-URI `<img>` ≤ ~200 KB, total ≤ ~3 MB); ≥2 cross-domain examples per concept.
- **Accessibility (WCAG 2.2 AA):** skip-link, landmarks, visible focus, touch targets ([a11y-audit](../a11y-audit/SKILL.md#motor--touch)), keyboard quizzes/accordions, reduced-motion, no color-only cues (`reference.md §5`).
- **Content & distribution:** Every fact traces to `digests/*.md` (`PLAYBOOK.md` Phase 1), never memory; verify/date versions and run `anti-slop-review`. Declare PUBLIC or INTERNAL before digesting; anonymize digests for public courses and run `--sensitive` (`reference.md §7`).

## Workflow (`PLAYBOOK.md` phases in order)

1. **Digest sources** into `digests/*.md` (anti-hallucination gate).
2. **Write curriculum contract** before prose (parts/modules/lessons + per-lesson briefs).
3. **Author lessons:** solo (≤ ~8 lessons) in a copy of `template.html`; larger courses fan out fragments with `mNlK-` SVG id prefixes (`PLAYBOOK.md` Phase 3).
4. **Assemble fan-out builds:** `python3 ~/.conan-agent-skills/interactive-course-builder/scripts/assemble_course.py <contract.json>` (resolve symlink if installed elsewhere).
5. **Validate & review:** loop `python3 ~/.conan-agent-skills/interactive-course-builder/scripts/validate_course.py <course.html>` to 0 errors, then run the manual pass (keyboard, 375px, light+dark, digest fact-check, anti-slop, 5-question self-test). Ship bar: `reference.md §9`.
