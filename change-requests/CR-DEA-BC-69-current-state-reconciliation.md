# CR-DEA-BC-69: Current-State Reconciliation

| Field | Value |
|---|---|
| **CR** | CR-DEA-BC-69 |
| **Title** | Current-state reconciliation |
| **Status** | Landed (this PR) |
| **Series** | CR-DEA-BC |
| **Change layer** | Catalog documentation, governance accounting, and generated index truth |
| **Target repository** | `technehub-labs/dea-catalog-business-capabilities` |
| **Target branch** | main |
| **Dependencies** | CR-DEA-BC-13 (ECF primary-coordinate rule); CR-DEA-BC-36 (release-history reset); CR-DEA-BC-52 (readiness standard); CR-DEA-BC-61 (canonical index truth); CR-DEA-BC-67 (admission-linkage gate); CR-DEA-BC-68 (candidate-register closure) |
| **Decision authority** | Catalog governance (repository owner) |
| **Date** | 2026-11-30 |
| **Trigger** | Reconcile current documentation and generated catalog metadata against live repository state after the 40-capability admission programme and CR-DEA-BC-68 closure. |

## 1. Objective

Establish one evidence-backed statement of the present catalog state across canonical inventory, ECF placement guidance, contribution and admission governance, CR lifecycle accounting, and version/release posture.

This is a documentation and governance reconciliation. It admits, removes, renames, or semantically edits no capability record, and it declares no release or release-readiness decision.

## 2. Baseline evidence at main HEAD

Evaluated main revision: `9d5e0f296680a348bd17af7fc3c632f4d9b37b56` (2026-11-30).

- The canonical inventory contains **40** files matching `entities/v1-alpha/*/capabilities-*.yaml`; each record has type `BusinessCapability`.
- All 40 canonical IDs in those records match the 40 canonical IDs in `CATALOG.yaml`; CATALOG reports 43 total indexed entities: 40 canonical, 3 preserved candidate-state investigations, 0 retired.
- The three preserved investigation trees are closed per CR-DEA-BC-68; they are not pending admissions.
- The CR index contains CR-DEA-BC-69 as the next sequential request. Before this CR, all indexed CR files have terminal lifecycle states except CR-DEA-BC-06, whose `status: superseded` YAML front matter was ignored by the generator's Markdown-only parser. CR-06's supersession is corroborated by its human-readable status line and the CR index (superseded by the retired framework publication pipeline).
- `docs/reports/CATALOG-INTEGRITY-REPORT.md` and `docs/reports/RELEASE-READINESS-RRR-2026-01.md` assess an earlier revision and report a 29-record inventory. They remain historical evidence for their stamped state, not evidence about current main.
- The release policy records withdrawal of v1-alpha.0 through v1-alpha.8 and no successful post-reset release cut. Current main has no release-readiness assessment at its own revision.

The canonical ID set checked against the source records and generated index is:

```text
capabilities:capability-asset-management-judtwr
capabilities:capability-audit-and-assurance-management-n7qv25
capabilities:capability-billing-and-revenue-management-k7mwq2
capabilities:capability-change-management-hukdeq
capabilities:capability-continuity-management-v3rn6u
capabilities:capability-customer-management-f3n8wb
capabilities:capability-enterprise-governance-uas48u
capabilities:capability-enterprise-performance-management-5fxren
capabilities:capability-facility-management-tx73hb
capabilities:capability-financial-resource-management-cd3c7c
capabilities:capability-financial-stewardship-c7xtfk
capabilities:capability-idea-management-86dckf
capabilities:capability-incident-and-problem-management-c2wk96
capabilities:capability-information-management-6vjgdh
capabilities:capability-insight-management-ms4n9d
capabilities:capability-learning-and-development-b8qw5n
capabilities:capability-legal-matter-management-zzbd2u
capabilities:capability-marketing-xmc539
capabilities:capability-offering-management-6egkc8
capabilities:capability-operations-management-pm3w8k
capabilities:capability-order-management-t6wm3h
capabilities:capability-organizational-design-vanefq
capabilities:capability-partner-management-cp3vdb
capabilities:capability-policy-management-w5qb87
capabilities:capability-portfolio-and-investment-management-m4kw72
capabilities:capability-privacy-and-consent-management-h3mw69
capabilities:capability-product-development-q9nv34
capabilities:capability-regulation-management-gya4d8
capabilities:capability-risk-management-h9uxdw
capabilities:capability-security-management-wmzc7c
capabilities:capability-sourcing-and-procurement-esucp4
capabilities:capability-strategic-planning-k3rz7a
capabilities:capability-strategy-formulation-sf7q2x
capabilities:capability-subscription-and-service-management-p3n8rt
capabilities:capability-supplier-management-d6fuj4
capabilities:capability-talent-management-v2qw9c
capabilities:capability-technology-enablement-y6nkws
capabilities:capability-technology-management-maus5n
capabilities:capability-workforce-management-9e8d8s
capabilities:capability-workforce-planning-b43rhm
```

## 3. Changes

1. Update the README's present-state narrative to 40 canonical capabilities, distinguish the preserved closed investigations, state that current release readiness is not assessed, and retain the 29-entry history only in its explicitly historical admission chronology.
2. Align the README and normative METHODOLOGY §8 on the ECF primary rule: semantic centre of gravity and principal domain-stage relationship, determined by where defining work is sustained; lifecycle-first placement is historical.
3. Replace the obsolete contribution gate with the continuing evidence-led admission and change-control process. Add repository-specific contribution guidance while preserving the authorship rule.
4. Correct CR status parsing to prefer the working Markdown lifecycle status and fall back to YAML front matter when the bounded file head contains no Markdown status. Add regression coverage for all supported shapes, regenerate `CATALOG.yaml`, and reconcile its open CR count to zero (CR-06 is superseded; CR-69 lands with this PR).
5. Record the current post-reset version and release posture in `docs/VERSIONING.md`. Preserve the initial CR-36 snapshot, withdrawn tag archive, historical integrity report, and RRR-2026-01 unchanged.
6. Add this CR to the CR index and Unreleased changelog.

## 4. Version and release impact

No catalog version bump or tag is authorized by this reconciliation. The catalog remains at the post-reset `v1-alpha` baseline. The v1-alpha.0..v1-alpha.8 tag set remains withdrawn as archived by CR-DEA-BC-36. No readiness result is carried forward to the current state; a future release cut requires a fresh assessment and authorization under CR-DEA-BC-52 and `docs/release-cut-procedure.md`.

## 5. Acceptance criteria

1. The canonical record count is 40 and its ID set matches the generated index.
2. Current documentation describes the 40-entry baseline and correctly distinguishes three closed investigation subtrees from open candidates.
3. README and normative ECF guidance consistently identify semantic centre of gravity and the principal domain-stage relationship as the primary coordinate rule.
4. Contribution and admission guidance reflects the active evidence ladder, reviews, CR linkage, and validation process.
5. The CR index and `CATALOG.yaml` agree on lifecycle accounting; superseded CR-06 is not counted open.
6. The current post-reset version and release posture are explicit, with historical reports and withdrawn tags preserved.
7. Generated outputs and affected validators pass in CI on the PR revision. No unresolved decision is implied to be resolved.

## 6. Unresolved items

- The prior readiness decision RRR-2026-01 assessed its own earlier source revision only. Whether a release cut is ready at the merged CR-69 revision remains unassessed and requires a new CR-52 assessment with current CI evidence.
- No semantic review of the 40 capabilities is performed by this reconciliation; CR-DEA-BC-70 remains the proposed follow-on for that work.
