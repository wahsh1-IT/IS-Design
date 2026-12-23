# Design review checklist

Mark each item `PASS`, `FAIL`, `PARTIAL`, `NOT APPLICABLE` or `NOT TESTED`; attach evidence.

## Requirements and traceability
- [ ] Scope, users and goals are clear.
- [ ] Requirements are testable and have owners/sources.
- [ ] Assumptions and business rules are explicit.
- [ ] Models, screens, reports and tests trace to requirements.

## Process and data
- [ ] Process models use declared notation and are balanced/consistent.
- [ ] Entities, keys, relationships, cardinality and optionality are justified.
- [ ] Functional dependencies come from business rules, not sample repetition alone.
- [ ] Normalization and integrity constraints are evidenced.

## Form/report/interface
- [ ] Title, audience, task and context are clear.
- [ ] Field controls and validation match data meaning.
- [ ] Labels, grouping, hierarchy, formatting and units are clear.
- [ ] Navigation, feedback, help and recovery are consistent.
- [ ] Table/chart choices match the reader's task.
- [ ] Color is not the only carrier of meaning.

## Architecture, implementation and operations
- [ ] Security/privacy and failure boundaries are considered.
- [ ] Performance/availability assumptions are testable.
- [ ] Backup, rollback, training and support are planned.
- [ ] Tests cover normal, boundary, invalid and recovery paths.
- [ ] Maintenance ownership and change process are defined.

## Findings

| ID | Severity | Evidence | Impact | Recommendation | Owner | Retest/status |
|---|---|---|---|---|---|---|
