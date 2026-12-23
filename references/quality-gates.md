# Quality gates and evidence

## Requirements gate

- Every requirement has an ID, source, rationale, priority, owner, acceptance condition and status.
- Functional and nonfunctional requirements are distinguished.
- Conflicts, constraints, assumptions and exclusions are visible.
- Important scenarios have normal, alternate and exception paths.

## Process/data gate

- Process model scope, boundaries, external actors, stores and flows are explicit.
- DFD decomposition is balanced where applicable.
- ER model has business definitions, identifiers, cardinalities and optionality.
- M:N and recursive relationships are represented explicitly.
- Business rules and data domains are recorded.

## Database gate

- Candidate keys, selected PKs and FKs are justified.
- Functional dependencies come from business rules and have examples/counterexamples.
- 1NF, 2NF and 3NF claims are independently checked.
- Decomposition is checked for losslessness and dependency preservation where feasible.
- Referential integrity, nullability, uniqueness, checks and delete/update behavior are specified.
- Indexes and denormalization are justified by workload evidence.

## Forms/reports gate

- Audience and task are clear.
- The data displayed is traceable to requirements and authoritative sources.
- Title, period, units, labels, sorting and totals are unambiguous.
- Table/chart choice matches the reader's task.
- Numeric, textual and alphanumeric values have consistent alignment/formatting.
- Color is not the sole carrier of meaning.

## Interface/dialogue gate

- Interaction style and controls match user skill and frequency of tasks.
- Navigation has predictable next/back/cancel/exit paths.
- Defaults and computed values reduce avoidable data entry.
- Validation rules and error recovery are actionable.
- Destructive actions have review/confirmation/reversal where appropriate.
- Help is findable and context-sensitive where useful.

## Implementation/release gate

- Tests trace to requirements and include negative/boundary conditions.
- Critical workflows are tested end-to-end.
- Defect status and residual risks are explicit.
- Data migration, training, support and rollback are planned.
- Security and privacy controls are checked in context.

## Review result format

Use `PASS`, `FAIL`, `PARTIAL`, or `NOT APPLICABLE`. Every result must include evidence (file, screen, test output, query result, or observed behavior). `NOT TESTED` is not `PASS`.
