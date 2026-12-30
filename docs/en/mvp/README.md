# Incremental engineering — First experimental MVP

[Español](../../es/mvp/README.md) · [P01 strategy](../strategy/README.md) · [Roadmap](../../../ROADMAP.md)

**Approved methodological decision:** option C — Parallel design and incremental engineering. **Date:** December 22, 2026.

## Decision and rationale

Activate experimental engineering without waiting for every reference-bank design block to close. Resolve five enabling decisions for the first MVP and begin implementation, with acceptance criteria and controls from the first increment. This applies [P00.12](../foundations/P00.12.md), rather than superseding foundational decisions. P01 and the remaining strategic blocks stay open and will be elaborated in parallel according to each increment's needs and dependencies.

| Alternative | Approach |
|---|---|
| A | Complete conceptual design before engineering. |
| B | Temporarily suspend strategic design and focus on the MVP. |
| C | Combine comprehensive design and incremental engineering in parallel. |
| D | Experiment technically first and use the results to define the MVP. |

Option C allows hypotheses to be validated through visible deliverables, learning from implementation while retaining the ambition of designing a realistic bank, both greenfield and through modernization of an existing institution.

## Workstreams

- Conceptual design: banking business, strategy, organization and ecosystem.
- Engineering: reusable capabilities and end-to-end use cases.
- Codex experimentation: specialized agent coordination, independent review and human oversight.
- Communication and learning: code, progress, demonstrations, evidence, limitations and curated lessons.

## Enabling decisions

| ID | Decision | Status |
|---|---|---|
| MVP.01 | [First MVP scope](MVP.01.md) | Approved (C) |
| MVP.02 | [Initial technology architecture](MVP.02.md) | Approved (C) |
| MVP.03 | [Minimum identity, security and authorization](MVP.03.md) | Approved (C) |
| MVP.04 | [Codex multi-agent engineering organization](MVP.04.md) | Approved (C) |
| MVP.05 | [Acceptance criteria and initial construction plan](MVP.05.md) | Approved (C) |

MVP numbering identifies enabling decisions and does not replace blocks P00–P23. Implementation details will be resolved as needed; blocking risks and controls will not be deferred.

## Proposed delivery sequence

| Increment | Intended demonstration |
|---|---|
| 1 | Query simulated balances and transactions through an authorized external agent. |
| 2 | Prepare and confirm a simulated transfer with customer authorization. |
| 3 | Integrate payments and collections into a test ERP. |
| 4 | Embed financing into a test e-commerce platform. |
| 5 | Detect financial opportunities and produce explained recommendations. |
| 6 | Execute simulated activities under authorized mandates. |

This sequence is an approved planning direction; the first MVP scope is approved in [MVP.01](MVP.01.md) and the enabling decisions are approved and the [initial plan](MVP.05.md) guides engineering. It is not a schedule and does not imply delivered capabilities.

## Conditions

[P00.11](../foundations/P00.11.md), [P00.14](../foundations/P00.14.md), [P00.15](../foundations/P00.15.md), [P00.16](../foundations/P00.16.md) and [P01.10](../strategy/P01.10.md) remain applicable: synthetic data and simulated funds only, isolated environments, bounded permissions, risk management, independent review, human acceptance and traceable changes. No experimental implementation constitutes an authorized or production-ready bank.

The [multi-agent pilot](https://github.com/avilagab1403/open-agentic-banking/issues/1) and [experimental controls](https://github.com/avilagab1403/open-agentic-banking/issues/2) open items must be addressed during preparation of the increments that require them. The website and public communications do not block MVP design or preparation.
