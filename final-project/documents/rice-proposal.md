# Rice midterm proposal

Public Markdown reference from the working document. Controlled links and contact details are omitted.

Municipality Rice Production Patterns in Western Visayas

MIT 525 Midterm Data Mining Project Proposal

Gilmour B. Almalbis

MIT-2A

Instructor: Dr. Regin Cabacas

October 13, 2026

Submitted for the MIT 525 midterm project. The proposed study uses LGU–DA rice planting, harvest, and production records approved for coursework. It proposes a method and an evaluation plan; model fitting and operational recommendations remain for future work.

## Executive Summary

The project asks whether the 101 municipalities represented in Western Visayas LGU–DA rice records can be grouped into useful, interpretable seasonal profiles. Monthly planting and harvest workbooks from 2016–2025 have already been assembled into a reproducible panel of 12,120 municipality-month rows across five provinces. The panel is suitable for descriptive analysis and conditional clustering, but unreported cells are common. The project will therefore make reporting coverage visible in every profile and evaluate whether any clusters are stable enough to guide human review.

CRISP-DM organizes the proposal from the planning decision through data understanding, preparation, modeling, evaluation, and controlled reporting [1]. The midterm submission establishes the problem, documents the data audit, and specifies a testable mining plan. It does not claim a fitted model, a causal effect, or a deployed decision system.

## 1 Problem Background and Research Question

Rice activity is reported in separate annual planting and harvest workbooks, each with monthly worksheets and municipality records. Regional and provincial totals are useful summaries, but they hide variation among municipalities. Recent district-level rice clustering and municipality-level farm typologies show why geographic detail can matter for exploratory grouping [3], [4]. Planning staff need a way to compare seasonal patterns while seeing where reporting gaps limit confidence. The LGU operational records are the project source; PSA palay estimates use a survey methodology and serve only as independent context [2].

Research question: Which municipalities show similar long-run patterns in reported planted area, harvested area, production, and yield, and how robust are those patterns to incomplete reporting and year-to-year variation? Secondary question: Which records or patterns merit source review before they influence a planning discussion?

The scope is the 2016–2025 monthly municipality panel. The 2026 workbooks are retained as a separate, incomplete reference and will not enter model development or historical trend comparisons. Outputs are for coursework and analyst discussion, subject to LGU–DA sharing controls.

## 2 Data Mining Framework

CRISP-DM is appropriate because the decision problem and the evidence must be checked before choosing an algorithm. Its six phases are iterative: a failed data-quality check can change the question or feature design, and an uninterpretable model can send the work back to preparation [1].

| CRISP-DM phase | Project application | Midterm evidence or planned output |
| --- | --- | --- |
| Business understanding | Define who uses the profiles and what a useful monitoring decision is. | Research question, stakeholders, objectives, risks. |
| Data understanding | Inspect source coverage, fields, formulas, missingness, and relationships. | 22-workbook audit and 2016–2025 panel quality report. |
| Data preparation | Build coverage-qualified municipality features with source lineage. | Reproducible extraction and planned feature rules. |
| Modeling | Compare simple descriptive grouping with candidate clustering. | Predeclared methods and parameter search. |
| Evaluation | Check separation, stability, temporal transfer, and interpretation. | Decision gates and validation plan. |
| Deployment | Report aggregate profiles and a review queue only if validated. | Controlled reporting and review plan. |

## 3 Business Understanding

3.1 Decision context

The proposed users are DA regional rice-program analysts, provincial agriculture offices, and municipal agriculture officers. A profile could help them decide which locations or seasons deserve discussion or data review. Agricultural typology studies show how grouping can support targeted review, while the choice of features and groups still requires local interpretation [5], [6]. The student researcher will produce the analysis; the participation of DA reviewers in interpreting future clusters is proposed and has not yet been arranged.

| Objective | Success evidence | Linked mining objective |
| --- | --- | --- |
| Profile seasonal rice activity | Every eligible municipality has an interpretable profile with a coverage score. | DMO1 |
| Surface unusual entries | Each flagged record has a reason, workbook/sheet/row reference, and review status. | DMO2 |
| Make comparisons reviewable | Summaries show units, denominators, missingness, and uncertainty. | DMO3 |
| Respect source differences | 2026 and PSA figures remain separate from the historical LGU panel. | DMO1–DMO3 |

