# CR-DEA-BC-70 — WP-02 Enterprise-Generality Refresh Protocol

**Status:** Execution protocol established; evidence collection not yet assessed  
**Governing change request:** CR-DEA-BC-70  
**Population baseline:** 40 canonical Business Capabilities  
**Execution baseline:** `main` at `d31847b37a12b0b912fff5979cf0a13f04fc3805` (2026-12-26)  
**Work package:** WP-02 — current-population enterprise-generality refresh

## 1. Purpose and boundary

WP-02 determines whether each of the 40 canonical Business Capabilities is evidenced as an enduring ability across materially different enterprise contexts, and records where evidence is limited, sector-specific, indirect, stale or absent.

This is a research and assessment work package under CR-DEA-BC-70. It does not admit, retire, rename, merge, split, reclassify or otherwise alter any canonical capability. It does not assign the final CR-70 semantic dispositions. Its output is a revision-stamped generality evidence assessment that will inform the later population-wide review.

The historical `enterprise-generality-matrix.yaml` remains preserved as candidate-era research. Its values, aggregate rule and source references are not carried forward as current findings merely because a CAND-to-canonical identity crosswalk now exists.

## 2. Verified population and scope

The current assessment register contains exactly 40 canonical records. The execution baseline is the verified merge commit above, which is also the current `main` SHA at protocol preparation.

The 40-record population is fixed by the canonical IDs and paths in `CR-DEA-BC-70-ASSESSMENT-REGISTER.md`. Before evidence collection is finalized, the inventory must be re-run against the exact branch/commit being assessed. Any population or identity drift stops the assessment until reconciled.

The population includes the following later-admission capabilities whose generality must be assessed on current evidence rather than inferred from their admission or ECF placement: Enterprise Performance Management, Organizational Design, Financial Resource Management, Incident and Problem Management, Learning and Development, Order Management, Policy Management, Portfolio and Investment Management, Privacy and Consent Management, Product Development, and Technology Enablement.

## 3. Enterprise-context model

### 3.1 Context lenses, not mutually exclusive sectors

The historical method lists ten enterprise types: commercial, professional services, manufacturing, retail, financial services, healthcare, technology, infrastructure, government and non-profit. These are useful research lenses, but they are not a mutually exclusive or consistently defined partition. They mix ownership/governance forms, industries, operating models and infrastructure roles. For example, a government healthcare provider may also be a large infrastructure operator; a commercial manufacturer may operate retail and financial-services activities.

WP-02 retains these ten lenses for continuity with the historical research, but must not count them as ten independent or disjoint enterprise populations. Every source observation must identify the actual enterprise context and the relevant dimension(s), not merely inherit a label from a framework heading.

### 3.2 Required contextual dimensions

Where the source permits, record context across these dimensions:

- **Ownership / governance:** public, private/commercial, member-owned/co-operative, charitable/non-profit, or other explicitly evidenced form.
- **Operating model:** manufacturing, retail/distribution, professional services, financial intermediation, healthcare/social care, technology/digital services, infrastructure/utility, public administration, or other explicitly evidenced form.
- **Scale / complexity:** only where the source makes scale material; do not invent a size classification.
- **Enterprise boundary:** distinguish the enterprise itself from a regulator, supplier, customer, industry body or outsourced provider acting around it.

A single source may support more than one context lens, but it remains one source and one evidence stream unless independent underlying evidence is demonstrated.

### 3.3 Context assignment

Assign a context lens only when the source identifies the enterprise or operating context sufficiently to justify it. Do not infer context from a publisher's name, a document's audience, or a capability label. Where the context is ambiguous, record it as ambiguous and do not count it as a confirmed context observation.

## 4. Claim-level evidence model

The unit of evidence is a bounded claim about a canonical capability in a specified enterprise context, not a whole document and not a source's mere mention of a term.

Each evidence claim must record:

1. Stable claim ID.
2. Canonical capability ID and canonical name.
3. The precise generality proposition being tested (the ability that recurs, not a copied framework label).
4. Source ID and exact source title.
5. Publisher / issuing body and source class.
6. Exact public URL or stable document reference.
7. Publication / edition date and retrieval date.
8. Retrieval mode: direct primary source, direct secondary source, indirect quotation, membership-gated reference, or other explicitly described mode.
9. Exact page, section, table, clause or passage locator.
10. Concise observation or faithful paraphrase, separated from the reviewer inference.
11. Enterprise-context lens and contextual dimensions supported.
12. Evidence strength for the claim and rationale.
13. Independence group: underlying publisher, dataset, framework or source lineage used to prevent repeated derivative publications being counted as independent corroboration.
14. Freshness / currency assessment and any version limitation.
15. Scope limitation, counter-evidence, ambiguity or unresolved dependency.

A source register entry does not establish a claim. Each source must be linked to the exact capability claim and context it supports. Repeated references to the same underlying framework, dataset or research must not be counted as independent convergence.

## 5. Cell and capability synthesis vocabulary

### 5.1 Context-cell state

Every capability/context lens assessment uses one of these states:

| State | Meaning |
|---|---|
| `strong` | Direct, credible evidence supports recurrence of the defining ability in the stated context; the source scope and enterprise boundary are clear. |
| `moderate` | Evidence supports the ability, but its form, frequency, scope or source directness is materially qualified. |
| `sector-specific` | Evidence supports a bounded sector/industry form; this is not, by itself, evidence that the first-order capability is absent elsewhere. |
| `not-evidenced` | A documented search of the declared evidence scope found no adequate positive support for this context. This is not proof of absence. |
| `pending` | The context has not yet been researched to the declared minimum. |

