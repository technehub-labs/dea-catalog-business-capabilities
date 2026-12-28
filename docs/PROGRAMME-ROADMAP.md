# Business Capability Catalogue Programme Roadmap

**Status:** Active roadmap; 40/40 content reviews complete; WP-01 identity/reference integrity complete; WP-02 Batch A and Batch B context assessments complete (20/40); Batch C initial evidence scan prepared; record-level semantic dispositions remain pending  
**Baseline:** 40 canonical Business Capabilities; 3 preserved, closed investigation subtrees; 0 retired records  
**Roadmap established:** 2026-12-24  
**Current allocation:** OpenDEAM v0.9.3, projected and validated under CR-DEA-BC-71  
**Governance:** All phases require an explicit, scoped change request and evidence-backed acceptance.

## 1. Purpose

This roadmap sequences the next assurance and maturation work for the Business Capability catalogue. It converts the residual work identified by the admission programme and the current-state reconciliation into separately governed phases. It is a planning artefact, not a semantic decision, release-readiness declaration or authorization to modify canonical records.

The 40-record baseline is the current population reconciled by CR-DEA-BC-69. CR-DEA-BC-71 has since landed the OpenDEAM allocation projection receiver, the v0.9.3 pointer projection and independent validator alignment. Neither item substitutes for a semantic review of the capability population.

## 2. Baseline and planning constraints

- The catalogue has 40 canonical records and 3 preserved candidate-state investigation subtrees. CR-DEA-BC-68 closed the three investigations; their presence does not represent open admission work.
- CR-DEA-BC-69 reconciled the current state but expressly did not perform semantic review of the 40 canonical records. It identified CR-DEA-BC-70 as the proposed follow-on.
- CR-DEA-BC-66 recorded residual areas including enterprise-generality refresh, typed relationship population and realization references. These are review inputs, not blanket authorization to populate fields.
- CR-DEA-BC-57 and CR-DEA-BC-59 established that realization population is constrained by upstream-owned reference schemes and evidence. No links may be inferred from names, applicability or proximity.
- The current ECF rule is semantic-centre-of-gravity / principal domain-stage relationship, not lifecycle-first placement (CR-DEA-BC-69 and METHODOLOGY.md §8).
- CR-DEA-BC-71 is landed. The allocation pointer is projected from OpenDEAM v0.9.3; the independent validator implementation is aligned to v0.9.4 with the governed temporary v0.9.3 pin exception. This is an allocation-governance concern, not a catalogue semantic finding.
- No current-main release-readiness assessment is established by CR-DEA-BC-69. Historical reports and RRR-2026-01 remain revision-scoped and must not be reused as current evidence.

## 3. Phases and gates

### Phase 1 — Canonical semantic review

**Governing request:** CR-DEA-BC-70  
**Status:** In execution; five content-review tranches complete (40/40); population-wide evidence reconciliation initiated (0/40 final semantic dispositions)  
**Population:** All 40 canonical Business Capability records

Assess every record against the normative methodology, including:

1. Capability identity: enduring ability rather than process, outcome, service, organization, function or implementation.
2. Definition quality: clear ability, object/domain focus, meaningful outcome and implementation independence.
3. Distinctness and boundary: overlap, near-equivalence, parent/child confusion and boundary clarity against the other 39 records.
4. Enterprise generality: cross-enterprise applicability and any industry- or organization-specific dependency, using the existing evidence corpus and recording evidence gaps.
5. ECF placement: primary coordinate rationale under the current semantic-centre-of-gravity rule; secondary coordinates only where supported.
6. Evidence and provenance: adequacy, independence, freshness, source class and traceability of the admitted rationale.
7. Relationships and realization: current assertions assessed for semantic validity and evidence; absent relationships are not inferred.

