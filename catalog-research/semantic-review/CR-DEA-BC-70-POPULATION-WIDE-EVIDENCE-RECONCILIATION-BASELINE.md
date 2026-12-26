# CR-DEA-BC-70 — Population-Wide Evidence Reconciliation Baseline

**Assessment baseline:** `main` at `0f8973c5acc5185931a8946ab9616e7744bd4ef4`  
**Assessment population:** 40 canonical Business Capability records  
**Prepared:** 2026-12-25  
**Purpose:** Establish the applicability and limitations of historical research artefacts before refreshing evidence or assigning semantic dispositions.

## 1. Executive finding

The 40-record content review is complete, but the historical research artefacts cannot be treated as a current 40-record evidence assessment without reconciliation.

The current assessment register contains 40 canonical IDs and paths. By contrast:

- `enterprise-generality-matrix.yaml` is explicitly marked `candidate-not-canonical`, was compiled on 2026-09-11, and contains 31 distinct candidate IDs across 10 enterprise types. Its summary text says “29 of 30 rows”; history now establishes this as the v0.3 aggregate carried forward unchanged when v0.4 added CAND-037 as row 31.
- `distinctness-sweep.yaml` declares a 27-candidate scope and 351 evaluated pairs (27 choose 2). That is not the full 40-record population, which requires 780 unordered pair comparisons (40 choose 2). It explicitly excludes historical grouping/dissolved candidates and records decisions using legacy CAND identifiers.
- `evidence-register.yaml` is a candidate research register (v0.9.0) with 30 source entries, compiled 2026-09-11. Its source records include differing retrieval modes and source classes; the existence of a source entry does not establish that it supports every current canonical capability or that its cited material remains current.
- `normalization.yaml` is a candidate-not-canonical research decision register (v0.12.0), with 29 historical normalization decisions. Its decisions are important preserved governance evidence, but their applicability to current canonical identities and boundaries must be explicitly cross-walked rather than assumed from names.

These artefacts are useful inputs and historical decision evidence. They are not, individually or collectively, a fresh 40-record generality matrix, a complete current pairwise distinctness analysis, or a source-by-assertion validation.

## 2. Verified population baseline

The CR-DEA-BC-70 assessment register identifies 40 canonical Business Capability records. PR #139 merged the final Tranche 05 review at `0f8973c5acc5185931a8946ab9616e7744bd4ef4`, and `main` pointed to that exact merge commit during this baseline review.

| Measure | Verified value |
|---|---:|
| Canonical population | 40 |
| Tranche content reviews | 40/40 |
| Carried tranche questions | 37 |
| Possible unordered pairs in a complete population sweep | 780 |
| Final semantic dispositions | 0/40 |

The assessment register remains an inventory register; its rows are not converted to semantic dispositions by completion of the content reviews.

## 3. Historical artefact applicability audit

| Artefact | Current recorded state | What it contributes | Limitation / required reconciliation |
|---|---|---|---|
| `enterprise-generality-matrix.yaml` | v0.4.0; candidate-not-canonical; compiled 2026-09-11; 31 distinct CAND rows; 10 enterprise types | Historical cross-enterprise recurrence hypotheses and cell-level research | Candidate IDs must be mapped to current canonical IDs through authoritative admission/normalization history. The 31-row count conflicts with the embedded “29 of 30 rows” summary. Source evidence, row scope and any later admissions require refresh. |
| `distinctness-sweep.yaml` | v0.6.0; declared scope 27 candidates / 351 pairs; active historical sweep | Historical object-family partitions, explicit pair decisions, and prior boundary rationale | Scope is not the 40-record canonical population. Reconcile every included/excluded CAND ID to current canonical identity and preserve settled decisions only where their original evidence still applies. Complete the remaining current-population comparisons; 780 is the full unordered-pair count. |
| `evidence-register.yaml` | v0.9.0; 30 source entries; compiled 2026-09-11 | Source provenance, source classes, observations, retrieval honesty and historical evidence ladder | Validate each source's current accessibility, version/date, independence, enterprise-type coverage and support for each current capability. Do not treat a source's inclusion as proof of a particular claim. |
| `normalization.yaml` | v0.12.0; 29 decisions; candidate-not-canonical | Settled naming, merge, boundary and retention decisions, including references to canonical records | Build an explicit CAND-to-canonical identity crosswalk and record whether each decision remains applicable, is superseded, or needs review. No decision is reopened solely because the current canonical name differs. |
| Tranche 01–05 content-review reports | Five reports; 40 records; 37 questions | Current-revision inspection observations and bounded validation questions | Questions require source and cross-record validation; they are not findings or dispositions. |

