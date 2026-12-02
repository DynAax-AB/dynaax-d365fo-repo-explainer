# Contributing

Thanks for helping. These skills are only useful if what they say about a
codebase is true, so every change is checked by someone who works on F&O
code every day.

## Ways to help

- **Report a wrong answer.** Open an issue with the prompt, a small made-up
  example (or the sample repository) and what the answer should have said.
  Never paste customer code, names or secrets.
- **Improve a search hint.** The table in
  `skills/xpp-repo-explainer/references/fo-repo-structure.md` tells the
  assistant how to recognize Chain of Command, event handlers, SysOperation,
  business events and integrations. Add or sharpen a row.
- **Improve a template.** The overview and design document templates are in
  each skill's `assets/` folder. Keep sections short and factual.
- **Improve the sample.** `samples/ContosoFO/` is a small made-up
  repository. If you add an element, update the counts and expectations in
  `samples/expected-findings.md`; the checks compare them with the files.

## Rules for content

- **Your own words.** Don't copy text from Microsoft Learn, blogs or books.
  Link to the source instead.
- **No customer code.** Samples are made up. Use the Contoso demo names and
  the `Contoso` prefix. No customer names, environment names, tenant IDs or
  real secrets, even fake-looking ones from a real system. Every sample
  file says it is synthetic.
- **Read-only.** The skills never change source, metadata, pipelines or
  any F&O environment. Don't add steps that do.
- **Evidence first.** The explainer names a file for every statement and
  marks guesses `inferred from name`. The design-doc-writer marks
  inferences `Assumption - verify with <role>` and gaps
  `To be completed by <role>`. Keep it that way.
- **Scope.** The design-doc-writer documents code, customizations,
  business processes and integrations. Configuration values and batch job
  schedules are out of its scope.
- **Say when you're not sure.** Leave a comment in the file:
  `<!-- REVIEW: what needs checking -->`.
- **No product promotion.** No links to paid products or services.
- **House style.** Plain English, short sentences, sentence-case headings,
  no long dashes.

## Check your changes

With Python 3 installed:

```bash
python3 tests/check_skills.py
```

This checks the skill frontmatter and sections, the test questions, that
referenced files exist, that skills link only to Microsoft Learn, that the
sample descriptors parse and the element counts match
`samples/expected-findings.md`, that the inventory script reads the sample
correctly, and that there are no long dashes. To also check that every link
still opens:

```bash
python3 tests/check_skills.py --online
```

The same checks run on every pull request.

## Review

The maintainer reviews every pull request and may run the samples through
the skills. When a skill has been checked, its status changes to
`reviewed` and `checked-against` names the F&O version.
