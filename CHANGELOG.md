# Business Capability Catalog Changelog

> **Layout note (CR-DEA-BC-mv1, 2026-09-21):** This document was authored against the
> pre-migration catalog layout (`entities/v1-alpha/dea:*`) and the legacy `dea:*` id
> family. Ids and paths cited below are historical; see `reconciliation/migration-id-map.yaml`
> for the old-to-new id mapping and dea-metaframework `docs/entity-storage-layout.md` for
> the current layout.

All notable changes to this catalog are recorded here. The format is based
on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) adapted for
CR-DEA-BC-05 versioning: each entry records the bump tier (major / minor /
patch), the scope, the rationale, the PR that landed it, and any tag.

The catalog uses `v<N>-<word>` versioning while in v1 (lettered-suffix
regime) and `v<N>.<M>` semver from v2 onward. See
[`docs/VERSIONING.md`](docs/VERSIONING.md) for the normative procedure and
[`docs/release-cut-procedure.md`](docs/release-cut-procedure.md) for the
release-cut procedure (gated by the pre-release CI verification contract;
GPG-signed; documented in the prior-cut history table).
## [Unreleased]

### CR-DEA-BC-70: Canonical Business Capability Semantic Review (proposed)

Executes the first content-review tranche against the 40-record baseline. Records 1–8 have been reviewed for identity, definition/object focus, boundaries, ECF rationale, evidence references and existing relationships. Six review questions are carried forward for cross-record/source validation; no final semantic dispositions are assigned yet (0/40), and no canonical content or generated catalogue data is changed. PR #134 established the roadmap and baseline.

### CR-DEA-BC-71: OpenDEAM Allocation Projection Receiver

Installs the validated OpenDEAM repository-dispatch receiver for the Business Capability catalogue. It verifies target repository identity, root-model version/tag/commit, the complete allocated entity set and deterministic event identity, then invokes the canonical projector from the exact root-model checkout. The receiver can open a pointer-only projection PR; catalogue-owned identity, status, records, CATALOG.yaml, metamodel release metadata and capability content remain outside its write scope. The actual v0.9.3 pointer projection and independent validator alignment follow as separate changes.

### CR-DEA-BC-69: Current-State Reconciliation

Reconciles the current 40-capability canonical inventory with the generated catalog index; corrects the README's obsolete 29-entry current baseline, primary ECF mapping summary, and pre-admission contribution gate; makes methodology state the semantic centre of gravity and principal domain-stage relationship; and fixes CR status parsing for YAML-frontmatter records so superseded CR-DEA-BC-06 is not counted as open. CATALOG.yaml is updated to the resulting zero-open-CR count. The post-reset v1-alpha baseline remains unreleased; prior readiness reports remain historical and the current state is not assessed for release. Historical changelog entries and the withdrawn tag archive are unchanged.


### CR-DEA-BC-68: Candidate-Register Reconciliation

The three CR-DEA-BC-13 investigation records carry their closure verdicts: epm-5fxren closed-admitted (canonical EPM, CR-DEA-BC-23), orgdesign-a7s8bf closed-admitted (canonical Organizational Design, CR-DEA-BC-14), relmgmt-nu73v9 closed-not-admitted per the Track C evidence-register verdict (abstract grouping only). Zero open investigations remain; the index's 3 candidate-state subtrees are closed investigations preserved per BC-09 section 8, not pending work. Coverage fully closed at 40 canonical.

### CR-DEA-BC-67: CR-006 Admission-Linkage Gate

check_cr_index.py gains the --base-ref PR-scoped mode (mirroring IDM-008): a PR that adds canonical records without a change-requests/CR-*.md referencing each new record id now fails CI (blocking; report artifact). Motivating incident: the T1-T3 admissions needed retrospective CR files (CR-DEA-BC-66 section 3) - this gate makes that landing shape impossible to repeat. Incidental: migrate_ecf_conformance.py DOMAIN_MAP deprecated identifier form fixed per CR-ECF-012. Test suite extended with the org's first two-commit git fixture (12/12).

### CR-DEA-BC-66: T4 Admission and Coverage-Gap Programme Closure

