# INC-02 — Banking inquiry groundwork

[Español](../../es/mvp/INC-02-PREPARATION.md) · [MVP.05](MVP.05.md)

**Status:** technical proposal under review; external inquiries are not enabled.

INC-01 PR #13 is merged to main, but that does not demonstrate technical acceptance. Both the PR and merge CI runs remained queued when inspected. INC-01, #1 and #2 remain open. Financial inquiry exposure is blocked until mandatory controls are validated.

## Isolated scope

- Proposed read contract, without an HTTP route: balance and movements, account identifier, ARS and decimal amounts serialized as two-decimal strings.
- Deterministic .NET domain with fictional data and internal consent/ownership checks, not validated against external identity.
- Python adapter using an injected backend in tests; no direct banking data access or remote model.
- No new financial endpoint, transfer, secret, real customer or real funds. The contract is not an available public API.

Identity, channel, agent and permissions will come from an authenticated context verified by banking services, never model-generated text. The core will check resource authorization and consent validity; the agent layer will return only data from the service response. Audit, Keycloak identity, PostgreSQL, persisted revocation, integration tests and an actual model remain functional-delivery dependencies.

## Next step

Complete INC-01 CI and reproducibility; integrate identity and persistence in an isolated environment; implement the HTTP boundary with token verification and resource authorization, and verify rejection tests before connecting the channel. No acceptance or deployment without independent review and human approval.

## Groundwork evidence

Two engineering agents and an independent reviewer participated in the session. All 12 new Python tests and the previous 2 passed locally (14/14); the schema was checked and both fictional balances independently reconciled. The domain includes 32 .NET checks awaiting execution because the SDK is unavailable. Validate the contract by selecting a definition in $defs; the adapter adds calendar-date, account-correlation and unique movement-ID checks. Ambiguous or duplicate consent snapshots are denied in the isolated domain; the source must be current and trusted. CI was extended to run the .NET project and the domain added to the Dockerfile. No build, banking connection, integrated environment or Codex Cloud pilot is attested.
