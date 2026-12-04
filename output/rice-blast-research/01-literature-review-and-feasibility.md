# Integrated forecasting of rice leaf blast and neck blast
## Expanded literature review and feasibility assessment

Prepared 28 October 2026 | Indian multi-location pilot | Research design, not a validated forecasting product

### Assessment in brief

The proposed integration of weather, Sentinel-2, drone observations and field records is scientifically plausible and technically feasible as a research programme. Its most defensible design combines weather-based infection suitability with observed crop development, previous disease and current canopy condition. It should produce separate forecasts for leaf blast and neck blast, with probabilities calibrated against field-confirmed outcomes.

The central research uncertainty is whether satellite and drone measurements improve timely, reliable decisions beyond a strong weather-plus-field-records baseline. Existing studies support individual components, but the evidence reviewed here does not establish that the complete combination consistently improves prospective forecasting in Indian rice fields. High image-classification accuracy is not evidence of equivalent outbreak forecasting accuracy. The programme should therefore test incremental value, missing-data resilience and cost, rather than assume that more sensors are always better.

### 1. Scope and review approach

This is an expanded critical narrative review of primary studies and official data documentation, with searches and citation checks completed on 28 October 2026. It is not a registered systematic review or meta-analysis. Discovery combined PubMed through the Life Science Research NCBI Entrez workflow, OpenAlex, and targeted web searches of journal, institutional and official data-provider pages. Crossref metadata and DOI resolution verified the 20 DOI-bearing references included here; calibration methodology adds one non-DOI proceedings paper. The reproducibility notes and saved search responses accompany this document.

The recorded PubMed query returned 29 identifiers. The recorded OpenAlex query had 1,094 matches, of which the first 15 records were retrieved; 1,094 papers were not screened. Targeted title and topic searches supplemented these bounded searches. Selection emphasized rice blast epidemiology, operational forecasting, satellite or UAV disease assessment, crop-stage estimation and independent validation. General crop monitoring was retained only where it informs engineering feasibility. No comprehensive search of subscription agronomic indexes, duplicate independent screening or formal risk-of-bias instrument was completed. Some studies were assessed from abstracts or accessible publisher/institutional text rather than complete methods; uncertain details are not treated as established.

The terms used in this assessment are deliberately distinct. **Detection** identifies disease or stress already present. **Severity estimation** measures its current extent. **Forecasting** predicts a specified future outcome using only information available at the forecast issue time. **Infection suitability** describes conducive conditions; without confirmed infection observations and calibration, it is not an observed infection probability.

### 2. Epidemiological basis for a combined system

