# High-value crops midterm proposal

Public Markdown reference from the working document. Controlled links and contact details are omitted.

High Value Crop Production Profiles in Western Visayas

MIT 525 Midterm Data Mining Project Proposal

Name and Section: Vivien Nimue O. Quimpo-Almalbis - MIT-2A Date: October 13, 2026

Instructor: Dr. Regin Cabacas

This proposal asks whether municipality-level high-value crop reporting in Western Visayas can support interpretable crop production profiles. It uses LGU–DA workbooks approved for coursework and describes a planned mining workflow. No cluster model or planning recommendation has yet been produced.

## Executive Summary

The 2024 and 2025 workbooks each contain 1,596 municipality-month calendar slots across six provincial sheets, or 3,192 slots together. The completed extract contains 98,952 named-crop rows, but most production cells are blank; these rows are not confirmed reports. A full visible-sheet formula audit of exported workbook snapshots found broken references and displayed errors. Mixed-unit text and changed crop detail prevent a defensible pooled production total today. Descriptive coverage and source-quality profiles are feasible; municipality clustering remains conditional on data-owner definitions, a reviewed crop crosswalk, and adequate reporting. The structurally different 2026 workbook remains separate.

## 1 Problem Background and Research Question

DA Region VI receives high-value crop reports by province, municipality, month, and crop. A regional total can hide where reported activity is concentrated and where reporting is incomplete. Municipal crop typologies have been used to organize agricultural diversity for policy discussion, but a grouping is useful only when it reflects production patterns rather than spreadsheet omissions [1]–[4].

Research question: Which municipalities have similar, reliably reported mixes of high-value crop production in 2024–2025, and how sensitive are those profiles to missing reports and changes in crop definitions? Secondary question: Which source entries and reporting conventions need custodian review before comparison? The study describes reported production; it does not infer farm-level yield, profitability, or the cause of local differences.

## 2 Data Mining Framework

CRISP-DM is the primary framework. Its six iterative phases keep the DA decision, source meaning, preparation, modeling, evaluation, and controlled reporting connected. The work returns to Data Understanding if crop categories or monthly measures do not match, and returns to Preparation if missingness drives proposed clusters. Recent crop and farm typology studies support defining a useful profile before choosing a clustering algorithm [4]–[9]. The CRISP-DM process guide is listed separately under Framework Source.

| Phase | Project activity | Expected output and responsibility |
| --- | --- | --- |
| Business understanding | Define monitoring question, users, measurable success and restrictions. | Problem and success criteria; the researcher, with DA review proposed. |
| Data understanding | Inventory workbooks, categories, coverage, formulas and source arithmetic. | Data dictionary and quality report; the researcher, with the data custodian for definitions. |
| Data preparation | Exclude aggregate rows; harmonize geography and crop groups; preserve missingness. | Traceable municipality-crop table; the researcher. |
| Modeling | Compare a simple crop-profile baseline with k-means and agglomerative clustering. | Candidate profiles and settings; the researcher. |
| Evaluation | Check coverage, separation, resampling stability and local meaning. | Go/no-go report; the researcher, with DA review proposed. |
| Deployment | Present validated summaries under institutional controls. | Controlled report or dashboard; DA approval required. |

## 3 Business Understanding

The proposed users are DA regional high-value crop staff, provincial agriculture offices, and municipal agriculture officers. They could use a defensible profile to decide which crop patterns deserve discussion or source review. DA participation in interpretation is proposed, not yet arranged. The student confirmed that these records are approved for coursework; permission for wider distribution has not been established.

| Objective | Measurable success evidence | Mining link |
| --- | --- | --- |
| BO1 Describe municipal crop portfolios | Each eligible municipality has a profile with units and reporting coverage. | DMO1: cluster or descriptive profile. |
| BO2 Expose quality limits | Every exception has a workbook, tab, row and review reason. | DMO2: source-review screening. |
| BO3 Make comparisons reviewable | 2024 and 2025 views show the contributing municipalities and definitions. | DMO3: coverage-aware comparison. |
| BO4 Protect source records | Operational rows remain in controlled storage; public outputs contain only approved summaries. | All objectives. |

Success means a reader can distinguish observed crop activity from an absent report, understand why any municipalities were grouped, and trace findings to source rows. Unstable or low-coverage clusters will not be recommended. Key risks are category mismatch, summary-row double counting, formula errors, ambiguous zeros, short time coverage, and unconfirmed definitions.

