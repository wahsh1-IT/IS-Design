---
name: distributed-internet-architecture
description: "Choose and design LAN, client/server, cloud, service-oriented, web-service and Internet-system architectures based on requirements, workload, security and operations."
license: MIT
metadata:
  project: IS Design
  version: "1.0.0"
---

# Distributed and Internet systems architecture

## Reference-reading protocol

Before making a chapter-grounded decision, read the matching chapter guide(s) below and then consult the exact subsection in the lawful textbook copy when a fine-grained rule, figure or table matters:

- `../../../references/chapter-guides/chapter-12.md`
- Use `../../../references/book-map.md` for printed page navigation and `../../../references/principle-catalog.md` for cross-chapter rules.
- When this skill names a related skill, load that skill with OpenCode's native skill mechanism and read its instructions; do not assume merely mentioning its ID loaded it.
- Never quote or copy long textbook passages into outputs or repository files.


Use when the system spans multiple machines, sites, services, cloud environments, web users or external systems.

## Workflow

1. Gather workload, user/location, latency, availability, scalability, data residency, security, integration, offline and operational requirements.
2. Map components and responsibilities: presentation, application/business logic, data, integration, identity, logging and external services.
3. Compare LAN and client/server options where relevant. State where processing and data reside and what happens when network links fail.
4. Evaluate cloud characteristics and service responsibilities: on-demand self-service, broad network access, resource pooling, rapid elasticity and measured service. Distinguish IaaS (infrastructure primitives), PaaS (application platform) and SaaS (provider-hosted application); assess public/private or hybrid deployment choices.
5. Document shared responsibility, access control, encryption, backup/recovery, monitoring, cost controls, portability and provider dependency. Do not assume outsourcing infrastructure removes the organization's governance responsibilities.
6. Use middleware, multi-tier client/server or service-oriented architecture/web services where separation, reuse, loose coupling and integration justify the added complexity.
7. Define contracts: endpoints, message schemas, authentication, authorization, retries, timeouts, idempotency, error handling, versioning and observability.
8. For Internet systems, consider standards, consistency, content/site management, navigation, user sessions, personalization, accessibility and security.
9. Create a deployment/topology diagram and record major architecture decisions and trade-offs.
10. Validate with workload tests, failure scenarios, security review and operational readiness checks.

## Deliverables

Context and container/component views, deployment diagram, data-flow/security boundaries, integration contracts, availability/scaling assumptions, operational model, cost/risk register and architecture decision records.

## Related skills

Load `requirements-engineering` for quality and integration requirements; `project-planning-management` for feasibility/cost/risk; `software-acquisition-reuse` for cloud/vendor decisions; `implementation-testing-deployment` for migration and deployment; `systems-maintenance` for operations and change.

## Textbook navigation

Chapter 12, printed pp. 417-450: LAN pp. 419-420; client/server pp. 421-424; cloud pp. 425-431; SOA and web services pp. 432-433; Internet fundamentals/site consistency/management pp. 434-440. See `../../../references/book-map.md`.

## Pitfalls

- Do not select cloud or microservices by fashion.
- Do not ignore network failure, identity, data governance or cost growth.
- Do not design retries without thinking about duplicate operations.
- Do not rely on perimeter security alone.
