# FAQ

#### Q: Are there alternatives?

**A**: Yes. Spec-Driven Design (`sdd`) is one structured way to pair
context-rich drafting with independent subagent review. Use whichever workflow
fits your codebase and team; regardless of the tool, engineers own the outcomes.

#### Q: What concrete artifacts does `sdd` produce?

**A**: Three core deliverables:

*   **Design Document**: A peer-reviewed technical specification capturing
    intent, invariants, alternatives considered, and architectural direction.
*   **Implementation Plan / Checklist**: Explicit files to create, modify, or
    delete, concrete behavior changes, and verification steps.
*   **Repository Contracts**: Colocated Markdown documentation (`README.md`
    package contracts and directory blueprints) providing structured context for
    future engineering work.

#### Q: Will extra design documentation create a review bottleneck?

**A**: It can if applied indiscriminately. Reserve full `/sdd:brainstorm` ->
`/sdd:draft` -> `/sdd:review` loops for uncertain, high-risk, or cross-cutting
changes. Use `/sdd:lite` or direct edits for routine, well-understood tasks.

#### Q: Does this workflow slow down development?

**A**: It depends on the change. Design and independent review add upfront time
and rarely pay off for trivial changes. For complex or risky changes, exposing
missing assumptions and architectural dead-ends before writing code reduces
rework. Measure usefulness against your own tasks.

#### Q: What does a review cost, and how long does it take?

**A**: This answer covers the full review (`/sdd:review`); for small changes,
use `/sdd:lite`. Each reviewer runs as a fresh Antigravity subagent via
`invoke_subagent`, and most also read a document standard. Cost scales with:

*   **Reviewers and stages**: A full review runs five stages, numbered 5 to 9
    in `review`, sequentially. Reviewers within the same stage run in parallel.
    For a design with an implementation plan, the
    `Consolidated report with all review rubrics` preset (uninterrupted mode)
    runs each stage once: 10 reviewer subagents. A design with no
    implementation plan gets Stages 5 to 8 only: 7 reviewers.
    The `Interactive review with all review rubrics` preset pauses after each
    stage and runs Stages 7 and 9 through `review-loop`. Each round of that
    loop starts the stage's 3 reviewers again; it asks you before each new round
    and finishes after two clean rounds in a row. It also stops and asks you at
    5 rounds, where you can choose to continue, and on churn, when a new finding
    sits where a fix was applied and undoing that fix would resolve it. Stages
    5, 6, and 8 can run once more after the design changes, and Stages 7 and 9
    can run their whole loop once more. An interactive review can therefore
    start many more than 10 reviewers, depending on your choices.
*   **Retries**: Any reviewer that fails or times out is retried once.
*   **Design and context size**: Every reviewer reads the target document.
    Reviewers in every stage except Stage 6 also read `ReviewContext` (files
    you pass, workspace-internal linked files, and any approved external files
    or saved URLs). Some reviewers also search the codebase.
*   **Primary session**: The primary Antigravity session dispatches reviewers,
    consolidates stage reports, runs `resolve`, and waits for your input at each
    checkpoint.

If a run stops early due to usage limits or interruptions, resume individual
stages later with the `Step` parameter of `/sdd:review` (stage numbers `5` to
`9`).

For small, well-understood changes, use [SDD Lite](../skills/lite/SKILL.md)
(`/sdd:lite`) instead of a full five-stage review.

#### Q: Is expecting a design document to be complete enough for a zero-context implementer realistic?

**A**: Often for well-scoped features, though LLMs remain non-deterministic.
Treat implementation output the same way you review a teammate's patch: verify
with tests, apply small point fixes directly, and revise the specification if
the implementation reveals a design flaw.

#### Q: Should I open large pull requests?

**A**: No. Keep pull requests focused and reviewable, just as in standard
software engineering.

#### Q: How can I share a review example safely?

**A**: `sdd` writes files locally and never transmits data on its own (see
[data handling](privacy.md)). Before sharing any excerpt or report externally,
scrub secrets, credentials, internal URLs, personal names, and private code.
