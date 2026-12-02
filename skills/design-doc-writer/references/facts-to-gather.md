# Facts to gather

What to collect from the supplied material before writing, by type of
thing being documented. If a fact isn't in the material, don't fill it in:
write `To be completed by <role>` or mark your best reading
`Assumption - verify with <role>`.

## A class or a small group of classes

- Purpose, from the class summary comment, the method names and what the
  code does. A summary comment is the developer's claim; check it against
  the code.
- How it starts: a menu item that opens it, a `main` method, a controller,
  a service operation (`[SysEntryPointAttribute]`), an event handler
  (`[SubscribesTo(...)]`, pre or post handlers, data event handlers), or
  another class that calls it.
- Inputs: method parameters, data contract members (`[DataMember]`), and
  the records it selects.
- Outputs: tables inserted or updated, documents posted, messages shown,
  delegates raised, calls to other systems.
- Transactions: where `ttsbegin` and `ttscommit` are, and what happens to
  work already done when an error is thrown.
- Error handling: what is caught, what is logged, what reaches the user.
- Security: the menu item, the privilege that grants it, and any duty or
  role in the material.
- Dependencies: other classes, tables and packages it needs.

SysOperation and RunBase classes are code like any other: document the
controller, contract and service. If the controller can run in batch,
say so as a fact from the code (for example it extends
`SysOperationServiceController`, or implements `BatchRetryable`). Don't
document batch job setup, schedules, recurrence or job history: that is
outside this skill.

## A customization (several elements)

- The element list, grouped by type: classes, tables, table extensions,
  forms, entities, menu items, security, labels.
- For each extension of a standard object: the target, the mechanism
  (Chain of Command, event handler, table or form extension) and what it
  changes. For Chain of Command, whether `next` is always called.
- New fields and the code that reads and writes them. A field that
  nothing writes is a question for the team.
- How the pieces connect: which element starts the flow and which ones it
  calls.

## A business process

- The roles involved and what each one does.
- The steps in order, the screen or menu item for each step if the
  material shows it, and the expected result.
- The rules the system enforces, with the user's message (from labels).
- Outputs and the controls around them.
- Exceptions: what can go wrong and what the user does then.

Process descriptions often come from workshop notes or a user's summary.
Keep their words for the business side, and mark anything you added.

## An integration

- Direction: inbound, outbound or both.
- Trigger: what starts the exchange (a user action, an event, a delegate,
  a schedule set outside the code).
- Mechanism: data entity over OData or data management, custom service,
  business event, outbound HTTP, file.
- Counterpart: the other system, as named in the material. Don't guess the
  product behind a URL.
- Mapping: fields sent or received, from the code or entity.
- Error handling and retries: what happens when the other side is down.
- Volumes and timing: `To be completed by integration owner` unless
  supplied.
- Monitoring: where failures show up, from the code (logs, warnings).
- Endpoints and credentials: say where the address comes from (hard-coded,
  a parameter). Never repeat a secret; say one is present.

## Out of scope for this skill

- Configuration and setup documentation: parameter values, setup data,
  number sequence setup, and comparing setup across legal entities.
- Batch job documentation: schedules, recurrence, batch groups, job
  history and runbooks for batch jobs.

If the user asks for one of these, say it's outside what this skill
documents, and offer what it can do: the code, the customization, the
process or the integration behind it.
