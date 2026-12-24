# Business Capabilities

*OpenDEA catalogue · `dea-catalog-business-capabilities`*

A **Business Capability** is a durable ability an enterprise possesses or requires to produce, enable, control, preserve or realize a meaningful business outcome. It describes what the enterprise must be able to do—not the process, organization, service or technology through which that ability is exercised.

This repository is the canonical catalogue of **first-order, enterprise-general Business Capabilities**, together with governed specialization views, evidence, classification, relationships, and lifecycle records.

| Catalogue identity | Value |
|---|---|
| Metamodel entity | `dea:entity-capability` · `dea:BusinessCapability` |
| Class alias | `CAP` |
| Architecture placement | **L3 · Value Delivery** (`L3-value-delivery`) |
| OpenDEAM allocation | `v0.9.3` |
| Metamodel schema pin | `1.0.0` |
| ECF conformance profile | `dea:ecf@1.0.0` |
| Catalogue population | **40 canonical first-order capabilities**, 3 candidate records |
| Specialization views | 1 proving view: Mobile Communications Service Provider |

The OpenDEAM allocation version, metamodel schema pin, ECF profile version and catalogue release label are separate version axes. The metamodel allocation currently declares the entity lifecycle as `planned`; that is distinct from this repository's populated catalogue status.

## 1. Purpose and architectural role

The catalogue establishes a stable, evidence-based vocabulary for describing the abilities an enterprise needs to deliver its purpose and outcomes. It supports enterprise architecture, business architecture, capability-based planning, transformation analysis and traceability across business and digital architecture.

A capability is intentionally more stable than its realization. Processes may be redesigned, actors and organizational units may change, sourcing arrangements may shift, and systems may be replaced without changing the identity of the underlying capability.

The catalogue therefore provides a business-facing reference point between enterprise intent and the mechanisms used to realize it:

- **Enterprise intent and outcomes** explain why an ability is needed.
- **Business Capabilities** express the enduring abilities required or possessed.
- **Processes, Actors, Resources, Systems and Information** describe aspects of how those abilities are organized, performed, supported and evidenced.
- **The Enterprise Concept Framework (ECF)** classifies capabilities by their primary and secondary Domain × Stage coordinates; it does not define or generate the capabilities.

### Capability in the enterprise architecture

```mermaid
flowchart TB
    INTENT["Enterprise purpose, direction and intended outcomes"]
    CAP["Business Capability\nEnduring enterprise ability"]
    OUT["Outcome contribution"]
    PROC["Business Processes"]
    ACT["Actors and Roles"]
    RES["Resources"]
    SYS["Information Systems"]
    INFO["Information and Data"]
    ECF["ECF classification\nPrimary and secondary Domain × Stage"]
    SPEC["Specialization views\nEnterprise / industry context"]

    INTENT --> CAP
    CAP --> OUT
    CAP -. "realization context" .-> PROC
    CAP -. "realization context" .-> ACT
    CAP -. "realization context" .-> RES
    CAP -. "realization context" .-> SYS
    CAP -. "realization context" .-> INFO
    CAP -. "classified by" .-> ECF
    CAP --> SPEC
```

The diagram shows the catalogue's conceptual architecture. It does not assert that every possible realization link is populated for every capability. A relationship is recorded only where the canonical record and its referenced source establish it.

## 2. What belongs in this catalogue

A first-order capability must be recognizable across materially different enterprises without requiring an industry-specific interpretation. It must express an ability, have a meaningful outcome and remain independent of any single implementation.

| Construct | What it describes | Example |
|---|---|---|
| Business Capability | An enduring ability | Billing and Revenue Management |
| Business Process | A sequence of work | Invoice Customer |
| Outcome | A result or effect | Recognized revenue |
| Actor / organizational construct | Who is accountable or participates | A finance role or business unit |
| Service | A value offering or interaction contract | A customer billing service |
| System / technology | A mechanism used in realization | A billing platform |

A capability is not a process taxonomy, organizational chart, system inventory, service catalogue or list of outcomes. The metamodel relates these constructs; it does not equate them.

### First-order capabilities and specialization

The catalogue separates the enterprise-general first-order set from narrower specialization:

| Level | Meaning | Where represented |
|---|---|---|
| L1 | First-order Business Capability | Canonical catalogue entries |
| L2 | Enterprise or domain specialization | Specialization views |
| L3 | Industry or sector specialization | Specialization views |
| L4 | Organization-specific capability | The adopting enterprise's architecture |

A specialization refines a canonical parent for a defined context. It does not replace, rename or silently alter the first-order capability. Specialization records retain their parent references and supporting evidence.

The current proving view is for a **Mobile Communications Service Provider (MCSP)**. It records four admitted specializations and nineteen inherited first-order capabilities. See [the specialization view](mappings/specializations/VIEW-TELECOM-MCSP.md) and the [specialization-view register](mappings/specializations/README.md).