## 4 Data Understanding

| Source | Structure observed | Planned use |
| --- | --- | --- |
| LGU–DA 2024 | Six province tabs plus consolidated tabs; broad crop categories. | Candidate historical year. |
| LGU–DA 2025 | Six province tabs plus regional consolidation; more variety-level columns. | Candidate historical year. |
| LGU–DA 2026 | Five province-named tabs, NUPAP and consolidation; 974 columns in several tabs. | Separate structural and quality follow-up. |
| PSA crop tables | Different statistical reporting design and geographic grain. | Optional provincial context only. |

One source row is a province-tab place label and calendar month. The audit-ready analytical grain is province × source place × year × month × named source crop. Each year has 1,668 monthly place/total rows in six province tabs; excluding 72 provincial monthly totals leaves 1,596 municipality-month slots. The derived extract has 35,112 named-crop rows in 2024 (22 columns per slot) and 63,840 in 2025 (40 columns per slot). Each month has 133 place positions, while 2025 has 135 distinct normalized spellings across the year. Exact normalized cross-year overlap is 132; municipality-name variants, Panitt An, and Concepcion require review. No authoritative geocode was present in the inspected leading columns. Province and consolidated totals are validation aids only.

| Field | Meaning and preliminary role | Quality question |
| --- | --- | --- |
| Province, municipality, month, year | Keys and reporting period. | Name harmonization and uniqueness. |
| Crop or variety | 2024 broad groups; 2025 variety-level groups. | Which categories may be summed without overlap? |
| Volume of production, MT | Candidate monthly production flow. | Is blank no report, no crop, or unavailable? |
| Area planted/harvested, ha | Potential scale or yield context. | Stock versus monthly event; no automatic sum. |
| Farmer and tree counts | Possible supporting context. | Repeated stock and total arithmetic. |
| Source tab and row | Record lineage. | Required for review and reproducibility. |

The snapshot audit found broken references, displayed errors, and unit inconsistencies. Detailed source-cell examples are kept in the controlled coursework materials.

The completed extract records original value, status, parsed numeric value when valid, and source coordinate. Production status counts are 2024: 1,826 numeric, 71 explicit zero, 33,165 blank, 41 text, and 9 dash; 2025: 3,044 numeric, 28 zero, 60,702 blank, 60 text, and 6 dash. No blank was converted to zero. Coverage and named-crop counts can be reproduced from the controlled derived package. Provincial and consolidated rows are excluded from analytical rows. The 2026 workbook differs in structure and is kept separate.

4.1 Completed Coverage Evidence

Of the 1,596 calendar slots in 2024, 634 have at least one numeric named-crop production value and 962 have none. In 2025 the corresponding counts are 762 and 834. A numeric value in one crop does not confirm a complete municipality report. The 2024 workbook uses 22 broad named crops; 2025 uses 40 named crops and varieties. An approved nonoverlapping crosswalk and unit review are prerequisites for comparable annual profiles. The audit-ready extract supports descriptive quality analysis now, while clustering feasibility remains unresolved.

| Quality dimension | Completed snapshot finding | Required check |
| --- | --- | --- |
| Completeness | Many crop-production slots are blank. | Report coverage by crop, year, month and place; ask what blanks mean. |
| Validity | Text appears in numeric production fields. | Preserve original text; parse only with documented rule and source review. |
| Consistency | 2024 broad groups differ from 2025 varieties; place spellings vary. | Create approved crop and place crosswalks. |
| Uniqueness | 3,192 calendar slots; 2025 place spellings vary. | Review crosswalk and extra labels before joining. |
| Accuracy | Broken formulas and mixed-unit production text found. | Review source cells; retain flags and originals. |
| Timeliness | 2026 differs in structure and named provincial coverage. | Keep outside historical comparison until audited. |
| Target quality | No supervised label or confirmed complete crop portfolio exists. | Use conditional unsupervised profiles; avoid prediction claims. |

4.2 Exploratory Analysis Plan

| View | Question answered | Interpretation control |
| --- | --- | --- |
| Coverage matrix | Which places, crops and months have usable entries? | Show denominator and distinguish blank, zero and text. |
| Crop category crosswalk | Which 2025 varieties can map to 2024 groups? | Reject overlap or incompatible definitions. |
| Production distribution | Where are reported positive quantities concentrated? | Show count, units, and outlier source links. |
| Area and production relationship | Are values plausible under source definitions? | Do not compute yield before denominator is verified. |
| Year comparison | Which apparent changes reflect coverage? | Compare like-for-like eligible places and groups. |