**Deliverables:** [40-record assessment register](../catalog-research/semantic-review/CR-DEA-BC-70-ASSESSMENT-REGISTER.md), [initial review log](../catalog-research/semantic-review/CR-DEA-BC-70-INITIAL-REVIEW-LOG.md), [population-wide evidence reconciliation baseline](../catalog-research/semantic-review/CR-DEA-BC-70-POPULATION-WIDE-EVIDENCE-RECONCILIATION-BASELINE.md), and [Tranche 01](../catalog-research/semantic-review/CR-DEA-BC-70-TRANCHE-01-CONTENT-REVIEW.md) through [Tranche 05](../catalog-research/semantic-review/CR-DEA-BC-70-TRANCHE-05-CONTENT-REVIEW.md) content reviews (40/40 content-reviewed; 0/40 final semantic dispositions); record-level findings with severity and evidence; explicit no-change dispositions; unresolved questions; and separately scoped corrective proposals where warranted.

**Exit gate:** every canonical record has a reviewed disposition (conformant, conformant-with-observation, correction proposed, or unresolved/blocking), with evidence and reviewer rationale. No canonical record is changed by the assessment alone. Any correction requires its own approved scope or an explicitly accepted implementation tranche.

### Phase 2 — Cross-catalogue relationship reconciliation

**Status:** Planned; scope to be finalized from Phase 1 findings  
**Purpose:** Verify that catalogue-to-catalogue relationships are semantically valid, correctly directed, resolvable and supported by the owning source.

Review the relevant interfaces with Business Processes, Actors/Roles, Business Objects/Information, Information Systems/System Functions and Resources where authoritative catalogues and exercised identity contracts exist. Classify each observed relationship as supported, invalid, unresolved/upstream-blocked, expected-but-unasserted, or not applicable. Keep the catalogue's authority distinct from the owning catalogue's authority.

**Constraints:** no local substitute identity schemes; no invented reciprocal links; no relationship population based solely on names or presumed applicability; no model change without an explicit decision.

**Deliverables:** relationship reconciliation register, source snapshots/revisions, findings and separately governed remediation proposals.

**Exit gate:** every in-scope relationship family has an evidence-backed disposition and named upstream dependency or owner where unresolved.

### Phase 3 — ECF and catalogue conformance reassessment

**Status:** Planned; informed by Phases 1 and 2  
**Purpose:** Reassess the current population and generated catalogue projections against the active ECF and catalogue contracts.

Assess primary/secondary coordinate integrity, domain-stage coverage, record identity and schema conformance, relationship semantics, realization constraints, catalogue index and discovery-view freshness, and consistency with the projected OpenDEAM allocation. Distinguish mechanical conformance from human semantic assurance.

**Deliverables:** revision-stamped conformance assessment; refreshed coverage and integrity evidence; exceptions and unresolved-dependency register; remediation proposals.

**Exit gate:** all applicable automated gates are run against the assessed revision; every failure, observation, exception and not-assessed dimension is reported honestly. A green automated suite is not represented as proof of semantic quality.

### Phase 4 — Release readiness and publication decision

**Governing control:** CR-DEA-BC-52 and docs/release-cut-procedure.md  
**Status:** Planned; cannot begin as a release decision until preceding evidence is current  
**Purpose:** Make a fresh, revision-specific readiness assessment and obtain explicit publication authorization.

Reconcile the final canonical inventory, change-request state, evidence and documentation; run the complete release-readiness criteria; verify generated artefacts and CI on the exact candidate revision; resolve or explicitly govern exceptions; and present a decision record.

**Deliverables:** current-revision readiness report, exception decisions, release candidate evidence and explicit authorization decision.

**Exit gate:** publication proceeds only after the authorized decision and prescribed release-cut procedure. No version bump or tag is authorized by this roadmap.

## 4. Execution sequence and decision discipline

1. Establish the Phase 1 baseline and assessment register under CR-DEA-BC-70.
2. Review all 40 records without changing canonical content; resolve evidence questions and record findings.
3. Present the semantic-review results for decision. Create narrowly scoped corrective CRs only for accepted findings.
4. Derive Phase 2 scope from observed relationship evidence and live upstream contracts; do not assume every theoretical relationship family is currently exercisable.
5. Complete Phase 3 on the reconciled state and exact source revision.
6. Conduct Phase 4 only after the evidence and conformance gates are current.

