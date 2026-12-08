# Rice filled project description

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

Proposed title: Municipality Rice Production Patterns in Western Visayas. Section MIT-2A; Gilmour B. Almalbis. Instructor: Dr. Regin Cabacas. LGU–DA records are approved for coursework.

## Data Mining Framework

Primary framework: CRISP-DM. It begins with the DA monitoring decision, checks whether the operational data support that decision, then prepares features, compares cluster methods, evaluates usefulness, and plans controlled reporting. Revisit Business and Data Understanding if missingness or domain review changes the proposed task.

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

The study addresses a planning and reporting question: which municipalities show similar seasonal rice activity, and which apparent differences reflect incomplete reporting? The objective is a reviewable monitoring aid, not a causal explanation or automated allocation rule.

Business Understanding explains why the project exists before technical methods are selected. The reader should understand the decision or action that the organization wants to improve. Provide the narrative and include the following tables in the proposal content.

Problem Statement

Use: Current Situation → Problem/Opportunity → Consequence → Need for Data-Driven Support

|  |  |
| --- | --- |
| Current situation | LGU–DA monthly planting and harvest reports cover 101 municipalities in five Western Visayas provinces for 2016–2025. Planning currently requires interpreting many separate monthly workbooks. |
| Problem / opportunity | Municipalities may have distinct seasonal production profiles and reporting patterns that are difficult to see in raw sheets or regional totals. |
| Consequence / impact | A single regional summary can conceal local variation, and unexamined blanks or unusual figures can misdirect monitoring attention. |
| Why data mining is appropriate | Coverage-aware clustering can organize municipalities by measured patterns; descriptive checks and analyst review can turn those patterns into monitoring questions. |

Stakeholders

| Stakeholder | Role / Interest | Decision Supported | Information Needed |
| --- | --- | --- | --- |
| Primary stakeholder | DA regional planning and rice-program staff (proposed users). | Decide where to focus seasonal monitoring and technical follow-up. | Interpretable municipal profiles, coverage, and uncertainty. |
| Secondary stakeholder | Provincial agriculture offices. | Prioritize province-level follow-up and compare local patterns. | Within-province variation and flagged records. |
| Data owner/provider | LGU–DA reporting custodians; institutional permission for coursework was confirmed by the student. | Authorize data use and verify source definitions. | Lineage, access controls, and discrepancy log. |
| End user | Municipal agriculture officers and DA analysts. | Review unusual patterns and assess practical relevance. | Traceable records and plain-language explanations. |

Business Objectives

Write 2–4 measurable objectives. Avoid objectives such as 'analyze the data' or 'use machine learning.'

| Objective | Success Indicator | Related Mining Objective |
| --- | --- | --- |
| BO1 — Profile eligible municipalities by seasonal rice activity. | Each retained municipality receives a documented profile and coverage score. | DMO1 |
| BO2 — Identify potentially unusual reporting or production patterns for review. | Every flagged case has a source row, reason, and review disposition. | DMO2 |
| BO3 — Provide decision-ready summaries without treating blank reports as zero. | Outputs show denominators, missingness, and limitations for every comparison. | DMO3 |
| BO4 — Keep 2026 and PSA values separate from the historical LGU modeling panel. | No incomplete-year or cross-methodology figures enter the primary feature matrix. | DMO1–DMO3 |

Data Mining Objectives

| Objective | Task Type | Expected Output | Success Measure |
| --- | --- | --- | --- |
| DMO1 — Derive municipality profiles. | Clustering | Municipality seasonal/annual profiles; no predetermined class label. | Silhouette, resampling stability, coverage, and DA interpretability. |
| DMO2 — Screen unusual records. | Anomaly screening (secondary) | Traceable list of unusual municipality-month records for expert review. | Review yield, area, reporting gaps, and seasonal context; no automatic error label. |
| DMO3 — Summarize patterns. | Descriptive comparison | Province and month summaries with uncertainty and missingness. | Reproducible summaries and clear separation of LGU and PSA sources. |

Constraints, Assumptions, and Risks