3.2 Constraints and risks

LGU–DA records are approved for coursework, according to the student. This approval does not imply permission to publish operational rows or identify individual reporters. Row-level extracts stay in controlled Drive storage; public GitHub contains only documentation and code. The study also depends on source definitions, reporting completeness, and a domain reviewer to assess whether a mathematical group has practical meaning. No allocation decision will be automated from the clusters.

## 4 Data Understanding

4.1 Sources and access

The primary sources are 11 normalized annual planting workbooks and 11 normalized annual harvest/production workbooks covering 2016–2026 in controlled Drive working copies (Appendix D). Only 2016–2025 enter the historical panel. Source spreadsheets were read without changing originals or working copies. A value-only extract and build script reproduce the analytical panel (Appendix D). PSA palay production statistics are a separate benchmark whose survey design differs from the LGU operational reports [2].

| Source | Grain and period | Use |
| --- | --- | --- |
| LGU–DA planting and harvest copies | Municipality × month × year, 2016–2025 | Primary analysis; 12,120 joined records. |
| LGU–DA 2026 copies | Same calendar grain; year incomplete | Separate quality follow-up only. |
| PSA palay statistics | Published survey estimates, generally province or broader | Context; no row-level merge or equality assumption. |

4.2 Unit, variables, and provenance

Each analytical row represents one geocode, calendar month, and year. The key is unique across 12,120 rows: 101 municipalities × 12 months × 10 years. The five provinces are Aklan, Antique, Capiz, Guimaras, and Iloilo. The source extracts retain the source workbook ID, sheet, and row for both planting and harvest. Municipality name is descriptive; geocode is the join key. The model will aggregate monthly records into one feature profile per municipality, so repeated monthly rows are not treated as 12,120 independent municipalities.

| Field | Meaning and unit | Treatment |
| --- | --- | --- |
| Planted area | Monthly all-ecosystem total, hectares | Candidate activity feature; blanks preserved. |
| Rice physical area | Reported area, hectares | Diagnostic for exceedance review. |
| Harvested area | Monthly palay total, hectares | Candidate activity feature; blanks preserved. |
| Production | Monthly palay total, metric tons | Candidate activity feature; blanks preserved. |
| Reported yield | Metric tons per harvested hectare | Arithmetic check; possible feature if reliable. |
| Year, month, geocode | Period and municipality identity | Keys and seasonality; not numeric identifiers in distance. |

4.3 Audit and initial quality findings

The full visible-tab formula scan covered all 22 copied workbooks and 190,302 formulas. It found no calculated spreadsheet errors. No visible 2016–2025 formula matched the external-reference patterns used in the audit; visible annual sheet references resolve to existing visible monthly tabs. The 2026 workbooks contain 168 external import formulas (132 planting and 36 harvest), so their current values remain dependent on another operational spreadsheet. Hidden tabs and annual summary tabs were excluded from the analytical records [4].

In the 2016–2025 panel, 2,595 planted-area cells and 2,658 harvested-area, production, and reported-yield cells are blank. They are unreported values, not observed zeros. Six rows have planted area greater than reported rice physical area; they remain unchanged and flagged. All present source measures are nonnegative. Reported yield agrees with production divided by harvested area to within 0.02 MT/ha for historical rows where both can be checked. One place-name difference, Sapian versus Sapi-An, is reconciled by the same geocode. There are no duplicate period–geocode keys or missing cross-source keys [4].

These checks support a cautious feasibility finding: descriptive profiles are ready to build, while clustering needs coverage qualification and sensitivity analysis. Formula checks do not establish that every manually entered number is correct. Planting and harvest totals in the same calendar month can describe different crop cohorts, so their difference is not treated as an accounting error.

4.4 Planned exploratory analysis

