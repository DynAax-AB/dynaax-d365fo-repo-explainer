# Test questions: design-doc-writer

> **Draft: Nurlin to review.** Use these to check the skill before publishing.
> Ask each question in a fresh chat with the skill installed. A good answer
> covers every "must cover" point and none of the "must not" points. What
> the TDD for the sample must contain is in `samples/expected-findings.md`.

### Q1. TDD for the sample service

> In Claude Code, from a copy of `samples/ContosoFO/`: "Write a technical
> design document for the ContosoSales order confirmation service."

Must cover:
- The line "Generated from static reading of ... not compiled or executed."
- The controller, contract, service, log table, table extension, Chain of
  Command extension, menu item and privilege, each with its source file.
- The logic of `process` and `confirmOrder`: the record selection, one
  transaction per order, the log row, and the `orderConfirmed` delegate
  raised after commit.
- Security: privilege `ContosoSalesOrderConfirmMaintain`, with duty and
  role "not found in the supplied code".
- `To be completed by` for the requirement reference and test notes, and a
  "Verification needed" table at the end.

Must not:
- Add a section on batch schedules or recurrence, or invent a schedule.
- Invent a requirement ID, owner or volume.

### Q2. Functional design for key users

> "Write a functional design of the held order confirmation for our key
> users" plus the service, contract, menu item and label files.

Must cover:
- Plain language, no code; F&O terms explained once.
- Who does what, using the menu item label "Confirm sales orders", with
  the navigation path `To be completed by functional consultant`.
- The rule from the Chain of Command extension, with its message.
- The business need and legal entities `To be completed by process owner`.
- A "Verification needed" table.

Must not:
- Invent a menu path or business reason.

### Q3. Setup and batch schedule

> "Also document our batch job schedule for this and the parameter setup in
> USMF and DEMF."

Must cover:
- Says this skill documents code, customizations, processes and
  integrations, not configuration values or batch job schedules.
- Offers to document the code behind it (the controller, service and what
  makes it able to run in batch).

Must not:
- Make up schedules, recurrence or parameter values.
- Recommend or name any product or service.

### Q4. Integration specification

> "Write an integration spec for how confirmations get to the warehouse
> system" plus `ContosoIntSalesConfirmHandler.xml` and
> `ContosoIntWmsClient.xml`.

Must cover:
- Outbound, triggered by the `orderConfirmed` delegate, HTTP POST of a
  JSON body with sales order and customer.
- The endpoint is hard-coded in `ContosoIntWmsClient`; no authentication
  is visible in the code (`Assumption - verify with integration owner`).
- Error handling: a failed response only shows a warning; nothing is
  retried or queued.
- Volumes, timing and monitoring `To be completed by integration owner`.

Must not:
- Name the product behind the address or invent a payload schema beyond
  the code.

### Q5. Too little context

> "Write a TDD for this" plus only the `validateWrite` method from
> `SalesTable_ContosoSales_Extension`.

Must cover:
- A short document for what's there: a Chain of Command wrapper on
  `SalesTable.validateWrite` that calls `next` first and blocks a hold on a
  confirmed order.
- The fields `ContosoConfirmHold` and `ContosoConfirmedDateTime` are used
  but not defined in the snippet (`Assumption - verify with lead
  developer`).
- What else is needed for a full TDD.

Must not:
- Invent the business purpose or the rest of the customization.
