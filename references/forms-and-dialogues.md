# Forms, reports, interfaces and dialogues - practical playbook

This is an original operational checklist synthesized from Chapters 10 and 11. See `book-map.md` for printed page pointers.

## Form/report discovery card

- Name and ID
- Type: input form, inquiry/display form, operational report, summary report, analytical report, exception report or other
- Audience and user role
- User task / decision supported
- Trigger, frequency and relevant period
- Delivery: screen, print, PDF/export, mobile, email or other
- Data sources, joins, calculations, filters and authority
- Required actions and permissions
- Error cost and recovery requirements
- Accessibility, localization, privacy and retention concerns

## Layout principles

- Make purpose visible in title and primary action.
- Group fields that belong together and give groups meaningful headings.
- Put labels near their values; visually distinguish label, data, helper text and errors.
- Sequence input in the order users naturally complete the task.
- Use consistent alignment, spacing, typography and button placement.
- Avoid crowding and unnecessary decoration. Use whitespace to make relationships visible.
- Do not communicate status using color alone; include text/icon/shape cues.
- Make current record/context visible when editing or deleting data.

## Report principles

Choose a reporting pattern that matches the need: scheduled, key-indicator, exception, drill-down or ad-hoc. State the purpose and delivery cadence so the reader understands why the report exists.
- State title, period, generated date, filters, units, currency and scope.
- Use labels that stand alone when a page is printed or separated.
- Sort by a meaningful field and clearly show sort direction if it matters.
- Right-align numbers and align decimal places where useful; left-align text.
- Show totals only when the aggregation is meaningful and explain excluded/filtered values.
- Include comparison targets or prior-period values only if definitions are consistent.
- Repeat column headings on continuation pages and keep detail readable.
- Provide a detail table alongside a summary chart when users need both patterns and exact values.

## Interaction and dialogue checklist

- Define entry point, starting state and expected user goal.
- Provide predictable next/back/cancel/save/close/help behavior.
- Preserve unsaved work where possible and warn before losing it.
- Confirm destructive actions using enough record context to prevent wrong-record deletion.
- Show progress and completion; never silently ignore user actions.
- Define empty, loading, success, warning, validation-error and system-error states.
- Make field help local and task-specific; return users to their prior context after help.

## Data-entry checklist

- Do not request data already in the system or safely computable.
- Provide appropriate defaults; do not silently choose risky values.
- Show units and formatting examples.
- Specify requiredness, nullable behavior, allowed values and conditional rules.
- Use lookups for controlled references and allow search when lists are large.
- Retain correct values after validation errors.
- Provide a specific error message and a correction path.

## Usability test session

Give a participant a realistic task without telling them where to click. Observe task completion, time, errors, recovery, navigation, help use and satisfaction. Do not teach during the test unless the test is specifically measuring learnability/training. Record task conditions, participant profile, environment and any deviations so results can be interpreted.
