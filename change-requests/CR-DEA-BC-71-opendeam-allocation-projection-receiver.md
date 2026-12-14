# CR-DEA-BC-71: OpenDEAM Allocation Projection Receiver

| Field | Value |
|---|---|
| **CR** | CR-DEA-BC-71 |
| **Title** | Install validated OpenDEAM allocation projection receiver |
| **Status** | Proposed (this PR) |
| **Series** | CR-DEA-BC |
| **Change layer** | Catalogue governance and automation |
| **Target repository** | `technehub-labs/dea-catalog-business-capabilities` |
| **Target branch** | main |
| **Dependencies** | OpenDEAM v0.9.3; canonical projector in `dea-architecture-framework`; fan-out contract tracked by `dea-architecture-framework#38` |
| **Owner** | Emmanuel A. Otchere |
| **Date** | 2026-12-14 |
| **Trigger** | The root-model release fan-out identifies `dea:entity-capability` as allocated to this catalogue, while the current pointer and allocation validator remain pinned to OpenDEAM v0.2.1. A validated receiver is required before replaying the registered v0.9.3 event. |

## 1. Objective

Install a validated receiver so the Business Capability catalogue can accept root-model allocation projection events. OpenDEAM remains authoritative for allocation and lifecycle. This catalogue remains authoritative for its identity, classification, capability records, evidence, relationships, catalogue status and generated inventory.

The receiver installation is a prerequisite to projection; it does not itself update the pointer or any catalogue data.

## 2. Source allocation at the approved release

OpenDEAM v0.9.3 allocates:

| Field | Value |
|---|---|
| Entity | `dea:entity-capability` |
| Alias | `CAP` |
| Display name | Business Capability |
| Layer | L3 |
| Building block | `L3-value-delivery` |
| Lifecycle | planned |
| Consumer | `dea-catalog-business-capabilities` |

The event must carry the complete entity-ID set assigned to this repository in the exact source revision. No allocation is inferred from the current pointer or repository description.

## 3. Receiver contract

The receiver accepts only the `opendeam-allocation-projection` repository-dispatch event and validates:

- target repository identity, including owner;
- root-model version and matching version tag;
- exact checked-out root-model commit SHA;
- entity IDs against the complete Business Capability allocation registered in that root-model revision;
- deterministic SHA-256 event identity.

It checks out the exact root-model commit and invokes that checkout's canonical `scripts/project_catalogue_allocation.py`. It does not fork or duplicate projection logic.

## 4. Change scope and preservation

The automation may open a pull request changing only `metamodel-pointer.yaml`. The canonical projector replaces the allocation-bearing `metamodel:` block while preserving catalogue-owned identity and non-allocation metadata, including:

- top-level catalogue ID, name, abbreviation, version, status and owner;
- the separate OpenDEA `metamodel_version: 1.0.0` pin;
- the existing `catalog:` block and its populated status;
- description and links.

The receiver must not modify:

- `CATALOG.yaml`, discovery views or generated catalogue indexes;
- canonical capability records, candidate/research records, evidence, mappings or relationships;
- catalogue identity, descriptions, ownership or catalogue status;
- ECF contract pin or metaframework pin;
- the independent allocation validator implementation pin.

## 5. Validation and rollout

A dedicated projection-contract workflow runs unit tests for valid, stale, misdirected, incomplete, foreign and tampered events. After this receiver is merged:

1. replay the registered OpenDEAM v0.9.3 event;
2. verify the receiver run and generated pointer-only PR;
3. review and merge that projection separately;
4. align the independent allocation validator and any exact local pointer gate with v0.9.3 in a separate change.

The projection is not complete until the generated pointer, preserved catalogue metadata and post-merge catalogue conformance are verified.

## 6. Acceptance criteria

1. Valid events for the exact repository and root-model revision pass.
2. Wrong owner/repository, stale tag/version, mismatched commit SHA, incomplete/foreign entity sets and tampered event IDs fail.
3. The receiver invokes the canonical projector from the exact source commit.
4. Automated PR scope is limited to `metamodel-pointer.yaml`.
5. CI passes the projection-contract tests and existing catalogue workflows.
6. No catalogue content, generated index, ECF metadata or release tag changes in this receiver PR.
