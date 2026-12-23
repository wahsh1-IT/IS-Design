---
name: sdlc-method-selection
description: "Select and tailor a systems-development lifecycle or methodology based on uncertainty, risk, user involvement, organizational context and delivery constraints."
license: MIT
metadata:
  project: IS Design
  version: "1.0.0"
---

# SDLC and method selection

## Reference-reading protocol

Before making a chapter-grounded decision, read the matching chapter guide(s) below and then consult the exact subsection in the lawful textbook copy when a fine-grained rule, figure or table matters:

- `../../../references/chapter-guides/chapter-01.md`
- Use `../../../references/book-map.md` for printed page navigation and `../../../references/principle-catalog.md` for cross-chapter rules.
- When this skill names a related skill, load that skill with OpenCode's native skill mechanism and read its instructions; do not assume merely mentioning its ID loaded it.
- Never quote or copy long textbook passages into outputs or repository files.


Use for choosing or tailoring a development approach, explaining lifecycle stages, or deciding how analysis, design, construction and feedback should be organized.

## Method

1. Clarify the business objective, system boundary, risk, project size, novelty, constraints, regulatory context and delivery urgency.
2. Assess requirement stability, stakeholder availability, technical uncertainty, integration complexity, team experience and consequences of failure.
3. Compare plan-driven, iterative/incremental, Agile and OOAD practices. These are not mutually exclusive labels: select an approach and explain how governance, modeling, iteration and testing will work together.
4. Define lifecycle activities, deliverables, entry/exit criteria, review points, change control and stakeholder responsibilities.
5. Tailor the approach. Do not add paperwork without value; do not skip controls where risk demands them.
6. Record the selected approach, alternatives, trade-offs, assumptions and events that would trigger reconsideration.

## Practical selection guidance

- Prefer more upfront analysis and formal baselines when scope is stable, external approvals are heavy, dependencies are high, or change is costly.
- Prefer short feedback loops and prioritized increments when users can participate and requirements are likely to evolve.
- Use OOAD models when object identity, behavior, collaboration or inheritance materially clarifies the domain; do not use class diagrams as decoration.
- CASE and automated tools can improve consistency and productivity but do not replace sound analysis, stakeholder agreement or review.
- Any methodology must still produce adequate requirements, data/process models, design decisions, testing and operational readiness.

## Required output

- Context and constraints
- Selected lifecycle and why it fits
- Stages/iterations and deliverables
- Roles and user feedback cadence
- Risks and mitigations
- Change and quality gates
- Alternatives rejected and why

## Related skills

Load `project-selection` for portfolio prioritization; `project-planning-management` for feasibility, schedule and project control; `requirements-engineering` for elicitation; `implementation-testing-deployment` for test/release planning.

## Textbook navigation

*Modern Systems Analysis and Design*, 8th ed.: Chapter 1, printed pp. 3-25. Key areas: SDLC pp. 6-14; waterfall and process improvement pp. 15-17; Agile pp. 17-19; OOAD pp. 20-21; integrated approach pp. 22-23. See `../../../references/book-map.md`.

## Pitfalls

- Do not claim Agile means no planning or documentation.
- Do not assume waterfall is always wrong or Agile always best.
- Do not confuse a project phase with a specific methodology.
- Do not let tooling drive the process choice.