Each phase follows: inspect live source state → define/approve CR scope → assess evidence → implement only accepted changes → regenerate owned projections → run relevant tests and workflows → open PR → merge by authorized human → verify main and merge-commit checks.

## 5. Explicit exclusions

- No automatic rewriting, renaming, retirement, admission or reclassification of the 40 capabilities.
- No admission of the three closed investigation subtrees by virtue of their presence.
- No first-order admission of C-12 / Network and Production Asset Operations; its industry-specialization question remains separate.
- No invented relationship, realization or identity reference.
- No ECF or metamodel vocabulary change without an independently approved change.
- No release-readiness claim, version bump, release tag or publication authorization.

## 6. Current execution status

| Phase | Governing control | Status | Next action |
|---|---|---|---|
| 1. Canonical semantic review | CR-DEA-BC-70 | Content review complete 40/40; WP-01 identity crosswalk and CR-72 reference-integrity correction complete; WP-02 protocol established against verified main `d31847b37a12b0b912fff5979cf0a13f04fc3805`; Batch A and Batch B ten-context assessments 20/40 (200/400 cells); provisional syntheses 20/40; 37 questions; 0/40 final dispositions | Complete Batch C initial evidence validation and ten-context assessment, then Batch D, complete the 780-pair distinctness review, reconcile 37 questions, and validate relationship assertions and constrained realizations |
| 2. Cross-catalogue relationship reconciliation | To be scoped after Phase 1 | Planned | Derive scope from Phase 1 findings and live upstream contracts |
| 3. ECF and conformance reassessment | To be scoped after Phases 1–2 | Planned | Define revision-specific assessment and evidence set |
| 4. Release readiness and publication | CR-DEA-BC-52 | Planned | Fresh readiness assessment and explicit authorization |

This roadmap is maintained through governed repository changes. Update status only when the corresponding evidence exists on the repository's main branch.


### WP-01 execution note — 2026-12-26

The [CAND-to-canonical identity crosswalk](../catalog-research/semantic-review/CR-DEA-BC-70-CANDIDATE-IDENTITY-CROSSWALK.md) maps all 37 numbered CAND records, the legacy Technology Enablement candidate identifier and the separate C-01..C-12 coverage-gap sequence. This accounts for the 40 canonical records without name-based inference. The generality-matrix 31-versus-30 discrepancy is reconciled against v0.3/v0.4 history: CAND-037 was added as row 31 while the prior summary remained unchanged; current row-level values are 30 demonstrated and one sector-bound.

At the initial crosswalk stage, three candidate-pointer mismatches (N-016, N-018, N-019) and two decision-reference mismatches (N-027, N-030) were identified. That interim finding was superseded by CR-DEA-BC-72, which corrects the current research registers and records an erratum while preserving the historical CR-31 and INV-BC-31 artefacts. WP-01 identity and reference-integrity work is now complete. No semantic disposition or canonical mutation is authorized by this note.


### WP-01 reference-integrity correction — 2026-12-26

CR-DEA-BC-72 corrects the three candidate pointers in N-016/N-018/N-019, the two grouping-parent decision references in N-027/N-030, and the corresponding candidate-register provenance notes. The authoritative references are CAND-001, CAND-012, CAND-003 and N-007. The normalization register remains at 29 decisions; no semantic outcome or canonical record changes. Historical CR-31 and INV-BC-31-v0.1 remain intact and are reconciled by a separate erratum. WP-01 identity and reference-integrity work is complete; next is WP-02, a fresh enterprise-generality evidence assessment for all 40 canonical capabilities.


### WP-02 Batch A initial evidence scan — 2026-12-26

