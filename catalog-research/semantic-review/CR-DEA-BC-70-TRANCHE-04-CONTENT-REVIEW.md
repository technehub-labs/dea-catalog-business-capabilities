# CR-DEA-BC-70 — Tranche 04 Record-Content Review

**Assessment baseline:** `main` at `9112f170ccf14246e6875c446af8e62210651907` (PR #137 merge)
**Review date:** 2026-12-25
**Scope:** Assessment-register records 25–32
**Execution state:** Record-content review completed for 32/40; final semantic dispositions remain 0/40 pending source validation and population-wide comparisons.

## 1. Method and limits

This tranche reviews the eight canonical records' identity, definition, purpose/outcome, business-object anchor, ECF primary/secondary rationale, related-capability assertions, evidence references, provenance, boundary, non-examples and specialization boundary. It uses the current ECF semantic-centre-of-gravity / principal domain-stage rule in `METHODOLOGY.md §8`, not the historical lifecycle-first rule, and treats prior admission and normalization decisions as decision history rather than proof of current adequacy.

The existing generality matrix and distinctness sweep predate the final 40-record population. The records admitted under CR-DEA-BC-62 use SRC-023/026/027 for process-mirror, object-demand and cross-signal discovery; these signals support candidate discovery and admission rationale but do not independently complete the current enterprise-generality assessment. Existing E3/E4 claims in records are recorded claims to validate against the evidence register and underlying source provenance, not re-certified by this tranche.

This is a content review and question register, not a final source audit or semantic disposition. No canonical record, relationship, realization, schema, projection or release artifact is changed.

## 2. Record review

### 2.1 Portfolio and Investment Management

- **Identity/object:** Defines selection, prioritization, funding and oversight of the initiative/investment portfolio against strategic direction. The canonical object anchor is `Project`; the admission evidence rationale cites a broader five-object demand cluster: project, business case, transformation plan, budget and grant. This is a potentially important scope-to-anchor distinction, not an automatic defect.
- **Boundary:** Explicitly distinguishes strategy formulation (direction), Change Management (initiative execution) and Enterprise Performance Management (outcome measurement). Its related-capability assertions are Strategic Planning, Enterprise Performance Management and Technology Management. Validate the role of Technology Management in this relationship set and the boundary with Strategic Planning, especially where plans express investment priorities.
- **ECF:** Strategy and Direction / Design is primary; Strategy and Direction / Build and Finance and Accounting / Conceive are secondary. The rationale identifies portfolio selection and shaping as the defining activity, with funding and business-case conception participating. Test this against §8 and the full definition rather than assuming a lifecycle stage or object cluster establishes the primary coordinate.
- **Evidence:** SRC-023, SRC-026 and SRC-027. The record explicitly leaves enterprise-generality pending the next matrix refresh.
- **Carry-forward:** Generality refresh; validate Project as the primary object anchor against the broader investment object cluster; compare with Strategic Planning, Strategy Formulation, Enterprise Performance Management and Change Management; inspect the Technology Management assertion.

### 2.2 Privacy and Consent Management

- **Identity/object:** Defines governance of personal-data processing and consent so privacy obligations are met across the information lifecycle. The canonical object is `Consent Record`; the admission rationale also cites `Party Credential` and a cross-catalogue pull from PII information-class controls and data-subject rights.
- **Boundary:** Distinguishes privacy governance from Security Management's threat-based protection and Information Management's stewardship of the information estate. Regulation Management is also a related capability. Validate the boundary between the enterprise's general obligation-conformance capability and the specialized governance of personal-data processing, including whether the record's full scope is accurately represented by the Consent Record anchor.
- **ECF:** Governance and Existence / Design is primary; Governance and Existence / Operate and Party and Relationship / Operate are secondary. The rationale says privacy-by-design is defining, while consent operations and the party interface participate. Validate the primary coordinate against the entire definition, including ongoing lawful-basis and data-subject-rights governance.
- **Evidence:** SRC-023, SRC-026 and SRC-027; the record cites control-catalogue evidence for PII lawful-basis and data-subject-rights obligations. Enterprise-generality remains pending.
- **Carry-forward:** Validate object scope (Consent Record versus Party Credential and broader personal-data processing), the boundary with Regulation Management, Information Management and Security Management, and generality across materially different enterprise contexts. Do not infer new relationships from the control catalogue.

### 2.3 Product Development

- **Identity/object:** Defines taking product concepts through requirements, design, build and release to market readiness. `Product` is the object anchor and the stated outcome concerns validated requirements, managed defects and release.
- **Boundary:** The record distinguishes Product Development from Idea Management and Offering Management, and says it does not run products in market (Marketing). Tranche 03 separately raised the wider distinction among offering portfolio lifecycle, product development, idea realization, demand creation and delivery. Validate these boundaries without treating Product and Offering as synonyms or assuming all products are independently commercial offerings.
- **ECF:** Product and Value / Design is primary; Build and Activate are secondary. The rationale identifies product definition through design as the defining activity. Confirm the primary coordinate against the full concept-to-release definition and the current §8 rule.
- **Evidence:** SRC-023, SRC-026 and SRC-027; four-object demand cluster (product, requirement, release candidate, forecast). Enterprise-generality is explicitly pending.
- **Carry-forward:** Generality refresh; validate Product as object anchor and compare with Idea Management, Offering Management and Marketing. The current record text supports a product-development boundary, but the full population-wide distinctness assessment remains open.

### 2.4 Regulation Management

- **Identity/object:** Defines knowing the enterprise's obligations and conforming to them demonstrably. The canonical object anchor is `Regulation`; the record retains `Compliance Management` as an alias. The outcome covers obligations being identified, interpreted, met and demonstrably provable.
- **Boundary:** The record distinguishes obligation conformance from Risk Management's exposure assessment and Legal Matter Management's legal work. The alias and object wording raise a scope-validation question: establish whether the capability governs the full universe of enterprise obligations or only regulatory obligations, and whether the alias accurately communicates that scope without broadening or narrowing identity.
- **ECF:** Governance and Existence / Activate is primary; Operate is secondary. The rationale says compliance is activated when obligations bind and operated thereafter. Validate the defining activity under §8, including the ongoing obligation-knowledge and demonstrable-conformance aspects of the definition.
- **Evidence:** SRC-001, SRC-002, SRC-004 and SRC-005; E4 generality is asserted with a historical evidence trail in the original research register, matrix, distinctness sweep and admission closeout. Re-check source provenance and independence rather than treating the E4 label as current proof.
- **Carry-forward:** Clarify Regulation versus broader Obligation scope; validate the Compliance Management alias; compare with Policy Management, Risk Management, Legal Matter Management, Privacy and Consent Management, and Audit and Assurance Management. No alias or object change is proposed by this review.

### 2.5 Risk Management

- **Identity/object:** Defines identifying, assessing, treating and monitoring what could prevent enterprise outcomes. `Risk` is the object anchor; the purpose adds ownership and treatment to appetite.
- **Boundary:** Distinguishes exposure management from Regulation Management (obligation conformance), Legal Matter Management (legal work) and Security Management (protective control). Related-capability assertions point to those same three capabilities. Validate whether the related assertions express a specific semantic relationship and direction, rather than a generic governance grouping; preserve the boundary among exposure, obligation, legal matter and protective control.
- **ECF:** Governance and Existence / Conceive is primary; Operate and Improve are secondary. The rationale says risk posture is constituted with direction and continuously operated/improved. Test whether this accurately captures the semantic centre of gravity of identifying, assessing, treating and monitoring exposure.
- **Evidence:** SRC-001, SRC-002, SRC-004 and SRC-005; E4 generality is asserted with a historical evidence trail. Revalidate the underlying source evidence as part of the population-wide generality refresh.
- **Carry-forward:** Validate the ECF primary rationale and the three related-capability assertions; compare with Security Management, Regulation Management, Legal Matter Management and Continuity Management. No issue is concluded from the current record text alone.

### 2.6 Security Management

- **Identity/object:** Defines protecting enterprise people, assets and information from harm. The canonical `business_object` is the compound expression `Asset/Information`, while the definition explicitly includes people as well. CR-DEA-BC-58 records this compound expression as a bounded upstream Business Objects catalogue dependency; it must not be locally split or replaced.
- **Boundary:** Distinguishes protective control from Risk Management's ownership of risk appetite and Asset Management's stewardship of assets. Validate how protection of people, assets and information is represented by the compound object anchor and whether the boundary remains distinct from Privacy and Consent Management, Information Management and Continuity Management.
- **ECF:** Governance and Existence / Design is primary; Operate is secondary. The rationale identifies design of a protective posture followed by operation. Validate against the full protective outcome and current §8 rule.
- **Evidence:** SRC-002 and SRC-004; E3 generality is asserted in the record's historical evidence trail. The compound-object dependency and E3 claim both require explicit treatment in the current review.
- **Carry-forward:** Preserve the CR-58 upstream dependency; validate the object expression and coverage of people; refresh generality evidence; compare with Risk Management, Privacy and Consent Management, Information Management, Asset Management and Continuity Management. No local object mutation is proposed.

### 2.7 Sourcing and Procurement

- **Identity/object:** Defines acquisition of goods and services through sourcing choices, purchasing and receipt. The canonical object is `Acquisition Cycle`; the `why_capability` rationale refers to Purchase Order as the object in the historical sweep. This object-language difference should be reconciled against the owning Business Objects catalogue and the full acquisition scope.
- **Boundary:** Distinguishes acquisition execution from Supplier Management's supplier relationship and Asset Management's stewardship of acquired assets. Tranche 03 also raised Order Management's customer-order versus purchase/return scope. Validate the boundary between procurement acquisition, purchase-order lifecycle, customer order fulfilment and supplier relationship stewardship.
- **ECF:** Enablement and Operations / Operate is primary; Enablement and Operations / Build and Strategy and Direction / Conceive and Design are secondary. The rationale explicitly records successive historical remappings under older rules and the current CR-DEA-BC-13 semantic-centre-of-gravity rule. The current primary is sustained acquisition execution; verify that secondary coordinates remain justified by actual defining participation.
- **Evidence:** SRC-002, SRC-004 and SRC-005; E4 generality is asserted in the historical evidence trail. Source independence and current relevance remain to be validated.
- **Carry-forward:** Reconcile Acquisition Cycle versus Purchase Order object language; compare with Order Management and Supplier Management; inspect all secondary ECF coordinates under §8; refresh source evidence as part of the generality pass.

### 2.8 Strategic Planning

- **Identity/object:** Defines translating enterprise direction into an ordered set of intents, horizons and resource postures. `Plan` is the object anchor; the outcome is a maintained plan that operationalizes strategy into choices the enterprise can govern and fund.
- **Boundary:** The record distinguishes planning from Strategy Formulation (setting direction), Change Management (managing the resulting change portfolio) and Organizational Design (designing structure). Its related-capability assertions are Strategy Formulation, Organizational Design and Enterprise Performance Management. Compare with Portfolio and Investment Management, which selects and oversees funded initiatives, to ensure plans/resource postures are not conflated with investment selection and allocation.
- **ECF:** Strategy and Direction / Conceive is primary with no secondary coordinates. The rationale says planning is constituted when strategy is conceived. Validate that the plan-making and maintenance activity is best expressed at Conceive, rather than assuming that downstream status or lifecycle sequence determines placement.
- **Evidence:** SRC-001 and SRC-004; E3 generality is asserted with a historical evidence trail. The current generality review must test materially different enterprise types and contexts.
- **Carry-forward:** Refresh generality evidence; compare with Strategy Formulation, Portfolio and Investment Management, Enterprise Performance Management and Organizational Design; validate the Plan object anchor and the no-secondary-coordinate rationale.

## 3. Tranche questions

| ID | Record(s) | Question to validate | Treatment |
|---|---|---|---|
| T04-Q01 | Portfolio and Investment Management; Strategic Planning; Strategy Formulation; Enterprise Performance Management; Change Management | Are enterprise direction, planning, investment selection/allocation, performance feedback and initiative execution distinct, and does `Project` adequately anchor the portfolio capability's broader investment scope? | Pairwise boundary and object-scope validation; generality pending |
| T04-Q02 | Privacy and Consent Management; Regulation Management; Information Management; Security Management | Is privacy governance a distinct first-order capability, and does `Consent Record` sufficiently anchor its scope across personal-data processing, lawful basis and data-subject rights? | Object and boundary validation; generality pending |
| T04-Q03 | Product Development; Idea Management; Offering Management; Marketing | Are idea realization, product concept-to-release, offering lifecycle and demand creation distinct, and is `Product` the appropriate object anchor? | Pairwise boundary and generality validation |
| T04-Q04 | Regulation Management; Policy Management; Risk Management; Legal Matter Management; Privacy and Consent Management; Audit and Assurance Management | Does Regulation Management govern the full enterprise obligation universe or only regulatory obligations; is the Compliance Management alias accurate; and are the adjacent governance capabilities distinct? | Alias, object-scope and boundary validation; re-check historical E4 evidence |
| T04-Q05 | Risk Management; Security Management; Regulation Management; Legal Matter Management; Continuity Management | Are exposure identification/treatment, protective control, obligation conformance, legal work and continuity distinct, and are Risk Management's three related-capability assertions semantically justified? | Cross-record and per-assertion relationship review |
| T04-Q06 | Security Management; Asset Management; Information Management; Privacy and Consent Management; Continuity Management | How does the `Asset/Information` compound object represent the defined protection scope, including people, and what can only be resolved through CR-58's owning-catalogue dependency? | Preserve upstream dependency; object and generality validation |
| T04-Q07 | Sourcing and Procurement; Order Management; Supplier Management; Asset Management | Is `Acquisition Cycle` consistent with the historical Purchase Order rationale and the full sourcing/purchasing/receipt scope, and is the boundary with customer orders and supplier relationships clear? | Object, boundary, ECF-secondary and generality validation |
| T04-Q08 | Strategic Planning; Strategy Formulation; Portfolio and Investment Management; Enterprise Performance Management; Organizational Design | Are direction-setting, planning, investment portfolio selection, performance feedback and structural design distinct, and is Strategy and Direction / Conceive the correct primary coordinate for the defining planning ability? | Pairwise boundary, object and ECF validation; generality pending |

## 4. Tranche result

- Record-content reviews completed: **32 of 40**.
- Final semantic dispositions: **0 of 40**.
- Confirmed corrective findings: **0**.
- New review questions carried forward: **8**.
- Cumulative tranche questions carried forward: **29** (Tranche 01: 6; Tranche 02: 7; Tranche 03: 8; Tranche 04: 8).
- Canonical record changes: **0**.
- Relationship or realization population changes: **0**.

This tranche has not independently re-retrieved and re-evaluated every cited source. E3/E4 assertions remain source claims requiring current validation. For later admissions, object-demand and cross-signal evidence support discovery but do not complete generality. The `Asset/Information` expression remains governed by CR-58; no local decomposition is authorized.

## 5. Next tranche

Continue with assessment-register records 33–40: Strategy Formulation, Subscription and Service Management, Supplier Management, Talent Management, Technology Enablement, Technology Management, Workforce Management and Workforce Planning. Carry forward all Tranche 01–04 questions for population-wide comparison. Do not assign final dispositions until source evidence, 40-record generality and expanded distinctness comparisons are complete.
