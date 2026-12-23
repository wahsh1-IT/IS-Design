---
name: usability-human-factors
description: "Evaluate and improve usability of forms, reports, interfaces and dialogues using user, task, system and environment evidence."
license: MIT
metadata:
  project: IS Design
  version: "1.0.0"
---

# Usability and human factors

## Reference-reading protocol

Before making a chapter-grounded decision, read the matching chapter guide(s) below and then consult the exact subsection in the lawful textbook copy when a fine-grained rule, figure or table matters:

- `../../../references/chapter-guides/chapter-10.md`
- `../../../references/chapter-guides/chapter-11.md`
- Use `../../../references/book-map.md` for printed page navigation and `../../../references/principle-catalog.md` for cross-chapter rules.
- When this skill names a related skill, load that skill with OpenCode's native skill mechanism and read its instructions; do not assume merely mentioning its ID loaded it.
- Never quote or copy long textbook passages into outputs or repository files.


Use whenever a design must be understandable, efficient, learnable, accessible, error-tolerant or comfortable in its intended context.

## Evaluate context

Describe target users (experience, skills, education, language, motivation and accessibility needs), tasks (frequency, complexity, time pressure, error cost and duration), system (platform, devices, performance and constraints) and environment (lighting, noise, interruptions, physical setting and social roles).

## Measures

Use the relevant dimensions:

- Learnability: difficulty of first-time task performance.
- Efficiency: speed after the user has learned the task.
- Error rate and recovery: how often mistakes occur and how easily users recover.
- Memorability: how easily users resume after a gap.
- Satisfaction/aesthetics: user perception and comfort.

The textbook also summarizes usability through speed, accuracy and satisfaction. Treat these as complementary assessment lenses, not competing definitions.

## Assessment workflow

1. Define representative users and critical tasks.
2. Establish task success criteria and baseline measures.
3. Conduct observation, interviews, questionnaires, usability walkthroughs or keystroke/task analysis as appropriate.
4. Record completion, time, errors, recovery, help use, confusion and user comments.
5. Inspect the forms/reports usability success factors explicitly: consistency, organization, clarity, format and flexibility.
6. Inspect keyboard operation, focus order, readable labels, text scaling, contrast, error identification and non-color cues. These accessibility checks are modern engineering extensions; do not attribute current WCAG criteria to the 2017 textbook.
7. Prioritize problems by severity, frequency and task impact.
8. Refine the design, retest the same tasks and compare evidence.

## Deliverables

User/task profiles, usability goals, task scripts, findings log, severity-ranked improvements, before/after measures and unresolved risks.

## Related skills

Load `forms-reports-design`, `interface-dialogue-design` or `input-validation` depending on the artefact; use `design-assurance-review` for final quality assessment.

## Textbook navigation

Chapter 10, printed pp. 371-375: usability success factors and measures. Chapter 11, pp. 403-409: dialogue usability and prototype assessment. See `../../../references/book-map.md`.

## Pitfalls

- Do not call a design usable because it looks modern.
- Do not test only with the designer or developer.
- Do not optimize speed while increasing serious error risk.
- Do not report satisfaction alone without task performance evidence.
