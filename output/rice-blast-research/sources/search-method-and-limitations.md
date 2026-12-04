# Search method and evidence limitations

Search and source checks: 28 October 2026. This package is a critical narrative review, not a registered systematic review, exhaustive search, PRISMA study or meta-analysis.

## Sources actually used

- PubMed through the Life Science Research NCBI Entrez skill workflow: saved query and 29 returned identifiers in `pubmed-search.json`. Identifier retrieval is not represented as 29 complete full-text assessments.
- OpenAlex: saved query `rice blast forecasting weather remote sensing`, date filter through 2026-10-28, first 15 records requested, 1,094 total matches reported by the service. Only the 15 returned records were available from this query; the entire result set was not screened.
- Targeted web discovery and source inspection: primary journal pages, PubMed/PMC, institutional repositories, official IMD/government and Copernicus documentation. Searches followed the concept's weather, leaf-wetness, Sentinel-2, UAV, crop-stage and neck/panicle themes and specific candidate titles.
- DOI resolver and Crossref: all 20 DOI-bearing bibliography records resolved and returned metadata. Saved in `citation-verification.json`. This verifies bibliographic identity, not every reported empirical finding.
- PMLR: primary calibration-methodology paper, added as R21. Official data-provider documentation is listed separately as D01-D04.

## Recorded PubMed query

`(rice blast[Title/Abstract] OR panicle blast[Title/Abstract] OR neck blast[Title/Abstract]) AND (forecast*[Title/Abstract] OR epidemiolog*[Title/Abstract] OR multispectral[Title/Abstract] OR Sentinel[Title/Abstract] OR UAV[Title/Abstract]) AND (1900/01/01:2026/10/28[Date - Publication])`

The recorded request used relevance sorting and a maximum of 40 results; 29 identifiers were returned. Phrase and indexing choices can omit relevant studies. Targeted searches supplemented this query. No claim is made that this query captures all agronomic literature.

## Selection and appraisal

The included primary evidence addresses rice-blast forecasting, epidemiology, disease or severity imaging, crop-stage support, or closely related system engineering. General crop-monitoring evidence is explicitly labelled as indirect. Reviews discovered in broad searches were not used as primary proof of system performance. Duplicate citation identities were consolidated by DOI when preparing the bibliography. No duplicate independent screening or exhaustive exclusion ledger was performed.

Appraisal considered the disease endpoint, forecast-versus-detection distinction, observation timing, independent sampling unit, validation split, local transferability, calibration, missingness and management confounding. No pooled accuracy is calculated because metrics, outcomes and sampling units differ materially.

Access depth varies. Open full texts and accessible primary materials informed the central image-label and validation critiques, including the Spanish satellite study. Some studies, especially R09 and R11, were assessed from accessible abstract/publisher descriptions; unavailable method details are treated as uncertainty, not evidence that a method was absent. Bibliographic metadata alone was not treated as validation evidence. Numerical claims retain their study-specific context and are not deployment promises.

## Tool and coverage limitations

The preferred Parallel search command-line service was available but not authenticated, so the review used the available web search, PubMed and OpenAlex routes. Subscription databases such as CAB Abstracts, Scopus and Web of Science were not comprehensively searched. No formal publication-bias analysis or independent second-reviewer assessment was completed. Search responses are saved for the bounded PubMed and OpenAlex queries; the package does not claim a complete exported history of all exploratory web searches.

## Source interpretation safeguards

- Yield-based classes are not automatically confirmed disease-onset labels.
- Image-region counts are not independent field counts.
- A long retrospective weather window is not a long forecast horizon.
- Strong classification accuracy does not establish calibrated future probabilities.
- Crop-monitoring or heading-rate studies are not blast-forecast validation.
- Direct field infection is different from visible symptoms; infection suitability remains a separate index unless independently validated.
- Official product documentation must be checked again during implementation for access, units, resolution and current availability.

All pilot sizes, calendars, sensor allocations and operational windows in the proposal are design assumptions. No experimental data, fitted model, forecast maps of actual fields or validated system performance were generated in this task.
