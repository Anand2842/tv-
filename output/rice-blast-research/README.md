# Rice blast research package

Prepared 28 October 2026 for a proposed 36-month, multi-location Indian pilot. Sites, cultivars, institutional partners and budget remain to be selected.

## Documents

1. `01-literature-review-and-feasibility.pdf` and `.md`: expanded critical narrative review, evidence synthesis, constraints and feasibility decision.
2. `02-research-proposal.pdf` and `.md`: objectives, hypotheses, outcomes, cohort, measurements, validation, timetable and resource framework.
3. `03-system-architecture-and-implementation.pdf` and `.md`: architecture, data contracts, processing, output specifications, implementation phases and release criteria.

The Markdown versions are editable. PDFs provide a formatted reading copy. References R01-R21 and official documentation D01-D04 use consistent identifiers across documents.

## Supporting materials

- `figures/system-architecture.png`: standalone conceptual diagram.
- `figures/system-architecture.mmd`: editable Mermaid diagram with the same core data flow.
- `figures/image-generation-notes.md`: generation mode, prompt and interpretation notes.
- `sources/evidence-matrix.csv`: study-level evidence, limitations and design implications.
- `sources/references.json` and `sources/references.bib`: reference metadata and citation export. Author strings follow compact verified metadata; check full author formatting against any journal's submission rules.
- `sources/search-method-and-limitations.md`: search scope and appraisal limits.
- `sources/citation-verification.json`, `sources/pubmed-search.json`, `sources/openalex-search.json`: saved verification and bounded search records.

## Main conclusion

The combined system is feasible as a staged research pilot. Its added value over weather, phenology and disease records remains a testable hypothesis. The design separates detection from forecasting, leaf from neck outcomes, and forecast horizons from retrospective lookbacks. It includes a sample-size review because the proposed core cohort may not yield enough independent outbreaks for firm superiority claims.

No real field data, trained models, operational forecast service or intervention-effect evidence are included. The package is a proposal and implementation specification, not a completed system.
