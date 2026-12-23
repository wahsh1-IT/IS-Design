# Cross-chapter engineering principles

Each rule is written in original language and paired with a navigation pointer. Use the book-map to refine the exact passage when citing it.

## Systems development and projects

- Treat systems development as a coordinated organizational change, not simply a coding task. (Ch. 1, pp. 3-14)
- Select a development approach that fits uncertainty, organizational readiness, risk and user involvement. (Ch. 1, pp. 15-23)
- Compare build, buy, outsource and reuse options using fit, total cost, integration, support and risk. (Ch. 2, pp. 26-40)
- Establish project ownership, scope, deliverables, dependencies, milestones, risks, communications and control. (Ch. 3, pp. 46-71)
- Prioritize proposed systems against organizational strategy and scarce resources. (Ch. 4, pp. 88-103)
- Assess feasibility before committing: economic, technical and other organizational/operational concerns. (Ch. 5, pp. 114-126)

## Requirements and analysis models

- Combine elicitation techniques; stated procedures, observed work and stakeholder interviews may reveal different aspects of a process. (Ch. 6, pp. 150-166)
- Requirements should be clear, testable, prioritized, traceable and validated with users. (Ch. 6, pp. 147-179)
- DFDs describe movement and transformation of data; maintain balancing and consistency during decomposition. (Ch. 7, pp. 184-202)
- Use decision tables where combinations of conditions drive actions. (Ch. 7, pp. 203-205)
- Use cases describe actor goals and system responses; alternate and exception flows matter. (Appendix 7A, pp. 217-231)
- Activity/BPMN models clarify process flow; sequence diagrams clarify time-ordered interactions. (Appendices 7B-7D, pp. 232-252)
- Conceptual ER modeling should capture entities, attributes, identifiers, relationship degree, cardinality, associative entities, subtypes and business rules. (Ch. 8, pp. 261-278)

## Database design

- A well-structured relation minimizes unnecessary redundancy and supports consistent insert, update and delete operations. (Ch. 9, p. 317)
- Functional dependencies are business constraints; sample rows can disprove a dependency but do not establish it alone. (Ch. 9, pp. 319-320)
- 2NF removes non-key dependencies on only part of a composite candidate key. (Ch. 9, p. 320)
- 3NF removes transitive dependencies between non-key attributes. (Ch. 9, pp. 320-321)
- Map ER relationships according to degree and cardinality; M:N relationships require an associative relation in the relational model. (Ch. 9, pp. 322-326)
- Enforce referential integrity, domain/type/range and nullability rules at suitable layers. (Ch. 9, pp. 331-334)
- Consider physical layout and indexing for workload needs only after the logical model is sound. Denormalization trades update consistency for access patterns and must be justified. (Ch. 9, pp. 331-342)

## Forms and reports

- A form usually supports entry/display for one business item or record; a report presents predefined information for reading across a set of records. (Ch. 10, pp. 353-355)
- Begin with the users, purpose, timing, delivery/use location and audience size. (Ch. 10, pp. 355-356)
- Prototype, evaluate with users, refine, and document the design specification. (Ch. 10, pp. 355-359)
- Use clear titles, meaningful labels, logical grouping, consistent formatting, appropriate white space and readable hierarchy. (Ch. 10, pp. 360-363)
- Use color and highlighting sparingly to convey meaning; ensure the design remains understandable without color. (Ch. 10, pp. 362-365)
- Format text with familiar casing, punctuation, spacing and readable alignment. (Ch. 10, pp. 365-367)
- Label tables clearly, align numeric values consistently, sort meaningfully, repeat headings across pages, and leave enough white space. (Ch. 10, pp. 365-369)
- Prefer a table for precise lookup; use charts for trends, patterns and high-level comparisons. (Ch. 10, pp. 368-370)
- Evaluate usability in context: users, tasks, system and environment affect success. (Ch. 10, pp. 371-372)

## Interfaces and dialogues

- Interface design concerns how users exchange information with the system; dialogue design concerns the sequence of those interactions. (Ch. 11, pp. 381-382)
- Select an interaction style (command, menu, form, object/icon, natural language) to fit task frequency, user skill and context. (Ch. 11, pp. 382-390)
- Use consistent layout, clear grouping, predictable flow, navigation and user control. (Ch. 11, pp. 392-396)
- Avoid asking users to re-enter known or computed information; provide appropriate defaults, units, replacement options, captions, formats and contextual help. (Ch. 11, pp. 395-397)
- Validate data using suitable tests: type/composition, combinations, expected values, missing data, templates, range, reasonableness, check digits, size and standard values. (Ch. 11, pp. 397-399)
- Feedback and error messages should identify the problem in user terms and suggest a next action. Help should be simple, organized and example-driven. (Ch. 11, pp. 398-402)
- Dialogue design should consider consistency, shortcuts/sequence, feedback, closure, error handling, reversal, control and ease. (Ch. 11, pp. 403-406)
- Build prototypes and assess the dialogue sequence with representative users. (Ch. 11, pp. 404-409)

## Architecture, implementation and operation

- Select LAN, client/server, cloud, service-oriented and Internet approaches based on workload, coupling, availability, security, data governance and operating constraints. (Ch. 12, pp. 419-440)
- Plan coding, testing, installation, documentation, training and support as explicit implementation activities. (Ch. 13, pp. 454-473)
- Build a test strategy that traces to requirements and covers component, integration, system, performance/security as appropriate, and user acceptance. (Ch. 13, pp. 457-463)
- Select installation strategy based on transition risk and organizational readiness; plan rollback and data reconciliation. (Ch. 13, pp. 464-467)
- Treat maintenance as a managed lifecycle: classify, authorize, implement, test, release, document and monitor changes. (Ch. 14, pp. 486-500)

## Modern engineering extensions

The following complement the textbook and must not be attributed to the 2017 edition unless a relevant passage is separately verified:

- WCAG-based accessibility checks, semantic HTML, keyboard-only workflows and assistive-technology testing.
- Threat modeling, privacy-by-design, least privilege, secure defaults, secrets management and dependency risk review.
- Responsive layout, design tokens, component libraries and visual regression testing.
- Observability, structured logs, backups/restore drills, incident response and operational SLOs.
- Automated CI/CD, infrastructure as code and continuous delivery practices.