The first evidence scan covers assessment-register records 1–10 and is recorded in [WP-02 Batch A Evidence Scan](../catalog-research/semantic-review/CR-DEA-BC-70-WP-02-BATCH-A-EVIDENCE-SCAN.md). Thirteen public source records (SRC-029–SRC-041) have been added to the evidence register. The scan distinguishes direct scope statements from enterprise-context examples and records publisher/source-lineage dependencies.

Batch A has 10/10 records with at least one bounded source observation, but 0/10 complete ten-lens context assessments and 0/10 capability-level WP-02 syntheses. No historical evidence grade has been renewed and no final CR-70 disposition assigned. Next action is to complete context-specific evidence and counter-evidence for Batch A before moving to Batch B.


### WP-02 Batch A completion and Batch B start — 2026-12-26

PR #143 was verified merged at `73d5c872590426d3c1601b1fe362bcf58f2ea93d`; `main` pointed to the merge commit, all seven merge-commit checks passed, and all seven post-merge push workflows succeeded. The [Batch A Ten-Context Assessment](../catalog-research/semantic-review/CR-DEA-BC-70-WP-02-BATCH-A-TEN-CONTEXT-ASSESSMENT.md) assigns an explicit state to all 100 context cells for records 1–10 and records bounded WP-02 syntheses. It preserves pending cells and does not renew historical grades or assign final semantic dispositions. The assessment highlights unresolved scope questions for Audit and Assurance Management, Billing and Revenue Management, Customer Management and Enterprise Performance Management.

The [Batch B Initial Evidence Scan](../catalog-research/semantic-review/CR-DEA-BC-70-WP-02-BATCH-B-EVIDENCE-SCAN.md) starts records 11–20. Evidence sources SRC-042–SRC-049 are now registered. Batch B has initial source observations for 10/10 records; no ten-context assessments or syntheses are yet claimed. Next work is Batch B source validation and ten-context assessment, while preserving the outstanding Batch A evidence questions for later population-wide reconciliation.

**WP-02 position:** Batch A assessments 10/10; Batch B initial scan 10/10; Batch B context assessments 0/10; WP-02 syntheses 10/40; historical grades renewed 0; final CR-70 dispositions 0/40.


### WP-02 Batch B assessment — 2026-12-26

PR #144 was verified merged at `c07cfef6dd0259451773db4b7ba2781a1ef14b93`; `main` matched the merge commit, all seven merge-commit checks passed, and all seven post-merge push workflows succeeded.

The [Batch B Ten-Context Assessment](../catalog-research/semantic-review/CR-DEA-BC-70-WP-02-BATCH-B-TEN-CONTEXT-ASSESSMENT.md) completes records 11–20. It assigns explicit states to all 100 cells and records ten provisional syntheses. New source records SRC-051–SRC-065 supplement the initial scan. The assessment distinguishes normative applicability from enterprise prevalence, records the limitations of generic standards, and preserves pending cells where direct evidence is absent. It also explicitly excludes SRC-049's non-official ISO/IEC 20000-2 preview from cell-strength assignments.

**WP-02 position:** Batch A context assessments 10/10; Batch B context assessments 10/10; total assessed 20/40 (200/400 cells); provisional syntheses 20/40; historical grades renewed 0; final CR-70 dispositions 0/40. Next is Batch C (records 21–30), while the focused evidence gaps from Batches A and B remain open for the population-wide reconciliation pass.


### WP-02 Batch C initial evidence scan — 2026-12-26

The [Batch C Initial Evidence Scan](../catalog-research/semantic-review/CR-DEA-BC-70-WP-02-BATCH-C-EVIDENCE-SCAN.md) covers records 21–30 and registers SRC-066–SRC-078. The scan includes bounded issuer disclosures for order fulfilment, organizational restructuring, peer ecosystem partnerships, internal policy frameworks, investment portfolios, privacy permissions, product R&D, enterprise risk and security, plus the current ISO 37301 compliance-management scope. It records source lineage, retrieval mode and limitations, and deliberately assigns no context-cell strength.