Weather-driven blast models have an established biological basis: host susceptibility, crop age, temperature and moisture conditions interact with the availability of inoculum. The daily EPIRICE formulation illustrates how temperature, wetness, host age and cultivar susceptibility can be combined into an epidemiological risk calculation. Its structure is useful for feature design and baseline comparisons, but its original parameters and resulting risk index require local assessment before being interpreted as Indian field probabilities. [R16](https://doi.org/10.5423/PPJ.OA.07.2020.0135)

Wetness deserves direct measurement in a representative subset of fields. A Japanese dielectric-sensor study found that sensor installation and interpretation affected leaf-blast forecasting. This supports local wetness calibration, rather than treating a universal relative-humidity threshold or a rainfall total as an exact measure of wet leaves. Station weather and within-canopy conditions should be compared explicitly. [R03](https://doi.org/10.2480/cib.J-21-069)

Leaf and neck blast need separate targets. Panicle experiments show that susceptibility depends on developmental stage and temperature. Artificial inoculation results cannot be transferred directly into a universal natural-infection calendar because inoculation method and panicle exposure differ. Field protection experiments also found that panicle infection could occur after initial heading, extending to 15 days after initial heading in those experiments. The practical implication is to observe a developmental window, not restrict risk assessment to one nominal heading date. [R12](https://doi.org/10.1111/ppa.13386) [R18](https://doi.org/10.1094/PDIS-11-23-2390-RE)

Recent leaf-to-neck transmission experiments support considering previous leaf disease in neck-blast models. They do not justify a deterministic conversion from leaf severity to neck damage: protected and unprotected tillers both developed disease under the studied conditions. Likewise, panicle blast in a remote image is a broader visual outcome than pathologist-confirmed neck infection. The proposed data protocol must distinguish neck, branch and other panicle symptoms. [R13](https://doi.org/10.1094/PDIS-01-26-0039-RE)

### 3. Weather-based forecasting: substantial precedent, limited transferability

Kaundal and colleagues established an early Indian precedent for applying machine learning to weather-based rice blast prediction. The study supports using local weather and disease histories as a serious comparator, rather than treating weather-only approaches as obsolete. Its historical results do not establish performance with today's operational forecasts, new cultivars or different agroclimatic regions. [R01](https://doi.org/10.1186/1471-2105-7-485)

Nettleton and colleagues compared machine learning with process-based approaches using four European site-season datasets. Their reported average R-squared values of approximately 0.50 for machine learning and 0.40 for process models show that performance depends on both data and formulation. These are disease-severity fit statistics, not calibrated outbreak probabilities. The limited site-season coverage also constrains geographic generalization. [R02](https://doi.org/10.1186/s12859-019-3065-1)

The Taiwan study by Ou and colleagues is particularly relevant because it combined survey records and weather modelling for early warning. It used approximately 1,000 surveys from 50 fields over 2014-2021 and reported 87.3% accuracy. It evaluated historical weather windows and the addition of three-day weather forecasts, reporting a seven-day symptom-warning capability in its setting. A historical lookback extending 24 days is not a 24-day forecast. Its forecast definition, field sampling and validation need to be matched before comparing it with a new Indian system. [R04](https://doi.org/10.1016/j.ecoinf.2022.101950)

Other studies reinforce the importance of target definition. Guo and colleagues developed occurrence and incidence models from 18 years of county-level panicle-blast data in China. The reported 78.39% occurrence classification and incidence-error results concern that surveillance unit and seasonal disease outcome, not automatically a three-day field-level neck-blast endpoint. Lee and colleagues reported a best recall of 66.3% for Korean epidemic models, demonstrating that substantial missed-event risk can remain despite machine learning. [R05](https://doi.org/10.1094/PHYTO-08-22-0311-R) [R10](https://doi.org/10.5423/PPJ.NT.04.2022.0062)

An Indian advisory study published in 2026 reported strong ANN and logistic-regression results, including severity R-squared of 0.86 and AUC near 0.98. These support further local investigation, but the accessible material does not establish independent prospective performance for the proposed multimodal system. Its probability and disease-index thresholds should not be imported as universal treatment triggers. They must be checked against the intended field population, measurement scale and decision cost. [R09](https://doi.org/10.1016/j.mran.2026.100373)

### 4. Sentinel-2: useful canopy context, uncertain disease specificity

Sentinel-2 can provide repeatable field-level measures of canopy development and departures from expected growth. Such changes may accompany blast, but they may also reflect nutrient limitation, water stress, other diseases, crop establishment, senescence or lodging. Satellite features should therefore be interpreted alongside stage and field diagnoses, not used as direct pathogen measurements.

The 2025 Spanish study by Agenjos-Moreno and colleagues reported high classification accuracy, reaching approximately 94% at 55 days after sowing, with a later season held out for evaluation. That temporal separation is valuable. However, its disease classes were largely constructed from yield categories, with disease observations available on a smaller subset of fields. Yield-derived labels cannot independently establish early disease onset, and other yield constraints can influence the classification. This study supports investigating satellite signals associated with disease and production outcomes, while leaving the prospective symptom-forecasting question open. [R06](https://doi.org/10.3390/agriculture15242560)

Das and colleagues also reported promising spectral-index classification results, including 89.67% accuracy for an EVI-based analysis. The accessible study description does not establish a directly comparable prospective lead time for newly confirmed blast. Its outcome construction and independence of validation units therefore matter more to this proposal than the headline accuracy. [R11](https://doi.org/10.1016/j.rsase.2024.101394)

The Assam UAV-Sentinel-2 study cited in the concept is a useful local engineering precedent. It examined crop attributes such as biomass, leaf area and height across variable cropping conditions. It did not validate blast forecasts, and its seasonal observations do not resolve the problem of obtaining cloud-free optical data during every monsoon outbreak window. [R14](https://doi.org/10.1007/s44279-026-00537-z)

Official Sentinel-2 documentation describes native spatial resolutions of 10, 20 and 60 metres and a nominal five-day constellation revisit. Revisit is not a guarantee of a usable observation: cloud, shadow, haze and field geometry can reduce coverage. Red-edge information commonly involves 20-metre bands; resampling these to 10 metres does not create new spatial detail. Small or narrow fields may have too few uncontaminated pixels for stable estimates. The proposal should measure actual field coverage and observation age, with explicit missing-data states. [D03](https://documentation.dataspace.copernicus.eu/Data/SentinelMissions/Sentinel2.html)

### 5. Drones: strong prospects for current severity and scouting

Drone imagery offers finer spatial detail than Sentinel-2 and can localize symptomatic canopy patches or panicles. Lin and colleagues reported UAV RGB panicle-blast segmentation with 91.4% overall accuracy and an approximately 79% intersection-over-union result. These metrics evaluate segmentation of visible disease-associated regions; they are not estimates of future infection probability. Independence between image sets, flights and fields is critical when evaluating transportability. [R07](https://doi.org/10.1186/s13007-025-01333-4)

Liang and colleagues reported 98.90% holdout accuracy for leaf-blast severity grading using UAV multispectral data. The work used 1,801 curated regions of interest from small experimental plots over two years. A large number of image samples does not imply a large number of independent fields. Pooled plot or image partitions can preserve common background, cultivar and acquisition conditions, so this result should not become an expected accuracy target for new farms. [R08](https://doi.org/10.3390/plants15182854)

Zhao and colleagues used a hyperspectral vegetation index and machine learning for early leaf-blast detection, reporting 95.9% accuracy. Their acquisition included symptomatic observations. The result therefore does not by itself demonstrate prediction before symptoms. The narrow spectral wavelengths used in the proposed index are also not reproduced exactly by a generic multispectral camera. Sensor selection should follow the measurements required, rather than assuming every published index is available on every drone. [R20](https://doi.org/10.3390/agronomy14030602)

Drone-based stage assessment has a distinct role. Ma and colleagues estimated heading rate to identify a relevant monitoring period. This can help locate the susceptible crop window, but heading-rate estimation is not disease diagnosis or infection forecasting. Optional thermal imagery should initially be treated as an exploratory canopy-stress measurement, with a paired comparison to determine whether it adds value beyond weather and multispectral observations. [R19](https://doi.org/10.3390/land12020469)

### 6. What integration can reasonably add

A coupled crop-disease modelling study by Bregaglio and colleagues linked leaf and panicle blast with crop development and damage across cultivars and sites in northern Italy. It supports the principle that disease, crop stage and production impacts should be connected. It does not establish that an Indian multimodal system will predict short-term outbreaks accurately. [R17](https://doi.org/10.1016/j.eja.2016.02.009)

![Proposed integrated rice blast forecasting system](figures/system-architecture.png)

Figure 1. Proposed integration of the evidence streams. The schematic describes a research design, not demonstrated system performance. Leaf and neck endpoints require separate calibration and validation. Field feedback supplies observations for governed future updates; it does not automatically retrain a released model. A larger standalone image and editable diagram accompany the package.

The proposed system has a plausible division of labour: weather describes conducive conditions; epidemiology organizes biologically meaningful exposure histories; crop records locate susceptible stages; satellite time series supply wider canopy context; and drones improve local symptom and severity assessment. Their value may differ by disease, horizon and season. Drones could improve severity mapping without improving three-day onset prediction; satellite imagery could add value in clear periods but little during cloudy outbreaks.

For this reason, the research should compare four combinations on matched fields and issue dates: weather plus agronomy and disease history; that baseline plus satellite; baseline plus drone; and the full combination. Compare each with a transparent statistical baseline and a locally assessed process-based model. Missing inputs must be part of the evaluation, not removed by keeping only easy, clear-sky dates.

Spatial and temporal dependence must also shape validation. Randomly splitting image pixels, repeated observations or nearby fields can exaggerate generalization. Grouped and spatially separated evaluation is supported by cross-validation methodology for structured ecological data. Probability calibration requires its own assessment; strong discrimination or a high classifier score does not guarantee that a predicted 0.7 event probability occurs approximately 70% of the time. [R15](https://doi.org/10.1111/ecog.02881) [R21](https://proceedings.mlr.press/v70/guo17a.html)

### 7. Evidence-to-design matrix

| Evidence stream | What the evidence supports | What remains unproven | Consequence for this proposal |
| --- | --- | --- | --- |
| Weather and epidemiology [R01](https://doi.org/10.1186/1471-2105-7-485), [R02](https://doi.org/10.1186/s12859-019-3065-1), [R03](https://doi.org/10.2480/cib.J-21-069), [R04](https://doi.org/10.1016/j.ecoinf.2022.101950), [R05](https://doi.org/10.1094/PHYTO-08-22-0311-R), [R16](https://doi.org/10.5423/PPJ.OA.07.2020.0135) | Biologically meaningful exposure histories and useful forecasting baselines | Reliable probabilities after transfer to new Indian fields | Measure local microclimate; validate issued forecasts and calibrate locally |
| Panicle and neck biology [R12](https://doi.org/10.1111/ppa.13386), [R13](https://doi.org/10.1094/PDIS-01-26-0039-RE), [R18](https://doi.org/10.1094/PDIS-11-23-2390-RE) | Developmental stage and prior disease matter | A universal leaf-to-neck rule or single susceptible date | Separate neck labels; observe booting through post-heading stages |
| Satellite disease-associated signals [R06](https://doi.org/10.3390/agriculture15242560), [R11](https://doi.org/10.1016/j.rsase.2024.101394) | Repeatable canopy indicators can classify disease-related conditions | Specific early blast diagnosis and stable operational lead time | Use canopy features with diagnosis and confounder records |
| Drone assessment [R07](https://doi.org/10.1186/s13007-025-01333-4), [R08](https://doi.org/10.3390/plants15182854), [R20](https://doi.org/10.3390/agronomy14030602) | Fine-scale symptom localization and severity estimation | Independent-farm accuracy equal to image-split results | Split by field, season and flight; assess added scouting value |
| Crop monitoring and heading [R14](https://doi.org/10.1007/s44279-026-00537-z), [R19](https://doi.org/10.3390/land12020469) | Useful crop-stage and canopy engineering methods | Blast forecasting performance | Treat these as supporting components, not disease-validation studies |
| Structured validation [R15](https://doi.org/10.1111/ecog.02881), [R21](https://proceedings.mlr.press/v70/guo17a.html) | Separate evaluation and calibration are necessary | Adequate event numbers in this proposed pilot | Estimate uncertainty and revise sample size after the first season |

The accompanying evidence CSV gives study-specific endpoints, findings, limitations and design implications for all 20 DOI-bearing studies.

### 8. Feasibility assessment

| Component | Feasibility judgment | Main constraint | Practical response |
| --- | --- | --- | --- |
| Weather ingestion | Feasible, subject to access audit | Required variables, issue times and historical forecast archives may differ by product | Test real feeds and archive every issued forecast from project start |
| Leaf-wetness estimation | Feasible with local calibration | Station conditions may differ from canopy wetness | Use reference sensors across contrasting canopy and irrigation settings |
| Sentinel-2 time series | Feasible as intermittent context | Clouds, mixed pixels and delayed usable observations | Preserve image age and coverage; evaluate small-field eligibility |
| Drone monitoring | Feasible in a nested research cohort | Staff, travel, weather, processing and permissions | Schedule repeatable flights; assess marginal benefit per field visit |
| Field labels | Essential and resource intensive | Missed onset intervals, diagnostic ambiguity and rater variability | Frequent inspections, standard counts and expert quality review |
| Forecast models | Feasible with modest initial complexity | Limited independent outbreaks and changing management | Start with interpretable models and grouped validation |
| Nationwide deployment | Not established by this pilot | Only a few agroclimatic clusters and cultivars | Require external replication before broad operational claims |

IMD's public API documentation and government descriptions support the availability of several forecast products, including five-day district/block agrometeorological forecasts. They do not establish that every required hourly variable is available through one open endpoint. A seven-day city temperature feed is not equivalent to a complete hourly weather forecast for canopy wetness. Likewise, a rainfall-distribution category must not be interpreted as a rainfall amount. Access, licence, variable definitions, units and archive completeness need an initial product audit. Historical observations are a separate resource from archived forecasts. [D01](https://api.imd.gov.in/public/api_reference.html) [D02](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2223075&lang=2&reg=48) [D04](https://dsp.imdpune.gov.in/)

No reliable project price can be inferred from publications alone. Major costs will be personnel, repeat field assessment, drone services, station maintenance, travel, diagnosis and data processing. Free satellite access does not remove preparation and interpretation costs. A minimum useful deployment may ultimately consist of weather, phenology and field records, with satellite context and targeted drone scouting added only where they justify their cost.

### 9. Research gaps and decision

The strongest unresolved gaps are prospective validation with genuinely available weather forecasts; directly confirmed and separately defined leaf and neck outcomes; transfer across fields, seasons and cultivars; performance during cloud and sensor gaps; and economic value at a realistic scouting workload. A particularly important gap is the number of independent disease events: thousands of pixels or daily records cannot compensate for only a few affected fields.

**Recommendation: proceed with a staged, 36-month research pilot.** Establish the weather, phenology and diagnostic core first. Add satellite and drone measurements in a matched comparison. Freeze the system before the prospective evaluation season and report both successful and unsuccessful input combinations. Advance the most useful validated configuration, which may be simpler than the full concept. Claims of yield protection, reduced fungicide use or presymptomatic detection require additional evidence and are not assumed outcomes of this proposal.

### References

**R01.** Kaundal, R., Kapoor, A., Raghava, G. (2006). [Machine learning techniques in disease forecasting: a case study on rice blast prediction](https://doi.org/10.1186/1471-2105-7-485). BMC Bioinformatics, 7.

**R02.** Nettleton, D., Katsantonis, D., Kalaitzidis, A., et al. (2019). [Predicting rice blast disease: machine learning versus process-based models](https://doi.org/10.1186/s12859-019-3065-1). BMC Bioinformatics, 20.

**R03.** SUGAWARA, N., KOBAYASHI, T., HASE, S. (2021). [Forecasting of leaf blast using the dielectric leaf wetness sensor](https://doi.org/10.2480/cib.J-21-069). Climate in Biosphere, 21: 74-80.

**R04.** Ou, J., Kuo, C., Wu, Y., et al. (2023). [Application-oriented deep learning model for early warning of rice blast in Taiwan](https://doi.org/10.1016/j.ecoinf.2022.101950). Ecological Informatics, 73: 101950.

**R05.** Guo, F., Liu, W., Lu, M., et al. (2023). [Development of Two Early Forecasting Models for Predicting Incidence of Rice Panicle Blast in China](https://doi.org/10.1094/PHYTO-08-22-0311-R). Phytopathology®, 113: 448-459.

**R06.** Agenjos-Moreno, A., Simeón, R., Rubio, C., et al. (2025). [Early Detection of Rice Blast Disease Using Satellite Imagery and Machine Learning on Large Intrafield Datasets](https://doi.org/10.3390/agriculture15242560). Agriculture, 15: 2560.

**R07.** Lin, S., Huang, D., Wu, L., et al. (2025). [UAV rice panicle blast detection based on enhanced feature representation and optimized attention mechanism](https://doi.org/10.1186/s13007-025-01333-4). Plant Methods, 21.

**R08.** Liang, X., Song, Q., Lian, H., et al. (2026). [UAV Multispectral Remote Sensing for Rice Leaf Blast Severity Grading Using an Improved 1DCNN-Transformer Ensemble Model](https://doi.org/10.3390/plants15182854). Plants, 15: 2854.

**R09.** Jayashree, A., Prasannakumar, M., Chittaragi, A., et al. (2026). [Development of an actionable threshold based advisory system for rice blast management using artificial neural network and binomial logistic regression models](https://doi.org/10.1016/j.mran.2026.100373). Microbial Risk Analysis, 31: 100373.

**R10.** Lee, K., Han, J., Kim, K. (2022). [Optimizing Artificial Neural Network-Based Models to Predict Rice Blast Epidemics in Korea](https://doi.org/10.5423/PPJ.NT.04.2022.0062). The Plant Pathology Journal, 38: 395-402.

**R11.** Das, S., Bikram, P., Biswas, A., et al. (2025). [Multilayer optimized deep learning model to analyze spectral indices for predicting the condition of rice blast disease](https://doi.org/10.1016/j.rsase.2024.101394). Remote Sensing Applications: Society and Environment, 37: 101394.

**R12.** Du, Y., Qi, Z., Yu, J., et al. (2021). [Effects of panicle development stage and temperature on rice panicle blast infection by Magnaporthe oryzae and visualization of its infection process](https://doi.org/10.1111/ppa.13386). Plant Pathology, 70: 1436-1444.

**R13.** Ghatak, A., Willocquet, L., Kumar, J., et al. (2026). [Experimental investigation on disease transmission of rice blast from leaves to necks](https://doi.org/10.1094/PDIS-01-26-0039-RE). Plant Disease.

**R14.** Jena, P., Dutta, F., Handique, B., et al. (2026). [Advancing farm level crop monitoring through UAV–Sentinel 2 data integration under variable cropping scenarios of NER](https://doi.org/10.1007/s44279-026-00537-z). Discover Agriculture, 4.

**R15.** Roberts, D., Bahn, V., Ciuti, S., et al. (2017). [Cross‐validation strategies for data with temporal, spatial, hierarchical, or phylogenetic structure](https://doi.org/10.1111/ecog.02881). Ecography, 40: 913-929.

**R16.** Kim, K., Jung, I. (2020). [Development of a Daily Epidemiological Model of Rice Blast Tailored for Seasonal Disease Early Warning in South Korea](https://doi.org/10.5423/PPJ.OA.07.2020.0135). The Plant Pathology Journal, 36: 406-417.

**R17.** Bregaglio, S., Titone, P., Cappelli, G., et al. (2016). [Coupling a generic disease model to the WARM rice simulator to assess leaf and panicle blast impacts in a temperate climate](https://doi.org/10.1016/j.eja.2016.02.009). European Journal of Agronomy, 76: 107-117.

**R18.** Guo, F., Wang, R., Yao, H., et al. (2024). [Effects of Protection Time on Infection of Rice Panicle Blast](https://doi.org/10.1094/PDIS-11-23-2390-RE). Plant Disease, 108: 1842-1850.

**R19.** Ma, B., Cao, G., Hu, C., et al. (2023). [Monitoring the Rice Panicle Blast Control Period Based on UAV Multispectral Remote Sensing and Machine Learning](https://doi.org/10.3390/land12020469). Land, 12: 469.

**R20.** Zhao, D., Cao, Y., Li, J., et al. (2024). [Early Detection of Rice Leaf Blast Disease Using Unmanned Aerial Vehicle Remote Sensing: A Novel Approach Integrating a New Spectral Vegetation Index and Machine Learning](https://doi.org/10.3390/agronomy14030602). Agronomy, 14: 602.

**R21.** Guo, C., Pleiss, G., Sun, Y., Weinberger, K. Q. (2017). [On Calibration of Modern Neural Networks](https://proceedings.mlr.press/v70/guo17a.html). Proceedings of Machine Learning Research, 70: 1321-1330.

**D01.** India Meteorological Department (accessed 2026). [IMD public API reference](https://api.imd.gov.in/public/api_reference.html). Official documentation.

**D02.** Press Information Bureau, Government of India (accessed 2026). [Official account of district and block agrometeorological forecast services, 4 February 2026](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2223075&lang=2&reg=48). Official documentation.

**D03.** Copernicus Data Space Ecosystem (accessed 2026). [Sentinel-2 data and mission documentation](https://documentation.dataspace.copernicus.eu/Data/SentinelMissions/Sentinel2.html). Official documentation.

**D04.** India Meteorological Department (accessed 2026). [Data Supply Portal: historical meteorological observations](https://dsp.imdpune.gov.in/). Official documentation.
