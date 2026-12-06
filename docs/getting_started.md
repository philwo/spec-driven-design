# Setup and Workflow Guide

## Runtime Setup

Spec-Driven Design (`sdd`) is packaged as an Antigravity plugin (see
[Antigravity setup](antigravity.md) for installation instructions).

1.  **Skills (`skills/`)**: Eight skills invoked with the `/sdd:` prefix (for
    example `/sdd:brainstorm`, `/sdd:draft`, `/sdd:review`, `/sdd:lite`).
2.  **Reviewer Personas (`agents/`)**: Eight read-only subagent definitions
    invoked by the primary agent via `invoke_subagent` in fresh contexts.
3.  **Resources (`resources/`)**: Shared execution rules and five document
    standards read at runtime.

## Main Workflow

The workflow is flexible rather than rigid. Use whichever skill addresses your
current bottleneck, and skip formal design docs for trivial bug fixes that you
can handle directly or with `/sdd:lite`.

The goal is:

*   Code that does what you intended.
*   Documentation that records why the code is designed that way.

### Core Loop

1.  **`/sdd:brainstorm`**: Clarifies a rough idea through open-ended questions,
    runs seven independent reviewer lenses in parallel, and compiles a
    structured `concepts_brief.md` artifact.
2.  **`/sdd:draft`**: Turns a concept brief (or notes) into a formal Markdown
    design document (`design_draft.md`, finalized into `docs/designs/`),
    pausing after each section for approval.
3.  **`/sdd:review`**: Runs a five-stage independent review of a design document
    using fresh subagents to verify simplicity, self-containment, design
    quality, codebase alignment, and implementation readiness.

    This produces thorough feedback by design. Accept what is useful and
    contest or dismiss what does not apply. A full review of all five stages
    runs at least 10 reviewer subagents, which takes time and tokens; see
    [What does a review cost, and how long does it take?](faq.md#q-what-does-a-review-cost-and-how-long-does-it-take).
4.  **Human Review**: Share the design document in a pull request for human
    review. Automated reviews do not replace team judgment or product
    prioritization.
5.  **Implement**: Implement against the approved design plan. Fix small
    deviations directly; for major architectural changes, update the design doc
    first.

## What to Run Next

When returning to a project, inspect existing artifacts in the working
directory, Antigravity's artifact directory, `scratch/`, and `docs/designs/`.

A file indicates that a step started, not that it finished. Match reports to the
design document you intend to work on.

| Artifact (written by) | Next step |
| :--- | :--- |
| No artifacts or design yet | `/sdd:brainstorm` for a new idea, `/sdd:bootstrap` to document existing code, or `/sdd:lite` for small changes |
| `concepts_brief.md` (`/sdd:brainstorm`) | Review the brief, then run `/sdd:draft` (which can also start from notes or `discussion_summary.md`) |
| `design_draft.md` (`/sdd:draft`) | Continue drafting sections until ready to save as `docs/designs/<feature>.md` |
| `docs/designs/<feature>.md` | Run `/sdd:review docs/designs/<feature>.md` when ready for independent review |
| `zoom_out_report.md`, `comprehension_report.md`, `critic_report.md`, `intermediate_zoom_out_report.md`, `implementation_readiness_report.md`, or `consolidated_review_report.md` (`/sdd:review`) | Check which stage finished. Continue to the next stage, or run `/sdd:resolve` on completed findings |
| `review_resolution_report.md` (from `/sdd:review` or `/sdd:resolve`) without `Status: resolved` | Return to the pending resolution step, or run `/sdd:resolve` on the report |
| `review_resolution_report.md` with `Status: resolved` | Confirm the target document and that all intended review stages completed. Send for human review, then implement after approval |

Before implementing, verify which design is in scope, that no review or
resolution step is pending, and that a human has approved the design.

## Drift Detection

To keep checked-in design documents synchronized with evolving source code, use:

*   **`/sdd:drift-report <dir>`**: Compares each design doc or README in `<dir>`
    against current code and writes discrepancies to
    `YYYY-MM-DD_DRIFT_REPORT.md`. For each discrepancy, decide whether to update
    the document or the code.

## Bootstrapping Existing Codebases

### Recommended Project Structure

```text
path/to/project
|-- .antigravity/              # (optional) project-local skills or rules
|   `-- skills/
|       `-- project-context/   # Custom skill linking key project docs and code paths
|           `-- SKILL.md
`-- docs/
    `-- designs/               # Checked-in design documents
        |-- SITEMAP.md         # Index of design artifacts
        `-- FEATURE.md         # Detailed design specification
```

### Bootstrapping Directory Contracts

`/sdd:bootstrap <path/to/project>` generates, updates, and verifies `README.md`
contracts across a directory tree using bottom-up summarization:

1.  **Leaf Directories (Package Contracts)**: Generate a `README.md` documenting
    each directory's purpose, public interfaces, invariants, side effects, and
    verification command grounded in real source symbols.
2.  **Intermediate Directories (Directory Blueprints)**: Summarize child
    packages and link to verified child contracts.
3.  **Root Directory (Repository Blueprint)**: Compile the root `README.md`
    providing a high-level architectural map of top-level subsystems.

### Optional Project Context Skill

For larger codebases, you can create a lightweight local `project-context`
skill pointing to core modules, architectural invariants, and active design
documents so future sessions can load project context quickly without scanning
the whole repository.