Do not use `not-evidenced` for an unsearched cell. Do not convert an empty cell, missing source or absence from a taxonomy into a negative finding.

### 5.2 Capability-level generality synthesis

The WP-02 synthesis uses:

- **Demonstrated:** independent evidence supports recurrence across materially different enterprise contexts, including variation in ownership/governance and operating model; no unresolved sector-only limitation undermines the general claim.
- **Partial:** recurrence is supported, but breadth, frequency, form or independence is materially qualified; the limits are explicit.
- **Sector-bound:** positive evidence indicates the ability, as defined in the canonical record, is dependent on a bounded sector or industry context. This requires affirmative scope evidence, not merely missing evidence elsewhere.
- **Unresolved:** available evidence is insufficient, conflicting, stale, derivative or too narrow to support a defensible synthesis.

These are WP-02 evidence syntheses, not the final CR-70 semantic dispositions. A capability may remain unresolved pending another work package even after WP-02 closes.

### 5.3 No arithmetic shortcut

Do not carry forward the historical rule that a capability is demonstrated by being strong in seven or more of ten types. The ten lenses are overlapping and heterogeneous, and the old threshold can imply false independence and equal weighting. A numeric coverage summary may be reported descriptively, but synthesis must be justified by the diversity, independence, directness and scope of the underlying evidence. Any proposed quantitative threshold requires a separate rationale and sensitivity analysis before use.

## 6. Source selection and evidence quality

Prioritize public, authoritative and directly inspectable sources:

1. Cross-industry material with a clearly stated scope and traceable underlying evidence.
2. Public laws, regulations, government operating models, official strategies, audit reports and public-sector capability descriptions where they evidence an enterprise ability rather than merely a statutory function.
3. Public annual reports, governance reports and operating disclosures from identifiable enterprises across different ownership and operating contexts.
4. Standards and professional-body publications where the relevant clauses are accessible and the scope is clear.
5. Practitioner and commercial capability models as corroborative evidence, with explicit allowance for vendor framing and derivative reuse.
6. Internal baseline evidence only as a reality check; it cannot establish cross-enterprise generality alone.

For each source, capture its publication date/version, directness, authority, enterprise scope and limitations. Do not cite a landing page as if it supports a claim found only in a gated or inaccessible document. If only an abstract or secondary quotation is available, record the indirect retrieval honestly and lower the claim strength accordingly.

Evidence should be sought both to corroborate and to challenge the generality proposition. Sector-specific examples, counter-examples and material variations are recorded, not discarded.

## 7. Execution sequence

The 40 records will be assessed in four controlled batches of ten in assessment-register order:

1. Batch A — records 1–10.
2. Batch B — records 11–20.
3. Batch C — records 21–30.
4. Batch D — records 31–40.

For each batch:

1. Re-read the canonical record's definition, purpose/outcome, object focus, boundary, non-examples, specialization boundary, ECF rationale and current evidence/provenance.
2. Reconcile its identity and prior admission/normalization history using the WP-01 crosswalk.
3. Formulate the precise generality claim from the canonical semantics; do not substitute a framework's label.
4. Gather claim-level evidence across materially different contexts, including contrary or limiting evidence.
5. Validate source independence, dates, retrieval mode and context assignment.
6. Record all ten context-lens states, including `pending` or `not-evidenced` where appropriate.
7. Write a capability-level synthesis with explicit limitations and open questions.
8. Leave the final CR-70 disposition unchanged.

Batch completion is not population completion. The WP-02 register may claim 40/40 only when all 40 records have traceable claims, completed context assessments or explicit bounded unresolved states, and reviewer synthesis.

## 8. Completion criteria

WP-02 is complete only when:

- The exact 40-record population and source revision are recorded.
- Every capability has a precise, record-derived generality proposition.
- Every capability has claim-level source traceability; unsupported claims are explicitly unresolved.
- Each of the ten context lenses has a state and rationale for every capability.
- Source independence, freshness, retrieval mode and enterprise context are recorded.
- Positive, limiting and counter-evidence are represented.
- Capability-level synthesis is supported and does not use the superseded seven-of-ten shortcut.
- The four batches and the overall 40-record register reconcile without missing or duplicated IDs.
- The 37 tranche questions relevant to generality are cross-referenced, not silently treated as answered.
- No canonical record or relationship is modified and no final semantic disposition is assigned by WP-02 alone.

## 9. Explicit safeguards

- ECF occupancy, capability-layer values, realization links, object demand, catalogue presence and names are not evidence of enterprise generality.
- One enterprise's internal model is not cross-enterprise evidence.
- One process taxonomy is not a capability model; it may evidence recurring work from which a capability is inferred.
- Industry-specific sources may establish specialization boundaries but do not alone establish first-order generality.
- Derivative sources do not create independent corroboration.
- A missing source or unpopulated context is not evidence of absence.
- Do not revise historical source grades or candidate-era matrix values in place.
- Do not modify canonical records, IDs, relationships, realizations, schemas, projections, versions or release tags under this work package.

## 10. Initial execution status

At protocol establishment:

- Population: 40 canonical records.
- Prior content review: 40/40.
- Prior tranche questions: 37.
- WP-01 identity crosswalk and reference-integrity correction: complete.
- WP-02 capability generality syntheses: 0/40.
- WP-02 claim-level evidence coverage: 0/40.
- Final CR-70 semantic dispositions: 0/40.

The next action is Batch A source collection and claim-level assessment. No generality result is asserted by this protocol.
