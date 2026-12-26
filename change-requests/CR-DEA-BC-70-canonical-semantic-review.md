# CR-DEA-BC-70: Canonical Business Capability Semantic Review

| Field | Value |
|---|---|
| **CR** | CR-DEA-BC-70 |
| **Title** | Canonical Business Capability semantic review |
| **Status** | In progress |
| **Series** | CR-DEA-BC |
| **Change layer** | Semantic assurance and research assessment; no automatic canonical mutation |
| **Target repository** | `technehub-labs/dea-catalog-business-capabilities` |
| **Target branch** | main |
| **Dependencies** | CR-DEA-BC-66 (40-record programme closure); CR-DEA-BC-68 (candidate-register closure); CR-DEA-BC-69 (current-state reconciliation); METHODOLOGY.md; EVIDENCE.md; TAXONOMY.md |
| **Owner** | Emmanuel A. Otchere |
| **Proposed date** | 2026-12-24 |
| **Trigger** | CR-DEA-BC-69 expressly deferred semantic review of the 40 canonical records and identified CR-DEA-BC-70 as the proposed follow-on. |

## 1. Objective

Conduct a complete, evidence-led semantic and architectural review of the 40 canonical Business Capability records present on the approved assessment baseline. Determine whether each record remains a valid first-order, enterprise-general Business Capability under the catalogue's normative method, whether its boundary and definition are distinct, whether its evidence is sufficient, and whether its ECF placement and recorded relationships are defensible.

This is an assessment request. It does not itself authorize changes to canonical records, admission or retirement, schema or vocabulary changes, relationship population, or release publication.

## 2. Assessment population and baseline

The assessment population is the 40 canonical records reconciled by CR-DEA-BC-69, subject to a fresh inventory check at execution start. The baseline must be recorded by commit SHA and the exact canonical ID set. The three preserved candidate-state investigation subtrees are excluded from the canonical population; CR-DEA-BC-68 closed those investigations.

If the live population or identity set differs from the CR-69 baseline, stop and reconcile the scope before review. Do not silently add, omit or substitute records.

## 3. Review dimensions

Each record must be assessed against the normative criteria in METHODOLOGY.md, TAXONOMY.md and EVIDENCE.md:

1. **Capability identity:** durable ability, not process/activity, outcome, function, service, organization, system or technology.
2. **Definition and object focus:** clarity of the ability, managed object/domain, meaningful outcome and implementation independence.
3. **Distinctness and boundary:** semantic separation from the other canonical capabilities; overlap, duplication, containment and decomposition concerns.
4. **Enterprise generality:** applicability across materially different enterprises; identify sector-specific or organization-specific dependencies and assess evidence rather than assuming universality.
5. **Evidence sufficiency:** provenance, source quality and independence, evidence ladder, freshness and traceability to the admitted rationale.
6. **ECF classification:** primary coordinate and rationale under the current semantic-centre-of-gravity / principal domain-stage rule in METHODOLOGY.md §8; secondary coordinates only where justified.
7. **Relationships and realization:** semantic validity and evidence of existing assertions; absent links are not to be inferred or bulk-populated.

The review must also perform a population-wide comparison for cross-record distinctness and boundary consistency; isolated per-record reviews are insufficient.

## 4. Required deliverables

1. **Assessment baseline:** commit SHA, inventory count, canonical ID set and source-file paths.
2. **40-record assessment register:** one disposition per canonical record, with reviewer rationale and references to evidence.
3. **Findings register:** finding ID, affected record(s), dimension, severity, evidence, impact, proposed disposition and unresolved question or dependency.
4. **Population-wide analysis:** duplicate/near-duplicate candidates, boundary tensions, gaps in evidence and ECF distribution observations.
5. **Decision summary:** records conformant, conformant-with-observation, correction proposed, or unresolved/blocking; explicit no-change dispositions must be retained.
6. **Remediation proposals:** separate, narrowly scoped CRs for accepted changes. The assessment itself must not rewrite canonical records.

