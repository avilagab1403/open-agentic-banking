# MVP.02 — Initial technology architecture

[Español](../../es/mvp/MVP.02.md) · [Index](README.md)

**Status:** Approved · **Option:** C · **Initial record:** December 2026

## Decision

Adopt a hybrid, evolutionary architecture: a modular banking core, a financial services layer with defined contracts, an independent agentic platform and decoupled external channels. Future extraction into microservices will be evaluated when a demonstrated need arises.

## Alternatives considered

| Option | Architecture |
|---|---|
| A | Modular monolith including core, operations, security and AI. |
| B | Domain microservices from the outset. |
| C | Hybrid evolutionary architecture with a modular core and independent agentic platform. |
| D | Serverless, based on functions, managed services and events. |
| E | Integration of an existing open-source banking core. |

## Rationale

Option C balances engineering speed, component independence and operational complexity. It enables deterministic banking logic, AI model experimentation without coupling the models to the core, and distribution of development tasks among Codex agents using common contracts. It also preserves the possibility of connecting an existing core through adapters.

## Logical architecture

- Channels: external conversational assistant, simulated ERP and operational back office.
- Access and integration: APIs, identity, authorization and policies.
- Agentic platform: request interpretation, orchestration, authorized tools and model adapters.
- Financial services: contracts, permission validation, business rules and core adaptation.
- Modular banking core: customers, accounts, balances, transactions, transfers and accounting.
- Persistence: PostgreSQL, under core control for financial records.
- Cross-cutting controls: security, audit, observability and testing.

Channels and the agentic platform consume authorized financial capabilities. The agentic platform does not directly access the core database. Financial and accounting operations are executed exclusively through the banking domain.

## Technology stack

| Component | Approved technology |
|---|---|
| Banking core and APIs | .NET 10 / C# |
| Agentic platform | Python / FastAPI |
| Frontend | React + TypeScript + Vite |
| Database | PostgreSQL |
| Identity | Keycloak, subject to MVP.03 |
| Contracts | REST / OpenAPI |
| Agent integration | Tools through APIs and MCP where appropriate |
| Containers | Docker / Docker Compose |
| Repository and CI/CD | GitHub / GitHub Actions |
| Multi-agent engineering | OpenAI Codex |
| AI models | Interchangeable adapters for local or remote models |

Dependency versions, model providers, specific topology and environment configurations will be validated during preparation and implementation. Keycloak remains subject to the MVP.03 identity decision.

## Complementary rules

- Core independence from AI models and channels.
- No direct agent access to the core database.
- Deterministic financial and accounting logic.
- Single repository organized by component.
- Local experimental execution without mandatory cloud services.
- Adapters for future integration with existing cores.
- Automated tests and versioned contracts from the start.
- No Kubernetes, Kafka or additional distributed infrastructure until justified by a demonstrated need.

## Dependencies and outstanding validation

[MVP.01](MVP.01.md) establishes functional scope; MVP.03–MVP.05 will define identity, security, multi-agent organization and acceptance criteria. The architecture must be verified through integrated increments using simulated data and funds under P00.11. This decision does not establish that the stack is installed, services are implemented or the architecture is production-ready.
