# MVP.01 — First MVP scope

[Español](../../es/mvp/MVP.01.md) · [Index](README.md)

**Status:** Approved · **Option:** C · **Date:** December 26, 2026

## Decision

Build a reduced-scope comprehensive agentic bank with inquiries, simulated transfers, an initial financial intelligence capability and two external test channels: a conversational assistant and a simulated ERP. Delivery will be progressive and demonstrate that customers can access banking capabilities without using a bank application.

## Alternatives considered

| Option | Scope |
|---|---|
| A | Authorized account, balance and transaction inquiries, without monetary operations. |
| B | Inquiries and simulated transfers with authorization, confirmation and accounting. |
| C | Reduced-scope comprehensive bank: inquiries, transfers, financial intelligence and two external channels. |
| D | Embedded Finance: financial integration in ERP and e-commerce. |
| E | Delegation: agents executing activities under permissions and mandates. |

## Rationale

Option C validates channel independence, financial integrity, agent use and customer value without building a complete core. It allows incremental deliveries and reuse of capabilities, both for greenfield institutions and future integration with an existing core.

## Functional scope

| Component | Initial capability |
|---|---|
| Banking core | Fictional customers, accounts, balances and transactions. |
| Accounting | Double-entry recording of operations. |
| Operations | Simulated internal transfers. |
| Security | Identity, authentication, permissions and authorization. |
| Banking agent | Request interpretation and controlled execution through authorized services. |
| Financial intelligence | Detection of potential liquidity shortfalls from simulated balances and upcoming obligations. |
| External channel 1 | Conversational assistant. |
| External channel 2 | Simulated ERP. |
| Back office | Operational inquiries and audit. |
| Engineering | Development and review through Codex agents. |

## Delivery sequence

1. Authorized inquiries from the external assistant.
2. Simulated internal transfers with explicit confirmation and accounting entries.
3. Integration of inquiries and payment preparation from the simulated ERP.
4. Initial explainable detection of potential liquidity shortfalls.

Identity, authorization and audit controls will be incorporated from the first increment. Specific sequencing and dependencies will be refined in MVP.02–MVP.05.

## Complementary rules

- Use exclusively simulated customers, data, funds and operations.
- Do not require a bank application to perform operations.
- Keep the core independent of channels and AI models.
- AI may not directly modify balances or accounting records; operations must be processed through controlled banking capabilities.
- Incorporate security and audit from the first increment.
- Build small, reusable and demonstrable deliveries.
- Publish code, documentation, tests and curated lessons from each delivery.

## Exclusions and dependencies

Loans, cards, investments, real interbank transfers, connections to real banks and production integrations with WhatsApp or other third parties are initially excluded. Architecture, specific controls, the multi-agent model and acceptance criteria will be defined in MVP.02–MVP.05. The restrictions of [P00.11](../foundations/P00.11.md) and control models of [P01.05](../strategy/P01.05.md) and [P01.10](../strategy/P01.10.md) remain applicable.

The approved scope is an experimental target, not an existing implementation or a production-ready solution.
