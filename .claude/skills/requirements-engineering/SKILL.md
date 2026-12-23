---
name: requirements-engineering
description: "Elicit, analyze, document, prioritize, validate and trace functional, data, interface and nonfunctional system requirements."
license: MIT
metadata:
  project: IS Design
  version: "1.0.0"
---

# Requirements engineering

## Reference-reading protocol

Before making a chapter-grounded decision, read the matching chapter guide(s) below and then consult the exact subsection in the lawful textbook copy when a fine-grained rule, figure or table matters:

- `../../../references/chapter-guides/chapter-06.md`
- Use `../../../references/book-map.md` for printed page navigation and `../../../references/principle-catalog.md` for cross-chapter rules.
- When this skill names a related skill, load that skill with OpenCode's native skill mechanism and read its instructions; do not assume merely mentioning its ID loaded it.
- Never quote or copy long textbook passages into outputs or repository files.


Use at project discovery and whenever behavior, constraints, data, users or success criteria are unclear or changing.

## Workflow

1. Identify stakeholders and roles: sponsor, users, operations, support, compliance, external partners and affected third parties.
2. Define problem, goals, system boundary, current process, future outcomes, constraints, assumptions and out-of-scope items.
3. Plan elicitation using suitable combinations of interviews/listening, group sessions, observation, procedure/document analysis, JAD, prototypes and iterative feedback.
4. Ask about normal work, exceptions, handoffs, approvals, timing, volumes, failure cases, permissions, reports and audit needs.
5. Separate functional requirements (what the system must do) from quality/nonfunctional requirements (how well or under what constraints it must operate).
6. Write atomic, unambiguous, testable requirements with unique IDs, source, rationale, priority, owner and acceptance condition.
7. Model important scenarios/use cases and record alternate/exception flows.
8. Resolve conflicts and contradictions with stakeholders; never silently decide disputed business policy.
9. Prioritize by value, risk, urgency and dependencies. Trace requirements to process models, data elements, screens/reports and tests.
10. Validate through reviews, walkthroughs, prototypes and testable examples; baseline and control changes.

## Requirement quality checklist

- One primary obligation per requirement.
- Uses observable verbs and measurable criteria where possible.
- Defines trigger, actor, input, result, error/alternate path and permissions as applicable.
- Avoids implementation prescription unless it is a genuine constraint.
- Has no unresolved ambiguous terms such as "fast", "easy", "secure" without a measure or context.

## Deliverables

Stakeholder map, scope/context model, elicitation plan, requirement catalogue, business-rule register, glossary, use-case/scenario set, prioritization, traceability matrix, acceptance criteria and change log.

## Related skills

Load `process-modeling` for workflow/decision behavior; `conceptual-data-modeling` for entities and relationships; `project-planning-management` for scope/risk/schedule; `design-assurance-review` for baseline review.

## Textbook navigation

Chapter 6, printed pp. 147-181: requirements process pp. 147-150; traditional methods pp. 150-160; JAD/prototyping pp. 161-166; reengineering/disruptive technology pp. 167-168; Agile requirements pp. 169-171. See `../../../references/book-map.md`.

## Pitfalls

- Do not use an unvalidated prototype as the sole source of requirements.
- Do not treat every stakeholder statement as a requirement without context and conflict analysis.
- Do not write database or UI implementation details before understanding the need.
