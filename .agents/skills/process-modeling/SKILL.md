---
name: process-modeling
description: "Model system processes and logic using DFDs, decision tables, use cases, activity diagrams, sequence diagrams and BPMN with correct scope and consistency."
license: MIT
metadata:
  project: IS Design
  version: "1.0.0"
---

# Process modeling

## Reference-reading protocol

Before making a chapter-grounded decision, read the matching chapter guide(s) below and then consult the exact subsection in the lawful textbook copy when a fine-grained rule, figure or table matters:

- `../../../references/chapter-guides/chapter-07.md`
- Use `../../../references/book-map.md` for printed page navigation and `../../../references/principle-catalog.md` for cross-chapter rules.
- When this skill names a related skill, load that skill with OpenCode's native skill mechanism and read its instructions; do not assume merely mentioning its ID loaded it.
- Never quote or copy long textbook passages into outputs or repository files.


Use when explaining how work happens, how information moves, what actors do, or how conditions determine actions.

## Choose the notation deliberately

- DFD: data movement, transformations, external entities and data stores.
- Use case: actor goal and system behavior at the system boundary.
- Activity diagram/BPMN: workflow sequence, branching, loops, parallel work and responsibility lanes.
- Sequence diagram: time-ordered messages between actors, UI, services and data components.
- Decision table: condition combinations and the action for each rule.

State the notation and legend before presenting a diagram.

## DFD workflow

1. Establish context/boundary and external entities.
2. Identify processes, data stores, inputs, outputs and named data flows.
3. Ensure each process transforms inputs into outputs; avoid unsupported direct external-to-store flows where the notation prohibits them.
4. Decompose processes to a useful level without losing the parent input/output contract.
5. Balance child diagrams with parent flows; preserve names and scope.
6. Check for missing, duplicated, unnamed or impossible flows and data stores with no meaningful source/sink.

## Use-case workflow

Identify actors, goals, trigger, preconditions, main success steps, alternate/exception steps, postconditions and business rules. Keep use cases goal-oriented rather than turning each button into a use case.

## Activity/BPMN workflow

Show start/end, activities, decisions/guards, merges, loops, parallel gateways where relevant, roles/lanes and message boundaries. Model actual ownership and handoffs. Avoid crossing lines and unlabeled conditions.

## Sequence workflow

Identify participants and lifelines, messages, responses, activation/ordering, conditions/loops and system boundaries. Match message behavior to use-case steps and architecture responsibilities.

## Decision-table workflow

List conditions and valid values, actions, rules/columns and rule coverage. Check overlaps, gaps, impossible combinations and whether every valid condition set has an outcome.

## Deliverables

Context diagram, DFDs with balancing notes, use-case descriptions/diagrams, activity/BPMN model, sequence diagrams, decision tables, model assumptions and validation notes.

## Related skills

Load `requirements-engineering` first when process facts are not validated; `conceptual-data-modeling` for data entities/stores; `interface-dialogue-design` when designing user-facing task sequences; `design-assurance-review` for model checks.

## Textbook navigation

Chapter 7, printed pp. 182-216: DFDs pp. 184-202 and decision tables pp. 203-205. Appendices 7A-7D, printed pp. 217-252: use cases, activity diagrams, sequence diagrams and business process modeling. See `../../../references/book-map.md`.

## Pitfalls

- Do not confuse a DFD with a flowchart.
- Do not decompose a DFD without balancing its flows.
- Do not omit exception flows or actor/system boundaries.
- Do not mix UML, DFD and BPMN symbols without naming each notation.