4.3 Source Questions to Resolve

The data custodian should confirm whether “volume of production” is output during the named calendar month, cumulative output, or another measure; whether `pcs.`, `poles`, and other text denote different units; and which totals are calculated from municipality rows. They should clarify blank, dash, and zero semantics and whether cacao/coffee varieties in 2025 are mutually exclusive and comparable to 2024 broad groups. These answers determine valid aggregation.

For planted area, harvested area, bearing trees, nonbearing trees, and farmer counts, the proposal will document whether each figure is a month-end stock, a monthly change, or a season-to-date total. A stock is compared at a defined reporting date and is not added across twelve months. Harvested area may be an event measure, but its source convention still needs confirmation. If production divided by harvested area is used as a diagnostic, both measures must refer to the same crop group and reporting period and the denominator must be positive. A discrepancy will be flagged, not automatically repaired.

The cross-year place list must also be checked against an authoritative municipality/city code list. Name-only matching can confuse variants such as “San Remigio” and “San Remegio”. The analysis will retain both original spellings and any reviewed standard name. The 2024, 2025, and 2026 workbook timestamps do not by themselves prove when each crop value was collected or finalized; the custodian must confirm the reporting cutoffs. These questions are part of the Data Understanding deliverable rather than assumptions buried in feature code.

## 5 Data Mining Task and Methodology

DMO1 proposes clustering only if municipality crop portfolios pass coverage, unit, and category checks. The baseline is a transparent descriptive profile of valid reported crops and coverage. Candidate methods are k-means and agglomerative clustering; their assumptions and scale sensitivity will be compared [10], [12]. No unobserved class label or future outcome is predicted.

| Method | Reason | Required check |
| --- | --- | --- |
| Descriptive baseline | Works even when clustering fails. | Coverage and category eligibility. |
| K-means | Simple scaled-feature centroids. | Compare small k range, balance and stability. |
| Agglomerative | Shows nested similarity among eligible municipalities. | Distance/linkage sensitivity and interpretation. |
| Exception screening | Flags arithmetic and unusual values for source review. | No automatic error declaration. |

Before fitting, the study will publish the final comparable crop mapping, eligible-municipality count, minimum coverage rule, feature formulas, and treatment of mixed units. Numerical scaling will be fitted within each development exercise; identifiers and province names are not numerical distance variables. Missing crop values will not be globally replaced with zero. Production totals will be summed across months only after the source custodian confirms they are period flows; planted area and tree counts will not be summed as if monthly flows.

Evaluate mean silhouette, group sizes, sensitivity to feature and coverage rules, and assignment agreement across 2024 and 2025 where comparable reporting exists [12]. Two years cannot establish long-run temporal stability. A cluster passes only if it has adequate source support and an interpretable crop mix without a dominant reporting artifact. Otherwise the study reports descriptive profiles and quality findings.

5.1 Candidate Feature and Validation Rules

| Feature or rule | Definition to finalize before fitting | Reason |
| --- | --- | --- |
| Reported production | Sum verified monthly production by comparable crop group within a year. | Measure observed volume without adding stock values. |
| Crop share | Verified crop volume divided by verified total among the same comparable groups. | Describe mix without equating blank with zero. |
| Activity frequency | Count months with a valid crop report, labeled separately from count of positive months. | Keep reporting coverage visible. |
| Scale transform | Consider log transform and robust scaling on eligible production features. | Prevent a few large volumes from dominating distance. |
| Eligibility | Fix the minimum comparable-group and month coverage after the audit, before modeling. | Avoid selecting records to improve the score. |
| Sensitivity | Repeat with alternative defensible coverage and feature definitions. | Test whether labels depend on arbitrary choices. |

A high silhouette score alone does not establish a useful agricultural typology. The evaluation report will show the number and fraction of municipalities retained, medians for each group, cluster-size balance, province composition, and examples near group boundaries. A dominant province or reporting pattern in a group will trigger source and feature review. Stability will be assessed by rebuilding the profile separately for 2024 and 2025 only for places with comparable reports in both years. This is a short-period consistency check, not external validation of future behavior.

## 6 Proposed Preparation and Evaluation Protocol

