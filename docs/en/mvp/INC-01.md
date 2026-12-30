# INC-01 — Technical bootstrap

[Español](../../es/mvp/INC-01.md) · [MVP plan](MVP.05.md)

**Status:** initial implementation under review. Linked to issue #11.

## Scope

Three minimal components: .NET core, Python agent service and React channel shell. This is a startup foundation, not an implemented banking use case. Health routes verify process liveness only and do not attest to identity, authorization, data access or production readiness. No financial APIs, real customers or real funds.

## Intended execution

Requirements: Docker and Docker Compose with authorized access to images and dependencies. From the repository root:

```sh
docker compose config
docker compose up --build -d
python3 scripts/smoke.py
docker compose down
```

| Component | Local address |
|---|---|
| Core | http://127.0.0.1:8081/health |
| Agentic platform | http://127.0.0.1:8082/health |
| Test channel | http://127.0.0.1:8083/ |

Ports bind to loopback only. Do not expose the environment publicly.

## Verification and next steps

CI proposes building containers and running HTTP startup and financial-endpoint absence checks. Local .NET and Docker execution was unavailable during initial preparation; no build or integrated test is asserted until evidence is available.

The Python service passed two unit tests and a local HTTP request. Frontend compilation could not run because dependencies are absent; a reviewed npm lockfile and clean dependency resolution remain pending before increment acceptance. Base images currently use version tags and require pinning and reproducibility assessment.

INC-02 will incorporate PostgreSQL, Keycloak, authentication, resource-level authorization and revocable consent before exposing synthetic banking information. Environment validation and the Codex pilot in Issues #1 and #2 remain pending. Acceptance requires independent review and human decision.

## Multi-agent engineering evidence

Three independent engineering tasks (core, agent service and channel) and a separate review were performed using development-session agents. A07 verified the two Python tests, file syntax, loopback ports and scope without financial operations. Unit tests were added to CI and startup retries to the channel. Integrated validation and the npm lockfile remain pending. This exercise does not yet demonstrate the dedicated Codex Cloud pilot or persistent orchestration.