Before modeling, the study will calculate per-field and per-municipality coverage for each year and month. A calendar heatmap will display observed and blank cells separately so that a low monthly total cannot be mistaken for a missing report. Distribution plots will compare planted and harvested area, production, and yield within each province, with the sample size printed beside every estimate. These plots will be generated from the fixed historical extract rather than live source formulas. Recent rice-calendar and phenology studies document how rice timing varies by season and location; they motivate separate planting and harvest views here, although this proposal uses administrative reports rather than satellite-derived dates [7]–[9].

Seasonal comparisons will use observed monthly values and show the number of contributing municipalities. The annual trend view will separate the volume reported from reporting coverage; it will not interpret a fall in summed reports as a fall in regional production unless coverage is sufficiently comparable. Planted area and harvested area will be examined with plausible crop timing in mind, but no same-month equality constraint will be imposed. Arithmetic and range checks will be documented as questions for a custodian, not automatic corrections.

A data dictionary will confirm whether each source total is a monthly event count, an accumulated-to-date value, or another reporting convention. This is a necessary gate before temporal aggregation. It will also verify whether “physical area” is intended as a fixed parcel area, a season-specific cultivated area, or an administrative measure. The six exceedances cannot be resolved reliably from arithmetic alone. The preliminary extract preserves them for review and allows an analysis with and without those rows.

4.5 Coverage by year

Missingness is not uniform over time. The table below gives blank values for the two principal totals out of 1,212 municipality-month slots per year. It is an observed reporting pattern, not a measure of zero activity. The higher blank counts in some years are a reason to compare coverage before interpreting an annual rise or fall.

| Year | Blank planted area | Blank harvest and production |
| --- | --- | --- |
| 2016 | 366 | 439 |
| 2017 | 230 | 246 |
| 2018 | 189 | 178 |
| 2019 | 260 | 257 |
| 2020 | 271 | 268 |
| 2021 | 230 | 225 |
| 2022 | 151 | 171 |
| 2023 | 170 | 170 |
| 2024 | 375 | 334 |
| 2025 | 353 | 370 |

The 2024–2025 temporal check must therefore report both the stability of profiles and the effect of higher blank counts. If late-period coverage is too weak for a municipality, the validation will mark that case unassessable rather than count it as a changed cluster. This qualification is essential to avoid overstating the model’s generalization.

## 5 Data Mining Task and Methodology

5.1 Task definition

DMO1 is unsupervised clustering of municipality-level seasonal rice profiles. There is no validated class label, making supervised accuracy inappropriate. DMO2 is secondary anomaly screening to prepare a source-review list, not to declare records wrong. DMO3 is descriptive comparison of province and season patterns with visible reporting coverage. Reviews of k-means and broader clustering families support comparing a small set of methods with different assumptions rather than treating one algorithm as definitive [10], [11].

| Method | Reason to try | Limit and planned check |
| --- | --- | --- |
| Descriptive production quartiles | Transparent non-model baseline. | May hide seasonality; compare coverage and province. |
| K-means, k = 2–6 | Simple, interpretable centroids on scaled features. | Sensitive to outliers and k; compare silhouette and stability. |
| Agglomerative clustering | Shows nested similarity among 101 municipalities. | Distance and linkage sensitive; inspect dendrogram and stability. |
| DBSCAN, exploratory | Can isolate sparse profiles without forcing a cluster. | Use only if distance diagnostics support density separation. |

5.2 Analysis design

Candidate features include annual and seasonal sums or means of planted area, harvested area, and production; month-of-year concentration; annual variability; and reporting coverage. Yield is considered only where its denominator is valid. To prevent correlated totals from dominating, the analysis will compare a compact feature set with a richer one. Province will be used for interpretation and stratified checks, not treated as a numeric distance feature. All scaling and any imputation will be fitted on development years only.

The planned development period is 2016–2023. The 2024–2025 records form a later temporal check of whether municipal profiles retain similar interpretation. Within development years, repeat feature building and clustering over resampled years to assess assignment stability. A random row split would leak the same municipalities and adjacent seasons across train and test, so the split follows time. Low-coverage municipalities may be described separately instead of forced into a cluster.

5.3 Evaluation and decision rule

