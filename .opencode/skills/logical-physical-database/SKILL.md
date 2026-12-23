---
name: logical-physical-database
description: "Transform conceptual models into normalized relational schemas, identify keys and functional dependencies, enforce integrity and make justified physical database choices."
license: MIT
metadata:
  project: IS Design
  version: "1.0.0"
---

# Logical and physical database design

## Reference-reading protocol

Before making a chapter-grounded decision, read the matching chapter guide(s) below and then consult the exact subsection in the lawful textbook copy when a fine-grained rule, figure or table matters:

- `../../../references/chapter-guides/chapter-09.md`
- Use `../../../references/book-map.md` for printed page navigation and `../../../references/principle-catalog.md` for cross-chapter rules.
- When this skill names a related skill, load that skill with OpenCode's native skill mechanism and read its instructions; do not assume merely mentioning its ID loaded it.
- Never quote or copy long textbook passages into outputs or repository files.


Use for relational schemas, normalization, keys, constraints, data types, physical organization, indexing and measured denormalization.

## Logical design workflow

1. Start from validated business rules and conceptual ER model. Read `../../../references/decision-matrices.md` and `../../../references/principle-catalog.md`.
2. Map regular entities to relations; document candidate keys and select PKs.
3. Map 1:N, 1:1, M:N, unary, weak-entity and supertype/subtype structures according to the business semantics. Use associative relations for M:N; include relationship attributes where they belong.
4. Identify functional dependencies from business rules. A repeated value in sample rows is not proof of a dependency; counterexamples can disprove a proposed dependency.
5. Check relation properties and 1NF atomicity. Do not leave repeating groups or multi-valued cells in a relational row.
6. Identify composite keys and partial dependencies. Decompose to 2NF where non-key attributes depend on only part of a candidate key.
7. Identify transitive dependencies between non-key attributes. Decompose to 3NF where non-key facts depend on other non-key facts rather than the key alone.
8. Check lossless join and dependency preservation where possible; verify keys and FKs after decomposition.
9. Merge overlapping views/relations only after checking for duplicate entities, naming conflicts, non-key dependencies and subtype meaning.
10. Produce data dictionary and trace each column to a business concept or documented derivation.

## Physical design workflow

1. Choose DBMS-appropriate data types, lengths, precision, nullability, defaults and constraints based on actual domain and platform behavior.
2. Define PK, FK, unique, check and default constraints. Specify referential actions and whether null FK values are allowed.
3. Define domain/range/format checks and expected-value validation. Decide which rule belongs in the DB, application, or both.
4. Review transaction patterns, common query predicates, data volume, growth, concurrency and reporting workloads.
5. Select indexes/row organization based on observed access patterns and query plans, not guesswork.
6. Consider partitioning or denormalization only for a demonstrated workload need. Record consistency, update, storage and maintenance trade-offs.
7. Plan backup, recovery, migration, audit and security controls with operations stakeholders.

## Deliverables

Normalized relations, PK/FK map, functional dependency register, normalization evidence, lossless/dependency-preservation notes, data dictionary, constraints, index rationale and physical design decisions.

## Related skills

Load `conceptual-data-modeling` first unless the ER model is already validated. Load `requirements-engineering` if business rules are incomplete and `design-assurance-review` before schema implementation.

## Textbook navigation

Chapter 9, printed pp. 311-352: relational model p. 317; normalization and functional dependencies pp. 318-321; ER-to-relational transformation pp. 321-326; merging relations pp. 326-330; physical database design pp. 331-342. See `../../../references/book-map.md`.

## Pitfalls

- Do not call a table 3NF without listing its keys and relevant dependencies.
- Do not use surrogate keys to hide duplicate business facts; add the required alternate unique constraint.
- Do not confuse NULL, zero and blank.
- Do not denormalize before the normalized model and workload are understood.
