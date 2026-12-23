# Example: fictional clinic management system

This is an invented teaching example, not a template to copy without validating local clinic rules.

## Context

A small outpatient clinic wants to schedule appointments, maintain patient records, document encounters, issue prescriptions and provide management reports. It has reception staff, clinicians, a clinic manager and an external laboratory partner.

## Example requirement IDs

- REQ-001: Reception staff can register a patient and retrieve an existing patient without creating a duplicate.
- REQ-002: Reception staff can schedule, reschedule and cancel an appointment for a patient with an available clinician.
- REQ-003: A clinician can document an encounter associated with the patient and appointment.
- REQ-004: A clinician can issue a prescription containing one or more medication lines.
- REQ-005: Managers can review appointment volume by date range and clinician.
- NFR-001: Access to clinical notes is restricted by role and recorded in an audit trail.
- NFR-002: The clinic can recover data from a tested backup according to an agreed recovery objective.

## Example business rules to validate

- BR-001: Every appointment belongs to exactly one patient and one clinician.
- BR-002: An appointment has one status from an approved status set.
- BR-003: A clinician may not have overlapping confirmed appointments, unless an approved exception policy exists.
- BR-004: A prescription belongs to one encounter and has one or more prescription lines.
- BR-005: A prescription line references one medication catalogue item or a documented free-text exception.

Do not assume clinical policy, prescribing authority or legal retention periods; obtain them from accountable local sources.

## Example process sketch

Patient registration -> duplicate search -> create/update profile -> appointment request -> availability check -> confirm booking -> encounter -> clinical documentation -> optional prescription -> close encounter -> operational reporting.

Exception paths include duplicate patient, no availability, cancellation, no-show, clinician unavailable, invalid prescription item and external lab failure.

## Example conceptual entities

Patient, Clinician, Appointment, Encounter, Prescription, PrescriptionLine, Medication, UserAccount, Role, AuditEvent. A clinician-to-specialty relationship may be M:N if the real clinic rules support it. An appointment can produce no encounter (cancel/no-show), so do not force an encounter row prematurely.

## Example form/report inventory

- Patient registration form: identity/contact and duplicate-check flow.
- Appointment form: patient, clinician, date/time, reason, status and availability feedback.
- Encounter form: visit context and authorized clinical fields.
- Prescription form: medication lookup, dosage instruction, quantity and validation.
- Daily schedule report: exact appointment list for staff.
- Management report: appointment counts and status rates by clinician/date range.

## Learning point

A plausible entity list is not a validated schema. Confirm identifiers, cardinalities, clinical rules, privacy roles, retention and exception handling before implementation.
