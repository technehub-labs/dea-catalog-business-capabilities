# Contributing to the Business Capability Catalog

Contributions are governed by the catalog method and change-control process. The catalog is populated and continues to evolve through evidence-led review.

## Contribution paths

- **Canonical admission or semantic change:** propose an indexed CR in `change-requests/`; provide the evidence ladder, distinctness and enterprise-generality analysis, primary and secondary ECF rationale, and both semantic and architectural review outcomes required by [METHODOLOGY.md](METHODOLOGY.md).
- **Candidate or research work:** submit source evidence, retrieval notes, normalization decisions, candidate dispositions, and explicit uncertainty under [EVIDENCE.md](EVIDENCE.md). Candidate records and closed investigations remain distinguishable from canonical records.
- **Documentation, tooling, or governance corrections:** cite the governing CR or propose one under [GOVERNANCE.md](GOVERNANCE.md). Regenerate generated artifacts with their documented scripts and include freshness evidence.
- **Corrections and review:** identify the source of truth, affected records and views, version impact, and validation evidence.

A populated catalog does not waive admission gates. New canonical records require a change request linked in the same pull request, a complete evidence trail, review, and the CR-006 admission-linkage check. Do not infer a capability to fill an ECF cell; the ECF classifies capabilities established from enterprise evidence.

## Authorship

Every authorship-bearing field in this repository follows the organization-wide authorship rule: `Emmanuel A. Otchere` (or `TechNeHub Labs` for org-level CITATION.cff entries). The rule and its field registry are documented in [the cardinal rules](docs/governance/cardinal-rules.md) and `reconciliation/authorship-fields.yaml`; `scripts/check_authorship.py` enforces it. Extend the registry and its tests through a CR when introducing a new authorship-bearing field.

## Pull request process

1. Work on a focused branch and keep historical records intact.
2. Follow the applicable CR proposal or implementation shape in [GOVERNANCE.md](GOVERNANCE.md).
3. Run the affected validators and regeneration checks listed by the CR.
4. Open a pull request with scope, evidence, validation results, and unresolved decisions.

See [the CR index](change-requests/README.md), [the evidence standard](EVIDENCE.md), and [the DEA Architecture Framework](https://github.com/technehub-labs/dea-architecture-framework).