Evaluate the candidate models against the baseline using mean silhouette, cluster-size balance, sensitivity to feature choice and scaling, year-resampling adjusted Rand index, and 2024–2025 profile consistency. Internal validation indices such as silhouette summarize separation without ground-truth classes [12]; adjusted Rand index compares assignments under resampling, an approach discussed in the cluster-stability literature [13]. These metrics are necessary but not sufficient: the groups must also have clear feature descriptions and survive DA interpretation.

Provisional go/no-go gates are silhouette at least 0.25, resampling adjusted Rand index at least 0.70, and at least 80% of municipalities meeting a predeclared coverage rule. These are proposed screening thresholds, not observed results or universal standards. The final coverage rule will be fixed before fitting after the missingness profile is reviewed. If the gates or interpretation fail, the project will report descriptive profiles and the data-quality review queue without recommending clusters.

5.4 Feasibility of alternative tasks

The same panel could eventually support anomaly detection or forecasting, but neither should displace the midterm’s primary clustering question. Anomaly detection is feasible as a source-review aid because unusually high or low area and yield values can be identified after accounting for season and municipality scale. It cannot identify an error by itself: genuine weather, planting cycles, changed area, and late reporting could all appear unusual. Every alert therefore needs a human disposition and a link to its source record. The six planted-area exceedances are an initial review list, not proof of erroneous reporting.

Forecasting requires a different target and a stronger temporal design. A model that predicts monthly production from contemporaneous planting could be misleading because planting and harvest in the same month may concern different crop cohorts. It would need a defensible crop-lag relationship, enough consecutive nonblank observations, a seasonal naive baseline, and out-of-time error estimates. The project will not present a forecasting performance claim at midterm. If the clustering analysis proves unreliable because of coverage or unstable groups, the alternative submission remains a valid descriptive and quality assessment, not an untested switch to a more complex predictor. Recent reviews of rice and general crop-yield prediction identify data scarcity, temporal design, and generalization as important constraints, reinforcing this narrower midterm scope [14], [15].

Association rules and classification are also poor fits for the present question. There are no validated categorical outcomes for classification. Discretizing continuous production solely to create transactions would throw away magnitude and invite arbitrary thresholds. The chosen methods therefore follow the available evidence and the monitoring decision rather than the availability of algorithms.

5.5 Detailed validation protocol

For each candidate feature set, the study will publish the exact definition, scaling parameters, and number of eligible municipalities. The same eligible set will be used for fair method comparisons. K-means will be tried with multiple random initializations for each k from two through six. Agglomerative clustering will compare a small set of defensible linkage and distance choices. DBSCAN will be evaluated only after inspecting neighborhood distances; a large proportion of points labeled as noise will be treated as a reason to reject it as a general profiling method. The descriptive quartile baseline remains available regardless of fitted-model quality.

A within-development resampling exercise will draw sets of whole years from 2016–2023, rebuild profiles, refit the candidate method, and compare assignments for municipalities common to both runs. This tests whether one or two years drive the group labels. The later 2024–2025 period will be summarized using the development-period transformation; its profiles will be compared to the learned groups without refitting the scaler on later data. Sensitivity checks will vary the coverage rule, exclude flagged source rows, and remove one correlated feature family at a time. All such comparisons will report the change in eligible municipality count, since a more stable model obtained by excluding many municipalities may be less useful to planners.

No single metric will decide the outcome. Silhouette can favor compact geometric groups even when groups lack a policy-relevant explanation. Adjusted Rand index can reveal unstable assignments, but high stability can also arise from a dominant province or size variable. Therefore, interpretation will compare group medians, variability, reporting coverage, geographic distribution, and example municipalities. Where a group is almost entirely a province, the study will ask whether the model discovered production behavior or simply recreated geography. Proposed DA reviewers would examine a small, traceable set of representative and borderline municipalities before any recommendation is made.

## 6 Proposed Data Preparation

The source-to-panel steps already completed are reproducible: read only the exact visible January–December tabs; select municipality geocodes while excluding provincial and regional totals; take each top-level all-ecosystem monthly total once; join planting and harvest on year, month, and geocode; preserve blanks; retain workbook, sheet, and row lineage; calculate yield only when production and positive harvested area are present (Appendix D). No source workbook was edited.

