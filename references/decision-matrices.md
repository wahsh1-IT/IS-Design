# Design decision matrices

These are practical decision aids synthesized for this project. They are not quotations or replacement tables from the textbook.

## Development approach

| Situation | Candidate approach | Check before selecting |
|---|---|---|
| Stable scope, stable technology, sequential handoffs | Plan-driven / waterfall-like | Requirements stability, change cost, verification gates |
| Uncertain requirements, frequent feedback, incremental value | Agile / iterative | User availability, backlog ownership, test automation, architecture runway |
| Complex domain with objects/classes and collaboration behavior | OOAD techniques within an iterative or plan-driven lifecycle | Team skill, domain complexity, model consistency |
| Existing package meets most needs | Configure/acquire/reuse | Fit-gap, integration, customization cost, vendor risk, exit path |

Do not treat any lifecycle label as a substitute for project governance or verification.

## Requirements elicitation technique

| Need / condition | Technique candidates |
|---|---|
| Understand individual work and exceptions | Individual interviews and observation |
| Resolve conflicting viewpoints quickly | Facilitated group/JAD session |
| Learn what procedure actually happens | Direct observation and document/procedure analysis |
| Test uncertain workflow or screen behavior | Prototype and task-based review |
| Improve a broken end-to-end process | Process reengineering analysis |
| Requirements evolve during delivery | Continuous user involvement, prioritized backlog and iterative review |

Triangulate important requirements using more than one source where practical.

## Process model selection

| Question | Model |
|---|---|
| How does information move through processes and stores? | Data Flow Diagram (DFD) |
| What does an actor want to achieve with the system? | Use case and written use-case flow |
| How does work branch, loop or synchronize? | Activity diagram / BPMN process model |
| How do objects/components exchange messages over time? | Sequence diagram |
| Which conditions lead to which actions? | Decision table |

Do not mix diagram notations without naming the notation and legend.

## Database design

| Relationship / situation | Typical relational mapping |
|---|---|
| Regular entity | One relation with a stable primary key and attributes |
| 1:N | Put the one-side PK as FK on the many side |
| 1:1 | Place an FK on the side that best represents optionality/ownership; enforce uniqueness; document alternative |
| M:N | Create an associative relation; include participant FKs and relationship attributes |
| Weak entity | Include owner PK in dependent key, or use a surrogate key while preserving owner/partial-key uniqueness |
| Unary 1:N | Self-referencing FK |
| Unary M:N | Associative relation with two role-specific FKs to the same entity |
| Supertype/subtype | Shared supertype relation plus subtype relations, or another documented mapping strategy |

Always verify uniqueness, optionality, delete/update behavior, and business rules. A foreign key alone does not enforce every cardinality rule.

## Data normalization

1. Identify candidate keys and all attributes.
2. Establish functional dependencies from business meaning, not just sample repetition.
3. Confirm atomic values and relation properties for 1NF.
4. For composite keys, remove partial dependencies to reach 2NF.
5. Remove non-key-to-non-key transitive dependencies to reach 3NF.
6. Check lossless decomposition and dependency preservation where possible.
7. Only then assess physical performance and justified denormalization.

The textbook's core normalization treatment is in Chapter 9, printed pp. 318-321.

## Table versus graph

| User task | Preferred display |
|---|---|
| Look up an exact value, compare precise records, inspect details | Table |
| See a trend over time | Line graph |
| Compare categories or series | Bar/column graph |
| Inspect distribution or composition | Suitable distribution/composition chart when it communicates more clearly than a table |
| Need both precise values and pattern | Summary chart plus accessible detail table |

Choose based on task and audience, not decoration.

## Input control selection

| Data / choice | Control candidates | Validation |
|---|---|---|
| Short free text | Text field | Required, length, allowed character/format rules |
| Long narrative | Multiline text area | Length and content rules; avoid arbitrary constraints |
| One choice from a small fixed set | Radio group or select | Must match the authoritative option set |
| Multiple independent choices | Checkboxes | Enforce allowed combinations and limits |
| Date/time | Date/time picker plus typed entry where useful | Valid calendar value, range, timezone/meaning |
| Numeric quantity | Numeric field/stepper | Type, range, precision, unit, reasonableness |
| Related database record | Searchable lookup/autocomplete | Existing record, permission, duplicate disambiguation |
| Boolean state | Checkbox or clear toggle | Clear on/off meaning and default |

Do not use a dropdown for a long, frequently changing set without search. Do not make a control's visual affordance disagree with its behavior.

## Deployment choice

| Strategy | Operational effect |
|---|---|
| Direct | Fast transition, higher cutover risk; requires strong readiness and rollback |
| Parallel | Old and new run together; lower transition risk but extra cost and reconciliation work |
| Single-location | Pilot at one site before broad rollout; useful for multi-site organizations |
| Phased | Deploy by module, function or group; requires interface and data compatibility between phases |

Choose according to risk, criticality, training, data migration, location count and rollback capability.