## 3. Classification through the Enterprise Concept Framework

The [Enterprise Concept Framework](https://github.com/technehub-labs/dea-metaframework) is a 7 Domains × 7 Stages coordinate system for organizing enterprise concepts. The capability catalogue contributes entities where their semantics legitimately intersect the framework.

**Capability precedes coordinate.** Capabilities are identified from enterprise evidence; the ECF classifies them. The ECF does not manufacture capabilities, and the catalogue does not attempt to populate all 49 cells.

Each canonical capability has:

- one **primary** Domain × Stage coordinate, representing its semantic centre of gravity and principal relationship;
- optional **secondary** coordinates, recording other legitimate participation;
- a rationale explaining why the primary coordinate expresses the capability's defining activity.

The primary coordinate is not simply the earliest point at which a capability appears in a lifecycle. It identifies where the capability's defining activity is sustained. Co-location in an ECF cell does not imply equivalence, hierarchy or interchangeability.

The catalogue declares **CONFORMANT-WITH-EXTENSION** against `dea:ecf@1.0.0`. Its extensions support catalogue-specific display vocabulary, multiple contextual coordinates and held-unmapped states; they do not redefine ECF Domains, Stages or Coordinates. The conformance contract is implemented by `scripts/check_ecf_conformance.py`.

## 4. How to use the catalogue

Use the catalogue as a governed semantic reference, not as a pre-built operating model. A typical architecture workflow is:

1. **Establish the enterprise context.** Identify the enterprise, scope, purpose and intended outcomes.
2. **Select the relevant first-order capabilities.** Use the canonical records and discovery views; do not infer capability identity from an ECF cell.
3. **Apply specialization only when justified.** Use a specialization view when sector or enterprise context materially refines a first-order capability.
4. **Connect realization constructs.** Trace to processes, actors, resources, systems and information where authoritative records establish the relationship.
5. **Use the capability view for analysis.** Relate capabilities to strategic objectives, outcomes, operating-model design, investment choices, transformation scope, dependencies and change impact.
6. **Preserve provenance.** Keep evidence, classification rationale, lifecycle state and change history traceable to the canonical record and its governing change request.

For example, **Billing and Revenue Management** remains a capability whether invoices are produced by a shared service, a specialist team or an automated billing platform. “Invoice Customer” is a process that may realize part of that capability; the process is not the capability itself.

### Discovery and navigation

| Start here | Use it to |
|---|---|
| [Canonical Capability Index](docs/views/CAPABILITY-INDEX.md) | Browse the 40 canonical capabilities and open each record and entity README |
| [ECF Classification](docs/views/ECF-CLASSIFICATION.md) | Explore capabilities by governed primary Domain × Stage coordinate |
| [Related Capabilities](docs/views/RELATED-CAPABILITIES.md) | Navigate record-supported related-capability references |
| [Outcomes Overview](docs/views/OUTCOMES-OVERVIEW.md) | Explore the outcomes associated with canonical capabilities |
| [Specialization Views](mappings/specializations/README.md) | Find contextual refinements of first-order capabilities |
| [Change Request Index](change-requests/README.md) | Trace decisions, admissions, corrections and method changes |
| [Catalog Integrity Report](docs/reports/CATALOG-INTEGRITY-REPORT.md) | Review the generated integrity assessment |

The discovery views are generated from canonical records. They are navigation and analysis projections, not independent sources of entity identity or semantics.

## 5. Canonical record and evidence model

Each canonical capability has a machine-readable record and a human-readable entity README.

The **record** owns canonical identity, name, definition, classification, boundary, relationships, evidence, provenance, version and lifecycle status. The **entity README** explains and navigates that record; it must not introduce competing definitions, unsupported relationships or independent governance rules.

The admission method requires a complete evidence and review lifecycle:

```mermaid
flowchart LR
    C["Candidate"] --> O["Observed"]
    O --> K["Corroborated"]
    K --> N["Normalized"]
    N --> E["ECF mapped"]
    E --> R["Reviewed"]
    R --> A["Canonical"]
```

No candidate becomes canonical without passing the defined semantic and architectural review gates. Rejected, deferred, merged and specialized candidates retain their dispositions and rationale rather than disappearing from the research record.

Normative method and record documentation:

- [Methodology](METHODOLOGY.md) — definitions, admission tests, lifecycle and ECF mapping.
- [Evidence](EVIDENCE.md) — source assessment, corroboration and provenance.
- [Governance](GOVERNANCE.md) — decision rights, roles and change control.
- [Taxonomy](TAXONOMY.md) — naming, structure, aliases and specialization boundaries.
- [Business Capability Documentation Standard](docs/BUSINESS-CAPABILITY-DOCUMENTATION-STANDARD.md) — canonical entity narrative requirements.
- [Entity README Standard](docs/BUSINESS-CAPABILITY-README-STANDARD.md) and [template](docs/templates/BUSINESS-CAPABILITY-README-TEMPLATE.md) — the 14-section README contract.
- [Record Model](docs/BUSINESS-CAPABILITY-RECORD-MODEL.md) — canonical record structure.
- [Documentation Conformance](docs/BUSINESS-CAPABILITY-DOCUMENTATION-CONFORMANCE.md) — deterministic documentation checks and their limits.

## 6. Repository structure

```text
dea-catalog-business-capabilities/
├── metamodel-pointer.yaml          # Generated OpenDEAM allocation projection
├── CATALOG.yaml                    # Generated catalogue index
├── METHODOLOGY.md                  # Normative admission and classification method
├── EVIDENCE.md                     # Evidence and provenance rules
├── GOVERNANCE.md                   # Roles and change control
├── TAXONOMY.md                     # Naming and specialization rules
├── entities/v1-alpha/              # Canonical, candidate and retired entity records
├── mappings/specializations/       # Contextual specialization views
├── classifications/                # Classification artifacts
├── catalog-research/               # Research registers and investigations
├── reconciliation/                 # Migration and identity reconciliation
├── contributions/                  # Contribution queue
├── submittal-reviews/              # Reviews against catalogue releases
├── schemas/                        # Record and specialization schemas
├── docs/
│   ├── views/                      # Generated discovery projections
│   ├── reports/                    # Integrity and assessment reports
│   └── templates/                  # Documentation templates
├── change-requests/                # Governed change proposals and decisions
├── scripts/                        # Generators and validation gates
├── tests/                          # Automated tests
└── .github/workflows/              # Allocation, catalogue and conformance workflows
```

Generated artifacts—including `metamodel-pointer.yaml`, `CATALOG.yaml` and discovery views—must be regenerated through their owning scripts or workflows. Do not hand-edit generated projections.

## 7. Governance, change and conformance

Changes to the catalogue are governed by the change-request process. The applicable method determines whether a change is to a canonical entity, evidence, classification, schema, specialization view, relationship or repository mechanism.

| Change type | Governing control |
|---|---|
| New or retired canonical capability | Evidence ladder, semantic and architectural review, admission linkage |
| Definition, boundary or classification change | Entity change request and record-version rules |
| Method, evidence or taxonomy change | `CR-DEA-BC-*` change request |
| Specialization admission or revision | Specialization evidence, parent-reference and view validation |
| Allocation or metamodel pointer | Root-model projection; do not hand-edit generated allocation fields |
| Generated index or discovery view | Run the owning generator and its freshness check |

Automated workflows validate allocation, entity records, documentation conformance, authorship, entity-system references, ECF conformance, generated views and catalogue structure. These checks provide structural and referential assurance; they do not replace human semantic review or prove that a capability is enterprise-general.

The current catalogue is a **v1-alpha post-reset baseline**. Earlier `v1-alpha.0` through `v1-alpha.8` tags were withdrawn; a successful post-reset release tag has not yet been cut. Consult [Versioning](docs/VERSIONING.md) and the [release-cut procedure](docs/release-cut-procedure.md) before consuming or publishing a versioned release.

## 8. Contributing

Contributions may improve evidence, candidate analysis, canonical records, classification rationale, specialization views, documentation, validation or the method itself.

Before proposing a change:

1. Read [Methodology](METHODOLOGY.md), [Evidence](EVIDENCE.md), [Governance](GOVERNANCE.md) and [Taxonomy](TAXONOMY.md).
2. Identify the relevant canonical record or candidate and its current state.
3. Open or reference the appropriate change request.
4. Preserve source evidence, provenance, identity and relationship integrity.
5. Regenerate affected projections and run the repository validation suite.
6. Keep the pull request scoped to the approved semantic or technical change.

Do not hand-edit allocation projections or generated discovery artifacts. Do not promote an industry-specific or organization-specific ability into the first-order set without the required evidence and review.

## 9. Architectural references

- [DEA Metamodel](https://github.com/technehub-labs/dea-metamodel) — canonical entity semantics and relationship model.
- [DEA Architecture Framework / OpenDEAM](https://github.com/technehub-labs/dea-architecture-framework) — enterprise architecture allocation and entity placement.
- [Enterprise Concept Framework](https://github.com/technehub-labs/dea-metaframework) — shared Domain × Stage coordinate system.


## 10. Programme roadmap

The next assurance work is sequenced in the [Business Capability Catalogue Programme Roadmap](docs/PROGRAMME-ROADMAP.md). Phase 1 is the proposed CR-DEA-BC-70 semantic review of the 40-record canonical baseline; subsequent relationship, ECF/conformance and release-readiness phases are gated by its findings. The roadmap is planning guidance, not authorization to change canonical records or publish a release.
