# Spec-Driven Design (`sdd`)

## Find the right document

| Location | Purpose |
| :--- | :--- |
| [Getting started](getting_started.md) and [FAQ](faq.md) | Workflow overview, artifact handoffs, and everyday usage. |
| [Antigravity setup](antigravity.md) | Installation, subagent delegation, and known limits. |
| [Shared runtime resources](../resources/README.md) | Authoritative execution rules and document review standards. |
| [Data handling](privacy.md) | Local file boundaries and privacy considerations. |
| [Testing playbook](../TESTING.md) | Unit tests, linting, and `agy plugin validate` checks. |

`docs/` explains the system to users and maintainers. `resources/` holds the
authoritative rules that Antigravity loads at runtime. Link to `resources/`
instead of duplicating policy text in prose guides.

## Core Philosophy

Spec-Driven Design (`sdd`) separates context-rich authoring from fresh-context
independent review, keeping humans in charge of architectural decisions.

### Context-Rich Authoring (Primary Agent)

When designing a change, you want an assistant that understands the full picture:
system history, user journeys, architectural boundaries, and earlier trade-offs.
Code alone rarely captures why a system was built a certain way. Providing
structured repository documentation and iterating interactively lets the primary
agent help explore options, challenge assumptions, and draft thorough
specifications quickly.

### Independent Review (Fresh Subagents)

Language models are non-deterministic and prone to anchoring on their own prior
reasoning. Asking the same conversation session to critique a plan it just wrote
leaves blind spots intact. Spawning fresh, read-only subagents with zero prior
conversation history forces the document to stand on its own: missing
definitions, unstated prerequisites, codebase contradictions, and vague
implementation steps surface before code is written.

### Human Ownership

AI is a tool, not a decision-maker. Engineers guide design discussions, resolve
trade-offs, approve specifications, and verify results. Spec-Driven Design
explicitly pauses at human consensus gates so responsibility remains with the
author and team.

### Expected Benefits

*   **Lower rework:** Front-loading architectural alignment and edge-case
    discovery reduces downstream review churn.
*   **Higher accuracy:** Explicit interfaces, invariants, and file-level
    implementation plans reduce ambiguity during implementation.
*   **Better team documentation:** Checked-in specifications and package
    contracts accelerate onboarding, handoffs, and incident triage.

## Guides

*   [Getting Started](getting_started.md): Installation and core workflow.
*   [Antigravity Setup](antigravity.md): Plugin installation and delegation mechanics.
*   [Frequently Asked Questions (FAQ)](faq.md): Review cost, velocity, and usage patterns.
*   [Data Handling](privacy.md): Local workspace and artifact boundaries.
