# High-value crops filled project description

Public Markdown reference from the working document. Controlled links and contact details are omitted.

MIT 525 – ADVANCE DATA MINING (INFORMATICS) MIDTERM PROJECT DESCRIPTION

## Project Description

The Midterm Project is a proposal for a realistic data mining project that addresses a clearly defined organizational, community, educational, business, or operational problem. The proposal is not yet the final implementation. It demonstrates the student’s ability to translate a real-world problem into a structured data mining problem and design a defensible analytical methodology.

The proposal must emphasize four elements: (1) the Data Mining Framework that will guide the project, (2) Business Understanding, (3) Data Understanding, and (4) the Data Mining Task Methodology.

Core logic: Problem → Business Objective → Data → Mining Task → Method → Evaluation → Action

## Learning Outcomes

Define a meaningful real-world data mining problem.

Identify stakeholders, decisions, objectives, constraints, and success criteria.

Assess whether proposed data can support the problem.

Select an appropriate data mining task and candidate methods.

Design a defensible preparation, modeling, and evaluation methodology.

Recognize data leakage, bias, privacy, and ethical risks.

Communicate the project as a reproducible data mining plan.

## Proposal Outline

| Section | Required Content |
| --- | --- |
| 1. Title Page | Project title, Student Name, section, instructor, date. |
| 2. Executive Summary | Problem, proposed data, framework, mining task, and expected value. |
| 3. Problem Background | Context, current situation, motivation, consequences, and need. |
| 4. Data Mining Framework | Selected framework, justification, phase mapping, and outputs. |
| 5. Business Understanding | Problem statement, stakeholders, business objectives, mining objectives, success criteria, constraints, assumptions, risks. |
| 6. Data Understanding | Sources, unit of analysis, data dictionary, quality assessment, exploratory analysis plan, relationships, limitations. |
| 7. Data Mining Task Methodology | Task, target/output, predictors, candidate algorithms, baseline, validation, metrics, interpretation. |
| 8. Proposed Data Preparation | Cleaning, integration, transformation, feature engineering, encoding, scaling, imbalance, leakage controls. |
| 9. Modeling & Evaluation Plan | Candidate models, comparison, validation, metrics, selection criteria. |
| 10. Expected Outputs & Action | Model/pattern/report/dashboard and how stakeholders will use findings. |
| 11. Ethical, Privacy & Security | Privacy, consent, bias, fairness, security, responsible use. |
| 12. Timeline | Milestones, deadlines, |
| 13. References | Data sources, literature, documentation. Use IEEE format. |
| 14. Appendices | Data dictionary, preliminary charts, screenshots, supporting evidence. |

## Guide Outline for the Proposal Content

High Value Crop Production Profiles in Western Visayas. Student: Vivien Nimue O. Quimpo-Almalbis; MIT-2A; Instructor: Dr. Regin Cabacas; October 13, 2026.

## Data Mining Framework

Primary framework: CRISP-DM. Define the DA decision, audit the sources, prepare comparable features, compare a descriptive baseline with conditional clustering, evaluate usefulness, and report under controlled access. Return to source understanding when definitions or missingness invalidate a planned feature.

Each student must select ONE primary framework and use it throughout the proposal. CRISP-DM is strongly recommended because it provides a clear progression from business understanding to data understanding, preparation, modeling, evaluation, and deployment.

| Framework | How it should be used |
| --- | --- |
| CRISP-DM (recommended) | Business Understanding; Data Understanding; Data Preparation; Modeling; Evaluation; Deployment. The first two phases must receive the greatest detail. |
| KDD Process | Selection, preprocessing, transformation, data mining, and interpretation/evaluation. Map project activities to each stage. |
| SEMMA | Sample, Explore, Modify, Model, Assess. Explain why this workflow fits the proposed project. |
| Other framework | Allowed only with a clear explanation of phases and justification for its use. |

Framework Requirement

The proposal must contain a framework-to-project mapping table. The framework cannot simply be named in the introduction; each phase must have project activities, expected outputs, and responsible members. Include a narrative based on this guide statements.

Explain why the selected framework fits the problem.

Show how the framework controls the sequence of project work.

Identify expected outputs from each phase.

