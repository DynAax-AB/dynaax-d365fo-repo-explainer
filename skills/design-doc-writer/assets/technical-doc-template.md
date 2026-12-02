# Technical design: <name>

> Generated from static reading of <sources> on <date>; not compiled or executed.

| | |
|---|---|
| Model and package | |
| Requirement reference | To be completed by project lead |
| Developer | To be completed by lead developer |
| Status | Draft |

## 1. Purpose

<What the code does, in two or three sentences, from the code itself. The
business reason it exists is `To be completed by process owner` unless the
user supplied it.>

## 2. Scope

**In scope:** <the elements this document covers>

**Out of scope:** <related elements not covered, and why>

## 3. Solution overview

```mermaid
flowchart LR
  A[Entry point] --> B[Controller or service] --> C[(Tables)]
```

<How it starts (menu item, service operation, event, another class), and
the main steps.>

## 4. Elements

| Element | Type | New or extension | Purpose | Source file |
|---|---|---|---|---|

## 5. Data model

| Table | Fields added or used | Read or written | Indexes | Notes |
|---|---|---|---|---|

## 6. Logic

<Per main method: inputs, steps, outputs, and where transactions start and
end. Quote method names, not whole methods.>

## 7. Extensions of standard

| Target object | Mechanism | What changes | Calls next? | Source file |
|---|---|---|---|---|

## 8. Security

| Entry point | Privilege | Duty | Role |
|---|---|---|---|

<Write "not found in the supplied code" for any duty or role you can't see.>

## 9. Integrations

| Direction | Mechanism | Counterpart | Trigger | Source file |
|---|---|---|---|---|

## 10. Error handling and logging

<What is caught, what is logged and where, what the user sees, what is
retried and what isn't.>

## 11. Performance considerations

<Loops over large tables, calls inside loops, calls to other systems inside
or outside transactions. Facts from the code only.>

## 12. Deployment notes

<Database synchronization for new tables or fields, new labels, privileges
to add to duties or roles, dependencies on other packages.>

## 13. Test notes

To be completed by tester.

## 14. Verification needed

| # | Assumption or gap | Who can confirm |
|---|---|---|
