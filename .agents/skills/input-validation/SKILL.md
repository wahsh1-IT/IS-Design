---
name: input-validation
description: "Choose appropriate data-entry controls and define input validation, defaults, formats, field-level help, and actionable error handling."
license: MIT
metadata:
  project: IS Design
  version: "1.0.0"
---

# Input controls and validation

## Reference-reading protocol

Before making a chapter-grounded decision, read the matching chapter guide(s) below and then consult the exact subsection in the lawful textbook copy when a fine-grained rule, figure or table matters:

- `../../../references/chapter-guides/chapter-11.md`
- `../../../references/chapter-guides/chapter-10.md`
- Use `../../../references/book-map.md` for printed page navigation and `../../../references/principle-catalog.md` for cross-chapter rules.
- When this skill names a related skill, load that skill with OpenCode's native skill mechanism and read its instructions; do not assume merely mentioning its ID loaded it.
- Never quote or copy long textbook passages into outputs or repository files.


Use when designing data-entry forms, choosing widgets, specifying field behavior or preventing/correcting invalid input.

## Workflow

1. Define each field's meaning, source, data type, allowed values, required/optional status, unit, length/precision, default and dependency on other fields.
2. Choose a control that fits the number/type of options and the user context. Use searchable lookup for large changing reference lists; avoid free text where a controlled vocabulary is required.
3. Do not ask users to re-enter values already known or computed by the system. Provide sensible defaults only when safe and explainable.
4. Label fields clearly and place format/units/example text close to the input. Make optionality visible.
5. Specify validation tests as appropriate: class/composition, combinations, expected/reference values, missing data, pictures/templates, range, reasonableness, self-check digits, size and controlled values.
6. Validate at the right boundaries (client for immediate feedback, server/application for trust boundary, DB for persistent integrity). Never rely only on client-side validation for security or integrity.
7. Preserve valid entered data after an error. Identify the field and exact issue; offer a specific correction. Avoid blame, opaque codes and jargon.
8. Distinguish input error sources such as appending, truncating, transcribing and transposing characters; design checks where risks justify them.
9. Define null/blank/zero semantics and conditional requiredness explicitly.
10. Test boundary values, invalid formats, duplicate values, cross-field combinations, missing references and accessibility/keyboard behavior.

## Error message pattern

`What happened + where + expected condition + corrective action`. Example: "Enter a delivery date on or after the order date. The current value is earlier than the order date." Avoid exposing internal stack traces or sensitive data.

## Deliverables

Field specification, control mapping, validation matrix, defaults/nullability rules, error/help catalog and boundary test cases.

## Related skills

Load `forms-reports-design` and `interface-dialogue-design` when controls are part of a UI; `logical-physical-database` for persistent constraints; `usability-human-factors` for learnability/error recovery.

## Textbook navigation

Chapter 11, printed pp. 395-402: structuring data entry pp. 395-397; controlling input and validation tests pp. 397-399; feedback and help pp. 398-402. Chapter 10, pp. 360-365, for form formatting. See `../../../references/book-map.md`.

## Pitfalls

- Do not use a control just because it is easy to code.
- Do not encode business policy only in client-side scripts.
- Do not use a generic "invalid data" message when a specific correction is possible.
- Do not mistake missing, zero, empty string and unknown for the same state.