| Stage | Rule and control |
| --- | --- |
| Inventory | Freeze source IDs, tab names, source row coordinates and read dates. |
| Select rows | Use monthly municipality/city rows; exclude province and regional aggregates and hidden or working tabs. |
| Harmonize | Build reviewed province-place crosswalk; map varieties to common crop groups only with nonoverlap evidence. |
| Normalize values | Distinguish numeric zero, blank, dash, text anomaly and formula result; retain original value. |
| Validate | Check duplicate keys, units, nonnegative measures, farmer/tree totals, and source formula errors. |
| Create features | Aggregate period flows only; summarize stock measures at defined dates; carry coverage denominators. |
| Compare | Fit candidate methods to the same eligible municipalities; run sensitivity checks. |
| Interpret | Review group medians, province distribution and example source records with DA staff if available. |

The model will not use a random split of monthly rows because the same municipality appears repeatedly. Year-based checks will instead reveal changes in reported profiles, with unassessable places labeled as such. No classification accuracy or regression error will be claimed because there is no validated class or numerical target. Source discrepancies are a review queue, not evidence that a particular municipality reported incorrectly.

6.1 Risks and Decision Gates

| Risk | Possible effect | Decision gate |
| --- | --- | --- |
| Unclear blank meaning | False zero or artificial crop absence. | No portfolio share until reporting semantics are documented. |
| Different crop detail | Double-counting or unlike comparisons. | Only approved nonoverlapping crop families enter cross-year features. |
| Repeated stock measures | Inflated yearly area or farmer totals. | Use point-in-time summaries; do not sum monthly stock. |
| Formula or total discrepancy | Incorrect group profile. | Keep source value and flag; assess sensitivity. |
| Small eligible sample | Unstable or trivial clusters. | Report descriptive profiles only if groups are not defensible. |
| Geographic dominance | Model recreates provinces instead of crop behavior. | Interpret province distribution; compare within-province patterns. |

## 7 Expected Outputs and Responsible Use

Completed outputs are an audit-ready long-form crop extract, a municipality-month coverage index, a crop coverage table, and quality/formula audit reports. Planned outputs are a reviewed crop-category crosswalk, eligible municipality profiles, a conditional cluster comparison, and a source-review queue. Findings may guide reporting follow-up but not automatic resource allocation. Controlled operational rows are not for public GitHub.

7.1 Why the Proposed Technique Fits the Question

Agricultural typology studies show why crop profiles need a defined population and meaningful features. LaFevor [1] and Hassall et al. [2] provide general typology precedents, while Melo-Zipacon et al. [3] characterized cocoa farmers using biophysical and cultural variables. The cocoa study concerns farmers rather than Region VI municipalities, so its labels and thresholds are not transferred.

Recent applied studies motivate a bounded comparison. Muñoz et al. [4] used descriptive and clustering approaches for Colombian crop production. Banana, cocoa, Kerala, Indo-Gangetic, and Niger typology studies [5]–[9] illustrate how groups depend on variables, unit of analysis, and local context. The resulting labels and thresholds are not imported into this proposal.

The k-means review [10] explains one candidate algorithm; agricultural cocoa and coffee studies [11], [13], and [15] illustrate context-specific typologies. Cluster-validation work [12] and missing-data research [14] support the planned sensitivity and coverage checks. These precedents do not establish that the Region VI records already form valid clusters.

7.2 Alternatives and Their Limits

| Task | Fit to present data | Decision |
| --- | --- | --- |
| Supervised classification | No verified outcome class such as support priority or farmer risk. | Do not manufacture labels from arbitrary production cutoffs. |
| Forecasting or regression | Only two candidate comparable years, with sparse reports and changed crop detail. | Do not claim predictive accuracy at midterm. |
| Association rules | Could study co-occurrence, but blanks cannot be read as crop absence. | Defer unless explicit presence reporting is confirmed. |
| Anomaly detection | Could flag unusual numbers or formulas for review. | Use only as secondary screening, with source traceability. |
| Descriptive profiling | Works with transparent coverage and observed entries. | Use as baseline and fallback output. |

The choice of clustering is tied to the organizational question: whether a small number of meaningful municipality crop profiles can summarize comparable records. If the source audit leaves too few reliable cases, changing to another algorithm would not resolve the missing information. The final report should then state the feasibility result and present the descriptive findings that the evidence supports.

## 8 Ethics Privacy and Security

The selected analytical rows describe municipalities and crops, not named people, but the records are operational LGU–DA information. Coursework use is approved; wider sharing has not been established. The researcher will keep source rows and the derived extract in the controlled Drive folder, omit operational values from public GitHub, and seek owner clearance before any public examples. A blank report or low figure will not be treated as evidence that a municipality performed poorly. Human review is required before any consequential use.

