# Stage-aware multimodal forecasting of rice blast in India
## Research proposal: objectives, hypotheses and methodology

Prepared 28 October 2026 | Duration: 36 months | Multi-location Indian pilot

### Proposal status and abstract

This is a funder-neutral research proposal. Institutions, investigators, states, cultivars, field partners and funding are to be selected. Numbers below are planning assumptions requiring local feasibility and sample-size review; they do not describe an existing funded study.

The project will develop and prospectively evaluate separate forecasting models for rice leaf blast and neck blast using weather forecasts, historical observations, crop development, disease and management records, Sentinel-2 imagery and drone observations. It will test whether remote sensing improves reliable warning and scouting beyond weather and field records. The design emphasizes field-confirmed outcomes, information available at forecast issue time, independent field and season evaluation, probability calibration and operating cost. A core cohort of 120 fields across three contrasting rice-growing clusters is proposed over three crop cycles, with a nested 60-field drone cohort. A first-season review will determine whether the prospective cohort must expand to estimate performance adequately. The outputs will be a curated longitudinal dataset, independently evaluated models, an operational prototype, forecast maps with uncertainty, and an evidence-based choice of which inputs justify deployment.

### 1. Rationale and research question

Weather-based rice blast forecasting and fine-scale disease imaging both have substantial precedent, but their endpoints and validation schemes differ. Weather models often predict seasonal incidence or severity; image models often classify current symptoms. Neither alone establishes the performance of a combined, short-term Indian warning system. Crop stage is particularly important for panicle and neck disease, and visual panicle injury should not automatically be labelled neck infection. [R01](https://doi.org/10.1186/1471-2105-7-485) [R02](https://doi.org/10.1186/s12859-019-3065-1) [R04](https://doi.org/10.1016/j.ecoinf.2022.101950) [R07](https://doi.org/10.1186/s13007-025-01333-4) [R12](https://doi.org/10.1111/ppa.13386) [R18](https://doi.org/10.1094/PDIS-11-23-2390-RE)

The primary question is: **Does adding satellite and drone information to weather, crop-stage and disease-history records improve calibrated three-day forecasts of newly confirmed leaf blast and neck blast at an acceptable operational cost?** The secondary questions concern severity progression, cloudy-period resilience, usable warning time and the efficiency of field scouting.

### 2. Objectives and testable hypotheses

| Objective | Hypothesis | Main test |
| --- | --- | --- |
| O1. Establish a quality-controlled field and sensor dataset | Wetness and stage measurements can be collected with sufficient coverage and agreement for forecasting | Coverage, diagnostic agreement, stage agreement and timestamp audits |
| O2. Quantify incremental predictive value | H1: adding remote sensing reduces prospective Brier score relative to the weather-plus-records baseline | Paired field-clustered comparison of four input combinations, separately by disease |
| O3. Develop stage-specific neck forecasts | H2: observed phenology and prior leaf disease improve neck-blast performance beyond weather and static field characteristics | Prespecified feature-removal comparisons on the same eligible fields |
| O4. Evaluate practical use and robustness | H3: drone information improves severity assessment or scouting prioritization sufficiently to justify its marginal cost | Severity error, confirmed cases per scouting visit and added cost/time |

H1 and H2 are superiority hypotheses, not promised results. H3 permits drones to be useful for scouting even if they add little to onset forecasts. The primary H1 contrast is W+S+D versus W at three days in the matched drone cohort, separately for leaf and neck onset. Apply a Holm correction across these two primary disease comparisons if confirmatory hypothesis tests are adequately powered. Other input combinations, H2 ablations and secondary horizons are prespecified secondary analyses; report effect estimates and uncertainty rather than selecting only favourable comparisons.

### 3. Study setting and cohort

Select three rice-growing clusters with contrasting weather, crop calendars, cultivar susceptibility and field geometry. Selection should require a plant-pathology partner, recurrent natural blast observations, practical access for inspections, representative management practices and a credible weather-data pathway. Balance susceptible and locally important cultivars without deliberately creating disease in commercial fields. Obtain grower consent and institutional field-research approvals as applicable.

The initial planning cohort is 40 fields per cluster, or 120 fields per crop cycle. Retaining the same farms over three cycles yields 360 field-seasons, not 360 independent farms. Recruit replacement fields transparently when losses occur, retain stable field identifiers, and record changes in boundaries, cultivar and management. Nest drone monitoring within 20 fields per cluster, selected before outcomes are known and stratified by cultivar, field size and management. This gives 60 drone fields per cycle.

Twelve reference microclimate stations, initially four per cluster, are a starting allocation. Their placement should span representative canopy, irrigation and terrain conditions; they are not assumed to represent every field equally. Inspect spatial representativeness during the first season and add or relocate instruments if errors remain systematic.

### 4. Sample size and feasibility limits

The core cohort is suitable for method development and feasibility estimation, but it is not automatically sufficient for a definitive superiority claim. For illustration, if 25% of fields experience a given endpoint in the final evaluation season, 120 fields supply only about 30 positive field outcomes; the nested 60-field drone cohort supplies about 15. Disease incidence and independence will differ by endpoint and location. Repeated daily predictions do not create independent outbreaks.

A simple binomial approximation for sensitivity of 0.80 with a 95% margin of roughly 0.10 requires about 62 independent positive cases: 1.96 squared multiplied by 0.8 multiplied by 0.2, divided by 0.1 squared. At 25% event prevalence, this is approximately 248 evaluable fields, or around 292 enrolled fields allowing 15% loss. This is only an illustrative lower bound: correlation, differences between models, subgroup analyses and calibration can require more observations.

After season 1, use estimated event prevalence, field-level correlation, missingness and paired prediction differences to simulate precision and power for the primary Brier-score contrasts. The statistician will propose a documented final-season cohort size, potentially around 300 fields or more, with a sufficiently large matched drone subset if confirmatory drone comparisons are required. Expansion is conditional on funding and access. If the event count remains inadequate, report the final results as exploratory feasibility estimates with wide intervals rather than claiming equivalence or superiority from non-significant tests.

### 5. Outcomes and observation schedule

| Target | Eligible population at issue time | Outcome | Proposed horizon |
| --- | --- | --- | --- |
| Leaf-blast onset | Fields without confirmed leaf blast at the qualifying inspection | First confirmed symptomatic leaf blast | Primary: next 3 days |
| Leaf severity progression | Fields with confirmed leaf blast | Change in a prespecified leaf-severity measure | Secondary: next 7 days |
| Neck-blast onset | Fields in an observed, protocol-defined susceptible stage window without prior confirmed neck blast | First confirmed neck-blast symptoms | Primary: next 3 days |
| Panicle damage | Fields assessed through the reproductive period | Proportion of assessed panicles with confirmed neck disease; grain-fill measures separately | Secondary: specified later assessment |

These outcomes concern observed symptoms and damage. The project will not present latent infection probabilities as directly validated unless independent infection measurements are added. A weather-based infection-suitability index may be displayed separately with that limitation. One- and five-day symptom horizons may be explored only where forecast coverage and outcome observation support them. Seven-day severity projections are exploratory if the available weather feed does not cover that horizon; any continuation assumptions must be explicit.

As an initial operational rule, track reproductive suitability from observed booting through 21 days after observed 50% heading, and continue routine disease recording thereafter. Neck-symptom forecast eligibility begins when panicles and necks can actually be inspected. This monitoring window is a proposal assumption, not a universal biological limit; refine it using season 1 observations and freeze the rule before the final evaluation.

Use inspections at intervals no longer than three days during the principal leaf and reproductive risk windows, with weekly visits in lower-risk shoulder periods. Issue the primary evaluable onset forecast immediately after a qualifying disease-negative inspection; assess outcomes at the next scheduled inspection. Daily operational forecasts can still be generated, but their analyses must respect interval-censored onset and uncertain disease status between visits. Do not label every intervening field-day disease-free by carrying forward the last negative observation.

Record the last negative and first positive inspection timestamps. A three-day forecast can be assessed as occurrence by the follow-up visit, but exact biological onset time is unknown within that interval. One-day validation requires sufficiently frequent additional observations; a three-day visit interval cannot establish exact one-day lead time. Lead-time results should therefore report bounded intervals or an explicitly specified interval-censored analysis.

At each visit, record cultivar, crop stage, field condition, management changes and symptoms. Start with five spatially distributed assessment points and ten hills per point, refining this allocation after a variability study. Use a standard set of leaves per hill for leaf ratings, and at least 100 distributed panicles when assessing reproductive incidence where crop size permits. Preserve numerator and denominator counts. Separate incidence, estimated affected leaf area, ordinal severity and percent disease index; do not treat them as interchangeable measures.

A trained plant pathologist will define diagnostic criteria and review uncertain cases, including a representative set of apparent negatives. Record competing stresses such as brown spot, bacterial disease, water stress, nutrient stress and lodging. Duplicate approximately 10% of ratings to assess inter-rater agreement and drift. Retain georeferenced field photographs under an agreed data-access policy. Diagnostic reviewers should be blinded to the forecast where practical.

### 6. Data acquisition and alignment

**Weather and wetness.** Audit IMD and partner products for variable definitions, units, spatial resolution, issue time, forecast horizon, access terms and reliability. Archive every forecast version as issued. Collect temperature, humidity, rainfall and available wind/cloud variables, distinguishing observations from forecasts. Reference stations should measure canopy-related conditions and leaf wetness at approximately 10-15-minute intervals, with documented aggregation to hourly and daily features. Locally assess wetness estimation rather than assuming daily humidity resolves wetness duration. [R03](https://doi.org/10.2480/cib.J-21-069) [D01](https://api.imd.gov.in/public/api_reference.html) [D02](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2223075&lang=2&reg=48)

**Sentinel-2.** Use surface-reflectance observations with cloud and shadow screening. Extract field-level canopy summaries, vegetation and red-edge indices where suitable, recent changes, usable-area fraction and time since the last valid image. Select band combinations explicitly. Assess mixed-pixel effects in small fields and preserve native-resolution provenance; a 20-metre band resampled to 10 metres remains 20-metre information. All temporal smoothing used for a forecast must be causal, using observations available before issue time. [D03](https://documentation.dataspace.copernicus.eu/Data/SentinelMissions/Sentinel2.html)

**Drone imagery.** Acquire scheduled RGB and multispectral imagery in the nested cohort using consistent height, overlap, illumination checks and reflectance calibration. Georegister imagery to field boundaries and assessment points. Schedule approximately weekly imaging during agreed monitoring windows; weather-delayed flights retain their actual acquisition and availability times. Risk-triggered flights can be added for operational research, but analyses must separate them from scheduled sampling because they are selectively acquired. Optional thermal measurements require a small paired substudy before wider investment.

**Agronomy and records.** Collect sowing and transplanting dates, cultivar, nitrogen and irrigation records, prior disease, scouting, interventions and observed phenology, including booting and heading progress. Date-based crop age is useful but must not replace observed stage across cultivars and establishment methods. Management is a time-varying predictor; post-issue interventions cannot enter an earlier forecast.

All data will carry field ID, observation or acquisition time, availability time, ingestion time, source version and quality flags. Forecast weather also requires issue and valid times. Historic 1-, 3-, 7- and 14-day summaries are predictor lookbacks; they are not forecast lead times. If archived forecasts do not exist, analyses driven by subsequently observed weather must be labelled retrospective ideal-weather experiments, not operational forecast validation.

### 7. Modelling strategy and comparisons

Define W as weather plus agronomy, stage and prior disease records; S as Sentinel-2 features; and D as drone-derived canopy features. Compare W, W+S, W+D and W+S+D on the same nested-cohort fields and eligible issue dates. Also compare W against W+S in the larger cohort. Report both the full operational evaluation, including missing inputs, and a clearly secondary complete-data comparison. Do not compare W on easy fields against the full model on a different selected cohort.

Start with regularized logistic or generalized additive models for onset, and appropriate bounded or count-based models for severity and incidence. Add gradient-boosted trees only where sample size permits. Include a locally assessed epidemiological baseline, drawing on documented process-model structures without assuming their original parameters transfer. Construct separate leaf and neck models, allowing shared canopy features but different stage gates and response relationships. Deep image models may estimate current symptoms; their outputs become candidate predictors rather than automatically valid future-risk probabilities. [R02](https://doi.org/10.1186/s12859-019-3065-1) [R16](https://doi.org/10.5423/PPJ.OA.07.2020.0135)

Use out-of-fold predictions when training a fusion model so that it does not learn from base-model predictions fitted to the same outcomes. Select and fit calibration separately for each disease and horizon on reserved development data; prefer simple calibration when events are scarce. Avoid a large number of fine strata with too few outcomes. Compare predicted and observed risks using reliability plots, calibration intercept and slope, and Brier score. Calibration procedures themselves must never use the final evaluation outcomes. [R21](https://proceedings.mlr.press/v70/guo17a.html)

### 8. Validation, statistical analysis and management effects

Use clusters A and B during seasons 1 and 2 for development, with grouped, temporally appropriate internal validation. Reserve an explicit portion of development data for calibration. Keep cluster C outcomes out of model selection and calibration; use it for prespecified external evaluation. Freeze the model, preprocessing, thresholds and output rules before season 3. Evaluate season 3 in A and B as temporal validation and in C as geographic-plus-temporal validation. Three clusters do not establish national representativeness. [R15](https://doi.org/10.1111/ecog.02881)

The primary metric is the Brier score for each three-day onset endpoint, accompanied by the paired difference between input combinations and field-clustered confidence intervals. Average eligible issue-level losses within each field, then compare field means so that fields with more observations do not dominate the primary contrast. Report precision-recall AUC, sensitivity, positive predictive value, calibration, false alerts per field-season and the fraction of eligible opportunities with usable predictions. State event prevalence beside classification metrics. For severity and damage, report appropriate absolute error, bias and interval coverage on the original measurement scale. Distinguish overall model performance from the added value of each sensor.

Resample complete field histories, stratified by cluster where appropriate, to preserve repeated-measure dependence. With only three clusters, a field bootstrap estimates uncertainty within these selected clusters; it does not establish robust uncertainty for all Indian regions. Prespecify how repeated alerts are combined into alert episodes and select operating thresholds on development data at an agreed scouting workload. Do not optimize thresholds on final-season results. Register the primary contrast, multiplicity procedure, missing-outcome rules and analysis code before the prospective season.

Evaluate prospectively in shadow mode while farmers continue usual care. Outcome assessors should not receive experimental risk scores where blinding is practicable. Record all interventions because treatment after a forecast can prevent or change the measured outcome. The resulting risk estimates describe outcomes under the observed management setting; they are not untreated biological risk or causal treatment effects. A later randomized or otherwise adequately controlled advisory trial is needed to claim yield protection or reduced fungicide use. Scouting-workflow feasibility can be tested without claiming those causal benefits.

### 9. Implementation, milestones and decision gates

| Period | Work package and deliverables | Decision gate |
| --- | --- | --- |
| Months 1-3 | Select partners and sites; audit weather; approve field protocol; register endpoints; install reference instruments | Access, staffing and natural disease surveillance are credible |
| Months 4-12 | First crop cycle; baseline pipeline; field-label quality study; scheduled drone and satellite capture | Measurements and timestamps meet agreed quality criteria |
| Months 13-24 | Second cycle; model comparisons; missingness tests; calibration; sample-size simulation | Adequate evidence and resources to freeze a prospectively testable system |
| Months 25-33 | Third cycle; frozen prospective evaluation; operational and cost measurement | Assess skill, uncertainty, coverage and practical workload |
| Months 34-36 | Final analysis; data documentation; model cards; selected deployment configuration; publication drafts | Proceed, simplify, expand validation, or stop according to evidence |

The start date must allow three complete local crop cycles within 36 months. If recruitment misses the first eligible season, revise the calendar or narrow the claims rather than silently compressing biological observation periods.

### 10. Resources and budget framework

Required functions are plant pathology, field coordination, crop agronomy, meteorology, remote sensing, drone operations, statistics, data engineering and user-interface support. One person may cover compatible roles, but diagnostic independence and statistical review should be preserved. No salary, procurement price or institutional commitment is assumed here.

Build the budget from local quotations and effort estimates. Cost the core and potential expansion separately. Include staff-months, approximately 12 weather/wetness stations and spares, maintenance, scheduled field visits, shared drone campaigns, imagery processing, diagnostic assessment, travel, storage, communications, training and justified contingency. Treat thermal equipment as an optional work package. At an illustrative 32 visits per field-season, the core 360 field-seasons would require 11,520 visits; this workload must be reconciled with travel and field-team capacity. At 12 imaging rounds per drone field-season, the core requires 2,160 field-imaging events, which can be grouped into fewer sorties when fields are adjacent.

### 11. Risks, safeguards and expected outputs

The main scientific risks are few independent outbreaks, confounded image signals, uneven disease management, uncertain symptom timing and poor transfer between cultivars or locations. Operational risks are forecast-feed changes, cloud cover, sensor failure, weather-limited flights and insufficient field staff. Mitigations include the event-based sample review, expert diagnosis, a weather-and-records fallback, explicit missing-data reporting, field grouping for flights and a frozen prospective evaluation.

Protect farm identities and precise locations in public releases. Obtain permission for field imagery and sharing, document data licences, apply appropriate drone permissions, and publish only de-identified or suitably aggregated records. Forecast cards should communicate uncertainty and suggest scouting priority; automatic pesticide prescriptions are outside this proposal.

Expected outputs are a documented field-season dataset; separate leaf and neck forecast models; an independently evaluated four-way input comparison; a reproducible data pipeline and prototype dashboard; a quantified operating-cost assessment; and a deployment recommendation supported by prospective evidence. The project succeeds scientifically if it identifies a useful simpler configuration or establishes why the full combination is not yet justified.

### Selected references

**R01.** Kaundal, R., Kapoor, A., Raghava, G. (2006). [Machine learning techniques in disease forecasting: a case study on rice blast prediction](https://doi.org/10.1186/1471-2105-7-485). BMC Bioinformatics, 7.

**R02.** Nettleton, D., Katsantonis, D., Kalaitzidis, A., et al. (2019). [Predicting rice blast disease: machine learning versus process-based models](https://doi.org/10.1186/s12859-019-3065-1). BMC Bioinformatics, 20.

**R03.** SUGAWARA, N., KOBAYASHI, T., HASE, S. (2021). [Forecasting of leaf blast using the dielectric leaf wetness sensor](https://doi.org/10.2480/cib.J-21-069). Climate in Biosphere, 21: 74-80.

**R04.** Ou, J., Kuo, C., Wu, Y., et al. (2023). [Application-oriented deep learning model for early warning of rice blast in Taiwan](https://doi.org/10.1016/j.ecoinf.2022.101950). Ecological Informatics, 73: 101950.

**R07.** Lin, S., Huang, D., Wu, L., et al. (2025). [UAV rice panicle blast detection based on enhanced feature representation and optimized attention mechanism](https://doi.org/10.1186/s13007-025-01333-4). Plant Methods, 21.

**R12.** Du, Y., Qi, Z., Yu, J., et al. (2021). [Effects of panicle development stage and temperature on rice panicle blast infection by Magnaporthe oryzae and visualization of its infection process](https://doi.org/10.1111/ppa.13386). Plant Pathology, 70: 1436-1444.

**R15.** Roberts, D., Bahn, V., Ciuti, S., et al. (2017). [Cross‐validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure](https://doi.org/10.1111/ecog.02881). Ecography, 40: 913-929.

**R16.** Kim, K., Jung, I. (2020). [Development of a Daily Epidemiological Model of Rice Blast Tailored for Seasonal Disease Early Warning in South Korea](https://doi.org/10.5423/PPJ.OA.07.2020.0135). The Plant Pathology Journal, 36: 406-417.

**R18.** Guo, F., Wang, R., Yao, H., et al. (2024). [Effects of Protection Time on Infection of Rice Panicle Blast](https://doi.org/10.1094/PDIS-11-23-2390-RE). Plant Disease, 108: 1842-1850.

**R21.** Guo, C., Pleiss, G., Sun, Y., Weinberger, K. Q. (2017). [On Calibration of Modern Neural Networks](https://proceedings.mlr.press/v70/guo17a.html). Proceedings of Machine Learning Research, 70: 1321-1330.

**D01.** India Meteorological Department (accessed 2026). [IMD public API reference](https://api.imd.gov.in/public/api_reference.html). Official documentation.

**D02.** Press Information Bureau, Government of India (accessed 2026). [Official account of district and block agrometeorological forecast services, 4 February 2026](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2223075&lang=2&reg=48). Official documentation.

**D03.** Copernicus Data Space Ecosystem (accessed 2026). [Sentinel-2 data and mission documentation](https://documentation.dataspace.copernicus.eu/Data/SentinelMissions/Sentinel2.html). Official documentation.
