# AI-assisted literature review strategy

Version 2.1 · 16 December 2026 · Methodological proposal, not a validated guideline

Version 2.1: English translation of v2.0.

## 0. Purpose and central decisions

The review seeks to answer a question by means of traceable evidence and inferences proportionate to that evidence. AI is a resource for searching, organizing, reading and analysis, not a scientific authority. This document governs the methodology; the [flow](literature_review_protocol_flow_v2_1.md) operationalizes the stages. The [statistical module](literature_review_audit_validation_v2_1.md) is necessary when there is delegation of exclusions or a quantitative performance claim.

Convention: (+) logical consequence, or supported by the cited source within its scope; (~) unvalidated operational proposal; (-) conjecture. The profiles, gates, thresholds and allocation rules are (~) design choices. No commercial performance figure is taken as a guarantee.

### Checklist

1. Define the question, use of the answer, review type, profile, method requirements and consequences of errors.
2. Check for closely related reviews and protocols; justify the contribution and select sources by the coverage needed.
3. Prospectively fix eligibility, search, extraction, critical appraisal and synthesis; distinguish the pilot from the main execution.
4. Select AI tasks by risk, suitability and net benefit, without replacing human requirements.
5. Validate in proportion to the authority delegated; execute with traceability and explicit exceptions.
6. Appraise evidence, synthesize and test robustness; check each central claim at the source.
7. Revisit priorities by information gain and cost; declare limitations, amendments and status before disclosing.

## 1. Review type and profile are distinct choices

| Review type | Typical question | Evidence of completion | Candidate reference framework to verify |
|---|---|---|---|
| Exploratory/critical narrative | What is known and which hypotheses deserve investigation? | Map of positions, central studies and explicit limits of the selection | Disciplinary conventions |
| Theoretical/integrative | Which mechanisms or arguments explain the set of phenomena? | Comparison of theories, contrary data and discriminating gaps | Explicitly stated theoretical synthesis method |
| Scoping/mapping | How is the literature distributed? | Criteria, map and reproducible categories; not an effect inferred from counts | JBI, PRISMA-ScR |
| Systematic | What does the eligible body support about a defined question? | Traceable search and selection, critical appraisal and adequate synthesis | Disciplinary handbook; PRISMA 2020 where applicable |
| Rapid | What useful answer can be obtained with justified restrictions? | Declared shortcuts, risks and proportionate conclusions | Relevant rapid review guidance |
| Review of reviews | What do previous reviews support? | Quality of the reviews, overlap of studies and results | Relevant overview/umbrella method |
| Living | How does the conclusion change with new records? | Versions, update criteria, history and revalidation | Method of the underlying review type |
| Methodological/psychometric | How do methods or instruments behave? | Comparison under common criteria; properties and contexts | COSMIN where appropriate |

Meta-analysis and qualitative synthesis are synthesis methods, not synonyms for systematic review. The living review type is an updating property and can coexist with the others.

| Profile (~) | Exploratory (E) | Intermediate (I) | High assurance (G) |
|---|---|---|---|
| Aim | Orientation, hypothesis formulation | Delimited structured synthesis | Inference with losses/errors controlled according to the method |
| Search | Iterative; trails and limits recorded | Reproducible strategy and supplementation | Strategy per interface, specialist review when indicated, record of gaps |
| Protocol | Dated record sheet of question and limits | Protocol and amendments | Prospective registration where applicable, formal requirements |
| Screening | Declared prioritization and selective reading | Traceable criteria and decisions | Supervision and independence required by the method; delegation audit if permitted |
| Extraction | Excerpts for central dependencies | Form and critical verification | Required verification/duplication and appraisal by design |
| Conclusion | Provisional, without claiming exhaustiveness | Within the corpus and the limitations | According to the evidence, not only screening performance |

Choose the minimum profile compatible with the use of the conclusion. A rapid or scoping review may require G; E does not authorize hiding losses or declaring systematic coverage. If formal requirements do not fit within the budget, change the aim/scope with authorization or declare the method incomplete; do not relabel it as conformity.

