# MVP.05 — Acceptance criteria and initial construction plan

[Español](../../es/mvp/MVP.05.md) · [Index](README.md)

**Status:** Approved · **Option:** C · **Initial record:** December 2026

## Decision

Build end-to-end increments, starting with a banking inquiry capability spanning the external channel, agentic platform, identity, authorization, services, core and audit. Parallelize components when dependencies and contracts allow. Keep reference-bank design open.

## Alternatives considered

| Option | Strategy |
|---|---|
| A | Core First, with mandatory controls from the outset. |
| B | Experience First, initially using simulated services. |
| C | Incremental end-to-end engineering. |
| D | Simultaneous component engineering with agreed contracts. |

Option C validates the central premise through small, verifiable deliveries, reduces integration risk and enables learning through construction. It incorporates option D's parallelism where compatible.

## Approved plan

| Increment | Deliverable |
|---|---|
| 01 | Technical preparation: repository, structure, Docker, CI/CD and multi-agent environment. |
| 02 | Authorized inquiries for fictional accounts, balances and transactions through an external assistant. |
| 03 | Simulated internal transfers, confirmation and double-entry accounting. |
| 04 | Simulated ERP: inquiries and supplier payment preparation. |
| 05 | Detection and explanation of potential liquidity shortfalls. |
| 06 | Consolidation: end-to-end tests, security, documentation, demonstration and publication. |

## Acceptance criteria

| Dimension | Required evidence |
|---|---|
| Functional | End-to-end execution of the use case. |
| Security | Rejection of unauthorized, expired and revoked access. |
| Financial integrity | Consistent balances and transactions; no duplicate execution and balanced entries where applicable. |
| AI | Authorized capabilities; no invented financial information or direct record modification. |
| Quality | Passing automated tests and independent review. |
| Traceability | Identification of user, channel, agent and operation. |
| Reproducibility | Documented local execution through Docker. |
| Documentation | Published code, architecture, instructions, results and limitations. |
| Multi-agent | Actual evidence of assignment, execution, review and coordination. |

Applicability depends on the increment. Technical preparation does not demonstrate a complete banking use case. The first functional increment requires an authorized inquiry and deliberate rejection scenarios.

## Complementary rules

- Functional, demonstrable increments; technical preparation includes installation and startup tests.
- Exclusively synthetic or simulated data, customers and funds.
- Security from the first capability; critical security or integrity failures block acceptance.
- Automated tests may use a deterministic AI adapter; the agentic demonstration must validate integration with an actual model.
- Resolve additional decisions as needed without skipping blocking dependencies.
- Publish incremental progress and curated lessons.
- Separate implementation, independent review and human acceptance under MVP.04 and P00.14.

## Transition

MVP.01–MVP.05 are approved. Experimental engineering begins with technical preparation, backlog, multi-agent pilot, structure and the first banking inquiry. Open Issues #1 and #2 will be incorporated into preparation. P01 and other blocks remain open.

Approval authorizes experimental work; it does not establish executable code, validated environments, real banking operations or production readiness.