| Category | Description | Effect | Mitigation |
| --- | --- | --- | --- |
| Data availability | LGU–DA data are approved for coursework; scope of wider sharing must still be checked. | Sharing/quotation may be limited. | Keep operational extracts in controlled Drive; retain the coursework approval record. |
| Time/resources | Midterm deliverable is a proposal, not a deployed system. | Restricts modeling scope. | Specify methods, baseline, and evaluation; avoid claims of completed models. |
| Privacy/security | Municipality-level operational records and source links. | Potential confidentiality concern. | No row-level data in public GitHub; restrict access and report aggregate findings. |
| Data quality | Historical panel contains blank totals; 2026 is incomplete. | May bias profiles and trend comparisons. | Preserve missing values; use coverage thresholds; exclude 2026 from modeling. |
| Adoption/usability | DA adoption and review capacity are unconfirmed. | Clusters may not be actionable. | Ask domain staff to review labels and exceptions before use. |
| Technical constraints | Some annual summaries have formulas; 2026 has external imports. | Source values may change with upstream files. | Use audited, value-only 2016–2025 extract with workbook and row lineage. |

## Data Understanding

The source is a 2016–2025 LGU–DA municipality-month panel derived from normalized planting and harvest workbooks. It contains 12,120 unique rows for 101 geocoded municipalities in five provinces. The separate 2026 snapshot is incomplete and has upstream formula dependencies; PSA statistics provide context only.

Data Understanding establishes whether the proposed data can realistically answer the problem. Teams must explain what important variables mean, where the data comes from, what quality problems may exist, and how the data relates to the mining task. Provide the narrative and include the following tables in the proposal content.

Data Sources

| Source | Owner/Provider | Format | Expected Size | Access | Purpose |
| --- | --- | --- | --- | --- | --- |
| Primary — normalized Rice Planting and Harvest/Production, 2016–2025 | LGU–DA reporting custodians; coursework use approved | Google Sheets; derived CSV | 12,120 joined rows; 101 municipalities | Controlled Drive; approved for coursework | Primary operational panel |
| Secondary — PSA annual production and harvested area | Philippine Statistics Authority | Google Sheet working copy | Provincial/annual; comparable subset to verify | Working copy in Drive | Independent context, not row-level ground truth |
| Optional — 2026 normalized LGU–DA workbooks | LGU–DA reporting custodians; coursework use approved | Google Sheets; separate CSV | 1,212 calendar slots; late months sparse/blank | Controlled Drive; external formula dependencies | Future-year follow-up only; excluded from primary analysis |

Unit of Analysis

State exactly what one row represents (for example, one customer, transaction, student, product, day, or service request).

Unit of analysis: one municipality geocode × one calendar month × one year. The primary modeling period is 2016–2025 (12,120 unique rows); clustering features will be aggregated to one coverage-qualified profile per municipality.

Preliminary Data Dictionary

| Attribute | Meaning | Type | Role | Expected Issue |
| --- | --- | --- | --- | --- |
| Year and month | Calendar reporting period | Integer / category | Time key; seasonal feature | Monthly report timing differs from crop cohort timing. |
| Municipality geocode | Stable geographic identifier | Text | Join and lineage key | Name spellings differ for Sapian / Sapi-An. |
| Planted area | Total all-ecosystem monthly planted area | Numeric, hectares | Input feature | 2,595 historical cells blank; six values exceed physical area. |
| Harvested area | Total palay monthly harvested area | Numeric, hectares | Input feature | 2,658 historical cells blank. |
| Production | Total palay monthly output | Numeric, metric tons | Input feature | 2,658 historical cells blank; not PSA-equivalent. |
| Reported yield | Production per harvested hectare | Numeric, MT/ha | Derived check / possible feature | Undefined when harvested area is absent; audit against production ÷ area. |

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
| Production and harvested-area monthly heatmaps | Year, month, province, production, harvested area | Where are seasonal peaks and missing reports? |
| Municipality coverage matrix | Geocode, year, month, nonblank measures | Which municipalities have sufficient evidence for clustering? |
| Yield distribution and arithmetic plot | Reported yield, production ÷ area | Are yields plausible and internally consistent? |
| Area exceedance review | Planted area, rice physical area | Which six records need domain review? |
| Year and province profile comparison | Annual/seasonal aggregates and coverage | Are patterns stable or driven by one year/province? |

Data Limitations

1. Blank operational totals are unreported, not observed zeros; 2,595 planted and 2,658 harvest/production/yield cells are blank in 2016–2025.

2. The 2026 workbooks contain 168 external-import formulas and incomplete late-year observations; they remain separate.

3. LGU operational reports and PSA statistics have different purposes and may not be directly comparable; coursework use is approved; field definitions still require owner confirmation.

## Data Mining Task Methodology

