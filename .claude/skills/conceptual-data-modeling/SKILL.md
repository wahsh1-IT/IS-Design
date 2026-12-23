---
name: conceptual-data-modeling
description: "Discover and model entities, attributes, identifiers, relationships, cardinalities, associative entities, supertypes/subtypes and domain business rules."
license: MIT
metadata:
  project: IS Design
  version: "1.0.0"
---

# Conceptual data modeling

## Reference-reading protocol

Before making a chapter-grounded decision, read the matching chapter guide(s) below and then consult the exact subsection in the lawful textbook copy when a fine-grained rule, figure or table matters:

- `../../../references/chapter-guides/chapter-08.md`
- Use `../../../references/book-map.md` for printed page navigation and `../../../references/principle-catalog.md` for cross-chapter rules.
- When this skill names a related skill, load that skill with OpenCode's native skill mechanism and read its instructions; do not assume merely mentioning its ID loaded it.
- Never quote or copy long textbook passages into outputs or repository files.


Use before relational schema design to understand the business data and rules independently of DBMS implementation.

## Workflow

1. Gather data facts from stakeholders, documents, existing forms/reports, events and processes.
2. Identify candidate entity types (people, things, places, events, transactions, concepts) that need independent identity and lifecycle.
3. Define each entity in business language; avoid entities that are merely screens, reports or arbitrary code lists unless they have independent rules/maintenance.
4. Identify attributes and classify identifiers, descriptive, derived, optional, multivalued and relationship attributes.
5. Identify candidate keys and choose stable identifiers. Explain uniqueness, minimality and nullability.
6. Discover relationships and name them with meaningful verbs. Specify degree (unary, binary, ternary/higher), cardinality and optionality at both ends.
7. Resolve M:N with associative entities when the relationship needs attributes or independent identity. Model recursive roles explicitly.
8. Model supertypes/subtypes where shared identity/common attributes and subtype-specific facts justify them. Record overlap/completeness constraints.
9. Capture business rules, domains and triggering operations that affect integrity or process behavior.
10. Validate the model using sample scenarios, edge cases and stakeholder walkthroughs.

## Relationship precision

For every relationship, state both directions, for example: "One department may employ many employees; each employee belongs to exactly one department." Do not write only "one-to-many" without specifying optionality and participation.

## Deliverables

Entity catalogue, attribute dictionary, candidate-key rationale, ERD, relationship catalogue, associative entity list, business rules, domains, subtype constraints and model validation scenarios.

## Related skills

Load `requirements-engineering` for domain facts; `process-modeling` for data stores/flows and events; `logical-physical-database` for relational mapping and normalization; `design-assurance-review` for model completeness.

## Textbook navigation

Chapter 8, printed pp. 255-306: conceptual modeling pp. 256-260; ER concepts pp. 261-274; supertypes/subtypes and business rules pp. 274-278; database patterns pp. 279-283; class diagram appendix pp. 290-302. See `../../../references/book-map.md`.

## Pitfalls

- Do not infer relationship cardinality from one small sample dataset.
- Do not model an attribute as an entity unless identity, reuse or lifecycle rules justify it.
- Do not omit optionality or the role of each end in a recursive relationship.