## 2. Scientific contract and risks

Before observing results capable of guiding choices, record the question (PICO, PECO, PCC or another structure according to the aim), criteria with borderline cases, population, context, designs, languages, period, documents, unit (record, report, study, effect or argument), measures and outcomes, synthesis strategy, handling of missing data, biases, sources, resources and people responsible. Fix what will be considered evidence against the hypothesis. The orientation search and decisions already made are identified as retrospective; do not claim retroactive preregistration. Justified changes preserve versions and assess impact.

| Risk | Diagnosis | Control |
|---|---|---|
| Search losses | Studies outside the index or the string | Supplementary sources, independent seed studies, strategy review |
| Selection losses | Eligible items excluded after retrieval | Criteria, human review, validation/audit of exclusions |
| Duplication | Publications about the same participants | Study–report linkage and synthesis unit |
| Extraction error | Incorrect numbers, signs, groups, time points or concepts | Locator and critical verification |
| Undue inference | Causality, generalization or certainty beyond the design | Critical appraisal and sensitivity |
| Evidence selection bias | Search/reporting guided by favorable results | Protocol, contrary evidence and record of deviations |
| Privacy/licence | Undue sending to an external service | Permission, minimization, retention policy, access control |

Define tolerance to absolute loss, proportion and plausible impact separately. High recall does not prove a correct conclusion. Losing a study of great weight can be decisive. For high-impact questions, involve specialists in information, methods, statistics and the domain as needed.

## 3. Discovery and search

Before investing, look for existing reviews and protocols in disciplinary sources and relevant registries. Compare question, dates, eligibility and methods; update or supplement when advantageous. In theoretical inquiry, also search conceptual synonyms, rival arguments and traditions that use different terminology. Do not confuse absence of results in a finite search with demonstrated novelty.

Choose sources from the [catalogue](search_sources_v2_1.csv) by coverage, not by a fixed number. Distinguish database, interface, index, repository, discovery engine and registry. Use free terms, controlled vocabulary where available, linguistic variations and syntax per platform. Review design filters and limits. Semantic search, citations, reference lists of reviews and specialists supplement; they do not automatically replace structured search.

Record string, interface, date, filters, counts, exports, deduplication method, supplementary searches and gaps. Test seed studies (separate development from testing), but do not estimate universal recall from selected seed studies. In E, make the directed selection explicit; stop when the budget is exhausted or when the next increment does not promise to clarify a consequential question. In I/G, fulfil the planned sources and supplementations; no informal saturation rule replaces a coverage requirement. Results absent from the index are not a string error.

## 4. Extraction and appraisal of the evidence

Each important row links study and report ID, version, page/table/section, original datum, transformation, person responsible, checking status. Record not reported, not applicable, ambiguous or unavailable as distinct values; do not fill in by silent inference. Preserve estimates, denominators, units, direction of effect, time point and groups; examine multiple dependent effects/reports. Data that determine inclusion, effect, critical risk and conclusion require full human checking; if the method requires two independent humans, comply.

| Object | Candidate instrument (check version, purpose and design) |
|---|---|
| Randomized trials of interventions | RoB 2 |
| Non-randomized studies of interventions | ROBINS-I |
| Diagnostic accuracy | QUADAS family member suited to the question |
| Measurement properties | COSMIN |
| Existing reviews | ROBIS (risk of bias); AMSTAR 2 (methodological appraisal within its scope) |
| Certainty in intervention effects | GRADE, where applicable |
| Confidence in qualitative findings | GRADE-CERQual, where applicable |

These are not equivalent instruments nor a universal checklist. They are candidate references, not revalidated in this edition. Document justifications by domain and outcome, with excerpts; separate risk of bias from reporting quality and from certainty of the body of evidence. Do not score quality mechanically if the instrument does not authorize it. Indirect evidence, imprecision, inconsistency and publication bias can limit inference even with individually well-conducted studies.