Explain where iteration will occur when data or results require revision.

For CRISP-DM, provide substantial detail for Business Understanding and Data Understanding.

## Business Understanding

Business Understanding explains why the project exists before technical methods are selected. The reader should understand the decision or action that the organization wants to improve. Provide the narrative and include the following tables in the proposal content.

Problem Statement

Use: Current Situation → Problem/Opportunity → Consequence → Need for Data-Driven Support

|  |  |
| --- | --- |
| Current situation | DA Region VI high-value crop reports are spread across yearly provincial spreadsheets. The 2024–2025 files contain 3,192 municipality-month calendar slots; a source audit found sparse crop entries and formula errors. |
| Problem / opportunity | Which municipalities have comparable, reliably reported crop portfolios, and where does incomplete reporting prevent comparison? |
| Consequence / impact | Unqualified totals may hide local differences or portray blank reports as no crop activity; mixed units and broken references can distort profiles. |
| Why data mining is appropriate | Coverage-aware descriptive mining can reveal patterns and source issues; conditional clustering may group comparable municipality crop portfolios. |

Stakeholders

| Stakeholder | Role / Interest | Decision Supported | Information Needed |
| --- | --- | --- | --- |
| Primary stakeholder | DA Region VI high-value crop staff | Choose monitoring and source-review priorities. | Interpretable crop profiles with coverage and uncertainty. |
| Secondary stakeholder | Provincial agriculture offices | Investigate local patterns and unusual reports. | Within-province comparisons and traceable exceptions. |
| Data owner/provider | LGU–DA reporting custodians; coursework use approved | Confirm definitions, units, and corrected references. | Source coordinates, discrepancies, and access controls. |
| End user | Municipal agriculture officers and DA analysts | Interpret local context before acting. | Plain-language, source-linked findings. |

Business Objectives

Write 2–4 measurable objectives. Avoid objectives such as 'analyze the data' or 'use machine learning.'

| Objective | Success Indicator | Related Mining Objective |
| --- | --- | --- |
| BO1 — Describe high-value crop activity by municipality. | Report observed crop mix and coverage for all eligible places. | DMO1 |
| BO2 — Identify reports needing data-owner review. | Every flagged issue has a source cell and reason. | DMO2 |
| BO3 — Prevent misleading cross-year comparisons. | Only approved comparable units, crops, and places are compared. | DMO1–DMO3 |
| BO4 — Provide a responsible monitoring aid. | No automatic allocation or unsupported cluster recommendation. | DMO3 |

Data Mining Objectives

| Objective | Task Type | Expected Output | Success Measure |
| --- | --- | --- | --- |
| DMO1 — Describe and conditionally cluster portfolios. | Unsupervised clustering | Coverage-qualified municipality crop profiles, if feasible. | Eligible-case count, silhouette, stability, interpretability. |
| DMO2 — Flag questionable entries. | Source anomaly screening | Review queue with workbook, tab, row, and cell. | Traceability and custodian disposition. |
| DMO3 — Summarize reporting. | Descriptive analysis | Coverage, crop mix, and limitations by place/year. | Reproducible counts; blanks distinct from zeros. |

Constraints, Assumptions, and Risks

| Category | Description | Effect | Mitigation |
| --- | --- | --- | --- |
| Data availability | Only 2024–2025 have comparable candidate layouts; 2026 differs. | Limits long-run analysis. | Keep 2026 separate and disclose two-year scope. |
| Time/resources | Midterm is a proposal; owner review is pending. | Limits model claims. | Submit method and audit evidence; do not claim fitted clusters. |
| Privacy/security | Operational LGU–DA records have approved coursework use. | Wider sharing may be restricted. | Controlled Drive only for row-level data; no public GitHub upload. |
| Data quality | Blanks dominate; formulas and units have issues. | Can create artificial crop absence or scale. | Preserve statuses, flag errors, require definitions and coverage gate. |
| Adoption/usability | DA staff interpretation is proposed, not arranged. | Groups may lack practical meaning. | Request domain review before recommendations. |
| Technical constraints | 2024 broad crops vs 2025 varieties; name mismatches. | Cross-year joins may double count or misidentify places. | Use reviewed crosswalk; keep original labels and lineage. |

