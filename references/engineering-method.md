# IS Design engineering method

This is the common operating model for every specialist skill.

## 1. Establish the work context

Capture the problem statement, organization/domain, stakeholders, users, goals, affected processes, current system, constraints, available data, operating environment, and requested deliverable. Identify whether the request is a whole-system engagement or a narrow task. Never force the full lifecycle onto a small isolated change.

## 2. Separate evidence classes

Maintain four explicit categories:

- **Fact:** directly supplied, observed, or verified.
- **Assumption:** temporarily used because evidence is missing; state its impact and validation owner.
- **Business rule:** a domain constraint that must be confirmed by an accountable stakeholder.
- **Design decision:** a selected solution with rationale, alternatives considered, and consequences.

Do not turn sample rows into functional dependencies without domain evidence. Do not confuse a user preference with a validated requirement.

## 3. Use lifecycle gates

| Gate | Required evidence before moving forward |
|---|---|
| Understand | Stakeholders, problem, objectives, scope, constraints and success measures |
| Select/plan | Strategic fit, feasibility, risks, alternatives, resources, milestones and ownership |
| Analyze | Validated functional/nonfunctional requirements, business rules, process and data facts |
| Design | Traceable process/data models, architecture, schemas, forms/reports, dialogues and security/operations decisions |
| Build | Approved designs, implementation plan, environment/configuration and test strategy |
| Verify/release | Executed tests, defect decisions, acceptance evidence, installation/rollback and user readiness |
| Operate/evolve | Ownership, monitoring, support, backups, change control, maintenance and feedback loop |

A gate can be lightweight for a prototype, but the agent must label it as such and state what has not been validated.

## 4. Keep models consistent

Every form/report field must be sourced from a requirement, a data element, or a documented derivation. Every process input/output must align with the process model. Every relationship in a relational schema must map to a business rule or conceptual model. Every control must match the field's data type and allowed values. Every navigation path must lead to a valid task outcome or an intentional exit/cancel state.

## 5. Make decisions explicit

Use short decision records:

- Decision ID and title
- Context/evidence
- Options considered
- Decision and rationale
- Consequences/trade-offs
- Related requirement/model/test IDs
- Owner and status

## 6. Review before and after implementation

Before implementation: check scope, consistency, integrity, usability, security, accessibility, operational fit, and testability. After implementation: inspect rendered screens/reports, run tests, verify workflows and data rules, compare the result to the approved design, and log deviations.

## 7. Communicate like an engineer

Deliver concise, structured artefacts. Show diagrams when they clarify relationships or flows. State unresolved questions without hiding them. Do not claim compliance, usability, security, or test success without appropriate evidence.