For model preparation, first calculate coverage by municipality, measure, month, and year. Then create seasonal and annual features from observed values with their denominators. Exclude or separately review low-coverage profiles; do not replace all blank totals with zero. Inspect the six planted-area exceedances and implausible yields against source rows. Normalize numeric features using development-period parameters, document outlier handling, and run sensitivity analyses with and without flagged rows. The extraction, feature rules, exclusions, and software versions will be recorded so another analyst can reproduce the result.

The first feature set will be deliberately small: median observed annual production, median annual harvested area, a within-year monthly concentration measure, yield where enough valid denominators exist, and reporting coverage. A second set may add planted area and year-to-year variability if they contribute distinct information. Absolute volume and per-area measures answer different questions; both will be labeled clearly. Features that are mathematically redundant, such as production, area, and a yield calculated directly from both, will be checked for excess weighting. The final matrix will include one row per eligible municipality, a separate metadata sheet for province and geocode, and a feature dictionary listing units and formulas.

Missingness will be handled at the feature level. For totals, a municipality-year with inadequate monthly coverage will be marked unavailable rather than inflated by treating unreported months as zero. If a limited imputation method is necessary for a candidate algorithm, its parameters will be learned on development years and the results compared with complete-case profiles. All exclusions will be counted by province and year to reveal whether the retained sample becomes geographically unbalanced. If the data custodian confirms that a particular blank convention represents an actual zero, the rule will be documented and applied only to that field and period. Missing-data reviews show that the appropriate treatment depends on the missingness pattern and intended analysis; comparisons with and without limited imputation will therefore be reported rather than assumed equivalent [16], [17].

## 7 Expected Outputs and Action

If evaluation supports clustering, the planned outputs are an aggregate municipality-profile report; maps or heatmaps of seasonal activity and coverage; cluster descriptions using feature medians and representative profiles; and a record-review queue with source lineage. If evaluation does not support clustering, the project still provides a transparent descriptive account of seasonality, coverage, and data issues. Every display will state the period, unit, denominator, and missingness. Analysts should verify unusual values with source custodians before using them in planning.

The intended decision path is modest. An analyst first sees which municipalities have sufficient reporting, then compares seasonal profiles within an appropriate provincial context, then opens flagged records and asks a local officer to explain them. The report will state what the profile suggests and what it cannot determine. It will avoid ranking municipalities as “good” or “bad,” because observed production reflects land area, ecology, reporting practice, and other factors not isolated by this design. There is no deployment target for the midterm; a controlled report is only a possible later output after evaluation.

## 8 Ethics Privacy and Security

The selected panel identifies municipalities rather than persons, but it is operational LGU–DA information. Coursework approval has been confirmed by the student. Access is limited to the approved Drive workspace and the course submission; broader release requires the data owner’s permission. Public GitHub will contain code, workflow, and aggregate documentation only. The proposal will not label a municipality as underperforming solely from an incomplete or unusually low report. Human review is required before any consequential action, and the analysis will document uncertainty and source revisions.

Data minimization is built into the derived panel: the analytical fields contain geographic and production measures and omit personal reporter details. Source identifiers are kept only to support verification and will be handled inside the controlled workspace. A public presentation, if later permitted, should use aggregated findings or examples cleared by the owner. The study will maintain a record of source workbook versions and transformation steps so a corrected upstream value can be traced to every affected output. Results should be described as associations or profiles, never as proof that a particular intervention caused a production change.

## 9 Work Plan and Responsibilities

| Stage | Timing after midterm | Owner and deliverable |
| --- | --- | --- |
| Confirm definitions and scope | Week 1 | Gilmour B. Almalbis; field dictionary and permission record. DA custodian consultation proposed. |
| Profile coverage and quality | Week 1 | Student; documented missingness, anomaly, and source checks. |
| Build model features | Week 2 | Student; versioned feature matrix and exclusions. |
| Compare methods | Week 3 | Student; baseline and candidate clustering runs. |
| Evaluate and interpret | Week 4 | Student; stability report. DA interpretation proposed, subject to availability. |
| Prepare controlled report | After validation | Student; aggregate outputs and review queue for approved audience. |

