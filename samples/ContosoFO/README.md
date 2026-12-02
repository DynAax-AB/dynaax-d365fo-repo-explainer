# ContosoFO (synthetic sample)

> **Synthetic sample.** This is a tiny made-up F&O repository for testing the
> skills in this repo. It was never compiled or deployed. The names come from
> Microsoft's Contoso demo company. Nothing here is from a real customer.

The layout copies a typical F&O source repository:

- `Metadata/ContosoSales/`: a package with one model, `ContosoSales`.
- `Metadata/ContosoIntegration/`: a package with one model,
  `ContosoIntegration`, which references `ContosoSales`.
- `Pipelines/`: a build pipeline.

Ask the assistant to explain it, then compare the answer with
`../expected-findings.md`.
