# CR-DEA-BC-70 — CAND-to-Canonical Identity Crosswalk

**Assessment baseline:** `main` at `8c8ae5eae25538c715db4b01a2774b2416ef0436` (PR #140)  
**Crosswalk revision:** 2026-12-26  
**Governing request:** CR-DEA-BC-70  
**Purpose:** Reconcile the numbered historical candidate universe, the normalization decisions, the later coverage-gap admissions and the current 40-record canonical population without rewriting research history.

## 1. Result and control

The current 40-record population can be traced to three historical admission streams:

- 28 unique canonical targets are represented by the numbered CAND universe (including the merged CAND-006 → CAND-005 lineage).
- Technology Enablement was admitted through a legacy, unnumbered candidate identifier, `dea:candidate-technology-enablement`, preserved as a migration residual and promoted before the post-migration ID system.
- Eleven additional canonical capabilities were admitted through coverage-gap candidates C-01..C-11 under CR-DEA-BC-63..66.

This accounts for all 40 canonical targets without inventing a candidate identity. C-12 (Network and Production Asset Operations) remains deferred as an industry-specialization question and is not part of the canonical population.

**Numbered CAND register:** 37 records.  
**CAND rows resolving to canonical targets:** 29 (28 direct canonical identity rows plus CAND-006 merged into CAND-005; 28 unique canonical targets).  
**Grouping parent:** 1 (CAND-004).  
**Dissolved candidate:** 1 (CAND-011).  
**Non-capability / specialization / unresolved classifications:** 6 (CAND-030..035).  
**Numbered CAND rows without a canonical target:** 8 (CAND-004, CAND-011, CAND-030..035).

This is an identity/provenance crosswalk, not a renewed semantic assessment. It does not carry forward any historical evidence grade or enterprise-generality conclusion.

## 2. Numbered candidate crosswalk

| Candidate | Historical candidate name | Current disposition | Canonical target / explanation | Authority |
|---|---|---|---|---|
| CAND-001 | Strategy | Renamed; canonical identity | `capabilities:capability-strategy-formulation-sf7q2x` — Strategy Formulation; N-016 / CR-DEA-BC-20 | N-016 `affected_entry`; migration map |
| CAND-002 | Strategic Planning | Canonical identity | `capabilities:capability-strategic-planning-k3rz7a` | Migration map and canonical inventory |
| CAND-003 | Enterprise Governance | Canonical identity | `capabilities:capability-enterprise-governance-uas48u` | N-019 `affected_entry`; canonical inventory |
| CAND-004 | Stakeholder Relationship Management | Grouping parent; not a first-order capability | No canonical target. Retained as a research grouping only; N-007, with later closure under N-030 / CR-DEA-BC-31 | Candidate status; N-007; CR-DEA-BC-31 |
| CAND-005 | Customer Management | Canonical identity; research row retired | `capabilities:capability-customer-management-f3n8wb` | Candidate provenance; N-025 / CR-DEA-BC-27 |
| CAND-006 | Citizen / Member Relationship | Merged into canonical identity | `capabilities:capability-customer-management-f3n8wb` via CAND-005; not a separate canonical capability | N-029 / CR-DEA-BC-30 |
| CAND-007 | Supplier Management | Canonical identity; research row retired | `capabilities:capability-supplier-management-d6fuj4` | Candidate provenance; N-031 / CR-DEA-BC-32 |
| CAND-008 | Partner Management | Canonical identity; research row retired | `capabilities:capability-partner-management-cp3vdb` | Candidate provenance; N-032 / CR-DEA-BC-32 |
| CAND-009 | Offering Management | Canonical identity | `capabilities:capability-offering-management-6egkc8` | Canonical inventory |
| CAND-010 | Marketing | Canonical identity | `capabilities:capability-marketing-xmc539` | N-002; canonical inventory |
| CAND-011 | Value Delivery | Dissolved as a first-order candidate | No canonical target. Rejected aggregate; Operations was re-rooted separately | N-008 |
| CAND-012 | Operations | Renamed; canonical identity | `capabilities:capability-operations-management-pm3w8k` — Operations Management; N-018 / CR-DEA-BC-20 | N-018 `affected_entry`; migration map |
| CAND-013 | Financial Stewardship | Canonical identity | `capabilities:capability-financial-stewardship-c7xtfk` | Canonical inventory |
| CAND-014 | Financial Management | Renamed; canonical identity | `capabilities:capability-financial-resource-management-cd3c7c` — Financial Resource Management; N-011 / CR-DEA-BC-09 | N-011; migration map |
| CAND-015 | People / Workforce Management | Normalized; canonical identity | `capabilities:capability-workforce-management-9e8d8s` — Workforce Management; N-001 | N-001; canonical inventory |
| CAND-016 | Workforce Planning | Canonical identity | `capabilities:capability-workforce-planning-b43rhm` | Canonical inventory |
| CAND-017 | Information Management | Canonical identity | `capabilities:capability-information-management-6vjgdh` | N-003 / N-009; canonical inventory |
| CAND-018 | Analytics and Intelligence | Renamed; canonical identity | `capabilities:capability-insight-management-ms4n9d` — Insight Management; N-022 / CR-DEA-BC-22 | N-022 `affected_entry`; CR-DEA-BC-22 |
| CAND-019 | Technology Management | Canonical identity | `capabilities:capability-technology-management-maus5n` | Candidate definition; canonical inventory |
| CAND-020 | Risk Management | Canonical identity | `capabilities:capability-risk-management-h9uxdw` | Canonical inventory |
| CAND-021 | Compliance Management | Renamed; canonical identity | `capabilities:capability-regulation-management-gya4d8` — Regulation Management; N-010 / CR-DEA-BC-09 | N-010; migration map |
| CAND-022 | Legal Management | Renamed; canonical identity | `capabilities:capability-legal-matter-management-zzbd2u` — Legal Matter Management; N-013 / CR-DEA-BC-09 | N-013; migration map |
| CAND-023 | Resilience Management | Renamed; canonical identity | `capabilities:capability-continuity-management-v3rn6u` — Continuity Management; N-014 / CR-DEA-BC-09 | N-014; migration map |
| CAND-024 | Security Management | Retained; canonical identity | `capabilities:capability-security-management-wmzc7c` | N-015; canonical inventory |
| CAND-025 | Sourcing and Procurement | Canonical identity; object clarification | `capabilities:capability-sourcing-and-procurement-esucp4`; N-020 changed the business-object anchor from Purchase Order to Acquisition Cycle | N-020 `affected_entry` |
| CAND-026 | Asset Management | Canonical identity | `capabilities:capability-asset-management-judtwr` | Canonical inventory |
| CAND-027 | Facility Management | Canonical identity | `capabilities:capability-facility-management-tx73hb` | Canonical inventory |
| CAND-028 | Change Management | Canonical identity | `capabilities:capability-change-management-hukdeq` | Canonical inventory |
| CAND-029 | Innovation Management | Renamed; canonical identity | `capabilities:capability-idea-management-86dckf` — Idea Management; N-012 / CR-DEA-BC-09 | N-012; migration map |
| CAND-030 | Finance Department | Organization classification | No Business Capability target; classified as an organization that realizes a capability | Candidate classification |
| CAND-031 | Invoice Processing | Process classification | No Business Capability target; process evidence is not a capability identity | Candidate classification |
| CAND-032 | CRM System | System classification | No Business Capability target; realization artefact, not a capability | Candidate classification |
| CAND-033 | Customer Service Team | Actor classification | No Business Capability target; actor/realizer, not a capability | Candidate classification |
| CAND-034 | Telecom Customer Management | Specialization | No first-order canonical target; industry specialization, retained outside the first-order set | Candidate classification; specialization decision |
| CAND-035 | Common Good Production | Unresolved research classification | No canonical target; the research record itself says further investigation is needed | Candidate classification |
| CAND-036 | Organizational Design | Admitted; canonical identity | `capabilities:capability-organizational-design-vanefq` — CR-DEA-BC-14 | CR-DEA-BC-14; CR-DEA-BC-68 |
| CAND-037 | Enterprise Performance Management | Admitted; canonical identity | `capabilities:capability-enterprise-performance-management-5fxren` — CR-DEA-BC-23 | N-023; CR-DEA-BC-23; CR-DEA-BC-68 |

### 2.1 Legacy candidate outside the numbered CAND register

| Historical identifier | Disposition | Canonical target | Authority |
|---|---|---|---|
| `dea:candidate-technology-enablement` | Promoted to canonical before the post-migration ID system; the candidate identifier was not a live numbered CAND record at migration | `capabilities:capability-technology-enablement-y6nkws` | `reconciliation/migration-id-map.yaml` `known_residuals`; CR-DEA-BC-14 admission context |

## 3. Coverage-gap admission crosswalk

C-01..C-11 are a separate, later candidate sequence established by CR-DEA-BC-62. They are not numbered CAND records and must not be conflated with CAND-001..037.

| Coverage candidate | Canonical capability | Canonical ID | Admission authority |
|---|---|---|---|
| C-01 | Billing and Revenue Management | `capabilities:capability-billing-and-revenue-management-k7mwq2` | CR-DEA-BC-63 |
| C-02 | Subscription and Service Management | `capabilities:capability-subscription-and-service-management-p3n8rt` | CR-DEA-BC-63 |
| C-03 | Order Management | `capabilities:capability-order-management-t6wm3h` | CR-DEA-BC-64 |
| C-04 | Talent Management | `capabilities:capability-talent-management-v2qw9c` | CR-DEA-BC-63 |
| C-05 | Learning and Development | `capabilities:capability-learning-and-development-b8qw5n` | CR-DEA-BC-64 |
| C-06 | Portfolio and Investment Management | `capabilities:capability-portfolio-and-investment-management-m4kw72` | CR-DEA-BC-64 |
| C-07 | Product Development | `capabilities:capability-product-development-q9nv34` | CR-DEA-BC-65 |
| C-08 | Policy Management | `capabilities:capability-policy-management-w5qb87` | CR-DEA-BC-65 |
| C-09 | Privacy and Consent Management | `capabilities:capability-privacy-and-consent-management-h3mw69` | CR-DEA-BC-65 |
| C-10 | Audit and Assurance Management | `capabilities:capability-audit-and-assurance-management-n7qv25` | CR-DEA-BC-66 |
| C-11 | Incident and Problem Management | `capabilities:capability-incident-and-problem-management-c2wk96` | CR-DEA-BC-66 |
| C-12 | Network and Production Asset Operations | Deferred industry-specialization question; no canonical target | CR-DEA-BC-62; CR-DEA-BC-66 |

## 4. Normalization decision crosswalk

The normalization register contains 29 decisions (N-001..N-032, with numbering gaps). The decision IDs and their declared `affected_entry` values are preserved. Candidate references inside a decision are not silently repaired when they conflict with the numbered candidate register.

| Decision | Candidate / subject | Crosswalk result |
|---|---|---|
| N-001 | CAND-015 | Workforce Management |
| N-002 | CAND-005, CAND-009, CAND-010 | Customer Management; Offering Management; Marketing |
| N-003, N-009 | CAND-017, CAND-018 | Information Management; Insight Management; parent-child retained |
| N-004 | CAND-007, CAND-025 | Supplier Management; Sourcing and Procurement; distinct |
| N-005 | CAND-005 | Customer Management; synonym/overlap decision |
| N-006 | CAND-019 | Technology Management |
| N-007, N-027, N-030 | CAND-004..008 family | Stakeholder Relationship Management remains grouping-only; CAND-005/006/007/008 dispositions preserved. N-027 and N-030 cite N-018 for the grouping-parent decision, but the actual grouping decision is N-007; reference discrepancy retained below. |
| N-008 | CAND-011, CAND-012 | Value Delivery dissolved; Operations maps to Operations Management |
| N-010..N-015 | CAND-021, CAND-014, CAND-029, CAND-022, CAND-023, CAND-024 | Regulation Management; Financial Resource Management; Idea Management; Legal Matter Management; Continuity Management; Security Management |
| N-016 | Question names Strategy; `affected_entry` is Strategy Formulation | Canonical target is Strategy Formulation; the declared candidate pointer CAND-027 conflicts with candidates.yaml (CAND-027 is Facility Management). |
| N-018 | Question names Operations; `affected_entry` is Operations Management | Canonical target is Operations Management; the declared candidate pointer CAND-022 conflicts with candidates.yaml (CAND-022 is Legal Management). |
| N-019 | Question names Enterprise Governance; `affected_entry` is Enterprise Governance | Canonical target is Enterprise Governance; the declared candidate pointer CAND-007 conflicts with candidates.yaml (CAND-007 is Supplier Management). |
| N-020 | CAND-025 | Sourcing and Procurement; Acquisition Cycle object clarification |
| N-022 | CAND-018 | Insight Management |
| N-023 | CAND-037 | Enterprise Performance Management admitted |
| N-025 | CAND-005 | Customer Management; stale research row retired |
| N-026, N-029 | CAND-006, CAND-005 | Citizen / Member Relationship merged into Customer Management |
| N-028 | Enterprise Architecture Management; no CAND reference | Retired from the P3 list as a model construct, not a Business Capability |
| N-031 | CAND-007 | Supplier Management; stale research row retired |
| N-032 | CAND-008 | Partner Management; stale research row retired |

### 4.1 Normalization-reference integrity exceptions

Three decision records contain a candidate pointer that does not agree with the numbered candidate register:

| Decision | Candidate pointer in normalization | Candidate register identity | Decision text / `affected_entry` |
|---|---|---|---|
| N-016 | CAND-027 | Facility Management | Strategy → Strategy Formulation; `affected_entry` is `capabilities:capability-strategy-formulation-sf7q2x` |
| N-018 | CAND-022 | Legal Management | Operations → Operations Management; `affected_entry` is `capabilities:capability-operations-management-pm3w8k` |
| N-019 | CAND-007 | Supplier Management | Enterprise Governance retained; `affected_entry` is `capabilities:capability-enterprise-governance-uas48u` |

Two later decisions (N-027 and N-030) cite N-018 as the source for CAND-004's grouping-parent status, but CAND-004's grouping-parent decision is N-007. N-018 is the Operations rename decision. This is a separate decision-to-decision reference discrepancy.

The reference defects were corrected under CR-DEA-BC-72. N-016 now points to CAND-001 (Strategy), N-018 to CAND-012 (Operations), and N-019 to CAND-003 (Enterprise Governance). N-027 and N-030 now cite N-007 for CAND-004's grouping-parent decision. The corrected current research registers preserve the original decision outcomes and decision count. The historical CR-DEA-BC-31 and INV-BC-31-v0.1 artefacts remain immutable; erratum `INV-BC-72-v0.1.yaml` records their erroneous N-018 references and the authoritative correction.

## 5. Generality-matrix count discrepancy — reconciled historically

The matrix history explains the stale summary:

- At commit `3ea861f7328fbad552ddab518af1262d61042784` (CR-DEA-BC-18 / v0.3), the matrix contained 30 rows: CAND-001..029 plus CAND-036. Its summary recorded 29 demonstrated and 1 sector-bound, with the note “29 of 30 rows demonstrated”.
- At commit `beba0faf0feaef72fc02f3cf5618e68e1a3169f1` (CR-DEA-BC-19 / v0.4), CAND-037 was added as the 31st row. The summary block was not refreshed.
- The current v0.4 file therefore has 31 distinct rows, with row-level values of 30 `demonstrated` and 1 `sector-bound`. CAND-006 is the sector-bound row. CAND-004 and CAND-011 remain included in the row set even though their candidate dispositions put them off the first-order admission track.

The “29 of 30” statement is the v0.3 summary carried forward unchanged after the v0.4 addition. It is a stale aggregate, not evidence that a row is missing from the current matrix. This reconciliation records the historical count; it does not update the source matrix or renew any generality claim.

## 6. Applicability and limitations

1. Identity mappings are based on explicit canonical IDs, `affected_entry` values, admission CRs and the migration map, not name similarity alone.
2. Renamed candidates map to the current canonical identity; historical names and IDs remain preserved as provenance.
3. CAND-006 is a merge lineage to Customer Management, not a second canonical target.
4. CAND-004 and CAND-011 have no canonical targets; their historical matrix rows do not create canonical entities.
5. CAND-030..035 are not first-order Business Capability identities.
6. The legacy Technology Enablement candidate and C-01..C-11 are separate identity streams; neither is a numbered CAND row.
7. The matrix row values and source register membership are historical research claims. No evidence grade is renewed and no current 40-record generality result is assigned.
8. The four normalization-reference anomalies in §4.1 remain unresolved for correction. Their presence does not invalidate the canonical IDs explicitly established by admission CRs and the migration map.

## 7. Work-package status

**WP-01 identity coverage:** the 37 numbered CAND records, the legacy Technology Enablement identifier, and C-01..C-12 have been crosswalked to explicit canonical targets or non-canonical dispositions. The historical matrix count has been reconciled against its v0.3/v0.4 history.

**WP-01 normalization-register integrity:** corrected under CR-DEA-BC-72. The three candidate pointers and two grouping-decision references now resolve to their authoritative candidate/decision identities. Historical CR-DEA-BC-31 and INV-BC-31-v0.1 are preserved; their erroneous references are documented by the CR-72 erratum.

**No semantic disposition:** this crosswalk does not assign any of the 40 current capabilities a CR-70 final semantic disposition.