The extract preserves source workbook, sheet, row, and cell identifiers for verification. It does not copy personal reporter details into the analytical table. Coverage, mixed units, broken formulas, and unapproved crop mappings will be reported alongside results. If the owner corrects a source value, the reproducible extraction can identify affected outputs. The study will describe associations and reporting patterns, not causal effects of an intervention.

## 9 Work Plan and Responsibilities

| Milestone | Target after proposal approval | Evidence |
| --- | --- | --- |
| Confirm definitions and access | Week 1 | Custodian questions, crop map and approval record. |
| Confirm source definitions | Week 2 | Unit rules, place crosswalk and approved crop mapping. |
| Prepare model features | Week 3 | Coverage-qualified municipality feature matrix if feasible. |
| Model and evaluate | Week 4 | Baseline, conditional clustering and sensitivity. |
| Review and report | Week 5 | Interpretation, limitations and controlled presentation. |

## 10 References

The following 15 research papers were published in 2021–2026. The list emphasizes crop and farm typology studies distinct from the rice proposal, with selected method references. Operational workbooks appear only in Appendix D.

[1] M. C. LaFevor, “Characterizing agricultural diversity with policy-relevant farm typologies in Mexico,” Agriculture, vol. 12, no. 9, art. 1315, 2022, doi: 10.3390/agriculture12091315.

[2] K. L. Hassall et al., “Construction of a generalised farm typology to aid selection, targeting and scaling of onfarm research,” Computers and Electronics in Agriculture, vol. 212, art. 108074, 2023, doi: 10.1016/j.compag.2023.108074.

[3] W. F. Melo-Zipacon, D. S. Taborda Lozada, and I. Blanco-Gutiérrez, “A typological characterization of cocoa farmers in the Amazon region of Colombia based on biophysical and cultural variables,” Agroforestry Systems, vol. 99, art. 183, 2025, doi: 10.1007/s10457-025-01278-6.

[4] N. D. Muñoz, J. Barón-Velandia, and S.-C. Vanegas-Ayala, “Descriptive analysis and clustering-based productive scale segmentation of Colombian transitory crop production: A departmental-level approach,” Agriculture, vol. 16, no. 9, art. 980, 2026, doi: 10.3390/agriculture16090980.

[5] C. A. Quiloango-Chimarro, H. R. Gioia, and J. de Oliveira Costa, “Typology of production units for improving banana agronomic management in Ecuador,” AgriEngineering, vol. 6, no. 3, pp. 2811–2823, 2024, doi: 10.3390/agriengineering6030163.

[6] J. W. Hawkins et al., “Low-emissions and profitable cocoa through moderate-shade agroforestry: Insights from Ghana,” Agriculture, Ecosystems & Environment, vol. 367, art. 108961, 2024, doi: 10.1016/j.agee.2024.108961.

[7] A. Innazent et al., “Farm typology of smallholders integrated farming systems in Southern Coastal Plains of Kerala, India,” Scientific Reports, vol. 12, 2022, doi: 10.1038/s41598-021-04148-0.

[8] J. Kaur et al., “Farm typology for planning targeted farming systems interventions for smallholders in Indo-Gangetic Plains of India,” Scientific Reports, vol. 11, art. 20978, 2021, doi: 10.1038/s41598-021-00372-w.

[9] H. H. Hamidou et al., “Inferring multilocal typologies of agrosystems and farmers’ practices: A methodological basis for the setting of participatory breeding designs,” Heliyon, vol. 9, no. 3, art. e13992, 2023, doi: 10.1016/j.heliyon.2023.e13992.

[10] A. M. Ikotun, A. E. Ezugwu, L. Abualigah, B. Abuhaija, and J. Heming, “K-means clustering algorithms: A comprehensive review, variants analysis, and advances in the era of big data,” Information Sciences, vol. 622, pp. 178–210, 2023, doi: 10.1016/j.ins.2022.11.139.

[11] S. Guillén Mendoza, F. Urdaneta, and E. Portillo, “Tipificación socioproductiva de los agroecosistemas de producción de cacao de Manabí, Ecuador,” Agroalimentaria, vol. 29, no. 56, pp. 65–81, 2023, doi: 10.22004/ag.econ.338856.