The primary task is unsupervised municipality clustering because no validated categorical outcome exists. The model will use coverage-qualified seasonal/annual features, compare simple grouping with K-means and hierarchical clustering, and require stability plus domain interpretation before recommendations.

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
| Primary mining task | Unsupervised clustering of municipality rice activity profiles. |
| Target/output variable | No supervised target. Output is an interpretable municipality cluster assignment plus coverage and uncertainty. |
| Input/predictor variables | Coverage-qualified seasonal/annual planted area, harvested area, production, yield, seasonality ratios, and missingness; no identifier as numeric predictor. |
| Baseline method | Simple descriptive groups by production quartile and province, without fitted clustering. |
| Candidate algorithms | K-means and agglomerative hierarchical clustering; DBSCAN as exploratory comparison if density supports it. |
| Feature engineering strategy | Aggregate monthly observations to municipality seasonal/annual features; preserve coverage; standardize within development data. |
| Validation strategy | Use 2016–2023 to develop features and clusters; compare 2024–2025 profiles, plus year-resampling stability. No shuffled month split. |
| Evaluation metrics | Silhouette, cluster-size balance, adjusted Rand index under resampling, coverage, and DA interpretation. |
| Interpretation plan | Explain each group through feature medians, seasonal plots, and representative/atypical municipalities; avoid causal claims. |
| Final-method selection criteria | Prefer the simplest stable, interpretable solution; withhold cluster recommendations if evidence or coverage is weak. |

Candidate Algorithm Rationale

| Method | Why Appropriate | Strength | Limitation/Risk | Comparison Plan |
| --- | --- | --- | --- | --- |
| K-means | Compact groups in scaled municipality features. | Simple baseline with centroids. | Sensitive to scaling, outliers, and chosen k. | Compare k=2–6 using silhouette and stability. |
| Agglomerative clustering | Shows nested similarity among 101 municipalities. | Dendrogram and flexible linkage. | Can be sensitive to distance and linkage. | Compare standardized features and cluster cuts against K-means. |
| DBSCAN (optional) | Tests whether dense profiles and isolated cases appear. | Does not force every municipality into a group. | Parameter sensitivity; may label many as noise. | Use only if neighborhood diagnostics support it. |

Evaluation Strategy

Define success before seeing the final results. Metrics must match the task. Classification may use precision, recall, F1, accuracy, ROC-AUC, or a confusion matrix. Regression may use MAE, RMSE, or R². Clustering may use silhouette score plus domain interpretation. Association mining may use support, confidence, and lift. Include the following tables in the proposal content. Provide the narrative and include the following tables in the proposal content.

| Question | Response |
| --- | --- |
| Primary evaluation metric(s) | Mean silhouette and year-resampling adjusted Rand index, interpreted with coverage and group sizes. |
| Why these metrics fit the problem | There is no true class label; separation and assignment stability are more relevant than accuracy. |
| Minimum acceptable result / threshold | Provisional gate: silhouette ≥0.25, resampling ARI ≥0.70, and ≥80% of municipalities coverage-qualified; otherwise report descriptive patterns only. |
| How errors will affect stakeholders | Unstable groups could misdirect monitoring; no allocation or negative judgment should rely on an unreviewed cluster. |

## Proposed Data Preparation & Feature Engineering

Source transformations already completed for assessment: exclude hidden and aggregate rows, retain only monthly municipality totals, join by geocode and period, preserve blanks, and audit formulas and arithmetic. Planned model transformations will be fitted on development years only.

Provide the narrative and include the following tables in the proposal content.

| Stage | Planned Activity | Reason | Risk / Control |
| --- | --- | --- | --- |
| Cleaning | Exclude hidden tabs, annual summaries, and region/province totals; retain value-only source lineage. | Keep the municipality-month grain and avoid double counting. | Reconcile geocodes and column mapping. |
| Missing values | Preserve blanks; compute coverage and gate low-coverage profiles. Fit any imputation on development years only. | Blank reports are not zeros. | Report excluded records and sensitivity. |
| Outliers | Flag six planted-area exceedances and unusual yields; do not silently change values. | Separate data review from modeling. | Use source rows and domain review. |
| Encoding | Treat month as cyclical/seasonal; province for interpretation, not a numeric code. | Represent seasonality appropriately. | Avoid artificial ordinal geography. |
| Scaling/transformation | Scale numerical municipality features using development data. | Prevent large-volume features dominating distance. | Retain parameters for the 2024–2025 check. |
| Feature engineering | Construct annual/seasonal totals, shares, yields, variability, and reporting coverage. | Summarize comparable municipality behavior. | Avoid same-month planting-to-harvest causal assumptions. |
| Feature selection | Exclude duplicate totals, direct identifiers, and highly redundant derived variables. | Keep interpretable features. | Document sensitivity to feature choices. |
| Class imbalance | Not applicable to unsupervised clustering; review very small groups. | No class label or class balance target. | Do not manufacture labels. |
| Leakage prevention | Set thresholds, imputation, scaling, and feature selection from development years only. | Avoid future information entering model design. | Temporal check uses held-out 2024–2025 data. |

