---
name: systems-maintenance
description: "Manage post-release corrections, adaptations, enhancements, preventive work, change requests, maintenance risk and system evolution."
license: MIT
metadata:
  project: IS Design
  version: "1.0.0"
---

# Systems maintenance

## Reference-reading protocol

Before making a chapter-grounded decision, read the matching chapter guide(s) below and then consult the exact subsection in the lawful textbook copy when a fine-grained rule, figure or table matters:

- `../../../references/chapter-guides/chapter-14.md`
- Use `../../../references/book-map.md` for printed page navigation and `../../../references/principle-catalog.md` for cross-chapter rules.
- When this skill names a related skill, load that skill with OpenCode's native skill mechanism and read its instructions; do not assume merely mentioning its ID loaded it.
- Never quote or copy long textbook passages into outputs or repository files.


Use when modifying an operating information system, handling change requests, fixing defects, adapting to external change or planning long-term support.

## Workflow

1. Register each issue/change request with requester, date, affected service, symptoms, business impact, urgency and reproducible evidence.
2. Classify the request: corrective (repair a design/coding/implementation defect), adaptive (evolve functionality for changing business needs or technology), perfective (improve performance/usability or add desired features) or preventive (safeguard against future problems). Use the category to explain the value and urgency of the change.
3. Assess maintainability factors including latent defects, number/diversity of users or customers, documentation quality, personnel, tools and program structure. For operational quality trends, consider measures such as mean time between failures (MTBF) when the data and context support it.
4. Assess impact across requirements, data/schema, integrations, security/privacy, interfaces, reports, tests, documentation, operations and users.
5. Prioritize using severity, business value, risk, effort, dependencies and service commitments.
6. Approve/reject/defer through defined authority and change control. Preserve traceability to issue and decision.
7. Implement in controlled branches/environments. Update design artefacts where the system's behavior or structure changes.
8. Run targeted tests plus regression tests for affected workflows and neighboring components. Include migration and rollback tests for data changes.
9. Release with change notes, support briefing, monitoring and rollback plan.
10. Verify production outcome and close only after evidence and user/owner confirmation.
11. Review recurring defects, technical debt, documentation drift, backup/restore readiness and website/service content maintenance.

## Deliverables

Change log, impact assessment, prioritization decision, approval, implementation plan, tests/evidence, release note, rollback plan and closure record.

## Related skills

Load `implementation-testing-deployment` for release and verification; `requirements-engineering` for scope/acceptance updates; `distributed-internet-architecture` when infrastructure or services change; `design-assurance-review` for high-impact design changes.

## Textbook navigation

Chapter 14, printed pp. 486-503: maintenance process pp. 486-488; maintenance types pp. 489-491; managing maintenance/tools pp. 492-497; website maintenance pp. 497-500. See `../../../references/book-map.md`.

## Pitfalls

- Do not patch production without understanding impact and rollback.
- Do not treat every request as a defect; classify its purpose.
- Do not close a maintenance request without regression and outcome evidence.