Batch C is at 10/10 initial source-scan coverage; ten-context assessments remain 0/10 (0/100 cells) and provisional syntheses remain 0/10. Next is source validation and the ten-context assessment, retaining all Batch A/B unresolved questions for later population-wide reconciliation. WP-02 cumulative assessed coverage remains 20/40 (200/400 cells); historical grades renewed 0; final CR-70 dispositions 0/40.


### WP-02 Batch C ten-context assessment — 2026-12-28

PR #146 was verified merged at ee453caa990a2e924edaa06b832e878a897a0192; main matched the merge commit, all seven merge-commit checks passed and all seven post-merge push workflows succeeded. The [Batch C Ten-Context Assessment](../catalog-research/semantic-review/CR-DEA-BC-70-WP-02-BATCH-C-TEN-CONTEXT-ASSESSMENT.md) completes records 21–30 and assigns explicit states to all 100 context cells. Fifteen further source records, SRC-079–SRC-093, supplement the initial scan. The assessment records source lineage, directness and limitations, and retains pending cells where evidence is insufficient.

Batch C records ten provisional syntheses (eight partial and two unresolved). The principal open boundaries concern complete customer-order lifecycle evidence, policy lifecycle beyond policy artefacts, portfolio/investment forms across ordinary enterprises, privacy/consent scope and the Regulation Management / Compliance Management naming boundary. Security Management remains partial because available evidence is concentrated on information/cybersecurity and network-asset protection rather than the complete people/assets/information proposition.

**WP-02 position:** Batch A 10/10; Batch B 10/10; Batch C 10/10 context assessments; total assessed 30/40 (300/400 cells); provisional syntheses 30/40; Batch D 0/10; historical grades renewed 0; final CR-70 dispositions 0/40. Batch A/B/C open questions remain for population-wide reconciliation.


Batch C source-register correction: SRC-093 records NHS England's 2024/25 risk-governance disclosure, separating it from SRC-089 (Philips security). The register is version 0.14.0. Government annual-report entries SRC-081 and SRC-092 are classified as enterprise disclosures rather than government guidance. This correction changes no evidence judgment or canonical content.


### WP-02 Batch C merge verification and report reconciliation — 2026-12-28

PR #147 was verified merged at \`1290efe3a0a4b546144a5c808d6434aeb4479a10\`; all seven merge-commit checks and all seven post-merge push workflows completed successfully. The post-merge audit identified three report-level inconsistencies (source range, NHS England risk source reference, and the partial/unresolved synthesis count). PR #148 corrected the report; it merged at \`0cd72a5f8687f38334c6b900cf4069f08eef429e\`, which is the exact \`main\` SHA. All seven merge-commit checks and all seven post-merge push workflows completed successfully.

### WP-02 Batch D initial evidence scan — 2026-12-28

The [Batch D Initial Evidence Scan](../catalog-research/semantic-review/CR-DEA-BC-70-WP-02-BATCH-D-EVIDENCE-SCAN.md) covers records 31–40 and registers SRC-094–SRC-111 (18 entries). The scan includes public procurement and supplier-management material; retail enterprise disclosures; SEC-filed subscription and technology-provider disclosures; government strategy, workforce and annual-report material; and corporate strategy evidence. It records capability-specific scope questions and explicit source limitations.

One indexed ServiceTitan Form 10-K lead (SRC-100) has a URL/title identity mismatch and is quarantined as unvalidated; it is not eligible for context-cell assignment unless corrected. Batch D remains at 10/10 initial source-scan coverage, 0/100 context cells and 0/10 provisional syntheses at this stage.

**WP-02 position:** Batch A 10/10, Batch B 10/10, Batch C 10/10 and Batch D initial source scan 10/10; context assessments A/B/C total 30/40 (300/400 cells); Batch D context assessment 0/10; provisional syntheses 30/40; historical grades renewed 0; final CR-70 dispositions 0/40. No canonical record, relationship, ECF coordinate, realization, schema, projection, version or release tag changed.