Important: transformations learned from data, such as imputation values, scaling parameters, or feature selection, should be fitted using training data only when predictive modeling begins.

## Framework-to-Project Mapping

Provide the narrative and include the following tables in the proposal content.

| Framework Phase | Project Activities | Expected Deliverable | Responsible Member |
| --- | --- | --- | --- |
| Business Understanding | Define DA monitoring decision, stakeholders, measurable objectives, access constraints. | Problem and success criteria. | Student researcher; DA reviewer proposed, not confirmed. |
| Data Understanding | Audit 22 workbooks, validate 2016–2025 panel, profile missingness and definitions. | Data dictionary, quality report, feasibility decision. | Student researcher; data custodian for definitions. |
| Data Preparation | Build coverage-qualified municipality features with lineage and controlled transformations. | Reproducible feature table and preparation log. | Student researcher. |
| Modeling | Compare baseline, K-means, and hierarchical clustering; optional DBSCAN. | Candidate profiles and model settings. | Student researcher. |
| Evaluation | Test separation, stability, temporal consistency, and DA interpretability. | Evaluation report and go/no-go decision. | Student researcher; DA reviewer proposed. |
| Deployment | If approved, share aggregate dashboard and review queue under institutional controls. | Decision-support report, not automatic policy. | DA owner/user after permission. |

If another framework is selected, replace these phase names with that framework's phases and preserve the same mapping logic.

## Expected Outputs & Stakeholder Value

Expected value is a transparent set of municipality profiles and a data-quality review queue. A profile suggests where to investigate; it does not prove why production differs or replace local expertise.

| Output | Description | User | Potential Action/Decision |
| --- | --- | --- | --- |
| Analytical finding | Seasonal and geographic rice activity patterns with coverage notes. | DA planning staff. | Select topics and municipalities for discussion. |
| Model/pattern output | Interpretable municipality profiles and flagged unusual records. | DA analyst and provincial offices. | Review local context and data anomalies. |
| Visualization/dashboard | Maps/plots and a coverage dashboard using aggregate views. | DA regional and provincial users. | Compare seasons and understand uncertainty. |
| Recommendation | Documented monitoring priorities and data-quality improvements. | Data owner and LGU reporters. | Validate source entries and refine reporting. |

## Ethical, Privacy, and Responsible Data Mining

No personal identifiers are present in the selected municipality panel, but operational data may still be restricted. Keep row-level extracts in controlled Drive, avoid public GitHub upload, record coursework permission, present uncertainty and missingness, and require human review before any high-stakes use.

Provide the narrative using these guide statements.

Identify personally identifiable, confidential, or sensitive information.

Explain access, storage, sharing, and reporting controls.

Identify sampling, measurement, historical, or representation bias.

Consider whether predictions could unfairly disadvantage a group.

Explain what should and should not be inferred from the model.

Identify and prevent data leakage.

Document consent, permissions, licensing, or institutional restrictions where applicable.

## Timeline

The dates below are a proposed post-approval sequence. The actual class submission date and team responsibilities must be confirmed against the instructor's schedule.

| Milestone | Activities | Target Date | Deliverable |
| --- | --- | --- | --- |
| Proposal approval | Submit proposal and confirm the problem and approved coursework scope. | Midterm submission; date to confirm | Instructor-reviewed proposal. |
| Data acquisition | Record coursework approval and confirm source definitions. | After proposal approval | Access and definition record. |
| Data understanding | Review audit, missingness, seasonal patterns, and domain issues. | Week 1 after approval | Data-understanding report. |
| Data preparation | Build eligible municipality features and document exclusions. | Week 2 after approval | Reproducible modeling table. |
| Modeling | Fit baseline and candidate cluster methods. | Week 3 after approval | Candidate profiles. |
| Evaluation | Evaluate stability and interpret with domain reviewer. | Week 4 after approval | Evaluation and recommendations. |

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

References in the submission proposal: 15 research papers published from 2021 through 2026 are cited in IEEE style beside the claims they support. The CRISP-DM guide and PSA technical note are identified separately as framework and statistical-context sources. Operational LGU–DA source workbooks and the derived 2016–2025 analytical panel are linked in Appendix D of the proposal, not listed as research references.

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