The midterm submission is this proposal. The later modeling and interpretation stages are planned work; dates should be aligned with the instructor’s course schedule.

9.1 Deliverable and acceptance record

At the end of data understanding, the student will freeze a data dictionary, a quality log, and the coverage rule for modeling. The modeling stage will produce the exact feature matrix, parameters, candidate assignments, and random seeds. The evaluation stage will record every candidate’s eligibility count, separation, stability, and interpretation. A short decision note will state whether the predeclared gates were met and, if not, why only descriptive results are appropriate. These artifacts make the later work auditable and keep the present proposal’s promises testable.

The student is responsible for extraction, analysis, writing, and the coursework submission. LGU–DA custodians would be asked to clarify field definitions and specific source anomalies; DA analysts would be invited to review the usefulness of group descriptions. These external roles are prospective and are not represented as confirmed project team members. The required computing resources are modest: a controlled file workspace, spreadsheet access, and standard statistical software are enough for 101 municipality profiles. The main resource risk is domain review availability, followed by source-definition ambiguity and uneven reporting coverage.

## 10 References

[1] P. Chapman et al., CRISP-DM 1.0 Step-by-Step Data Mining Guide, CRISP-DM Consortium, 2000. [Online]. Available: https://kddlab.com/files/CRISPWP-0800.pdf. Accessed: Oct. 12, 2026.

[2] Philippine Statistics Authority, “Technical Notes on Palay and Corn Production Survey,” 2024. [Online]. Available: https://psa.gov.ph/content/technical-notes-palay-and-corn-production-survey. Accessed: Oct. 12, 2026.

[3] S. Sahlan et al., “Temporal clustering of rice productivity (1986–2023): Implications for integrated soil fertility management and food security,” Frontiers in Sustainable Food Systems, vol. 10, 2026, doi: 10.3389/fsufs.2026.1899969.

[4] M. C. LaFevor, “Characterizing agricultural diversity with policy-relevant farm typologies in Mexico,” Agriculture, vol. 12, no. 9, art. 1315, 2022, doi: 10.3390/agriculture12091315.

[5] K. L. Hassall et al., “Construction of a generalised farm typology to aid selection, targeting and scaling of onfarm research,” Computers and Electronics in Agriculture, vol. 212, art. 108074, 2023, doi: 10.1016/j.compag.2023.108074.

[6] M. Awoke Eshetae, W. Abera, L. Tamene, K. Mulatu, and A. Tesfaye, “Understanding farm typology for targeting agricultural development in mixed crop-livestock farming systems of Ethiopia,” Farming System, vol. 2, no. 3, art. 100088, 2024, doi: 10.1016/j.farsys.2024.100088.

[7] H. Li et al., “ChinaRiceCalendar – seasonal crop calendars for early-, middle-, and late-season rice in China,” Earth System Science Data, vol. 16, pp. 1689–1701, 2024, doi: 10.5194/essd-16-1689-2024.

[8] X. Zhao, K. Nishina, T. K. Akitsu, L. Jiang, Y. Masutomi, and K. N. Nasahara, “Feature-based algorithm for large-scale rice phenology detection based on satellite images,” Agricultural and Forest Meteorology, vol. 329, art. 109283, 2023, doi: 10.1016/j.agrformet.2022.109283.

[9] H. Yang et al., “A systematic method for spatio-temporal phenology estimation of paddy rice using time series Sentinel-1 images,” Remote Sensing of Environment, vol. 259, art. 112394, 2021, doi: 10.1016/j.rse.2021.112394.

[10] A. M. Ikotun, A. E. Ezugwu, L. Abualigah, B. Abuhaija, and J. Heming, “K-means clustering algorithms: A comprehensive review, variants analysis, and advances in the era of big data,” Information Sciences, vol. 622, pp. 178–210, 2023, doi: 10.1016/j.ins.2022.11.139.

