---
name: interface-dialogue-design
description: "Design human-computer interaction styles, interface layouts, navigation and dialogue sequences with clear user control, feedback, recovery and consistent behavior."
license: MIT
metadata:
  project: IS Design
  version: "1.0.0"
---

# Interface and dialogue design

## Reference-reading protocol

Before making a chapter-grounded decision, read the matching chapter guide(s) below and then consult the exact subsection in the lawful textbook copy when a fine-grained rule, figure or table matters:

- `../../../references/chapter-guides/chapter-11.md`
- Use `../../../references/book-map.md` for printed page navigation and `../../../references/principle-catalog.md` for cross-chapter rules.
- When this skill names a related skill, load that skill with OpenCode's native skill mechanism and read its instructions; do not assume merely mentioning its ID loaded it.
- Never quote or copy long textbook passages into outputs or repository files.


Use for screen layouts, menus, navigation, interaction patterns, task flows, GUI behavior and the sequence of user/system exchanges.

## Distinguish interface and dialogue

- **Interface:** how information is presented to and captured from users.
- **Dialogue:** the sequence and conditions under which screens/interactions are presented and actions are obtained.

## Workflow

1. Identify user groups, tasks, frequency, skill, environment, devices, accessibility needs and consequences of error.
2. Choose interaction style: command language, menu, form, object/icon, or natural language. Explain why it fits the user and task.
3. Establish screen hierarchy: page purpose, title, primary task, related actions, feedback/status and navigation.
4. Group related fields/actions; use consistent labels, locations, spacing, focus order, keyboard behavior and terminology.
5. Create navigation map or dialogue diagram covering entry points, next/back, save/cancel, errors, help, completion and exit.
6. Keep users in control. Avoid unexpected permanent saves; make commit points explicit. Support reversal where appropriate.
7. Give feedback for meaningful actions; design useful empty/loading/success/error states.
8. For menus, use meaningful titles, specific command wording, coherent grouping, manageable length, clear selection consequences and restrained highlighting.
9. Specify operational keyboard capabilities where relevant: move to next/previous/first/last field, move within a field, edit/delete characters or field contents, exit/transfer screens, confirm saving, and access field-level or screen-level help.
10. Design help using three practical qualities: simplicity (short language), organization (scannable structure) and showing (examples and expected results).
11. Prototype representative tasks. Observe users completing tasks and record hesitation, navigation errors, recovery and completion.
12. Update the form/report design and requirements where the prototype reveals missing or inconsistent behavior.

## Dialogue quality checklist

Use consistency, shortcuts and natural sequence, feedback, closure, error handling, reversal, user control and ease of navigation as explicit review dimensions. Destructive actions should show the target record and consequences before confirmation where appropriate.

## Deliverables

Interaction-style rationale, screen map, navigation/dialogue diagram, annotated wireframes, keyboard/focus behavior, state and error catalog, help approach, prototype test plan and usability observations.

## Related skills

Load `forms-reports-design` for screen content, `input-validation` for field behavior, `usability-human-factors` for evaluation, `process-modeling` for complex workflows and `design-assurance-review` before release.

## Textbook navigation

Chapter 11, printed pp. 381-416: interaction styles/devices pp. 382-391; layout and data entry pp. 392-397; feedback/help pp. 398-402; dialogue design pp. 403-406; GUI pp. 407-409; e-commerce interface patterns pp. 409-412. See `../../../references/book-map.md`.

## Pitfalls

- Do not confuse screen layout with dialogue sequence.
- Do not make every task depend on a long menu tree.
- Do not make destructive actions irreversible without a considered reason.
- Do not use hidden state, inconsistent labels or ambiguous exit/save behavior.
