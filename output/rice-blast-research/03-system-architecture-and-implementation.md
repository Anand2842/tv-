# Rice blast forecasting system
## Architecture and implementation plan

Prepared 28 October 2026 | Proposed architecture for a 36-month Indian research pilot

### 1. Operating concept

The system combines weather and field observations with satellite and drone measurements to issue separate, time-stamped leaf-blast and neck-blast forecasts. The deployable starting point is weather, phenology and disease history. Satellite and drone components become operational additions only if they improve validated performance or scouting efficiency. This document specifies a prototype and its acceptance criteria; it does not describe a system already deployed or tested.

![Proposed rice blast forecasting architecture](figures/system-architecture.png)

Figure 1. Conceptual data flow. The calibration block represents separate disease- and horizon-specific calibrators. The two disease branches contain distinct onset and severity/damage endpoints. Field feedback supplies new observations; it does not automatically retrain a released model. The figure is an AI-generated schematic of proposed components, not a presentation of measured results. An editable Mermaid source is included with the package.

### 2. Components and responsibilities

| Layer | Responsibilities | Stored or published result |
| --- | --- | --- |
| Source adapters | Retrieve issued forecasts, observations, imagery and field forms; record licences and versions | Immutable raw files and retrieval receipts |
| Quality and alignment | Validate units, timestamps, coordinates, clouds, wetness sensors and field identity | Quality flags, field-linked records and availability timestamps |
| Feature preparation | Compute causal weather histories, forecast exposures, stage and canopy features | Versioned field-and-issue-time feature table |
| Epidemiology and canopy models | Estimate suitability, observed canopy condition and stage susceptibility | Intermediate estimates with provenance and quality measures |
| Forecast models | Predict separately defined leaf and neck outcomes | Disease-specific raw scores and severity/damage estimates |
| Calibration and uncertainty | Apply validated calibrators; assess input gaps, domain and interval quality | Probabilities, intervals where supported, and reliability status |
| Decision and display | Apply stage eligibility and validated scouting thresholds | Field maps, forecast cards and queued scouting tasks |
| Verification and governance | Collect diagnoses, track performance, review changes and approve releases | Audit trail, evaluation reports and versioned model releases |

### 3. Data contracts and storage

Use a stable field registry with polygon, coordinate reference system, area, owner-consent status and crop-cycle identifier. Keep raw imagery and other large files in object storage, structured observations in a relational store with geospatial support, and processed features in versioned tabular files or tables. These are functional choices; vendors and software versions should be selected after the access and capacity audit.

Every observation requires field or station ID, measured value, unit, observation time, availability time, ingestion time, quality code and source version. Image metadata must include acquisition and processing dates, footprint, bands, resolution, cloud/usable-area measures and radiometric calibration information. Forecast records additionally require forecast issue time, valid time, horizon and product identity. Disease records require assessor, method, counts or scale, diagnostic confidence and last-negative/first-positive timestamps where relevant.

The feature builder must answer: "What information was actually available when this forecast was issued?" It must not use a newer forecast revision, later satellite acquisition, post-issue inspection or management action. An observation acquired earlier but processed later is unavailable until its recorded availability time. Offline evaluations must replay this rule rather than merge all records by calendar date.

### 4. Source pipelines