[11] A. E. Ezugwu et al., “A comprehensive survey of clustering algorithms: State-of-the-art machine learning applications, taxonomy, challenges, and future research prospects,” Engineering Applications of Artificial Intelligence, vol. 110, art. 104743, 2022, doi: 10.1016/j.engappai.2022.104743.

[12] B. A. Hassan et al., “From A-to-Z review of clustering validation indices,” Neurocomputing, vol. 601, art. 128198, 2024, doi: 10.1016/j.neucom.2024.128198.

[13] T. Liu, H. Yu, and R. H. Blair, “Stability estimation for unsupervised clustering: A review,” WIREs Computational Statistics, vol. 14, no. 6, art. e1575, 2022, doi: 10.1002/wics.1575.

[14] D. De Clercq and A. Mahdi, “Modern computational approaches for rice yield prediction: A systematic review of statistical and machine learning-based methods,” Computers and Electronics in Agriculture, vol. 231, art. 109852, 2025, doi: 10.1016/j.compag.2024.109852.

[15] S. M. Shawon et al., “Crop yield prediction using machine learning: An extensive and systematic literature review,” Smart Agricultural Technology, art. 100718, 2025, doi: 10.1016/j.atech.2024.100718.

[16] L. Ren, T. Wang, A. S. Seklouli, H. Zhang, and A. Bouras, “A review on missing values for main challenges and methods,” Information Systems, vol. 119, art. 102268, 2023, doi: 10.1016/j.is.2023.102268.

[17] Y.-F. Zhang and P. J. Thorburn, “Handling missing data in near real-time environmental monitoring: A system and a review of selected methods,” Future Generation Computer Systems, vol. 128, pp. 63–72, 2022, doi: 10.1016/j.future.2021.09.033.

## Appendix A Preliminary Data Evidence

The counts below are calculated from the value-only historical panel and its audit files. They describe source coverage and arithmetic, not model outcomes.

| Check | Observed result | Implication |
| --- | --- | --- |
| Historical rows and keys | 12,120 unique rows; 101 municipalities; 2016–2025 | Panel grain is consistent. |
| Blank total planted area | 2,595 cells (21.4%) | Coverage must accompany features. |
| Blank harvest, production, yield | 2,658 cells each (21.9%) | Do not infer zero production. |
| Area exceedances | Six municipality-months | Source review, no silent correction. |
| Formula scan | 190,302 formulas; no calculated errors | Visible 2026 external imports remain a dependency. |
| 2026 status | 1,212 calendar slots; Nov–Dec totals empty | Exclude from completed-year analysis. |

## Appendix B Provenance and Cleaning Rules

1. Keep source and working workbooks unchanged. Read exact visible January–December tabs; ignore hidden and annual summary tabs.

2. Select municipality rows by valid municipality geocode. Exclude regional and provincial aggregate rows to avoid double counting.

3. Use total all-ecosystem fields once. Do not sum nested seed or irrigation subtotals into them.

4. Join planting and harvest by year, month, and geocode; retain both source workbook IDs, sheets, and row numbers.

5. Preserve blanks, and separate them from observed zeros. Calculate yield only with a positive harvested-area denominator.

6. Flag physical-area exceedances and the municipality-name variants name difference; do not overwrite source values.

7. Keep 2026 and PSA data out of the 2016–2025 model panel. Document every later modeling exclusion and transformation.

## Appendix C Submission Readiness

The required midterm deliverable is the proposal. This document includes the framework, business and data understanding, mining task, preparation and evaluation plan, ethics, timeline, references, and supporting evidence requested in the course guide. The highlighted guide is a filled working aid; this proposal is the clean submission copy. The researcher should check the course portal for file-format and deadline instructions before uploading.

## Appendix D Controlled Data Sources

The operational source workbooks and derived files are approved for coursework and are linked here for authorized review. They are not scholarly literature and are therefore excluded from the IEEE References list.

Working source workbooks (2016–2026 planting and harvest/production): [controlled Drive link omitted]

Derived data and quality documentation folder: [controlled Drive link omitted]

Historical 2016–2025 municipality-month analytical panel: [controlled Drive link omitted]

Separate 2026 extract: [controlled Drive link omitted]

Readme and cleaning notes: [controlled Drive link omitted]