## Data Understanding

Completed preparation: read-only exports; selected six provincial sheets in 2024–2025; removed 72 provincial total rows per year, aggregate sheets and unnamed crops; preserved source cells and blank/zero/text status; audited all visible-sheet formulas in exported 2024–2026 snapshots. Cross-year crop aggregation is pending approved definitions.

Data Understanding establishes whether the proposed data can realistically answer the problem. Teams must explain what important variables mean, where the data comes from, what quality problems may exist, and how the data relates to the mining task. Provide the narrative and include the following tables in the proposal content.

Data Sources

| Source | Owner/Provider | Format | Expected Size | Access | Purpose |
| --- | --- | --- | --- | --- | --- |
| LGU–DA 2024/2025 HVC provincial workbooks | LGU–DA Region VI | Sheets/XLSX; derived CSV | 3,192 slots; 98,952 long named-crop rows | Controlled Drive; approved coursework | Primary audit-ready extract |
| Derived coverage and formula audit | Student, from LGU–DA sources | CSV/JSON | Two years of coverage; three workbook snapshots audited | Controlled Drive | Quality and feasibility evidence |
| LGU–DA 2026 HVC workbook | LGU–DA Region VI | Google Sheet / XLSX snapshot | Different 974-column structure | Controlled Drive | Separate future-year audit only |

Unit of Analysis

State exactly what one row represents (for example, one customer, transaction, student, product, day, or service request).

Unit of analysis: province × original municipality/city label × calendar month × named crop × year for the audit extract. A future model would use one coverage-qualified profile per verified municipality. The 98,952 long rows are grid cells, not 98,952 observations of production.

Preliminary Data Dictionary

| Attribute | Meaning | Type | Role | Expected Issue |
| --- | --- | --- | --- | --- |
| Year and month | Calendar reporting period | Integer/category | Time and source key | Monthly flow/stock meaning unconfirmed. |
| Province and source place | Original geographic labels | Text | Lineage and candidate join key | 2025 has 135 spellings over 133 monthly positions. |
| Source crop and provisional group | Named crop or variety | Text | Category candidate | 22 broad columns in 2024; 40 in 2025. |
| Production value and status | Raw entry, parsed MT if valid | Text/numeric | Potential feature | Many blanks; some entries say pieces/poles. |
| Planted/harvested area | Crop area measure | Numeric/text | Potential feature/check | 2025 selected area formula errors; stock/flow unclear. |
| Farmer and tree counts | Reported people/trees | Numeric/text | Context/check | Do not sum monthly stocks; tree formula errors. |

Data Quality Assessment

Provide the narrative description for the following characteristics.

Completeness – missing or incomplete records.

Validity – values within expected ranges and categories.

Consistency – formats, units, labels, and records agree.

Uniqueness – duplicates and identifier integrity.

Accuracy – values plausibly represent the real-world phenomenon.

Timeliness – data is current enough for the intended decision.

Target quality – outcome definition is consistent and appropriate.

Exploratory Analysis Plan

| Analysis / Visualization | Variable(s) | Question / Purpose |
| --- | --- | --- |
| Crop × year status heatmap | Crop, year, blank/zero/numeric/text | Which crop groups have usable evidence? |
| Municipality-month coverage grid | Province, place, month, valid production count | Where are the reporting gaps? |
| Cross-year category comparison | 2024 broad labels, 2025 varieties | Which mappings need owner approval? |
| Formula/error register | Workbook, tab, cell, cached value | Which source references need correction? |
| Unit and place mismatch review | Text values, names, source coordinates | Which records cannot be pooled? |

Data Limitations

1. Production cells are mostly blank: 33,165 of 35,112 named-crop rows in 2024 and 60,702 of 63,840 in 2025. A blank is not an observed zero.

2. Exported snapshots contain 16, 6, and 2 literal #REF! formulas in 2024, 2025, and 2026; 34, 33, and 14 displayed error cells respectively.

3. Crop detail, units, and place spellings differ across years; the 2026 workbook also has a different layout and is excluded from the historical extract.

## Data Mining Task Methodology

The mining task is unsupervised and conditional. Current evidence supports descriptive coverage analysis; clustering needs comparable metric-ton flows, reviewed place/crop mapping, and enough eligible municipalities.

