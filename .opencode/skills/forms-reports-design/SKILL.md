---
name: forms-reports-design
description: "Design task-centered business forms and reports with sound information hierarchy, clear labels, appropriate tables/charts, readable formatting and documented specifications."
license: MIT
metadata:
  project: IS Design
  version: "1.0.0"
---

# Forms and reports design

## Reference-reading protocol

Before making a chapter-grounded decision, read the matching chapter guide(s) below and then consult the exact subsection in the lawful textbook copy when a fine-grained rule, figure or table matters:

- `../../../references/chapter-guides/chapter-10.md`
- Use `../../../references/book-map.md` for printed page navigation and `../../../references/principle-catalog.md` for cross-chapter rules.
- When this skill names a related skill, load that skill with OpenCode's native skill mechanism and read its instructions; do not assume merely mentioning its ID loaded it.
- Never quote or copy long textbook passages into outputs or repository files.


Use whenever creating or revising a business form, screen-based data presentation, printed form, operational report, analytical report or dashboard output.

## Start with the task

Answer the five design questions: who will use it, what purpose/task it supports, when it is needed, where/how it will be delivered and used, and how many people will use/view it. Add user skill, frequency, decision context, device, print/export needs and error cost.

Distinguish:
- **Form:** supports entry and/or display for a specific business item, record or transaction.
- **Report:** passive, predefined output used for reading/review, commonly aggregating or listing multiple records.

## Report purpose patterns

Recognize the common report categories described in the reference and select by user purpose: scheduled (recurring routine information), key-indicator (recurring critical summary), exception (out-of-range conditions), drill-down (detail behind a summary/exception) and ad-hoc (unplanned decision support). A single report may combine patterns, but its audience and decision purpose must remain clear.

## Design workflow

1. Read `../../../references/forms-and-dialogues.md`, `../../../references/decision-matrices.md`, and relevant requirements/data model artefacts.
2. Create a form/report inventory with purpose, audience, trigger/frequency, source data, filters, calculations, security and output format.
3. Trace every displayed field/measure to an authoritative data element, requirement or documented computation.
4. Group related information logically. Use clear, meaningful titles and labels; distinguish labels from data; avoid unnecessary content.
5. Use consistent terminology, typography, spacing, hierarchy, alignment and navigation. Preserve sufficient whitespace and avoid dense screens.
6. Choose the presentation by task: tables for exact values; charts for trends, patterns and comparisons. Use both when the audience needs summary and detail.
7. Include report period, generated date, units, sort order, filters, scope, totals/subtotals and page/continuation labels where relevant.
8. Use highlighting and color sparingly and consistently. Do not rely on color alone to communicate status or errors; consider monochrome/printing and color-vision differences.
9. Ensure numeric values align consistently (typically right-aligned and decimal-aligned), text is readable and left-aligned, and long identifiers are grouped where appropriate.
10. Prototype and assess with representative users. Iterate until content, layout and flow support the task.

## Design specification

Produce three sections: (1) narrative overview of user/task/system/environment, (2) sample design/wireframe, and (3) testing and usability assessment. Include data sources, calculations, validation dependencies, print/export behavior and accessibility notes where relevant.

## Deliverables

Form/report inventory, data-source map, narrative overview, wireframe/mockup, field/measure definitions, filters/calculations, rendering specification, usability/test plan and sign-off criteria.

## Related skills

Load `requirements-engineering` for purpose and audience; `input-validation` for field rules; `interface-dialogue-design` for navigation and action sequence; `usability-human-factors` for task-based evaluation; `logical-physical-database` if source data design is in scope.

## Textbook navigation

Chapter 10, printed pp. 353-380: design process pp. 355-359; formatting, highlighting, color, text, tables and lists pp. 360-370; usability pp. 371-372; web forms/reports pp. 373-375. See `../../../references/book-map.md`.

## Pitfalls

- Do not design by field inventory alone; design for a specific user task.
- Do not put all possible data on one screen/report.
- Do not choose charts because they look attractive if precise lookup is the real task.
- Do not omit data provenance, report period, units or filter scope.