Final tranche: C-10 Audit and Assurance Management (governance-existence/improve) and C-11 Incident and Problem Management (enablement-operations/improve) admitted with full evidence ladders. Programme closed: 40 canonical capabilities (29 + 11); mechanically verified primary-cell occupancy 12/49 -> 19/49 (correcting the register's estimated base); open items recorded (candidate subtrees, C-12 specialization decision, generality-matrix refresh, typed relationships, realization). Index + discovery views regenerated (43 entities).

### CR-DEA-BC-62: Coverage-Gap Candidate Register and Tranche Method

Three-signal coverage analysis (15/49 ECF cells occupied; 70/74 canonical business objects referenced by no capability per new SRC-026; the processes catalog's 7x7 process structure as the mirror signal) identifies candidate capabilities C-01..C-11, with C-12 deferred to an industry-specialization decision. Register landed at catalog-research/COVERAGE-GAP-REGISTER.md (with an erratum correcting the workspace draft's cell arithmetic); SRC-026/SRC-027 added to the evidence register; tranche sequence fixed (CR-DEA-BC-63..66: T1 billing/revenue + subscription/service + talent; T2 order + learning + portfolio; T3 product + policy + privacy; T4 audit + incident). No records admitted in this CR.

### CR-DEA-BC-61: Candidate Misclassification Correction (Regenerator infer_state)

The vendored regenerator's infer_state canonical-file lookup checked only the colon-form id filename; the mv1 migration (CR-DEA-BC-mv1) renamed every record file to the normalized hyphen form, so all 29 populated records were counted as candidates since the migration - the committed index even pointed each record's path at candidates/.gitkeep. CI stayed green throughout because --check deterministically reproduces the same misclassification. Regenerator re-vendored from dea-metaframework (PR #58, with regression test); index regenerated: 29 canonical / 3 candidates (epm, orgdesign, relmgmt remain candidates correctly) / 0 retired. No record content changes. Downstream corrections: metamodel dea:BusinessCapability lifecycle, governance register v5. Named follow-up: CR-DEA-BC-06's YAML-frontmatter status shape is invisible to the status-token parser (conservative open count 1).

### CR-DEA-BC-60: Business Capability Enrichment Tranche Closure

Completion tranche Batch C — the closure assessment. `docs/BUSINESS-CAPABILITY-ENRICHMENT-CLOSURE-REPORT.md` reconciles all nineteen workstreams (BC-41..59, PRs #94–#112) with per-CR evidence, maintains the residual-work register RES-1..RES-9 (each with impact, classification, owner, next action, and closure condition — typed-relationship population open by evidence policy; realization deferred on the upstream processes gap; U-1/U-2 blocked on empty/absent upstream catalogs; two compound business_object values pending review; naming advisories; CI-hygiene deferral; reciprocity observation), and states ten separate programme conclusions without any composite score. The integrity report was regenerated at the assessed revision (15/15 automated dimensions pass). Release-readiness decision record `docs/reports/RELEASE-READINESS-RRR-2026-01.md`: **Ready** under the CR-52 criteria at the evaluated revision — explicitly an assessment artifact: no release, tag, or publication is declared or performed (the release-cut procedure owns that decision). Programme verdict: the documentation-and-governance programme complete; the enrichment programme **conditionally complete with explicit residuals**.

### CR-DEA-BC-57: Evidence-Led Realization Reference Population

Completion tranche Batch B step 3 — documented zero-population disposition. The only BC-56-supported category (`processes`) was reconciled against the upstream evidence base: the processes catalog's `realizes`/`identity_scope` contract spans 3,598 records but contains exactly one exemplar assertion targeting this catalog, and its target id (`dea:entity-capability:manage-customer-relationship`) predates both catalogs' identity migrations and does not resolve here. Mapping it via name similarity would be precisely the inference the CR prohibits. No records populated; the deferral is recorded with its named upstream gap (realizes coverage at scale plus target-id alignment — flagged as a processes-repo coordination item, not a local fix). Report at `docs/REALIZATION-POPULATION-REPORT.md` with the full §3.4 outcome-class accounting. No forced completeness: blank stays blank where evidence is absent.

### CR-DEA-BC-58 and CR-DEA-BC-59: Upstream Identity Dependency Dispositions (U-1, U-2)

Completion tranche Batch B step 2 — two investigation CRs, no canonical changes. **BC-58 (U-1):** the Business Objects catalog is an empty Wave 3 scaffold (0 entities, GitHub-API-verified), so no authoritative identity contract exists to consume; U-1 is dispositioned **blocked upstream**. All 28 distinct `business_object` values reconciled in `reconciliation/business-object-reconciliation-register.yaml` — 26 single descriptive values retained; 2 compound expressions (`Asset/Information`, `Market/Customer`) flagged for semantic review at the upstream catalog's first admissions; recommended-but-deferred strategy: typed reference plus retained label. **BC-59 (U-2):** actors blocked upstream (empty scaffold); resources/systems/information blocked upstream (no owning catalog exists — an org-level creation decision); services not required for the current realization model; technical vs semantic reference validity kept distinct and no local substitute identity schemes introduced. U-2 is dispositioned **blocked upstream with named blockers**; `realization.processes` proceeds under its own resolved contract (BC-57).

### CR-DEA-BC-56: Realization Target Scheme Reconciliation

Completion tranche Batch B step 1 — investigation; no population. `docs/REALIZATION-TARGET-SCHEME-RECONCILIATION.md` inventories all five realization target categories against the actual org catalog landscape: `processes` is supported under the existing contract (populated sibling catalog, `processes:*` scheme per CR-43 M-2, and the processes catalog's own `realizes` + identity_scope relationship contract — the capability-side view of a governed upstream relationship, whose assertions BC-57 will mine as evidence); `services` would require a model change (outside the declared realization arrays — not authorized); `actors`, `resources`, `systems`, and `information` are blocked upstream (empty scaffold or no owning catalog; schemes unexercised — recorded, with no local identity schemes invented). Semantics discipline: realization is distinguished from enabling systems, used information, and enabled outcomes; population is evidence-gated.

### CR-DEA-BC-55: Evidence-Led Business Purpose Population

Completion tranche Batch A step 3. `purpose` populated on all 29 canonical records, each value landing verbatim from the accepted BC-54 evidence register (disposition: supported — derivation from the record's admitted definition and outcome, E-level per why_capability); every record takes a patch-tier version bump and no other record content changes. Entity READMEs' Purpose section re-rendered from the record (replacing the not-yet-established state); discovery views and CATALOG.yaml regenerated. Population report at `docs/BUSINESS-CAPABILITY-PURPOSE-POPULATION-REPORT.md`: 29 populated, 0 unsupported/conflicted, 0 not assessed. The M-1 no-bulk-generation policy is honored — this is execution of an accepted per-capability evidence register, not wholesale text generation.

### CR-DEA-BC-54: Business Purpose Evidence Reconciliation

Completion tranche Batch A step 2 — investigation only; zero record changes. All 29 canonical capabilities assessed for purpose populability under explicit semantic discipline (definition = what; purpose = why the enterprise requires it; outcome = contributed result; why_capability = capability-hood rationale — kept distinct). Dispositions: 29/29 **supported**, each by derivation from admitted record evidence (the record's definition plus its evidence-ladder-admitted outcome, E-level per why_capability) — no inference from names, ECF coordinates, or generic enterprise assumptions, and no mechanical copying between fields. Deliverables: `docs/BUSINESS-CAPABILITY-PURPOSE-RECONCILIATION.md` and the machine-readable per-capability register `reconciliation/purpose-reconciliation-register.yaml` (evidence chains, proposed purpose statements, BC-55 eligibility: 29/29, contingent on acceptance of the findings).

### CR-DEA-BC-53: Canonical Relationship Semantics and Schema Alignment

Completion tranche Batch A step 1 — resolves R-1's representation gap. `related_capabilities` now accepts typed assertions `{id, type, rationale}` (strict object: registry-governed type enum depends-on/realizes/specializes, non-empty rationale, additionalProperties false) alongside the legacy bare-id form — backward compatible, with all 72 existing associations retained verbatim as legacy/untyped (zero auto-conversions: typing requires per-assertion evidence in a future CR). The entity-system registry gains `type_field: type`, and `check_entity_system.py` ES-003 is fixed to read the registry-configured carrier field and type key — a latent hardcode defect found at landing (the gate read a `relationships` key regardless of the registry's declaration, so ES-003 had never fired for BC records). New RI-005 in the relationship-integrity gate (type within the registry canonical set, rationale present, target resolves, no target asserted in both forms); RI-004's observation resolves to "expressible; population evidence outstanding". Discovery views render a Type column distinguishing typed assertions from untyped associations; the 29 entity READMEs' relationship section wording updated; the schema fixture demonstrates both forms with negative cases in tests (81 total). The Relationship Integrity Standard gains the typed-semantics table with cardinality/reciprocity recorded as unresolved rather than invented.

### CR-DEA-BC-52: Catalog Release Readiness and Publication

Governance tranche step 5 (final). `docs/CATALOG-RELEASE-READINESS-STANDARD.md` establishes the readiness decision layer on top of the existing release policy (VERSIONING.md and release-cut-procedure.md remain authoritative; post-reset posture stands): ten criteria mapped to authoritative evidence (inventory/schema/identity/documentation/relationship/governance/freshness dimensions from the CR-51 integrity report; CI green on the exact evaluated revision; reproducibility requiring the report's source revision to match; versioning alignment); the four-state decision vocabulary (Ready / Ready with approved exceptions / Not ready / Not assessed); the twelve-step checklist; explicit exception discipline and failed-assessment handling with mandatory reassessment of the updated state. Decision-record template at `docs/templates/RELEASE-READINESS-DECISION-RECORD.md`. Semantic quality and warning-freedom are explicitly not readiness criteria. Current posture recorded as Not assessed; landing this CR declares no release, tag, or publication.

### CR-DEA-BC-51: Catalog Integrity and Conformance Reporting

Governance tranche step 4. New `scripts/generate_catalog_integrity_report.py` producing `docs/reports/CATALOG-INTEGRITY-REPORT.md`: 15 automated dimensions aggregated by invoking the authoritative gates themselves (schema, index freshness, id-system, entity-system, ECF, naming, versions, view refs, visual labels, authorship, doc-links, CR-index, documentation conformance, relationship integrity, views freshness), each with its reproduction command and headline; the six result states stay distinct (pass/fail/not assessed/not applicable/exception/unresolved — not assessed never counted as pass); no composite score (none is authorized — explicit denominators only); human-review dimensions (semantic review, exceptions, unresolved dependencies) reported as outstanding, never as automated results; source revision stamped for reproducibility. The report is a committed on-demand snapshot — no CI freshness gate, since a revision-stamped report is stale-by-design on the next commit; reproduction is the generator itself. This is the evidence instrument CR-52's readiness assessments consume.

### CR-DEA-BC-50: Canonical Entity Change Impact Management

Governance tranche step 3. `docs/ENTITY-CHANGE-IMPACT-STANDARD.md` establishes the impact-assessment practice: seven change categories with review floors (identity changes always escalate to org-wide governance); ten impact dimensions — semantic, identity, relationships, documentation, evidence, validation, lifecycle, derived views, consumers, migration — each requiring the impact or an explicit reasoned no-impact (unknowns recorded, never assumed absent); escalation conditions; and a retrospective worked example (the CR-DEA-BC-23 EPM admission) demonstrating that a validation-dimension assessment would have caught the schema gap later repaired by BC-40 before landing. Reusable assessment template at `docs/templates/ENTITY-CHANGE-IMPACT-ASSESSMENT.md`. Integrates with existing CR governance; no new automation or platform.

### CR-DEA-BC-49: Capability Lifecycle Governance

Governance tranche step 2. `docs/CAPABILITY-LIFECYCLE-GOVERNANCE-STANDARD.md` formalizes the existing two-axis lifecycle: the append-only admission ladder (provenance; 9 registry states, retired terminal) distinct from the record `lifecycle_status` (upstream vocabulary proposed/planned/active/deprecated/retired; 29/29 records currently active). Defines state meanings, entry conditions, permitted and prohibited transitions (deprecation precedes retirement unless a CR explicitly combines them with rationale + reference sweep), evidence and approval authority per transition, effects on references and discovery views (deprecated marked; retired terminal, excluded from the active set, never deleted), the six-way supersession/retirement distinction (correction, revision, split, merge, supersession, retirement-without-replacement), identity survival, and conformance mapping. No new status values, schema changes, or gates.

### CR-DEA-BC-48: Canonical Relationship Integrity

Governance tranche step 1. Inventory of all relationship representations with evidence (72 directed related_capabilities references across 29 records, 32 reciprocal pairs — reciprocity observed, not required; 6 structured-boundary references, all resolving; parents/children and realization declared but unused; the registry's ES-003 types declared but not expressible — the R-1 gap). New gate `scripts/check_relationship_integrity.py`: RI-001..003 blocking (related-id and structured-boundary resolution, boundary rationale presence), RI-004 reporting the R-1 gap as an observation that never fails the build; no acyclicity, reciprocity, or self-reference rules imposed (no semantic authority). Standard at `docs/CANONICAL-RELATIONSHIP-INTEGRITY-STANDARD.md` with the findings register (R-1 open; reciprocity gap recorded as observed-not-defect). Wired into `validate-entries.yml`; self-test + 4 pytest modules (80 tests). No new relationship types or upstream changes.

### CR-DEA-BC-47: Canonical Capability Discovery Views

Tranche step 7 (CR-42 backlog R-6). New deterministic generator `scripts/generate_discovery_views.py` with four committed views under `docs/views/` (each marked GENERATED, regenerated by script, freshness-gated in CI via `--check` in `catalog-conformance.yml`): `CAPABILITY-INDEX.md` (all 29 capabilities — name→README link, primary ECF, definition, ladder summary, record link), `ECF-CLASSIFICATION.md` (grouped by governed primary coordinate; co-location implies nothing), `RELATED-CAPABILITIES.md` (recorded references, explicitly untyped until R-1 — no graph emitted, which would fabricate relationship semantics), `OUTCOMES-OVERVIEW.md` (outcome + business object, no inference from shared values). Derivation contracts (purpose, inputs, selection, transformation, output, freshness, limitations per view) in `docs/BUSINESS-CAPABILITY-DISCOVERY-VIEWS.md`. Self-test + 4 pytest modules (76 total). No canonical-record changes; textual navigation preserved (no image-only output).

### CR-DEA-BC-46: Canonical Entity Documentation Remediation

Tranche step 6 (CR-42 backlog R-5). All 29 canonical entity READMEs remediated to the BC-44 contract by deterministic rendering from their canonical records: identity, verbatim definition, boundary (incl. the structured BC-29 form on Enterprise Performance Management), ECF coordinates + rationale, specialization boundary, related capabilities (untyped until R-1, stated), outcome, evidence + ladder provenance, lifecycle, and conformance rendered from record data; explicit honest states where the record is unpopulated (purpose per the M-1 no-bulk-generation policy; realization pending U-2; assessment standing not-applicable). Zero canonical records modified; the `entities/v1-alpha/README.md` population drift corrected (31/34 -> 29 canonical + 3 candidates). Machine-readable inventory at `reconciliation/documentation-remediation-inventory.yaml`; closure report at `docs/BUSINESS-CAPABILITY-DOCUMENTATION-REMEDIATION-REPORT.md` (baseline 523 blocking / 87 warnings -> 0 / 0). The CR-DEA-BC-45 CI step flips to `--strict` (blocking) in this landing.

### CR-DEA-BC-45: Documentation Conformance Validation

Tranche step 5 (CR-42 backlog R-4). New documentation-conformance gate `scripts/check_doc_conformance.py` enforcing the deterministically checkable subset of the documentation standard at the entity-README layer: rule catalogue DCV-001..010 (structural: README existence + the 14 contract sections; referential: own-record link + related-capability resolution; cross-artifact: name/id/definition-verbatim/version/lifecycle/primary-ECF agreement), severities blocking vs warning per the CR-45 contract, with semantic judgments explicitly left to human review. Specification: `docs/BUSINESS-CAPABILITY-DOCUMENTATION-CONFORMANCE.md`. Self-test fixtures + 6 pytest modules (72 tests). Wired into `validate-entries.yml` in advisory mode with the recorded baseline (523 blocking, 87 warnings across the 29 pre-standard stub READMEs) — CR-DEA-BC-46 performs the remediation and enables `--strict`. Schema/ECF validation reused unchanged; no existing gate weakened.

### CR-DEA-BC-44: Canonical Capability README and Documentation Template

Tranche step 4 (CR-42 backlog R-3). Establishes the entity-README documentation contract: `docs/BUSINESS-CAPABILITY-README-STANDARD.md` implements the 14-section contract (CR-41 §5.1) at README layer with per-section purpose, information source, requirement class, and conformance criteria, source-of-truth responsibilities, honest-state rendering rules for gaps, prohibited content, and a 12-step review procedure that separates automatable structural/link checks from human semantic judgment; `docs/templates/BUSINESS-CAPABILITY-README-TEMPLATE.md` provides the reusable template (record-derived placeholders; explicit no-copy guidance; author checklist); `docs/BUSINESS-CAPABILITY-REFERENCE-ENTITY-ASSESSMENT-ASSET-MANAGEMENT.md` records the evidence-based assessment of the reference entity (16 findings: cross-artifact consistency conformant; identity/definition partial; ten structural omissions whose content already exists in the canonical record; purpose/realization honest-gap states awaiting R-5). All remediation is classified and bounded to the catalog-wide remediation CR; no README rewrite, schema change, or CI gate lands under this CR.

### CR-DEA-BC-43: Canonical Record Model Enrichment

Executes CR-DEA-BC-42's R-2 scope under its execution condition (findings accepted via PR #95). Approved manifest M-1..M-5: `purpose` declared recommended with an evidence-authored population policy (no bulk fabrication; backfill via the remediation CR); `realization` target formats — `processes` items now pattern-constrained to `processes:*` (the confirmed sibling scheme; the field is unpopulated so the constraint is non-breaking) with guidance on the other arrays pending upstream id schemes (U-2); a structured-`boundary` applicability note (BC-29 rich-narrative justification); new `docs/BUSINESS-CAPABILITY-RECORD-MODEL.md` giving per-property semantic definitions, requirement classes, the deliberately-absent list, and open dependencies (R-1 relationship typing, U-1 business-objects identity, U-2 remaining realization schemes); and explicit escalations. Schema diff is surgical (15+/7-); fixture demonstrates the clarified model incl. a negative `processes` case; 29/29 records still validate; no record migration; no relationship typing (reserved to R-1).

### CR-DEA-BC-42: Canonical Record Model Gap Analysis

Tranche step 2. `docs/BUSINESS-CAPABILITY-RECORD-MODEL-GAP-ANALYSIS.md` maps every BC-DOC requirement (CR-41) to the live schema and all 29 canonical records with direct-inspection evidence (population stats, boundary-form census, registry relationships block). Findings: the model is materially sufficient — 12/12 aspects covered; five grounding field candidates (scope.*, governance, documentation_profile, value_contribution, beneficiaries) rejected as duplicate sources of truth; genuine gaps are population (purpose, realization: schema-declared, 0/29 populated), guidance (structured-boundary applicability; realization target formats; `processes:*` scheme confirmed), relationship typing (the entity-system registry already declares related_capabilities as the ES-003 carrier with types depends-on/realizes/specializes that the bare-list record form and schema pattern cannot express -> routed to a dedicated Relationship Semantics CR, R-1), and the README interface layer (stub READMEs; no record-vs-README drift check -> BC-44, R-4, R-5). Ordered follow-on backlog R-1..R-6 with dependencies; upstream escalations U-1/U-2. Analysis only: no schema, record, identity, ECF, or CI changes.

### CR-DEA-BC-41: Business Capability Documentation Standard

Foundation CR of the enrichment tranche (grounding assessment preserved in the programme workspace). Establishes `docs/BUSINESS-CAPABILITY-DOCUMENTATION-STANDARD.md`: the normative documentation contract for canonical capability entities — twelve documentation aspects, requirement applicability classes (universally/conditionally mandatory, recommended, optional, prohibited), a 14-section entity documentation contract with five explicit content states, artifact responsibilities (canonical record authoritative; README the human interface; no duplicate sources of truth), cross-artifact consistency rules, and a five-dimension documentation conformance model (structural completeness, semantic completeness, referential integrity, cross-artifact consistency, governance traceability) with local requirement identifiers BC-DOC-001..012. Foundation only: no schema, entity, relationship, README-rewrite, or CI changes; subsequent tranche CRs implement the standard (entity model enrichment, relationship semantics, README template + Asset Management reference entity, documentation conformance gate, catalog remediation, discovery views).

### CR-DEA-BC-40: Entity-Schema Reconciliation for the Post-mv1 Admission Record Shape

Reconciles `schemas/entity.schema.json` with the record shapes the landed CRs introduced: structured `boundary` (`against_capabilities[]` + `loop_role`, CR-DEA-BC-29 rich-narrative form, as `oneOf` with the legacy plain string), `provenance.admission_cr` / `evidence_seed_cr` / `migration`, the `evidence-seeded` and `admitted` ladder stages (post-mv1 admission flow, CR-DEA-BC-23), and the root `loop_closure_narrative` (BC-SR-A001 §16). This un-reds the `validate-entries` workflow, failing on `main` since 2026-10-15 with 5 violations — all in the Enterprise Performance Management record, the only affected entry of 29. No entity records change: the schema moves to meet the governed content. All 29 entries and the schema fixture validate (verified by replicating the workflow's inline Draft7 validator locally).

### CR-DEA-BC-39: Index, Numbering, and Doc-Truth Restoration (+ Recurrence Gates)

Restores the CR series' records to truth and adds gates so the drift cannot silently recur. Numbering: the release-history reset CR is renumbered to its CHANGELOG/PR identity CR-DEA-BC-36 (file renamed; heading + self-references amended; renumbering note appended; recorded in the index Numbering section per the BC-01A precedent), and the org-wide id confirmation CR to CR-DEA-BC-35A (collision with the entity-system slice). Index: 16 backfilled rows (BC-20..33, BC-34, BC-35A, BC-36); BC-20 is recorded as a documented gap (no standalone CR file landed; the rename shipped in PR #76); the BC-05 malformed row repaired; legacy rows linkified. Status truth: backfill across 12 CR files with landing-PR evidence — `open_change_requests` steps 12 -> 0. Docs: 23 broken relative hrefs fixed (CHANGELOG, README, CR-DEA-BC-17/18, docs/REVIEWS.md, docs/publication-pipeline.md, catalog-research/VISUALS-v0.1.md); README repository-structure section rewritten for the populated catalog and its header typo fixed; GOVERNANCE §1/§2.4 posture updated; `dependencies.yaml` withdrawn-tag pin dropped; `docs/governance/cardinal-rules.md` processes-repo glob corrected to `capabilities-*.yaml`. New blocking gates wired into `validate-entries.yml`: `scripts/check_doc_links.py` (DL-001) and `scripts/check_cr_index.py` (CR-001..005), each with self-test fixtures and pytest modules (66 tests total).

### CR-DEA-BC-38: CI Test Wiring + Gate Honesty: CI Test Wiring + Gate Honesty

`count_open_change_requests` in `scripts/regenerate_catalog.py` now parses both metadata shapes (bold-line and table-row) and closes on the status vocabulary this repo actually uses (`Merged/Landed/Applied/Accepted/Rejected/Superseded/Withdrawn`); previously only `Merged` counted closed, so every CR counted open (`open_change_requests: 40`). The duplicated condition at the old line 518 is gone. `open_change_requests` steps 41 -> 12 at this landing. The full test suite (`python -m pytest tests/ -q`) now runs as a named CI step in `catalog-conformance.yml` (pytest was installed but never run; `tests/test_check_entity_system.py` ran nowhere). The entity-system gate's record walk now excludes the per-entity state directories (`research/`, `candidates/`, `retired/`) per CR-CATALOG-STRUCT-01 §5 — parity with `validate-entries.yml` — and `validate-entity-system.yml` drops `continue-on-error: true`, so the strict gate blocks; divergence from the `dea-catalog-processes` original is recorded in the script header for future propagators. New regression test for the state-dir exclusion (54 tests total).

### CR-DEA-BC-37: Main-Red Remediation (Authorship Backfill + CATALOG Freshness + CST Pinning)

Returns `main` to green after PRs #88/#89 merged with red gates. Three AUT-001 authorship corrections, recorded per GOVERNANCE §2.2 (`**Owner**`/`author` values `Coder (for eaojnr)` -> `Emmanuel A. Otchere` in the release-history CR, the org-wide id confirmation CR, and `catalog-research/recon/INV-BC-35-v0.1.yaml`); the fields regressed after the CR-DEA-BC-34 retro-sweep. `CATALOG.yaml` regenerated (committed `open_change_requests: 39` lagged the computed 40; blocking freshness check). The `dea-metaframework` checkout in `catalog-conformance.yml` pinned to release tag `v2.6.0`, satisfying CST-013/CST-014 (reproducible toolchain). No entity, id, schema, or gate-logic changes.

### CR-DEA-BC-36: Release-History Reset (Path B) + Release-Discipline Extensions

Withdraws the nine v1-alpha.x tag set (v1-alpha.0 .. v1-alpha.8) as pre-mature, plus the three pre-tag abandoned sections (STRUCT-03a, STRUCT-03b, v1-alpha.0-pipeline-live). Cross-repo dependency sweep: 0 hits across the 8 sibling repos. Extension set A+B+D+F adopted: pre-release CI verification contract, prior-cut history table (empty post-reset), GPG-signing procedure, doc split to docs/release-cut-procedure.md. Recovery appendix captured in change-requests/CR-DEA-BC-36-release-history-reset-and-discipline.md section 2; fossilised record at docs/release-history-archive.md. No entity records, ids, or gate counts change. PR #88.



### CR-DEA-BC-35: Entity System Stage 5-6 (BC Slice)

BC slice of the General Entity System institutionalisation (cross-repo cascade T7 of the umbrella programme). New `reconciliation/entity-system-registry.yaml` (BC-specific: 1 profile `BusinessCapability` with required fields `id, type, name, definition, version, metamodel_pin, lifecycle_status`; BC id pattern `^capabilities:capability-[a-z0-9-]+-[a-z2-9]{6}$`; BC lifecycle ladder states `candidate -> observed -> corroborated -> normalized -> ecf-mapped -> reviewed -> canonical -> active -> retired`; per-type gate delegation to `scripts/check_business_capability.py`). New `scripts/check_entity_system.py` (5-rule umbrella gate; copied verbatim from `dea-catalog-processes`). New `scripts/check_business_capability.py` (per-type gate stub; ES-005 existence check only; full per-type validation lives in the conformance rollup). New `tests/test_check_entity_system.py` (32 tests; all pass; copied verbatim). New `.github/workflows/validate-entity-system.yml` (runs gate under `--strict` on every PR). Live posture: 32/32 admitted `BusinessCapability` records pass ES-001..ES-005; 3 pre-admission candidate records (`capabilities:candidate-relmgmt-nu73v9`, `capabilities:candidate-epm-5fxren`, `capabilities:candidate-orgdesign-a7s8bf`) carry advisory ES-001 + ES-002 findings (documented as class-level disposition). No entity, schema, or id changes. D-004 clean. 118a/118b/118c authorship gates remain CONFORMANT.

> Correction (2026-10-27, CR-DEA-BC-38): the workflow as originally landed carried `continue-on-error: true` on the strict step, so the gate was advisory in effect despite the claim above. CR-DEA-BC-38 resolves the three candidate-record findings by excluding state directories from the walk and removes `continue-on-error`; the claim is now true.
 1414f50 (feat: CR-DEA-BC-35 entity-system BC slice)

### CR-DEA-BC-34: Authorship Cardinal Rule (R1, R2) - Org-Wide Propagation Slice

User directive 2026-10-13: "no `Coder` / `Agent` / agent or tool names in any
authorship field of any published artifact". The CR-BP-118 cardinal rules (R1
and R2) are propagated to this repo. New blocking gate
`scripts/check_authorship.py` (CR-BP-118 / AUT-001..003), data-driven from
`reconciliation/authorship-fields.yaml` (allowlist
`{Emmanuel A. Otchere, TechNeHub Labs}`; denylist
`{Coder, Agent, Hermes, Claude, GPT, Cline, OpenAI, MiniMax, MiniMax-M3}`).
A retroactive sweep rewrites every authorship-metadata hit in the repo:
73 files, ~93 textual replacements. 0 entity content changes; 0 id changes;
0 cross-reference changes. The gate's `prefix_match: true` opt-in is new for
this repo: actor / reviewer values are routinely followed by rich context
(e.g. `actor: "Emmanuel A. Otchere, BC-13 B.1 Track A candidate seeded"`),
and exact-match AUT-003 would false-positive on the trailing context. CI
wiring: new workflow `.github/workflows/validate-authorship.yml` runs the
gate in `--strict` mode on every push and PR. 21/21 `test_check_authorship`
pass on this repo's tree. Carrier:
`change-requests/CR-DEA-BC-34-authorship-cardinal-rule.md`.


## Unreleased (historical)

DEA-BC-20). Renames two entries that fail the noun-as-ability rule (TAXONOMY section 1 rule 7) under the post-mv1 id system.

- **`dea:capability-strategy` -> `dea:capability-strategy-formulation`.** Renamed (N-016). New id `capabilities:capability-strategy-formulation-sf7q2x`. Version 1.1.1 -> **2.0.0** (Major per VERSIONING section 1.1: name change is a breaking identity change for callers; `aliases: [Strategy]` preserves the colloquial reference). The new name reads as an ability rather than as a noun-of-discourse; parallels Strategic Planning (kept; passes noun-as-ability with the Planning suffix). Related entries updated: Organizational Design, Enterprise Governance, Strategic Planning, Technology Enablement (related_capabilities + boundary prose).
- **`dea:capability-operations` -> `dea:capability-operations-management`.** Renamed (N-018). New id `capabilities:capability-operations-management-pm3w8k`. Version 1.0.1 -> **2.0.0** (Major). `business_object: Operation` (singular) -> `business_object: Operations` (plural) per DP-D (top-level concept retained; semantic breakdown of Production and Service Delivery added to the definition prose). `aliases: [Operations, Production Management, Service Delivery Management]` added for discoverability. The naming change parallels Customer Management, Asset Management, Risk Management. Related entries updated: Technology Enablement, Offering Management (related_capabilities + boundary prose).
- **Enterprise Governance retention (N-019).** `verdict: review-retained`. Version 1.0.1 -> **1.0.2** (Patch; VERSIONING section 1.2 minor = advisory-clearance bump). Rationale: `governance` reads as an ability verb; the entry's `business_object` `Decision` is the *subject of governing* not the *ability-object noun*.
- **Sourcing and Procurement `business_object` clarification (N-020).** `business_object: Purchase Order` -> `business_object: Acquisition Cycle` (Purchase Order is a process artifact, not the ability-object noun; Acquisition Cycle names the sustained activity). Version 1.2.0 -> **1.3.0** (Minor). The capability name itself is unchanged; it already passes noun-as-ability as a gerund pair.
- **Linter hardening.** `scripts/check_naming.py` gains H8 (noun-as-ability; structural hard check with suffix-pattern library + single-gerund + gerund-pair regex) and a review-retained exemption registry that reads `catalog-research/normalization.yaml` for `verdict: review-retained` decisions (resolved by `affected_entry` under the post-mv1 id system). Default exit code unchanged (0 on PASS; 1 on H1-H8 violations). The lint was previously advisory on the noun-as-ability axis (BC-09 section 7); it is now a hard gate, with the only legal override being a registered N-NNN review-retained decision. CI calls `check_naming.py` without `--strict`; A1 (object-anchoring heuristic) remains advisory as it is semantic-review territory per TAXONOMY section 1A.3.
- **TAXONOMY rule 7 codified** at section 1 (noun-as-ability); section 1A.3 machine-enforcement scope updated to include rule 7.
- **reconciliation/migration-id-map.yaml extended**: version 1 -> 2; 3 new id_map entries (`dea:capability-strategy-formulation`, `dea:capability-operations-management`, `dea:capability-insight-management` for BC-22 follow-on); 3 new known_residuals for the pre-rename slugs (`dea:capability-strategy`, `dea:capability-operations`, `dea:capability-analytics-and-intelligence`).

### Affected entries (BC-20)

- **Renamed (Major):** Strategy 1.1.1 -> Strategy Formulation 2.0.0; Operations 1.0.1 -> Operations Management 2.0.0.
- **Bumped (Patch/Minor; no name change):** Enterprise Governance 1.0.1 -> 1.0.2; Sourcing and Procurement 1.2.0 -> 1.3.0.
- **CATALOG.yaml** regenerated to reflect id/path/version/last_modified for the four affected entries.
- **Catalog count** unchanged at 28 first-order canonical capabilities.
- **Normalization register** version 0.2 -> 0.3; decisions N-015 verdict formalized, N-016, N-018, N-019, N-020 appended; N-017 deferred to CR-DEA-BC-21 recon.

**Research-CR** (CR-DEA-BC-21). Closes the DP-E deferred item from CR-DEA-BC-20: the recon procedure for Analytics and Intelligence (CAND-018) ran five steps (three-class source sweep, distinctness sweep, semantic-center-of-gravity test, ECF placement audit, user vocabulary test) and evaluated four candidate vectors. Recommendation: V-A Insight Management (PRIMARY).

- **V-A Insight Management chosen.** Three source classes converge on `insight` as the noun-of-product: BABOK v3 (knowledge/insights/recommendations), BIZBOK v14 (insight lifecycle practice area), DMBOK 2nd ed. (insights from data) plus OMG DMN (decision insight) and APQC PCF 7.4 (process 7.7.8.2 "Develop insights into workforce analytics outcomes"). Note: APQC PCF 7.4 has no process named "Business Intelligence" -- the PCF has moved past that label. Forrester analyst vocabulary has shifted from "BI Platforms" to "Enterprise Insight Platforms".
- **V-B Intelligence Management deprecated.** "Intelligence" as head noun collapses to "Analytics" under DMBOK 2nd ed. and Forrester; APQC PCF 7.4 reserves "intelligence" for market-research contexts. One source class only.
- **V-C Decision Intelligence Management deprecated.** Gartner Decision Intelligence is a vendor-class market category, not an enterprise-generic ability. APQC PCF 7.4 does not use the DI arity.
- **V-D Analytics and Intelligence reviewed-retained deprecated.** H8 hard fail; the only legal override is a verdict review-retained decision. V-A supersedes with a clean rename.
- **User ratified V-A on 2026-09-30** (Discord message id `1554690132228051015`; "V-A insight management is adopted"). Promotes ADR-ES-021 status from `proposed` to `ratified (2026-09-30)`.
- **Recon artifacts**: `catalog-research/recon/INV-AI-v0.1.yaml` (5-step procedure; 4 vectors), `catalog-research/recon/ADR-ES-021.yaml` (recommendation ADR; status ratified 2026-09-30).
- **Normalization register** version 0.3 -> 0.4; N-022 appended (verdict `review-retained-pending-ADR`; closes to `rename-applied` on user ratification of V-A; recommendation V-A Insight Management).
- **Evidence register** version 0.7.0 -> 0.8.0; SRC-023 (APQC PCF 7.4; cross-industry-process class), SRC-024 (Forrester Wave Enterprise Insight Platforms; BIZBOK v14; business-architecture class), SRC-025 (DMBOK 2nd ed.; OMG DMN; IIBA BABOK v3; standards-body class) added; G11 (BC-21 recon closure) appended.
- **Candidates register** version 0.5.0 -> 0.5.1; `cand_018_vectors` extension (V-A/B/C/D) appended.

**Major** (CR-DEA-BC-22). Applies the BC-21 recon V-A rename on 2026-09-30. Closes the BC-09 named-advisories list (down from 5 to 4 review-retained entries; the Analytics and Intelligence advisory is the one that goes away).

- **`dea:capability-analytics-and-intelligence` -> `dea:capability-insight-management`.** Renamed (N-022; verdict closes `review-retained-pending-ADR` -> `rename-applied`). New id `capabilities:capability-insight-management-ms4n9d`. Version 1.0.0 -> **2.0.0** (Major; semver-incompatible name change). `aliases: [Analytics and Intelligence, Data and Analytics, Insight, Intelligence, Business Intelligence]` retained for provenance and discoverability. `business_object: Insight` retained (it was already `Insight` in the prior entry; the rename aligns the name to the object). The new name reads as an ability (Management gerund); the noun-of-product `Insight` is the cross-domain pattern observed in BABOK v3 (knowledge/insights/recommendations), BIZBOK v14 (insight lifecycle), DMBOK 2nd ed. (insights from data), OMG DMN (decision insight), and APQC PCF 7.4 (process 7.7.8.2 "Develop insights into workforce analytics outcomes"). Related entries updated: Information Management (boundary prose), Technology Enablement (related_capabilities + boundary prose). CR-DEA-BC-21 recon procedure and recommendation ADR are recorded; ADR-ES-021 status `ratified (2026-09-30)`.

### Affected entries (BC-22)

- **Renamed (Major):** Analytics and Intelligence 1.0.0 -> Insight Management 2.0.0 (id, name, aliases appended).
- **CATALOG.yaml** regenerated for `dea:capability-insight-management` block (id, name, path, version 2.0.0, last_modified 2026-09-30). The research sub-folder (containing `boundary-decision-cand-018.yaml`, `BOUNDARY-DECISION-CAND-018.md`, `README.md`) is moved with the parent directory and is listed in the catalog research refs against the new id.
- **Catalog count** unchanged at 28 first-order canonical capabilities (rename, not admission).
- **Normalization register** version 0.4 -> 0.5; N-022 verdict `review-retained-pending-ADR` -> `rename-applied`; `affected_entry` updated to `capabilities:capability-insight-management-ms4n9d`; `prior_affected_entry` recorded for provenance.
- **ADR-ES-021** status `proposed` -> `ratified (2026-09-30)`; user ratification timestamp recorded.
- **Capability map** regenerated (28 entities, 31 cells; cell `enablement-operations x operate` now shows Insight Management).

**Major** (CR-DEA-BC-23). Admits Enterprise Performance Management (CAND-037) as the 29th first-order canonical capability.

- **`dea:candidate-epm-5fxren` -> `capabilities:capability-enterprise-performance-management-5fxren`.** Admitted (N-023 verdict admitted; TER-EPM-001 evidence-pending -> admitted). New id under the post-mv1 id system. Version 1.0.0 (admission is the first release). metamodel_pin 1.0.0 (org-wide pin). The capability was carried at E3 from BC-19 (Track B research-CR; SRC-020 Kaplan & Norton Balanced Scorecard; SRC-021 OKR framework; SRC-022 OMG Business Performance Management via OCEB 2 -- three-source convergence). Enterprise-generality demonstrated across B2B, B2C, G2C archetypes; foundation-grade under BC-SR-A001 §17.
- **Cell populated**: `strategy-direction x operate` (primary); `strategy-direction x improve` + `finance-accounting x operate` (secondaries). ECF placement per CR-DEA-BC-13 §D.2 + CR-DEA-BC-19 (BC-23 carries the placement forward unchanged).
- **Direction loop closure (BC-SR-A001 §16)**: Strategy Formulation -> Strategic Planning -> Performance Management (EPM) -> Insight Management -> Adaptation. EPM and Insight Management are the governance/measurement and insight halves respectively; together they complete the loop that Strategy Formulation opens. Loop-closure narrative recorded on the entity's `boundary.loop_role` field.
- **H8 noun-as-ability**: Management gerund passes cleanly. H3 (rule 4 outcome-free) was firing on the word "Performance"; N-024 records the review-retained verdict (the marker is the noun-of-product of a recognized governance ability, parallel to Risk Management's Risk; the linter's OUTCOME_MARKERS regex is the known false-positive source and the BC-25 follow-on linter patch is the right fix). The linter's H3 outcome-marker path was extended in this commit to read the review-retained exemption registry (N-024), bringing the linter into parity with H8.
- **Sourcing and Procurement business_object Acquisition Cycle** (BC-20 N-020) and **Sourcing and Procurement** (BC-20) are unaffected.
- **Siblings updated**: Strategy Formulation, Strategic Planning, Insight Management, Financial Resource Management, Financial Stewardship, Organizational Design (related_capabilities + boundary prose). view-telecom-mcsp.yaml inherited[] updated; VIEW-TELECOM-MCSP.md coverage section updated.
- **reconciliation/migration-id-map.yaml** extended (v2 -> v3): 3 new id_map entries (`dea:candidate-epm-5fxren` -> canonical, `dea:capability-enterprise-performance-management` -> canonical, `dea:capability-epm` -> canonical). 1 new known_residual for the pre-admission candidate id.
- **CATALOG.yaml regenerated**: 32 entities (29 canonical + 3 candidates). Capability map regenerated.
- **Distinctness sweep** v0.6.0: Track B (EPM) admitted; 4 -> 8 peers; sweep-completed-as-admitted.
- **Evidence register** v0.9.0: TER-EPM-001 admitted; CAND-037 E3 confirmed; loop_closure_status closed; status field updated.
- **Candidates** v0.5.2: CAND-037 evidence_strength E1 -> E3; canonical true; admitted 2026-10-12; admitted_cr CR-DEA-BC-23.
- **Normalization** v0.7.0: N-023 (admission verdict); N-024 (review-retained verdict for H3 outcome-marker false positive on the word "Performance" in the canonical name). 22 decisions total.

### Affected entries (BC-23)

- **Admitted (Major; first release)**: Enterprise Performance Management 1.0.0 at `capabilities:capability-enterprise-performance-management-5fxren`.
- **Sibling cross-references updated**: 6 entries (Strategy Formulation, Strategic Planning, Insight Management, Financial Resource Management, Financial Stewardship, Organizational Design).
- **Catalog count**: 28 -> 29 first-order canonical capabilities.
- **All 7 structural gates PASS post-commit**: check_naming (29 entries, 4 advisories -- unchanged); check_versions (29); check_ecf_conformance (29 + MCSP view); check_view_refs (clean); check_visual_domain_labels (9 visuals); check_catalog_index (32 entities); check_id_system (IDM-001..007 CONFORMANT).

**Major** (CR-DEA-BC-mv1). Org-wide id system migration (Wave 2): all 31 records (28 canonical capabilities + 3 candidates) move from the legacy `dea:*` family to `capabilities:capability-<slug>-<hash>` / `capabilities:candidate-<slug>-<hash>`; entity dirs move to `entities/v1-alpha/<slug>-<hash>/` (flat layout); every structured cross-reference rewritten; README.md per entity dir (IDM-007); new blocking gate `scripts/check_id_system.py` (IDM-001..007 + IDM-008 PR-scoped) wired into catalog-conformance CI; vendored STRUCT tools and catalog-index schema ported to the dual-family id system (upstream: dea-metaframework PR #34); `ecf_rationale` maxLength 1000 -> 1280 in the entity schema (namespaced ids are longer); 36 historical artifacts bannered with the CR-DEA-BC-mv1 layout note (content verbatim; see `reconciliation/cross-check-mv1.md`); migration id map at `reconciliation/migration-id-map.yaml` with 7 documented known residuals.


**Housekeeping** (no version bump; pre-release cleanup). Removes en/em dashes from every GitHub-visible artifact in the repo (32 files; 213 em-dashes + 24 en-dashes removed from Markdown; 23 em-dashes from YAML prose). The punctuation policy now lives in memory; the artifact layer reflects it without stating it. Change-requested under user instruction 2026-09-11.


## [v2.5.0-migration] - 2026-09-08

CR-BC-ECF-03 implementation: ECF Domain enum migration to the v2.5.0 canonical Domain set (carried by `technehub-labs/dea-metaframework` v2.5.0; CR-ECF-008 + ADR-ECF-003). One of seven Domains renamed: Domain 6 `OperationsAndEnablement` → `EnablementAndOperations` (kebab-case `operations-enablement` → `enablement-operations`; lowerCamelCase `operationsEnablement` → `enablementAndOperations`), driven by the Domain/Stage Orthogonality Stress Test. 44 files re-keyed (1 schema, 3 scripts, 26 entity YAMLs, 7 catalog-research files, 3 CR records). Also fixes the Domain 6 display label in `scripts/lib/grid.js` (the Domain-3 fix from CR-CATALOG-STRUCT-09 left Domain-6 stale). No content redistribution required (CR-ECF-008 §3.5).

**Files touched**: 44 files + 1 new CR carrier. See `change-requests/CR-BC-ECF-03.md` for the full mapping table and validation evidence.

**Unchanged**: Domain number (6), matrix position, semantic anchor (`Execution`), seven-Domain partition, seven lifecycle Stages, Stage 5 name (`Operate`), and the `ECF = Domain × Stage = 49 coordinates` construction.

## [v2.4.0-migration] - 2026-09-07

CR-CATALOG-STRUCT-09 implementation: ECF Domain enum migration to the
v2.4.0 canonical Domain set (carried by `technehub-labs/dea-metaframework`
v2.4.0; CR-ECF-007 + ADR-ECF-002). One of seven Domains renamed: Domain 3
`PeopleAndOrganization` -> `AgencyAndOrganization` (kebab-case
`people-organization` -> `agency-organization`), driven by the Substrate
Independence Stress Test. 39 files re-keyed (1 schema, 3 scripts, 26 entity
YAMLs, 7 catalog-research files, 2 CR records). Also fixes a pre-existing
bug in `scripts/lib/grid.js` where the six other Domain display labels were
stale from pre-v2.3.0. No content redistribution required (CR-ECF-007 §6.3).

## [v2.3.0-migration] - 2026-09-07

CR-CATALOG-STRUCT-08 implementation: ECF Domain enum migration to the
v2.3.0 canonical Domain set (carried by
`technehub-labs/dea-metaframework` v2.3.0; CR-ECF-006 + ADR-ECF-001).
Five of seven Domains renamed; one Domain replaced (Supply & Resources
-> Strategy & Direction). 53 files modified; no new entities admitted.

This is the **4th and final landing in the v2.3.0 wave** at the
metaframework + metamodel + catalogs tier (after metaframework,
metamodel, and the process catalog).

### Changed

- **Schema enum** (`schemas/entity.schema.json`): the `domain` enum in
  `ecfConformance` updated to the v2.3.0 set.
- **`scripts/check_ecf_conformance.py`**: `CANON_DOMAINS` set updated;
  5 of 7 values flipped; the conformance check now PASS on 26
  entries + MCSP view (verified post-migration).
- **`scripts/migrate_ecf_conformance.py`**: `DOMAIN_MAP` (kebab -> Pascal)
  and `DOMAIN_ID` (kebab -> lowerCamelCase) updated to the v2.3.0 set.
- **30 entity YAMLs** in `entities/v1-alpha/`: every
  `ecf.primary.domain`, `ecf.secondary.domain`, and
  `ecfConformance.canonicalReferences[].domain` updated to the v2.3.0
  kebab-case and PascalCase values.
- **MCSP view** (`mappings/specializations/view-telecom-mcsp.yaml` +
  `VIEW-TELECOM-MCSP.md`): updated.
- **8 catalog-research files** in `catalog-research/`:
  `preliminary-ecf-overlay.yaml`, `admission-review.yaml`,
  `admission-review-supplementary.yaml`,
  `admission-gate-closeout.yaml`, `normalization.yaml`,
  `ECF-OVERLAY-v0.1.md`, `RESEARCH-REPORT-v0.1.md`,
  `ADMISSION-REVIEW-v0.1.md`, `ADMISSION-REVIEW-SUPPLEMENTARY-v0.2.md`.
  Every reference to the v2.2.0 Domain names updated to v2.3.0.
- **1 CR file** (`change-requests/CR-DEA-BC-03.md`): narrative updated.
- **1 doc file** (`docs/FOUNDATIONS.md`): narrative updated.
- **1 lib file** (`scripts/lib/grid.js`): the grid layout labels
  re-keyed to the v2.3.0 display form.

### Not changed (out of scope for the v2.3.0 migration)

- **No new capabilities admitted.** The v2.3.0 wave is a pure rename.
- **The 6 open conflict flags (CAND-008, 010, 017, 018, 019, 028)**
  deliberately held in v0.2 remain unchanged. Their disposition
  references are now keyed to the v2.3.0 Domain names but the
  rationales and decisions are unchanged.
- **The v0.2 ECF Overlay re-derivation** (re-running the candidate
  set against the v2.3.0 Domain taxonomy) is a separate task that
  follows this PR. Parked but ready to dispatch.
- **The 4 pre-existing build-script path bugs** (regenerate_catalog.py,
  check_catalog_index.py, migrate_ecf_conformance.py all look for
  `tools/catalog-index-schema.json` but the schema lives in
  `catalog-index-schema/`) are pre-existing and not introduced by
  this PR.

### Verification

- `scripts/check_ecf_conformance.py`: **PASS** (26 entries + MCSP view
  conform).
- `scripts/check_versions.py`: **PASS** (26 entries conform to
  CR-DEA-BC-05 version discipline).
- `scripts/check_view_refs.py`: runs as expected.