This section connects the business problem to the future implementation. The student must identify the primary mining task, expected output, candidate methods, validation strategy, and evaluation criteria. Provide the narrative and include the following tables in the proposal content.

Select one or more task appropriately and necessary. Describe the Data mining task, relevance and expected outcomes. Include the following tables in the proposal.

| Task | When to Use | Example Output |
| --- | --- | --- |
| Classification | Categorical outcome | Risk class, churn yes/no, category. |
| Regression | Numeric outcome | Cost, sales, score, demand. |
| Clustering | No predefined target; discover groups | Customer/student/product segments. |
| Association Rules | Discover co-occurring items/events | Product bundles or behavior patterns. |
| Anomaly Detection | Identify unusual observations | Fraud or unusual activity. |
| Forecasting | Predict future values | Demand, enrollment, traffic. |
| Text Mining | Extract patterns from text | Topics, sentiment, document classes. |

Methodology Specification

| Component | Team Proposal |
| --- | --- |
| Primary mining task | Conditional unsupervised clustering of municipality high-value crop portfolios. |
| Target/output variable | No supervised target; output would be an interpretable cluster label with coverage, if data gates pass. |
| Input/predictor variables | Approved comparable crop production measures, coverage and activity frequency; province is not a numeric distance feature. |
| Baseline method | Coverage-labeled descriptive crop profiles and dominant valid reported crop. |
| Candidate algorithms | K-means and agglomerative clustering; anomaly screening only for source review. |
| Feature engineering strategy | Preserve statuses; approve place/crop crosswalk; aggregate only verified flows; scale valid features. |
| Validation strategy | Compare 2024 vs 2025 where assessable; vary defensible coverage and feature rules. |
| Evaluation metrics | Eligible-place count, silhouette, group size, sensitivity, cross-year assignment agreement, DA interpretation. |
| Interpretation plan | Report group medians, crop mix, coverage and examples; no causal or allocation claims. |
| Final-method selection criteria | Use simplest stable interpretable result; otherwise report descriptive feasibility findings only. |

Candidate Algorithm Rationale

| Method | Why Appropriate | Strength | Limitation/Risk | Comparison Plan |
| --- | --- | --- | --- | --- |
| K-means | Simple candidate for scaled crop portfolios. | Readable centroids. | Sensitive to scale, k, blanks and outliers. | Compare small k values and stability. |
| Agglomerative clustering | Shows nested similarity. | Flexible linkage and dendrogram. | Sensitive to distance and linkage. | Compare same eligible cases with k-means. |
| Descriptive baseline | Reliable even if clusters fail. | Transparent reported-crop profiles. | Does not assign discovered groups. | Use as feasibility fallback. |

Evaluation Strategy

Define success before seeing the final results. Metrics must match the task. Classification may use precision, recall, F1, accuracy, ROC-AUC, or a confusion matrix. Regression may use MAE, RMSE, or R². Clustering may use silhouette score plus domain interpretation. Association mining may use support, confidence, and lift. Include the following tables in the proposal content. Provide the narrative and include the following tables in the proposal content.

| Question | Response |
| --- | --- |
| Primary evaluation metric(s) | Eligible-case count, silhouette, group balance, sensitivity and cross-year agreement. |
| Why these metrics fit the problem | No true label exists; separation alone is insufficient without coverage and interpretation. |
| Minimum acceptable result / threshold | Prespecify threshold after definitions and audit; no cluster recommendation when eligible sample or stability is weak. |
| How errors will affect stakeholders | False clusters could misdirect DA monitoring; all outputs need human review. |

## Proposed Data Preparation & Feature Engineering

Provide the narrative and include the following tables in the proposal content.

