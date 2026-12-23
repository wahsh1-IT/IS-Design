# Chapter 14 - Maintaining Information Systems

**Printed pages:** 486-503. **Primary skill:** `systems-maintenance`.

## Role of this chapter

Maintenance is part of the systems development life cycle, not an informal afterthought. The chapter frames maintenance as changes that fix or enhance a system and describes a four-step maintenance process: obtain requests, transform requests into changes, design changes, and implement changes.

## Main topics

- **Maintenance process:** obtain and evaluate maintenance requests; translate approved requests into controlled changes; design and implement those changes with appropriate verification.
- **Corrective maintenance:** repair defects in system design, code or implementation. These requests can be urgent because defects may interrupt normal business operations.
- **Adaptive maintenance:** evolve system functionality to respond to changing business needs or migrate to a different operating environment.
- **Perfective maintenance:** add desired features or improve processing performance and interface usability.
- **Preventive maintenance:** make changes that reduce the likelihood of future system failure.
- **Maintainability:** ease with which software can be understood, corrected, adapted and enhanced. The chapter highlights latent defects, number of customers, documentation quality, maintenance personnel, tools and program structure as influencing factors.
- **Maintenance organization:** compare separate maintenance groups, combined development/maintenance groups and functional-unit maintenance arrangements; document handover and ownership.
- **Effectiveness measures:** track failure count, time between failures and failure type. Mean time between failures (MTBF) is the average interval between one identified system failure and the next; trends should be monitored rather than treated as a standalone quality guarantee.
- **Request control:** classify requests, assess severity and impact, prioritize work, authorize changes and track completion. Do not allow uncontrolled changes to bypass testing or release management.
- **Website maintenance:** maintain content and technical operation as the site, services and organizational needs evolve.

## Engineering workflow

1. Register the request with requester, date, affected system/version, observed behavior and business impact.
2. Reproduce the issue where possible; distinguish a defect, environment change, enhancement or preventive action.
3. Assess severity, urgency, affected users, security/privacy implications, dependencies, effort and risk.
4. Analyze impact on requirements, processes, data, interfaces, integrations, architecture, documentation and operations.
5. Decide priority and obtain authorization; record rejected, deferred and approved requests with rationale.
6. Design the change and update the affected baseline artefacts before implementation.
7. Implement in a controlled environment; run targeted tests and regression tests, then obtain acceptance where appropriate.
8. Release with backup/rollback arrangements, version/change records, user communication and monitoring.
9. Verify the expected business result, close the request and update documentation/knowledge for future maintainers.
10. Review trends in failure types, frequency and MTBF to identify recurring quality problems and improvement opportunities.

## Expected outputs

Maintenance request record, classification and priority, impact/risk assessment, authorization decision, updated design artefacts, change/test evidence, release and rollback record, updated documentation, closure note and maintenance metrics.

## Related chapters and skills

- Ch. 6: changed or newly discovered requirements.
- Ch. 9-12: impact on database, forms/reports, interfaces/dialogues and distributed/Internet architecture.
- Ch. 13: implementation, testing, installation, documentation and handover.
- Skills: `implementation-testing-deployment`, `requirements-engineering`, `distributed-internet-architecture`, `design-assurance-review`.

## Page navigation

Maintenance introduction/process pp. 486-488; types of maintenance and cost pp. 489-491; maintainability and its factors pp. 491-492; maintenance organization, effectiveness measures and MTBF pp. 492-494; request control/management pp. 494-497; website maintenance pp. 497-500. Use the exact subsection in the source copy for detailed figure/table interpretation.
