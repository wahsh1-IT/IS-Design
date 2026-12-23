---
name: design-assurance-review
description: "Conduct independent, evidence-based reviews of requirements, process/data models, databases, forms, reports, interfaces, architecture and implemented behavior."
license: MIT
metadata:
  project: IS Design
  version: "1.0.0"
---

# Design assurance and review

## Reference-reading protocol

Before making a chapter-grounded decision, read the matching chapter guide(s) below and then consult the exact subsection in the lawful textbook copy when a fine-grained rule, figure or table matters:

- `../../../references/chapter-guides/chapter-09.md`
- `../../../references/chapter-guides/chapter-10.md`
- `../../../references/chapter-guides/chapter-11.md`
- `../../../references/chapter-guides/chapter-13.md`
- Use `../../../references/book-map.md` for printed page navigation and `../../../references/principle-catalog.md` for cross-chapter rules.
- When this skill names a related skill, load that skill with OpenCode's native skill mechanism and read its instructions; do not assume merely mentioning its ID loaded it.
- Never quote or copy long textbook passages into outputs or repository files.


Use before implementation for design approval, after implementation for conformance review, and after major changes. This skill coordinates review; it does not replace specialist analysis.

## Review workflow

1. Define review scope, artefacts, user groups, critical tasks, risk and acceptance authority.
2. Read `../../../references/quality-gates.md`, `../../../references/principle-catalog.md` and the relevant book-map ranges.
3. Identify applicable specialist skills and load only those relevant to the artefacts under review.
4. Trace each requirement to models, data, screens/reports, implementation behavior and test cases where applicable.
5. Review internal consistency: same terms, identifiers, cardinalities, business rules, calculations, permissions and status meanings across all artefacts.
6. Review suitability for users/tasks/environment; evaluate error handling, help, navigation, field validation and report interpretation.
7. Review data integrity, security/privacy, auditability, failure handling, backup/recovery, performance assumptions and maintainability where in scope.
8. Record findings by severity, affected artefact, evidence, user/business impact, recommendation and owner.
9. Assign `PASS`, `FAIL`, `PARTIAL`, `NOT APPLICABLE` or `NOT TESTED`. Never convert untested conditions into a pass.
10. After changes, verify each finding with new evidence and close only when resolved or explicitly accepted as residual risk.

## Review severity

- Critical: data loss/corruption, unauthorized access, major business-rule violation, unsafe destructive operation or release blocker.
- High: core workflow fails, incorrect financial/decision output, major integrity defect or inaccessible key task.
- Medium: recurring usability problem, incomplete validation, inconsistent behavior or maintainability concern.
- Low: minor clarity, alignment, wording or noncritical polish issue.

Severity must reflect actual impact and context, not personal design taste.

## Output format

Review scope; artefacts reviewed; requirements/traceability coverage; findings table; evidence; unresolved assumptions; accepted risks; decision; retest plan.

## Related skills

Load any relevant skill from the routing matrix in `../../../references/workflow-matrix.md`. Do not load all skills mechanically. For database reviews use `conceptual-data-modeling` and `logical-physical-database`; for form/UI reviews use `forms-reports-design`, `interface-dialogue-design`, `input-validation` and `usability-human-factors` as applicable.

## Textbook navigation

Use the relevant chapter references: Chapter 9 pp. 311-352; Chapter 10 pp. 353-380; Chapter 11 pp. 381-416; Chapter 13 pp. 453-485. For lifecycle/process requirements see Chapters 1 and 6-8. Specific page references must be verified through `../../../references/book-map.md` and the source text.

## Pitfalls

- Do not approve based on visual appearance alone.
- Do not treat a checklist as proof; attach evidence.
- Do not hide unresolved decisions or accepted risks.
