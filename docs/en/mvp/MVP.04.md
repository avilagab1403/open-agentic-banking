# MVP.04 — Codex multi-agent engineering organization

[Español](../../es/mvp/MVP.04.md) · [Index](README.md)

**Status:** Approved · **Option:** C · **Initial record:** December 2026

## Decision

Adopt hierarchical orchestration and specialized teams under human direction, applying P00.07 and P01.10. A coordinator organizes tasks, dependencies, reviews and integration; specialized agents execute bounded assignments. Start with a small number of active agents and expand according to needs and pilot evidence.

## Alternatives considered

| Option | Model |
|---|---|
| A | One generalist agent under human supervision. |
| B | Specialized agents with manual human coordination. |
| C | Hierarchical orchestration and specialized teams. |
| D | Autonomous multi-agent teams by domain. |

## Rationale

Option C seeks to benefit from specialization and parallelism without losing traceability, dependency control or human oversight. Roles represent responsibilities activated as needed, not eight permanent agents or a claim of technical availability.

## Responsibility structure

| Role | Responsibility |
|---|---|
| Product Owner (human) | Vision, priorities, functional decisions and acceptance. |
| A01 | Architecture, technical coordination, dependencies and integration. |
| A02 | Banking core, data model and accounting. |
| A03 | APIs, contracts and integrations. |
| A04 | Identity, authorization and security. |
| A05 | Agentic platform, AI and financial intelligence. |
| A06 | Frontend, external assistant, ERP and back office. |
| A07 | Quality, testing and independent review. |
| A08 | Documentation and publishable technical content. |

## Workflow

1. The Product Owner approves functional scope and priority.
2. A01 decomposes work and records dependencies, scope, permissions, affected files and acceptance criteria.
3. Specialized agents execute independent tasks in parallel where the environment supports it, using isolated branches or workspaces.
4. Changes are submitted as pull requests with automated tests and reproducible evidence.
5. A07 conducts independent review, including functional, technical, accounting and security tests as applicable.
6. A01 coordinates integration and the Product Owner accepts outcomes under approved controls.
7. A08 documents progress, results, limitations and curated lessons.

## Complementary rules

- Record agent instructions and boundaries in AGENTS.md and component-specific instructions when appropriate.
- GitHub is the official source for code, documentation, backlog and evidence.
- Isolate changes and resolve dependencies before concurrent execution.
- No agent may approve critical changes it implemented; retain independent review and human acceptance.
- Keep strategic and functional decisions under human control.
- Record time, costs where observable, errors, rework and quality.
- Publish curated progress and relevant failures without exposing private discussions or sensitive information.
- Expand autonomy only in accordance with evidence.
- Preserve P00.11 restrictions, MVP.03 controls and P00.14 rules.

## Outstanding validation

The multi-agent coordination pilot (Issue #1) must verify actual Codex availability, isolation, parallelism, limitations and evidence before assuming automated orchestration. If a capability is unavailable, disclose the limitation and coordinate tasks through verified mechanisms without simulating results. MVP.05 will establish the initial plan and acceptance criteria; P23 will elaborate the methodology.

Organizational approval does not demonstrate deployed agents, a prepared environment or validated workflows.
