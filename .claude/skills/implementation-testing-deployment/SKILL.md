---
name: implementation-testing-deployment
description: "Prepare implementation, coding, test strategy, acceptance, installation, migration, documentation, user training and support for an information system."
license: MIT
metadata:
  project: IS Design
  version: "1.0.0"
---

# Implementation, testing and deployment

## Reference-reading protocol

Before making a chapter-grounded decision, read the matching chapter guide(s) below and then consult the exact subsection in the lawful textbook copy when a fine-grained rule, figure or table matters:

- `../../../references/chapter-guides/chapter-13.md`
- Use `../../../references/book-map.md` for printed page navigation and `../../../references/principle-catalog.md` for cross-chapter rules.
- When this skill names a related skill, load that skill with OpenCode's native skill mechanism and read its instructions; do not assume merely mentioning its ID loaded it.
- Never quote or copy long textbook passages into outputs or repository files.


Use when moving from approved design to working software, verifying behavior, installing a release or preparing users and support teams.

## Workflow

1. Confirm design baseline, requirements, architecture, data model, acceptance criteria and known risks.
2. Plan coding/build, configuration, version control, environments, dependencies, data migration, integration and configuration management.
3. Create a master test plan linked to requirements and risks. Structure it with an introduction, overall plan, testing requirements, procedure/change control and test-specific plans with pass criteria. Include component, integration, system, security, performance/reliability, usability, regression and user acceptance tests as appropriate.
4. When applying the textbook's seven test techniques, distinguish the categories precisely: manual static inspection; automated static syntax checking; manual dynamic walkthrough and desk checking; automated dynamic unit, integration and system testing. These are complementary techniques, not seven interchangeable test levels.
5. Design test cases with preconditions, test data, steps, expected result, actual result and evidence. Cover normal, boundary, invalid, permission and failure/recovery paths.
6. Execute tests in controlled environments. Record defects with severity, reproduction steps, owner, status and retest evidence.
7. Conduct user acceptance with representative users and authorized business owners. Record approval, conditions and deferred defects.
8. Plan installation strategy: direct, parallel, single-location/pilot or phased. Justify against risk, cost, criticality, site count and rollback ability.
9. Plan migration reconciliation, backups, rollback, monitoring, cutover communications and support coverage.
10. Produce technical/user documentation, training and support processes. Verify readiness before go-live.
11. After release, monitor behavior, incidents, feedback and unresolved risks; hand over to maintenance ownership.

## Deliverables

Implementation plan, environment/configuration notes, test strategy and cases, execution evidence, defect log, acceptance record, migration/cutover/rollback plan, training materials, user/technical documentation and support handover.

## Related skills

Load `requirements-engineering` for traceability; `design-assurance-review` before/after; `distributed-internet-architecture` for topology and deployment; `systems-maintenance` for change ownership.

## Textbook navigation

Chapter 13, printed pp. 453-485: implementation/coding pp. 454-457; testing pp. 457-463; installation pp. 464-467; documentation, training and support pp. 468-473; organizational/security issues pp. 474-477; WebStore testing/deployment pp. 478-480. See `../../../references/book-map.md`.

## Pitfalls

- Do not equate successful compilation with system acceptance.
- Do not call tests passed without execution evidence.
- Do not deploy without migration validation, backup and rollback considerations.
- Do not treat training and support as optional afterthoughts.
