# Skill routing and dependency matrix

The master skill should load the smallest set that can complete the user's deliverable. The graph below is a recommended dependency map, not a requirement to load every connected skill.

| Skill ID | Main responsibility | Common companion skills |
|---|---|---|
| is-design-engineer | Route and govern the end-to-end engagement | Load task-specific skills only |
| sdlc-method-selection | Lifecycle and method selection | project-selection, project-planning-management |
| software-acquisition-reuse | Build/buy/outsource/reuse assessment | project-planning-management, distributed-internet-architecture |
| project-selection | Portfolio fit and project prioritization | sdlc-method-selection, project-planning-management |
| project-planning-management | Feasibility, plans, schedules, risks | project-selection, requirements-engineering, implementation-testing-deployment |
| requirements-engineering | Elicitation, specification and validation | process-modeling, conceptual-data-modeling, project-planning-management |
| process-modeling | DFD, use case, activity, sequence, BPMN, decision tables | requirements-engineering, conceptual-data-modeling |
| conceptual-data-modeling | ER and conceptual data model | requirements-engineering, logical-physical-database |
| logical-physical-database | Relational schema, normalization and physical DB | conceptual-data-modeling, design-assurance-review |
| forms-reports-design | Form/report content and presentation | requirements-engineering, input-validation, interface-dialogue-design, usability-human-factors |
| interface-dialogue-design | Interaction styles, layout and dialogue sequence | forms-reports-design, input-validation, usability-human-factors, process-modeling |
| input-validation | Controls, field behavior and validation | forms-reports-design, interface-dialogue-design, usability-human-factors |
| usability-human-factors | Usability and user/task/context evaluation | forms-reports-design, interface-dialogue-design |
| distributed-internet-architecture | LAN/client-server/cloud/SOA/Internet choices | sdlc-method-selection, project-planning-management, implementation-testing-deployment |
| implementation-testing-deployment | Coding readiness, tests, rollout, documentation/training | requirements-engineering, design-assurance-review, systems-maintenance |
| systems-maintenance | Change, correction, adaptation and evolution | implementation-testing-deployment, requirements-engineering |
| design-assurance-review | Independent pre/post design quality review | All relevant specialist skills; avoid loading irrelevant skills |

## Bounded companion-loading rule

- A specialist may recommend companion skills, but must not recursively demand every skill in the graph.
- Load each skill at most once per task.
- If a specialist's instruction conflicts with the master, follow the user's explicit scope and the more specific technical rule; record the conflict.
- For a narrow design-only task, do not load project selection or feasibility unless technology/project scope is genuinely in question.
- For a database-only task, typically load conceptual data modeling + logical/physical database + review.
- For a form/report task, typically load forms/reports + input validation + usability; add interface/dialogue when navigation or interaction flow is in scope.