## 4. Control findings

### EVID-BASE-01 — No current canonical identity crosswalk

The historical generality, distinctness, evidence and normalization artefacts use CAND identifiers and legacy candidate naming. The assessment population uses canonical `capabilities:capability-*` identifiers. A controlled crosswalk is required before row-level evidence can be reused. Name similarity is not sufficient to assert identity.

### EVID-BASE-02 — Generality matrix summary stale after v0.4 addition

Historical commits establish the sequence: v0.3 contained 30 rows and a matching 29 demonstrated / 1 sector-bound summary; v0.4 added CAND-037 as row 31 without refreshing the summary. The current 31 row-level values are 30 demonstrated / 1 sector-bound. This reconciles the historical arithmetic but does not renew the underlying generality evidence or authorize editing the historical matrix.

### EVID-BASE-03 — Distinctness sweep is not population-complete

The declared historical scope of 27 candidates and 351 pairs is smaller than the current 40-record population and its 780 possible unordered pairs. The historic sweep remains valuable for settled rationale, but cannot be represented as a completed 40-record sweep.

### EVID-BASE-04 — Source register membership is not claim validation

The 30 historical source entries contain different source classes and retrieval modes. Each reuse must identify the specific claim, source observation, applicable enterprise context, retrieval/version limitation and independence relationship. No E3/E4/E5 rating is renewed by this baseline audit.

## 5. Population-wide reconciliation work packages

| Work package | Required activity | Completion evidence |
|---|---|---|
| WP-01 Identity crosswalk | Map every historical CAND row and every normalization decision to canonical IDs, including retired, merged, dissolved, deferred and admitted states; preserve one-to-many and no-match cases explicitly | Crosswalk completed for 37 numbered CAND rows, legacy Technology Enablement identifier and C-01..C-12; four normalization-reference anomalies remain under separate correction control |
| WP-02 Generality refresh | Assess each of the 40 canonical capabilities against materially different enterprise types using claim-level source evidence; distinguish strong, moderate, sector-specific and not evidenced; retain unsupported/pending results | Current 40-row matrix, source-to-cell traceability and method note |
| WP-03 Distinctness completion | Reconcile historic pair decisions, then complete the 780-pair population comparison using object focus, ability, scope, outcomes, boundaries and evidence; do not rely on object-name differences alone | 40-record pairwise register, 780 pair slots accounted for, explicit rationale for non-distinct/related/overlap/parent-child cases |
| WP-04 Question reconciliation | Map all 37 Tranche 01–05 questions to WP-01–WP-03 and to record/relationship findings; deduplicate only where the underlying question and evidence obligation are genuinely identical | Question-to-work-package disposition ledger; unresolved questions retained |
| WP-05 Assertion validation | Inventory every current `related_capabilities` assertion and validate its reference, type (if typed), rationale, direction and evidence under CR-DEA-BC-48/53; legacy bare-ID associations remain semantically unresolved unless evidence exists | Assertion-level evidence ledger; no automatic type inference |
| WP-06 Realization constraints | Reconcile current realization population only against the approved target-scheme findings and constraints from CR-DEA-BC-56/57/59; validate existing assertions and target resolvability | Realization assessment with supported, invalid, unresolved and not-applicable classes; no inferred targets |

## 6. Evidence handling rules

1. Treat the historical research registers as inputs, not as current semantic authority.
2. Preserve original candidate IDs, decisions, evidence grades and source-retrieval statements; add crosswalks rather than rewriting history.
3. Record evidence at claim level: canonical capability, claim, source observation, source class, enterprise type, retrieval/version, independence, date and limitation.
4. Distinguish direct evidence from indirect quotation, membership-gated material, commercial capability maps, process taxonomies, standards and internal baseline evidence.
5. Do not count multiple documents that repeat the same underlying source as independent convergence.
6. Do not infer enterprise generality from ECF occupancy, catalogue presence, object demand, a process mirror or a single sector example.
7. Preserve the current ECF primary-coordinate rule in METHODOLOGY.md §8; do not reinstate lifecycle-first placement.
8. Keep absent relationships and realization references optional unless an authoritative contract says otherwise.
9. Do not assign final semantic dispositions until all applicable evidence and cross-record comparisons for the record are complete.
10. No canonical record, relationship, realization, schema, projection, version or release tag is changed by this baseline.