The initial population register is maintained at [catalog-research/semantic-review/CR-DEA-BC-70-ASSESSMENT-REGISTER.md](../catalog-research/semantic-review/CR-DEA-BC-70-ASSESSMENT-REGISTER.md). The initial corpus and evidence-gap scan is recorded in [CR-DEA-BC-70-INITIAL-REVIEW-LOG.md](../catalog-research/semantic-review/CR-DEA-BC-70-INITIAL-REVIEW-LOG.md). Both are working assessment artefacts; all 40 semantic dispositions remain not assessed. Five revision-stamped content-review reports now cover all 40 records (Tranches 01–05). The subsequent population-wide evidence reconciliation baseline identifies that the historical generality matrix (31 candidate rows), distinctness sweep (27 candidates / 351 pairs), evidence register (30 sources) and normalization register (29 decisions) are candidate-era artefacts requiring an explicit CAND-to-canonical crosswalk and claim-level revalidation. The matrix also contains an unresolved 31-versus-30 summary count discrepancy. These historical artefacts are not a current 40-record semantic assessment. The numbered CAND universe, legacy Technology Enablement identifier and C-01..C-12 admission sequence have since been crosswalked in [the identity crosswalk](../catalog-research/semantic-review/CR-DEA-BC-70-CANDIDATE-IDENTITY-CROSSWALK.md). The historical matrix count is reconciled; four normalization-reference anomalies remain unresolved and require a separately governed correction. All 40 final dispositions remain unassigned. See the crosswalk, baseline report and execution work log for the controlled next steps.

## 5. Disposition vocabulary

- **Conformant:** reviewed and no material semantic or architectural issue found against the assessed criteria.
- **Conformant with observation:** no corrective change is justified, but a bounded caveat or evidence limitation is recorded.
- **Correction proposed:** a specific evidence-backed issue is identified; implementation requires an accepted change scope.
- **Unresolved / blocking:** evidence or an authoritative decision is insufficient to reach a defensible disposition.

A missing relationship or unpopulated realization field is not automatically a defect. Existing upstream contracts, ownership and the prior dispositions in CR-DEA-BC-57/59 govern whether a population question is actionable.

## 6. Acceptance criteria

1. Assessment baseline is freshly verified on the execution branch and records the exact main commit and all 40 canonical IDs.
2. Every canonical record receives a complete assessment across all applicable dimensions.
3. Population-wide distinctness and boundary review is documented.
4. Evidence references are traceable to repository artefacts or identified authoritative sources; assumptions are labelled and not presented as evidence.
5. ECF primary placement is evaluated under the current normative rule, not the superseded lifecycle-first heuristic.
6. Findings, severity, impact, disposition and unresolved dependencies are explicit.
7. No canonical record is modified by the review unless a separate accepted implementation scope expressly authorizes it.
8. The assessment register and report are internally consistent and validated by repository checks.
9. The final decision summary identifies any follow-on CRs and the precise conditions for closure.

## 7. Not-list

1. No automatic renaming, rewriting, reclassification, admission or retirement.
2. No new first-order capability admission, including the deferred C-12 industry-specialization question.
3. No invented business-object, process, actor, role, system, resource, information or service references.
4. No local substitute for an upstream-owned identity scheme.
5. No ECF, metamodel or schema change.
6. No release-readiness decision, version bump, tag or publication.

## 8. Execution method

Review the live main state and upstream evidence before making findings. Preserve a revision-stamped evidence trail. Record no-change outcomes as deliberately as corrective findings. Where a finding requires a change, submit it for governance approval as a separate CR or an explicitly authorized implementation tranche. Do not treat automated conformance as a substitute for semantic review.


## 9. WP-01 reference-integrity correction

CR-DEA-BC-72 has been accepted to correct the candidate and decision references identified by the identity crosswalk. It changes no substantive normalization outcome and no canonical record. The next CR-70 work package is the current-population enterprise-generality evidence refresh; it must not inherit the candidate-era generality ratings as current conclusions.
