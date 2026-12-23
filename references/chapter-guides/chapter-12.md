# Chapter 12 - Designing Distributed and Internet Systems

**Printed pages:** 417-450. **Primary skill:** `distributed-internet-architecture`.

## Role of this chapter

The architecture must support where processing occurs, where data reside, how components communicate and how users access the system across networks or the Internet. Design choices influence performance, availability, security, cost and operations.

## Main topics

- **Distributed design process/deliverables:** establish requirements and select a topology/architecture that fits workload and organizational structure.
- **LANs:** understand local network characteristics and the system components/services they connect.
- **Client/server:** allocate presentation, application and data responsibilities; evaluate network traffic, server load, data access and maintainability.
- **Cloud computing:** understand on-demand self-service, broad network access, resource pooling, rapid elasticity and measured service. Distinguish IaaS, PaaS and SaaS, and public/private cloud approaches. Evaluate availability, reliability, scalability, provider viability, security, privacy, compliance, openness, breadth of services and cost.
- **Middleware and multi-tier systems:** separate presentation, application processing and data responsibilities; middleware connects distinct components and devices.
- **Service-oriented architecture and web services:** define reusable services and contracts for integration; avoid service boundaries without a business or technical reason.
- **Internet design:** apply standards, site consistency, content management and navigation while considering users, sessions, security and operational management. The chapter also discusses trust signals (design quality, disclosure, current content), personalization versus user customization, persistent useful links, and the need to balance security with ease of use.
- **Advertising server case:** illustrates component-level design and management reporting in a web context.

## Engineering workflow

1. Identify users, locations, workload, data sources and external systems.
2. Draw component and deployment views with trust boundaries.
3. Compare LAN/client-server/cloud/service options against quality requirements.
4. Define service contracts, identity, authorization, errors, timeouts, retry/idempotency and versioning.
5. Specify backup/recovery, monitoring, security, data governance and operational ownership.
6. Test network failure, service unavailability, load, access controls and data synchronization.

## Expected outputs

Architecture decision records, deployment/topology diagram, component responsibilities, integration contracts, security boundaries, availability/performance assumptions and operations plan.

## Related chapters and skills

- Ch. 2: software and cloud sourcing.
- Ch. 5: feasibility and cost.
- Ch. 13-14: installation, operations and maintenance.
- Skills: `software-acquisition-reuse`, `project-planning-management`, `implementation-testing-deployment`, `systems-maintenance`.

## Page navigation

LAN pp. 419-420; client/server pp. 421-424; cloud pp. 425-431; SOA/web services pp. 432-433; Internet/site design pp. 434-440; case pp. 441-443.
