# Chapter-to-skill coverage matrix

The book is organized as a systems development journey. Each chapter is represented by a primary specialist skill and one or more companion skills. The orchestrator chooses which of these to load for a specific task.

| Book chapter | Main coverage | Primary skill | Companion skills |
|---|---|---|---|
| 1 - Systems Development Environment | SDLC, waterfall, Agile, OOAD, process selection | `sdlc-method-selection` | `project-planning-management`, `requirements-engineering` |
| 2 - Origins of Software | Acquisition, outsourcing, COTS, software sourcing, reuse | `software-acquisition-reuse` | `project-planning-management`, `distributed-internet-architecture` |
| 3 - Managing the IS Project | Initiation, planning, execution, scheduling, Gantt, network, PERT | `project-planning-management` | `sdlc-method-selection`, `project-selection` |
| 4 - Project Identification and Selection | Strategy, IS planning, portfolio prioritization | `project-selection` | `project-planning-management` |
| 5 - Project Initiation and Planning | Economic/technical/operational feasibility, baseline project plan | `project-planning-management` | `software-acquisition-reuse`, `requirements-engineering` |
| 6 - Determining Requirements | Interviews, observation, document analysis, JAD, prototypes, Agile discovery | `requirements-engineering` | `process-modeling`, `conceptual-data-modeling` |
| 7 - Structuring Process Requirements | DFD, balancing, decision tables, use cases, activity, sequence, BPMN | `process-modeling` | `requirements-engineering`, `interface-dialogue-design` |
| 8 - Structuring Data Requirements | ER modeling, identifiers, cardinality, subtypes, business rules, class models | `conceptual-data-modeling` | `requirements-engineering`, `logical-physical-database` |
| 9 - Designing Databases | Relational mapping, normalization, integrity, physical design | `logical-physical-database` | `conceptual-data-modeling`, `input-validation` |
| 10 - Designing Forms and Reports | Form/report purpose, prototypes, format, tables/charts, usability | `forms-reports-design` | `input-validation`, `usability-human-factors` |
| 11 - Designing Interfaces and Dialogues | Interaction styles, layout, data entry, validation, feedback/help, navigation | `interface-dialogue-design` | `input-validation`, `usability-human-factors`, `forms-reports-design` |
| 12 - Distributed and Internet Systems | LAN, client/server, cloud, SOA, web services, Internet design | `distributed-internet-architecture` | `software-acquisition-reuse`, `project-planning-management` |
| 13 - System Implementation | Coding, seven test techniques, installation, documentation, training, support | `implementation-testing-deployment` | `design-assurance-review`, `systems-maintenance` |
| 14 - Maintaining Information Systems | Change requests, maintenance types, maintainability, website maintenance | `systems-maintenance` | `implementation-testing-deployment`, `requirements-engineering` |

## Cross-cutting skills

- `is-design-engineer`: selects and coordinates the relevant lifecycle and specialist skills.
- `usability-human-factors`: assesses users, tasks, systems and environments across forms, reports and interfaces.
- `design-assurance-review`: checks consistency, traceability, evidence and residual risk before and after implementation.

## Use of the matrix

A task may span multiple chapters. For example, a new sales report may require requirements (Ch. 6), data/process understanding (Ch. 7-9), report design and usability (Ch. 10), and testing (Ch. 13). Load the relevant specialists in one bounded pass; do not recursively load every companion skill.
