---
name: literature-review
description: Find, screen and synthesize a body of scholarship for a survey, thesis, scoping review or systematic review. Include a reproducible search log and explain disagreements. Use for discovery and synthesis across studies, including a supplied corpus.
---

# Literature review

## Define the protocol

Record the question, scope, outcomes, dates, languages, publication types, databases and eligibility rules before screening. For a supplied corpus, record its origin, selection limits and size. Respect requests to use only supplied work. Use a scoping review for an exploratory map. Call a review systematic only when the actual protocol, search coverage, screening and appraisal justify it. Record changes to the protocol and their reasons.

For example, to compare two document retrieval methods, specify the document collection, query type, relevance judgments, baseline, retrieval cutoff and evaluation split. Exclude studies without a usable comparator from a head-to-head estimate. They may still inform a separate discussion of implementation.

## Search and screen

- Combine synonyms within concepts with OR, then join concepts with AND. Check whether the query retrieves a known eligible work, if available. Examine references and later citing works for omissions.
- Use the applicable guide for [OpenAlex](references/openalex.md), [PubMed](references/pubmed.md) or [USPTO records](references/uspto.md). Use existing exports when access is limited. Identify which sources were actually searched. Report unrun queries as planned and failed queries as unavailable. Reserve zero hits for a successful search returning no matches.
- For each run record the database, search date, exact query, filters, hit count, number exported and persistent record IDs. Record pagination limits. Never include credentials or private query material in a shared log.
- Deduplicate by DOI or stable identifier. Check title, authors and year for unresolved matches. Link preprints, final versions, corrections and reports of the same study. Check retraction notices and flag affected findings. Count shared samples once when estimating effects.
- Screen titles and abstracts, then inspect eligible full texts. Keep a primary reason for each exclusion. Track unretrieved reports separately. Reconcile numbers at each step and distinguish records, reports and studies.

## Extract and synthesize

| Study ID and source | Design and data | Method and comparator | Metric, units and uncertainty | Result and locator | Bias or limitation |
|---|---|---|---|---|---|
| ID and locator per outcome | Sample and split | Evaluation conditions | Definition and direction | Table, figure or page | Missing data or confounding |

Group findings by question. Compare sample selection, measurement, uncertainty, risk of bias and independence before attributing disagreements to the method. A retrieval score at 10 and one at 100 require separate comparisons. Pool results only with compatible outcomes, justified weighting and appropriate uncertainty estimates.

Return the synthesis, search log, screening counts, evidence table, limitations and verified references. Label abstract-only evidence and unresolved citation details. Distinguish a lack of eligible evidence from evidence of no effect.
