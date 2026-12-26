# CR-DEA-BC-72: Normalization and candidate-register reference integrity correction

**Status:** Accepted (implementation carried by this PR)  
**Filed:** 2026-12-26  
**Author:** Emmanuel A. Otchere  
**Parent programme:** CR-DEA-BC-70 — Canonical Business Capability Semantic Review  
**Baseline:** `main` at `1ec605defa80da9089f7e2a980b7251cfeaa870e` (PR #141)  
**Recon:** `catalog-research/recon/INV-BC-72-v0.1.yaml`

## 1. Objective

Correct demonstrable candidate and decision cross-reference defects in the historical normalization register and candidate register. This is a reference-integrity correction only. It does not revisit, reverse, extend or reinterpret the substantive outcomes of N-007, N-016, N-018, N-019, N-027 or N-030.

## 2. Authoritative source findings

The candidate register establishes:
- CAND-001 = Strategy.
- CAND-003 = Enterprise Governance.
- CAND-004 = Stakeholder Relationship Management, status `grouping_parent`, with the grouping disposition recorded by N-007.
- CAND-012 = Operations.

The normalization decision records establish:
- N-016 concerns Strategy and its `affected_entry` is Strategy Formulation.
- N-018 concerns Operations and its `affected_entry` is Operations Management.
- N-019 concerns Enterprise Governance and its `affected_entry` is Enterprise Governance.
- N-007 is the decision that reclassifies CAND-004 as a grouping parent.

These explicit candidate names, decision subjects, candidate-register records and canonical `affected_entry` values agree. The incorrect candidate pointers are reference defects, not ambiguous semantic decisions.

## 3. Approved correction

| Location | Incorrect reference | Correct reference | Correction |
|---|---|---|---|
| N-016 question and candidates list | CAND-027 | CAND-001 | Strategy candidate identity |
| N-018 question and candidates list | CAND-022 | CAND-012 | Operations candidate identity |
| N-019 question and candidates list | CAND-007 | CAND-003 | Enterprise Governance candidate identity |
| N-027 source and evidence rationale | N-018 | N-007 | CAND-004 grouping-parent decision |
| N-030 source and decision rationale | N-018 | N-007 | CAND-004 grouping-parent decision |
| CAND-004 / CAND-007 / CAND-008 notes | N-018 | N-007 | Grouping-parent provenance |

No decision is added or removed. The normalization register remains at 29 decisions; only its revision advances from 0.12.0 to 0.13.0. The candidate register revision advances from 0.5.5 to 0.5.6 for the reference-only provenance correction.

## 4. Historical artefact treatment

The landed CR-DEA-BC-31 and `INV-BC-31-v0.1.yaml` are historical decision artefacts and are not edited in place. Their incorrect attribution of the grouping-parent decision to N-018 is recorded in `INV-BC-72-v0.1.yaml`. The current normalization and candidate registers are corrected so that future consumers resolve the decision chain consistently.

## 5. Not in scope

- No change to the meaning, verdict, evidence grade or confidence of any normalization decision.
- No change to canonical Business Capability records, IDs, definitions, relationships, ECF coordinates or realizations.
- No candidate admission, retirement, merge, split or reclassification.
- No change to the 40-record CR-70 population or its 37 open tranche questions.
- No final semantic disposition is assigned.

## 6. Acceptance criteria

1. N-016 references CAND-001 in its question and candidate list.
2. N-018 references CAND-012 in its question and candidate list.
3. N-019 references CAND-003 in its question and candidate list.
4. N-027 and N-030 refer to N-007 for the CAND-004 grouping-parent decision.
5. Candidate-register notes refer to N-007, not N-018, for the grouping-parent provenance.
6. The erratum preserves the historical CR-31 and INV-BC-31 records without rewriting them.
7. Register versions and change history accurately record the reference-only correction.
8. All relevant repository validation and CI workflows pass on the merged commit.

## 7. Decision

**Accepted for implementation.** The correction is limited to the references listed in §3. Any additional discrepancy discovered during validation must be reported separately rather than silently folded into this CR.
