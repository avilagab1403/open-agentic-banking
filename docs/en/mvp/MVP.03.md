# MVP.03 — Minimum identity, security and authorization

[Español](../../es/mvp/MVP.03.md) · [Index](README.md)

**Status:** Approved · **Option:** C · **Date:** December 30, 2026

## Decision

Adopt comprehensive, granular and progressive security from the first increment. Banking identity, authentication and authorization will be independent of internet banking and AI models. Combine MFA, granular permissions, revocable consent, transaction authorization, independent agent identities and auditing.

## Alternatives considered

| Option | Model |
|---|---|
| A | Individual authorization for each operation. |
| B | Security based on predefined roles and permissions. |
| C | Comprehensive, granular and progressive security. |
| D | Advanced banking security from the outset, with more complex controls and infrastructure. |

## Rationale

Option C preserves the premise of operating through external channels without handing over banking credentials or unrestricted access. It enables verifiable controls from initial inquiries, extending them according to risk and complexity without confusing an experimental environment with production banking infrastructure.

## Initial controls

| Component | Intended implementation |
|---|---|
| Identity | Keycloak. |
| Authentication | OpenID Connect and MFA. |
| API authorization | OAuth 2.0. |
| Permissions | Roles, scopes and resource-level checks. |
| Consent | Specific, time-limited and revocable. |
| Agents | Independent identity and permissions. |
| Transfers | Explicit confirmation bound to the specific operation. |
| Audit | Records of requests, decisions and operations. |
| Credentials and secrets | Secure storage outside source code. |
| Communications | Encryption and connection validation. |
| AI security | Tool restrictions and instruction validation. |

Keycloak is confirmed as the MVP.02 identity component; its specific configuration requires validation.

## Illustrative flow: ERP payment

1. The user requests preparation of a simulated payment from an external ERP.
2. The user authenticates through a secure bank-controlled browser interface, without installing a banking application or opening internet banking.
3. Authorization services validate identity, permissions, account, beneficiary and amount.
4. The customer explicitly confirms the specific operation details in a trusted interface independent of agent instructions.
5. The core rechecks authorization conditions and executes the simulated transfer with accounting and audit records.
6. The authorized result is returned to the ERP.

## Complementary rules

- Deny by default and apply least privilege.
- Do not provide customer banking credentials to external platforms.
- No agent may grant or expand its own permissions.
- Security decisions must be independent of AI models.
- Customers may inspect and revoke their authorizations.
- Protect operations against duplicate execution.
- Malicious instructions directed at agents must not change their permissions.
- Test unauthorized access, credential expiry, revocation and operation tampering.
- Prevent exposure of sensitive data, credentials and tokens in audit records.

## Dependencies and outstanding validation

Controls will be implemented and verified incrementally under MVP.01, MVP.02 and MVP.05 acceptance criteria. P00.11, P00.14, P01.05 and P01.10 remain applicable. The project will use synthetic data and simulated funds. Advanced production controls, regulatory requirements and detailed configuration will be elaborated in P13–P18.

Conceptual approval does not establish implemented controls, passing tests or production readiness.