| Stage | Planned Activity | Reason | Risk / Control |
| --- | --- | --- | --- |
| Cleaning | Exclude hidden, provincial, regional, consolidated and unnamed other-crop columns. | Avoid double counting and unlabeled categories. | Retain source coordinates. |
| Missing values | Keep blank, dash, explicit zero and text separate. | Do not invent crop absence. | Report denominators and excluded cells. |
| Outliers | Flag broken formulas, mixed units and arithmetic discrepancies. | Prevent invalid features. | No silent source repair. |
| Encoding | Use reviewed geographic and crop labels. | Avoid numeric encoding of names. | Preserve original labels. |
| Scaling/transformation | Scale valid comparable numeric features if a model is fitted. | Prevent volume domination. | Fit transforms within analysis exercise. |
| Feature engineering | Create profiles only after monthly flow/stock and crop-unit confirmation. | Avoid repeated-stock sums and unlike totals. | Record definitions and coverage. |
| Feature selection | Remove redundant or unapproved categories from model matrix. | Keep features interpretable. | Document selection and sensitivity. |
| Class imbalance | Not applicable to unsupervised task. | No class label. | Do not fabricate labels. |
| Leakage prevention | Fix crosswalk, thresholds and features before evaluating clusters. | Avoid score-driven selection. | Keep 2026 separate. |

Important: transformations learned from data, such as imputation values, scaling parameters, or feature selection, should be fitted using training data only when predictive modeling begins.

## Framework-to-Project Mapping

Provide the narrative and include the following tables in the proposal content.

| Framework Phase | Project Activities | Expected Deliverable | Responsible Member |
| --- | --- | --- | --- |
| Business Understanding | Define DA monitoring decision, users and success criteria. | Problem and decision scope. | The researcher; DA reviewer proposed. |
| Data Understanding | Inventory sources; complete value and formula audit; confirm semantics. | Data dictionary and quality report. | The researcher; data custodian for definitions. |
| Data Preparation | Use reproducible extract; review crosswalk and eligible features. | Controlled analytical table. | The researcher. |
| Modeling | Compare descriptive baseline and conditional clustering. | Candidate profiles or feasibility result. | The researcher. |
| Evaluation | Check coverage, sensitivity, stability and DA meaning. | Evaluation and decision gate. | The researcher; DA reviewer proposed. |
| Deployment | Share controlled summary after approval and review. | Decision-support report. | The researcher and data owner. |

If another framework is selected, replace these phase names with that framework's phases and preserve the same mapping logic.

## Expected Outputs & Stakeholder Value

| Output | Description | User | Potential Action/Decision |
| --- | --- | --- | --- |
| Analytical finding | Coverage and crop activity by municipality/year. | DA and provincial staff. | Choose records for follow-up. |
| Model/pattern output | Conditional interpretable portfolio groups. | DA analysts. | Discuss local crop patterns if validated. |
| Visualization/dashboard | Coverage and source-quality figures. | Data custodian and reviewers. | Locate missing or error-prone entries. |
| Recommendation | Source-linked review queue and feasibility conclusion. | LGU–DA custodian. | Clarify definitions and correct source when appropriate. |

## Ethical, Privacy, and Responsible Data Mining

Approved coursework use does not imply public release. Store operational rows in controlled Drive, publish no raw data to public GitHub, disclose sparse coverage, and require human review before decisions.

Provide the narrative using these guide statements.

Identify personally identifiable, confidential, or sensitive information.

Explain access, storage, sharing, and reporting controls.

Identify sampling, measurement, historical, or representation bias.

Consider whether predictions could unfairly disadvantage a group.

Explain what should and should not be inferred from the model.

Identify and prevent data leakage.

Document consent, permissions, licensing, or institutional restrictions where applicable.

## Timeline

| Milestone | Activities | Target Date | Deliverable |
| --- | --- | --- | --- |
| Proposal approval | Submit filled template and proposal. | October 13, 2026 | Instructor review. |
| Data acquisition | Confirm unit meanings, category and place crosswalk. | After approval, week 1 | Definition record. |
| Data understanding | Review completed extract and formula audit with owner. | After approval, week 2 | Verified quality report. |
| Data preparation | Build coverage-qualified feature matrix if feasible. | After approval, week 3 | Reproducible profiles. |
| Modeling | Compare baseline and candidate methods conditionally. | After approval, week 4 | Candidate groups or feasibility finding. |
| Evaluation | Evaluate and report with domain review. | After approval, week 5 | Evaluation and responsible-use report. |

## Deliverables

10–15 page proposal, excluding appendices (recommended).

Explicit framework selection and justification.