**Weather pipeline.** Retrieve products on their release schedule, preserve the original response, verify units and completeness, and match them to fields using a documented spatial method. Separate observations from forecasts. Calculate lagged temperature, humidity, rainfall and wetness features and horizon-specific future exposures only where supported by the feed. Preserve forecast age and skill diagnostics. A district forecast provides district-scale information; the map must not imply that it independently resolves microclimate within every field. [D01](https://api.imd.gov.in/public/api_reference.html) [D02](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2223075&lang=2&reg=48)

**Wetness pipeline.** Combine reference wetness measurements with locally evaluated relationships to humidity, rainfall and temperature. Retain measured and estimated values as distinct variables. If only daily forecast summaries are available, propagate the uncertainty of any inferred wetness duration and test whether that feature improves outcomes. Do not manufacture hourly observations from daily values without a declared and validated model. [R03](https://doi.org/10.2480/cib.J-21-069)

**Satellite pipeline.** Ingest Sentinel-2 surface reflectance, apply quality and cloud/shadow masks, align to field boundaries and summarize valid canopy pixels. Derive a small, prespecified set of vegetation and red-edge features, their changes and departures from locally appropriate stage trajectories. Track observation age and valid-area fraction. Do not fill a past gap using a later image in a simulated historical forecast. Where fields lack enough suitable pixels, mark satellite features unavailable and evaluate the fallback model. [D03](https://documentation.dataspace.copernicus.eu/Data/SentinelMissions/Sentinel2.html)

**Drone pipeline.** Process calibrated RGB and multispectral imagery into georeferenced canopy products. Retain flight and processing identifiers so all patches from the same flight can be kept together in validation. Separate measured reflectance indices from model-derived symptom scores. A panicle symptom score is not a confirmed neck-blast label. Store optional thermal features with acquisition conditions and assess their marginal value before wider use. [R07](https://doi.org/10.1186/s13007-025-01333-4) [R08](https://doi.org/10.3390/plants15182854) [R20](https://doi.org/10.3390/agronomy14030602)

**Field pipeline.** Provide an offline-capable inspection form with field ID, stage, disease measures, photographs, management changes and diagnostic review status. Validate impossible dates and denominators, but preserve original entries and corrections in an audit history. Queue ambiguous diagnoses for expert review. Records selected because of an alert should be distinguishable from routine surveillance to avoid biased evaluation.

### 5. Forecast and fusion design

Maintain four candidate configurations: W, W+S, W+D and W+S+D, where W includes weather, agronomy, phenology and disease history. The production candidate may route to an input-appropriate model when imagery is absent, but each fallback needs its own documented validation and calibration. A model that happened to train on complete imagery must not silently receive zeros for missing images.

For each eligible field and issue time, the leaf model estimates the probability of newly confirmed symptoms within the target horizon. An independent progression model estimates future severity for fields already affected. The neck model operates within the protocol-defined phenological window and predicts confirmed neck symptoms; a separate later outcome concerns panicle incidence or damage. The neck branch may use previous leaf severity as a predictor, but it must not multiply leaf risk by an assumed fixed conversion factor. [R12](https://doi.org/10.1111/ppa.13386) [R13](https://doi.org/10.1094/PDIS-01-26-0039-RE) [R18](https://doi.org/10.1094/PDIS-11-23-2390-RE)

Prefer feature-level or simple late fusion initially. If separate image and epidemiology models are combined, train the fusion layer on out-of-fold predictions. Reserve development data for calibration and freeze it before prospective testing. Mechanistic suitability is an explanatory feature or separately labelled index until calibrated against the specified outcome. Probability calibration and interval coverage must be checked under the actual intended data-availability conditions. [R16](https://doi.org/10.5423/PPJ.OA.07.2020.0135) [R21](https://proceedings.mlr.press/v70/guo17a.html)

### 6. Uncertainty, eligibility and missing data

Distinguish uncertainty from four sources: future weather, imperfect measurements and diagnosis, model estimation, and transfer to unfamiliar fields or seasons. Model ensembles or field-level resampling can characterize part of this uncertainty, but their intervals must be checked empirically. Where calibrated intervals are not supported, report a data-quality or out-of-domain warning rather than an invented numerical confidence interval.

Define explicit output states: valid forecast; valid forecast using a documented fallback; unavailable because data are insufficient; and not applicable because the disease-stage or endpoint criteria are not met. A cloudy image, failed sensor or out-of-season field must never be shown as a low disease risk merely because a score was not produced. Display age and coverage of influential observations to explain uncertainty.

No universal probability cutoffs are specified here. Select alert thresholds using development data, the cost of missed events and the available scouting capacity, then freeze them for evaluation. Review alert persistence and a cooldown policy to avoid repeatedly counting the same risk episode. High risk should lead to a field-scouting task and diagnostic confirmation under the agreed research workflow.

### 7. Output specification

| Forecast-card field | Required meaning |
| --- | --- |
| Field and crop cycle | Stable identity, mapped boundary and current stage |
| Disease and endpoint | Leaf onset, leaf progression, neck onset or later panicle damage |
| Issue and validity times | Exact issue timestamp and future interval covered |
| Risk or estimate | Calibrated endpoint probability, or severity estimate on its named scale |
| Uncertainty and status | Validated interval if available; fallback, coverage or domain flags |
| Supporting observations | Weather issue time, image age, recent inspection and stage source |
| Scouting recommendation | Priority and inspection window based on the frozen operating rule |
| Provenance | Model, feature, calibration and data-source versions |

Use separate map layers for disease and horizon, with an explicit legend for unavailable or inapplicable fields. Field-level risk maps should not imply metre-level infection localization. Drone-derived current-severity maps may have a finer support, but their native resolution and symptom-label uncertainty must remain visible. The same dashboard should keep forecast risk and observed severity visibly distinct.

Lead time is measured after evaluation, relative to the bounded symptom-onset interval; it is not simply the number of days printed on the forecast card. The dashboard can display the forecast horizon immediately, but must not advertise a validated warning advantage until prospective results support it.

### 8. Implementation sequence

| Phase | Build and evaluate | Reviewable completion criterion |
| --- | --- | --- |
| 1. Foundation, months 1-3 | Field registry, source inventory, access audit, protocols and data contracts | Demonstrate end-to-end retrieval with known units, issue times and ownership |
| 2. Core pipeline, months 4-9 | Weather and field capture, quality checks, replayable feature generation and baseline model | Reproduce forecasts using only records available at their issue times |
| 3. Sensor integration, months 10-18 | Satellite processing, scheduled drone cohort, diagnostic review and canopy models | Measure field coverage and image-model error on independent field groups |
| 4. Model development, months 19-24 | Four-way comparisons, grouped validation, calibration and sample-size review | Freeze model and evaluation protocol; resolve leakage and label defects |
| 5. Prospective operation, months 25-33 | Shadow forecasts, feed monitoring, field verification and resource measurement | Maintain complete forecast and outcome audit trails without tuning on test outcomes |
| 6. Decision and handover, months 34-36 | Final evaluation, selected configuration, documentation and training | Demonstrate useful skill and cost, or document why simplification/extension is needed |

These phases overlap with crop calendars. Calendar months cannot substitute for enough naturally occurring disease observations. Final-season model changes are limited to safety or data-integrity issues that are logged; material changes create a new model version and must not be pooled with the frozen evaluation without a declared analysis plan.

### 9. Verification and operational monitoring

Before prospective operation, verify field joins, coordinate systems, numerical units, time zones, missing-value handling and disease-scale conversions. Replay historical issue dates to check that no later information enters a forecast. Confirm that fields, image patches and flights cannot cross development and evaluation partitions in ways that leak outcomes. Review model outputs against independently calculated examples and confirmed field cases.

Evaluate reliability with calibrated probabilities, false-alert burden, missed events, coverage and actionable warning intervals. Track feed age, image-processing latency, instrument downtime and mobile-form synchronization separately from biological performance. Evaluate performance during cloudy periods and on small fields rather than reporting only complete, high-quality imagery cases. The independent unit is the field or appropriate higher grouping, not the image pixel. [R15](https://doi.org/10.1111/ecog.02881)

During the frozen evaluation, incoming labels update monitoring reports but not the model. At a later release review, a new version can be trained on an expanded development set and evaluated against an untouched or newly collected external set. Maintain rollback capability, release notes, a model card and a clear record of which version produced each map.

### 10. Cost and staffing worksheet

| Cost category | Planning quantity or basis | Pricing action |
| --- | --- | --- |
| Field assessment | Core: 360 field-seasons; illustrative 32 visits each | Quote staff time, travel and diagnostic review per visit |
| Weather and wetness | Initial 12 stations plus maintenance and spares | Obtain installation, calibration and servicing quotations |
| Drone campaigns | Core: 180 drone field-seasons; illustrative 12 rounds each | Quote grouped campaign cost, processing and repeat flights |
| Satellite processing | Eligible fields and all usable acquisitions | Estimate analyst time, storage and processing rather than image purchase alone |
| Modelling and data systems | Defined staff-months and managed infrastructure | Price development, independent statistics and ongoing support |
| Optional expansion | Prospective sample size after season 1 review | Cost incremental fields and an adequately matched drone subset |
| Optional thermal | Small paired substudy | Release funds only after the incremental question is specified |

The visit and flight counts are workload estimates, not fixed sampling mandates or verified prices. Nearby fields can share a flight campaign; poor weather can require repeats. Evaluate the marginal cost of each modality per hectare, per usable forecast and per additional correctly prioritized scouting visit. Claims of avoided crop loss require a separate causal evaluation.

### 11. Release decision and handover package

Proceed beyond research deployment only when the selected configuration has meaningful prospective skill relative to baseline, usable probability calibration, acceptable alert burden, adequate coverage and a practical operating cost. Establish the minimum worthwhile improvement with agronomists and intended users before examining final-season performance. A confidence interval that includes no improvement should not be reported as proof of equivalence; limited event numbers may justify more validation.

The handover should contain a data dictionary, field and diagnostic SOPs, weather-product inventory, model and calibration specifications, versioned training and inference workflows, field/season split definitions, independent evaluation reports, operating-cost workbook, dashboard guide and retraining policy. Share an appropriate de-identified dataset and reproducible materials where consent and licences permit. Select a simpler model if it provides equivalent practical value at lower measured cost; retain optional sensing for targeted investigation where justified.

### Selected references

**R03.** SUGAWARA, N., KOBAYASHI, T., HASE, S. (2021). [Forecasting of leaf blast using the dielectric leaf wetness sensor](https://doi.org/10.2480/cib.J-21-069). Climate in Biosphere, 21: 74-80.

**R07.** Lin, S., Huang, D., Wu, L., et al. (2025). [UAV rice panicle blast detection based on enhanced feature representation and optimized attention mechanism](https://doi.org/10.1186/s13007-025-01333-4). Plant Methods, 21.

**R08.** Liang, X., Song, Q., Lian, H., et al. (2026). [UAV Multispectral Remote Sensing for Rice Leaf Blast Severity Grading Using an Improved 1DCNN-Transformer Ensemble Model](https://doi.org/10.3390/plants15182854). Plants, 15: 2854.

**R12.** Du, Y., Qi, Z., Yu, J., et al. (2021). [Effects of panicle development stage and temperature on rice panicle blast infection by Magnaporthe oryzae and visualization of its infection process](https://doi.org/10.1111/ppa.13386). Plant Pathology, 70: 1436-1444.

**R13.** Ghatak, A., Willocquet, L., Kumar, J., et al. (2026). [Experimental investigation on disease transmission of rice blast from leaves to necks](https://doi.org/10.1094/PDIS-01-26-0039-RE). Plant Disease.

**R15.** Roberts, D., Bahn, V., Ciuti, S., et al. (2017). [Cross‐validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure](https://doi.org/10.1111/ecog.02881). Ecography, 40: 913-929.

**R16.** Kim, K., Jung, I. (2020). [Development of a Daily Epidemiological Model of Rice Blast Tailored for Seasonal Disease Early Warning in South Korea](https://doi.org/10.5423/PPJ.OA.07.2020.0135). The Plant Pathology Journal, 36: 406-417.

**R18.** Guo, F., Wang, R., Yao, H., et al. (2024). [Effects of Protection Time on Infection of Rice Panicle Blast](https://doi.org/10.1094/PDIS-11-23-2390-RE). Plant Disease, 108: 1842-1850.

**R20.** Zhao, D., Cao, Y., Li, J., et al. (2024). [Early Detection of Rice Leaf Blast Disease Using Unmanned Aerial Vehicle Remote Sensing: A Novel Approach Integrating a New Spectral Vegetation Index and Machine Learning](https://doi.org/10.3390/agronomy14030602). Agronomy, 14: 602.

**R21.** Guo, C., Pleiss, G., Sun, Y., Weinberger, K. Q. (2017). [On Calibration of Modern Neural Networks](https://proceedings.mlr.press/v70/guo17a.html). Proceedings of Machine Learning Research, 70: 1321-1330.

**D01.** India Meteorological Department (accessed 2026). [IMD public API reference](https://api.imd.gov.in/public/api_reference.html). Official documentation.

**D02.** Press Information Bureau, Government of India (accessed 2026). [Official account of district and block agrometeorological forecast services, 4 February 2026](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2223075&lang=2&reg=48). Official documentation.

**D03.** Copernicus Data Space Ecosystem (accessed 2026). [Sentinel-2 data and mission documentation](https://documentation.dataspace.copernicus.eu/Data/SentinelMissions/Sentinel2.html). Official documentation.