## 7. Recommended execution order

1. Complete the governed correction of the four normalization-reference anomalies recorded in the identity crosswalk; identity coverage and historical matrix arithmetic are now reconciled.
2. Build the current 40-row generality refresh with source-to-cell traceability.
3. Complete the 780-pair distinctness register, reusing historic decisions only after crosswalk and evidence review.
4. Reconcile the 37 tranche questions against the crosswalk, generality and distinctness work.
5. Inventory and validate relationship assertions and constrained realization claims.
6. Only then prepare record-level findings and semantic dispositions.

## 8. Current outcome

This baseline identifies material applicability and coverage gaps in the historical evidence artefacts. It does not conclude that any canonical Business Capability is non-general, duplicative, invalid or misclassified. No final semantic disposition is assigned.

**Phase 1 state:** record-content review 40/40 complete; population-wide evidence reconciliation initiated; final semantic dispositions 0/40.


## 9. WP-01 identity crosswalk update (2026-12-26)

The [CAND-to-canonical identity crosswalk](CR-DEA-BC-70-CANDIDATE-IDENTITY-CROSSWALK.md) now accounts for all 37 numbered CAND records, the legacy unnumbered Technology Enablement candidate identifier, and the separate C-01..C-12 coverage-gap sequence.

The crosswalk traces 28 unique canonical targets through the numbered CAND universe (including CAND-006 as a merge into CAND-005), one legacy Technology Enablement admission, and eleven coverage-gap admissions. Together these explain the current 40-record canonical population. C-12 remains deferred and has no canonical target. Grouping, dissolved, non-capability, specialization and unresolved research records remain explicitly non-canonical.

The matrix count discrepancy is historically reconciled: v0.3 at `3ea861f7328fbad552ddab518af1262d61042784` had 30 rows and a matching 29 demonstrated / 1 sector-bound summary; v0.4 at `beba0faf0feaef72fc02f3cf5618e68e1a3169f1` added CAND-037 as row 31 but did not refresh the summary. The current 31 row-level values are 30 demonstrated and 1 sector-bound. This is a historical arithmetic reconciliation only; no generality result is renewed.

The normalization register is not fully internally reconciled. N-016, N-018 and N-019 contain candidate pointers that conflict with the numbered candidate register, while N-027 and N-030 cite N-018 where the grouping-parent decision is N-007. The crosswalk records these anomalies without rewriting source history. They require a separately governed correction before the normalization register can be treated as internally consistent.

**WP-01 identity coverage:** mapped. **WP-01 normalization-reference integrity:** partially reconciled; four reference anomalies remain. **Final semantic dispositions:** 0/40.


## 10. WP-01 crosswalk and historical count reconciliation

The detailed [CAND-to-canonical identity crosswalk](CR-DEA-BC-70-CANDIDATE-IDENTITY-CROSSWALK.md) accounts for the 37 numbered candidate records, the legacy unnumbered Technology Enablement candidate identifier and the separate C-01..C-12 coverage-gap sequence. These streams explain the current 40 canonical targets; C-12 remains deferred.

The generality-matrix summary discrepancy is reconciled against the v0.3 and v0.4 commits. The current file has 31 distinct rows and row-level values of 30 demonstrated / 1 sector-bound. The “29 of 30” summary is stale because the v0.4 addition of CAND-037 did not refresh the v0.3 summary block. Historical evidence grades are not renewed.

The crosswalk also identifies three candidate-pointer mismatches (N-016, N-018, N-019) and two decision-reference mismatches (N-027, N-030 cite N-018 rather than N-007 for the CAND-004 grouping-parent decision). These remain open correction items. The crosswalk does not rewrite the historical normalization register.


## 11. WP-01 reference-integrity correction

CR-DEA-BC-72 corrects three candidate pointers (N-016 → CAND-001; N-018 → CAND-012; N-019 → CAND-003) and two decision references (N-027 and N-030 → N-007 for the CAND-004 grouping-parent disposition). The candidate register's corresponding provenance notes are corrected as well. The normalization decision count remains 29; no verdict, evidence grade, candidate classification or canonical record changes. Historical CR-DEA-BC-31 and INV-BC-31-v0.1 remain preserved, with their reference error recorded in the CR-72 erratum.