Detailed Business Understanding.

Detailed Data Understanding and preliminary data dictionary.

Data Mining Task Methodology with candidate methods and evaluation strategy.

Framework-to-project mapping.

Preliminary evidence that the proposed data can be accessed or obtained legitimately.

Timeline and team responsibilities.

References and supporting documentation.

IEEE-style research references [1]–[15] are in the companion MIT525 High Value Crop Proposal. Controlled source and derived-data links appear in that proposal’s appendix, not in the research-paper list.

## Grading Rubric

Total = 100 points. Description: 5 = Excellent, 4 = Very Good, 3 = Satisfactory, 2 = Developing, 1 = Beginning.

| Criteria | Weight | 5 – Excellent | 4 – Very Good | 3 – Satisfactory | 2 – Developing | 1 – Beginning |
| --- | --- | --- | --- | --- | --- | --- |
| 1. Framework & Alignment | 15 | Framework clearly justified; phases accurately mapped to activities and outputs; proposal is coherent. | Appropriate framework and good mapping with minor gaps. | Framework identified and generally appropriate; mapping incomplete. | Weak justification or inconsistent application. | Framework absent, inappropriate, or merely named. |
| 2. Business Understanding | 25 | Problem, stakeholders, objectives, success criteria, constraints, assumptions and risks are specific, measurable, and connected. | Strong analysis with minor gaps. | Adequate but several details are general. | Problem/objectives vague or incomplete. | No clear business problem or actionable objective. |
| 3. Data Understanding | 25 | Sources, unit of analysis, data dictionary, quality, exploration plan and limitations are detailed and linked to the problem. | Good understanding with minor omissions. | Basic description but limited quality/exploration analysis. | Superficial or weakly connected. | Data source/structure unclear or unsupported. |
| 4. Mining Task Methodology | 25 | Task, target/output, features, candidate methods, baseline, validation, metrics and selection criteria are technically sound and strongly justified. | Appropriate methodology with minor gaps. | Task/methods identified but rationale or evaluation needs improvement. | Incomplete, generic, or weakly aligned. | No credible mining methodology. |
| 5. Feasibility, Ethics & Quality | 10 | Feasible, responsible, privacy-aware, bias-aware, leakage-aware, well organized and professional. | Mostly feasible and professional with minor omissions. | Generally feasible with basic ethics/timeline treatment. | Significant feasibility or responsible-use gaps. | Impractical, poorly organized, or ignores responsible data mining. |

| Score | Interpretation | Action |
| --- | --- | --- |
| 90–100 | Outstanding | Proceed; refine using feedback. |
| 80–89 | Very Strong | Proceed with targeted revisions. |
| 70–79 | Acceptable / Developing | Revise weak sections before implementation. |
| 60–69 | Major Revision Needed | Address major gaps before modeling. |
| Below 60 | Insufficient | Rework problem, data, framework, and methodology. |

| Name: |  |  | Score: |  |
| --- | --- | --- | --- | --- |
| Course and Section: |  |  | Date: |  |

## Student Pre-Submission Checklist

☐ Student has identified one clear real-world problem.

☐ Student has identified primary stakeholders and affected decisions.

☐ Student has selected and justified one Data Mining Framework.

☐ Student has mapped project activities to framework phases.

☐ Student has wrote measurable Business Objectives.

☐ Student has translated them into Data Mining Objectives.

☐ Student has identified the unit of analysis.

☐ Student has documented proposed data sources and key attributes.

☐ Student has included a data quality assessment plan.

☐ Student has selected and justified the primary mining task.

☐ Student has proposed candidate methods and a baseline.

☐ Student has specified validation and evaluation metrics.

☐ Student has addressed feature engineering and leakage.

☐ Student has addressed privacy, bias, ethics, and security.

☐ Student has prepared a realistic timeline and team roles.

☐ Student has documented references and data access.

## Instructor Feedback

Strengths:

________________________________________________________________________________

________________________________________________________________________________

________________________________________________________________________________

Required revisions:

________________________________________________________________________________

________________________________________________________________________________

________________________________________________________________________________

________________________________________________________________________________

Decision: ☐ Approved ☐ Approved with Revisions ☐ Revise and Resubmit