In psychology, examine definition, operationalization, measurement validity, invariance, sampling and causal alternatives. In philosophy, distinguish explicit statement, reconstruction and one's own argument; check passages and objections. In computing, distinguish computational model, theoretical guarantees and empirical performance; compare baselines and versions. Do not impose clinical appraisal on a conceptual thesis.

## 5. Synthesis and robustness

| Method | Main requirement | Typical limit |
|---|---|---|
| Map | Clear categories and denominators | Publication frequency does not measure effect |
| Structured narrative | Justified grouping, direction, magnitude and uncertainty, contrary evidence | Do not count significance results as votes |
| Meta-analysis | Comparable effects, unit, dependence, model and heterogeneity justified | Do not pool only because numbers are available |
| Qualitative | Coding and interpretation approach, context, reflexivity and discordant cases | Do not impose unsuitable quantitative criteria |
| Theoretical | Supported phenomena, mechanisms, rivals, counterexamples, predictions | Coherence does not demonstrate empirical truth |
| Review of reviews | Overlap and dependence, quality, differences in scope | Do not add up repeated samples |
| Causal | Estimand, design, assumptions and confounding | Association is not enough |
| Methodological | Equivalent comparison, validity and applicability | A better isolated metric does not imply general superiority |

Execute the prospective plan; new analyses are exploratory or dated amendments. Assess missing data, high-risk studies, model choices and effects of late-retrieved records. Do not presume that absence of significance is equivalence. Do not invent missing values. Report statistical and substantive uncertainty separately. In syntheses without meta-analysis, state explicitly why not to pool and how the conclusion was reached.

## 6. Allocation and autonomy decisions

Review each natural increment: question, product, completion criterion, cost, finding, limit, alternative and next action. Light documentation profile by default; accountable/metered use may add forecasts and a failure count. B1: fix verifiable milestones before the work. B2: after two consecutive failures of comparable milestones, reassess alternatives; do not penalize exploratory search that concluded without a positive finding. B3: check for drift when searches, record sheets or tools accumulate without gain. B4: compare the next step as a new proposal, including stopping, consolidating or expanding verification. These are (~) heuristics, not validated rules.

Private autonomy: read, structure, write code, execute permitted analyses and update records within scope. Reserve to the person responsible the decisions on material change of question, eligibility, profile, threshold, protocol, external sending of data, approval of delegation, contact and publication. Do not invent execution; without access to the source, mark as pending. Stop for budget, reserved decision, unauthorized risk, context limit, blockage with no independent route or lack of useful action. Record the condition for resumption.

## 7. Reporting and integrity

Check existence, metadata, version, corrections/retractions where relevant, attribution, data and support of central citations directly in the texts. An abstract supports only what it states explicitly. AI-generated references are leads until checked. Identify each use of AI that made or suggested judgements, configuration, supervision, validation, audit, failures, deviations, costs and limits. Review by a model is not equivalent to independent human review. Identify status (exploratory, evidence located, checked, provisional synthesis, human review, published/corrected) without mixing it with novelty.

## 8. Reference frameworks and limits of this version

Consulted on 16 December 2026 on the institutional pages/results: joint statement Cochrane/Campbell/JBI/CEE (2025), https://pmc.ncbi.nlm.nih.gov/articles/PMC12594113/ — responsibility, supervision and reporting of judgements; Cochrane Handbook, chapters 4 and 5, https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-04 and https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-05 — selection, linkage and extraction; MECIR C39–C42, https://www.cochrane.org/authors/handbooks-and-manuals/mecir-manual/standards-conduct-new-cochrane-intervention-reviews-c1-c75/performing-review-c24-c75/selecting-studies-include-review-c39-c42 — independence in the final eligibility decision in Cochrane intervention reviews. PRISMA 2020, https://www.prisma-statement.org/prisma-2020 — reporting, not certification of quality; PRESS 2015, https://pubmed.ncbi.nlm.nih.gov/27005575/ — review of search strategies. Additional reference frameworks to check in the project: PRISMA-P, PRISMA-S, relevant extensions and current disciplinary handbooks. No systematic review of guidelines and no validation of the flow was carried out.
