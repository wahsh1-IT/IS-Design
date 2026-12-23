---
name: software-acquisition-reuse
description: "Evaluate software sourcing, package acquisition, outsourcing, custom development and reuse options with fit-gap, cost, integration and lifecycle risk analysis."
license: MIT
metadata:
  project: IS Design
  version: "1.0.0"
---

# Software sourcing, acquisition and reuse

## Reference-reading protocol

Before making a chapter-grounded decision, read the matching chapter guide(s) below and then consult the exact subsection in the lawful textbook copy when a fine-grained rule, figure or table matters:

- `../../../references/chapter-guides/chapter-02.md`
- Use `../../../references/book-map.md` for printed page navigation and `../../../references/principle-catalog.md` for cross-chapter rules.
- When this skill names a related skill, load that skill with OpenCode's native skill mechanism and read its instructions; do not assume merely mentioning its ID loaded it.
- Never quote or copy long textbook passages into outputs or repository files.


Use when deciding whether to build, buy, outsource, configure, reuse or adopt an existing software product/service.

## Workflow

1. Define required capabilities, constraints, user groups, integration points, data ownership, security/privacy needs, availability and expected lifetime.
2. Identify viable sourcing options: in-house development, commercial/off-the-shelf package, open-source software, outsourcing/contract development, cloud service, reuse of existing components, or hybrid.
3. Perform a fit-gap analysis: required capability, available capability, configuration, customization, workaround, or unsupported gap.
4. Compare total lifecycle cost, not just purchase price: acquisition, implementation, migration, integration, training, operation, support, upgrades, customization and exit/migration cost.
5. Assess vendor/community health, service commitments, roadmap, licensing, security practices, data portability, lock-in, continuity, support and contract terms.
6. Validate claims using trials, references, demonstrations, test datasets, security review and contractual evidence. Do not accept marketing claims as proof.
7. Recommend an option with a weighted decision matrix and documented assumptions.

## Required deliverables

- Options register
- Fit-gap matrix
- Total-cost and benefit assumptions
- Technical/integration assessment
- Vendor/community and support assessment
- Legal/licensing/data-portability questions for specialist review
- Proof-of-concept and acceptance criteria
- Recommendation and exit strategy

## Related skills

Load `project-planning-management` for feasibility and project plan impact; `distributed-internet-architecture` for hosting, services and integration; `implementation-testing-deployment` for package acceptance, migration and deployment.

## Textbook navigation

Chapter 2, printed pp. 26-43: acquisition pp. 26-37; outsourcing p. 27; software sources pp. 28-34; package selection pp. 34-37; validation and reuse pp. 37-40. See `../../../references/book-map.md`.

## Pitfalls

- Do not choose a package based only on feature count or brand familiarity.
- Do not assume open source means free to operate or free of license obligations.
- Do not outsource accountability for business outcomes or data governance.
- Do not customize a package before checking whether configuration or process change is safer.