[12] B. A. Hassan et al., “From A-to-Z review of clustering validation indices,” Neurocomputing, vol. 601, art. 128198, 2024, doi: 10.1016/j.neucom.2024.128198.

[13] T. Getahun, G. Mamo, D. Markos, G. Haile, and G. Tesfaye, “Principal component and cluster analysis of coffee production environments in the Gedeo Zone of southern Ethiopia,” Beverage Plant Research, vol. 5, art. e028, 2025, doi: 10.48130/bpr-0025-0015.

[14] L. Ren, T. Wang, A. S. Seklouli, H. Zhang, and A. Bouras, “A review on missing values for main challenges and methods,” Information Systems, vol. 119, art. 102268, 2023, doi: 10.1016/j.is.2023.102268.

[15] G. D. Konan, K. B. Kpangui, K. A. Kouakou, and Y. S. S. Barima, “Typologie des systèmes agroforestiers à base de cacaoyers selon le gradient de production cacaoyère en Côte d’Ivoire,” International Journal of Biological and Chemical Sciences, vol. 17, no. 2, pp. 378–391, 2023, doi: 10.4314/ijbcs.v17i2.7.

## Framework Source

P. Chapman et al., CRISP-DM 1.0 Step-by-Step Data Mining Guide, CRISP-DM Consortium, 2000. https://kddlab.com/files/CRISPWP-0800.pdf

## Appendix A Preliminary Data Evidence

Counts are from the read-only 2024–2025 extract and the visible-sheet formula audit of exported snapshots. They describe source coverage, not fitted models or confirmed crop absence.

| Check | 2024 | 2025 | Implication |
| --- | --- | --- | --- |
| Municipality-month slots | 1,596 | 1,596 | Calendar positions, not confirmed reports. |
| Named-crop long rows | 35,112 | 63,840 | 2024 has 22 crop columns; 2025 has 40. |
| Numeric production cells | 1,826 + 71 explicit zeros | 3,044 + 28 explicit zeros | Most crop cells are blank. |
| Blank production cells | 33,165 | 60,702 | Do not interpret blank as zero. |
| Slots with any numeric production | 634 | 762 | A valid cell does not prove complete reporting. |
| Literal #REF! formulas | 16 | 6 | Review source references before modeled totals. |
| Displayed spreadsheet errors | 34 | 33 | Retain source-linked error register. |

The separate 2026 snapshot has 550,066 formulas, two literal #REF! formulas, and 14 displayed error cells. It has a different layout and no Negros Occidental-named tab; it is not pooled with 2024–2025.

## Appendix B Provenance and Cleaning Rules

1. Keep all source and working workbooks unchanged. Extract from read-only snapshots and record workbook, sheet, row, and cell.

2. Use six provincial sheets in each historical year; exclude 72 provincial monthly total rows per year, consolidated sheets, grand totals, and unnamed other-crop columns.

3. Preserve the original place and crop labels. Treat 2025 municipality-name variants as unresolved crosswalk entries until reviewed.

4. Preserve blank, dash, explicit zero, numeric, and text entries separately. Do not parse pieces or poles as metric tons.

5. Do not sum repeated monthly area, farmer, or tree stocks. Aggregate production only after confirming monthly flow semantics and consistent units.

6. Keep the 2024 broad crop labels and 2025 variety labels separate until an approved non overlapping mapping exists.

7. Carry the 2026 snapshot separately. Report formula errors and source-total discrepancies; do not silently repair source values.

Questions for the data custodian: What do blank, dash, and zero mean? Is production monthly or cumulative, and what units apply to text entries? Are cacao and coffee varieties mutually exclusive? Are area, farmer, and tree counts stocks or monthly events? Which totals are authoritative, and what are the reporting cutoffs?

## Appendix C Submission Readiness

The midterm submission is a proposal. This document includes CRISP-DM mapping, business and data understanding, the proposed mining task, preparation and evaluation rules, ethics, timeline, references, and preliminary audit evidence. The companion filled Project Description template shows the answers in the original course format. No fitted cluster or operational recommendation is claimed.

## Appendix D Controlled Data Sources

The copied operational workbooks and derived files are approved for coursework and remain in the controlled Drive folder. They are not counted as research-paper references.

Working folder: [controlled Drive link omitted]

2024 working copy: [controlled Drive link omitted]

2025 working copy: [controlled Drive link omitted]

2026 working copy, separate: [controlled Drive link omitted]

Derived 2024–2025 analytical CSVs and audit JSONs are in the same controlled working folder as individual files.
