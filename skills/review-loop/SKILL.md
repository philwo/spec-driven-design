---
name: review-loop
license: Apache-2.0
disable-model-invocation: true
description: >-
  Executes the iterative independent review loop for Spec-Driven Design (sdd)
  to audit documents against qualitative standards and structural templates,
  and apply approved fixes. Use when reviewing design docs, READMEs, feature
  specifications, implementation plans, or verifying document completeness
  and tone.
metadata:
  logo: assets/icon.svg
---

# Independent Review Loop (Orchestration Driver)

## Overview

This skill drives the iterative multi-agent review loop. It separates two
distinct context roles:

*   **Independent Reviewers (Fresh-Context Auditors)**: Subagents spawned via
    `invoke_subagent` in isolated, zero-history contexts to catch unstated
    assumptions without conversation bias.
*   **Primary Agent (Persistent Resolver)**: The main session holding project
    history to evaluate findings and apply approved edits.

The driver manages argument intake, resolves paths for reviewers and standards,
unconditionally re-parses target line ranges before every iteration, spawns
concurrent independent reviewers directly in parallel, and coordinates with
[resolve](../resolve/SKILL.md) to address findings.

## Delegation

An independent reviewer runs in a fresh context with no parent conversation
history. Spawn each requested reviewer directly in parallel using Antigravity's
`invoke_subagent` tool. Each reviewer is defined in `agents/<file>.md` and
registers under its frontmatter `name` (for example `sdd-zoom-out`). Pass the
resolved absolute paths of the persona file and document standard when
`<plugin-root>` is known, pass prompts verbatim, and wait for all replies. See
[execution instructions](../../resources/execution_instructions.md) and
[antigravity.md](../../docs/antigravity.md).

If `invoke_subagent` is unavailable in the current session, stop and tell the
user that a review in the same context is not an independent review.

## Inputs

The caller or user provides these parameters:

*   **`TargetFile`**: Absolute or relative path to target document.
*   **`SemanticTarget`**: Descriptive targeting string (e.g., *"Target the H4
    block with SS-ID 'S1.12'"*), or `full file`.
*   **`Reviewers`**: List of reviewer names (shortnames or paths).
*   **`Standards`**: Mapping of reviewer names to standard names (shortnames or
    paths).
*   **`ReviewContext`**: A reading list (source files, directories, or
    documentation URLs) fed to reviewers to establish their baseline. An empty
    list from the caller counts as provided; do not ask for it again. Because
    read-only reviewers cannot open URLs, before the first round save the raw
    page of each URL as a new file in the working or artifact directory and pass
    its absolute path instead. If a page cannot be saved, ask the user for a
    local copy and end your turn; if no one can answer, as in a headless run,
    leave it out, tell the user, and keep going.

## Path & Standard Resolution Logic

When resolving names in `Reviewers` and `Standards`:

*   **Reviewer Shortnames**: Map reviewer shortnames (`design_critic` /
    `sdd-design`, `structural` / `sdd-structural`, `style` / `sdd-style`,
    `implementation_readiness` / `sdd-implementation-readiness`,
    `codebase_details` / `sdd-codebase-details`, `comprehension` /
    `sdd-comprehension`, `zoom_out` / `sdd-zoom-out`, `inventive_catalyst` /
    `sdd-inventive-catalyst`) to `agents/{name}.md` and their corresponding
    `sdd-*` subagent type.
*   **Standard Shortnames**: Map standard shortnames (`feature-spec-standard`,
    `implementation-readiness-standard`, `zoom-out-standard`,
    `heilmeier-standard`, `re-implementation-standard`) to
    `resources/document_standards/{name}.md`.
*   **Custom Paths**: If the name contains a slash (`/`), treat it as an
    absolute or workspace-relative path and read it directly.

## Execution Workflow

### Step 1: Intake & Configuration UX

Evaluate the provided inputs (`TargetFile`, `SemanticTarget`, `Reviewers`,
`Standards`, `ReviewContext`).

1.  **Identify Missing Inputs**: Determine which of the required parameters are
    missing.
2.  **Interactive Onboarding**:
    *   If **all** inputs are present, proceed to Step 2.
    *   If **some or all** inputs are missing, interactively prompt the user
        **only for the missing inputs**, one at a time via chat messages.
3.  **Reviewer Recommendations**:
    *   *Feature Specs*: Recommend `design_critic` (mapped to
        `resources/document_standards/feature-spec-standard.md`) and
        `structural` (mapped to `resources/document_standards/feature-spec-standard.md`).
    *   *Implementation Plans*: Recommend `implementation_readiness` (mapped to
        `resources/document_standards/implementation-readiness-standard.md`)
        and `codebase_details`.
4.  **Confirm Configuration**: Display the consolidated plan (Target, Reviewers,
    and mapped Standards) and ask the user to confirm before proceeding.

### Step 2: The Refinement Loop (Iterative Cycle)

Execute the following sequence in a continuous loop:

#### 2.1 Unconditional Target Resolution

Before every iteration, unconditionally re-scan `TargetFile` by reading it and
using the stable `SemanticTarget` string (e.g., locating the target header) to
dynamically determine the updated absolute start and end line numbers. This
ensures accuracy even if the file was edited in prior rounds. (If `full file`
mode is specified, confirm full-file line bounds.)

#### 2.2 Parallel Reviewer Execution

1.  **Direct Parallel Dispatch**: Spawn each requested reviewer subagent in
    `Reviewers` directly in parallel via `invoke_subagent`. Instruct each
    subagent to follow its persona definition (`agents/{name}.md`), audit
    `TargetFile` at the resolved line range against its designated standard in
    `resources/document_standards/`, and consult `ReviewContext`.
    *   Each reviewer produces findings with severity (`[Blocker]`, `[Major]`,
        `[Nit]`), line numbers, discrepancy descriptions, and rationales.
2.  **Consolidate Findings**: Deduplicate and collect all findings across
    reviewers into a single flat `FindingsList`. Give each finding a stable id
    (`<reviewer>-<round>-<n>`) and record its reviewer, severity, and affected
    scope. Track the status (`completed` or `not run`) of every requested
    reviewer.
3.  **Failed Reviewers**: A reviewer that times out, fails, or returns no report
    did not review. Retry it once. If it fails again, record it as **not run**
    in the report. Never count it as a reviewer with zero findings. Any
    requested reviewer without an explicit `completed` status counts as not run.

#### 2.3 Aggregated Resolution Handoff

1.  Pass `TargetFile`, the active line range, and the aggregated `FindingsList`
    to [resolve](../resolve/SKILL.md).
2.  Execute the resolution workflow in the primary agent context:
    *   Categorize findings into `CONTEST`, `ESCALATE`, `PROPOSE FIX`, or
        `DECLINE`.
    *   Save `review_resolution_report.md` with `write_file`.
    *   Present the interactive decision gate (Auto accept, Continue,
        Interactive breakdown).
    *   Apply approved text repairs to `TargetFile` using `edit_file`.

#### 2.4 Iteration Check & Turn Boundary

Fresh reviewers sample differently each round, so a round with zero findings
is rare even when the document improves. Use these rules instead:

*   **Settled findings**: A finding is settled when it is contested or recorded
    without a fix (accepted risk). Keep the settled list across rounds. If a
    new reviewer raises a settled finding again (same affected scope, same
    issue), do not re-open it.
*   **Fixed findings**: An applied fix does not settle a finding. If a later
    reviewer raises the same issue at the same scope, the fix failed or a later
    edit reintroduced the issue. Re-open the finding.
*   **Clean round**: A round is clean when no reviewer raises a Blocker or
    Major finding that is not settled. Nits do not block. A reviewer recorded
    as not run makes the round not clean. Decide this from the review results,
    before you apply the fixes of that round.
*   **Converged**: Two consecutive clean rounds. One clean round is not enough,
    because the next fresh reviewer can find a different gap in the same text.
*   **Cap**: 5 rounds.
*   **Churn**: A new finding is at the scope of an applied fix, and reverting
    that fix would resolve it.

On converged, go to Step 3. On cap or churn, write a short list of the open
findings by severity, then ask the user one question: accept and proceed,
continue past the cap, or return the document to drafting.

**Crucial Turn-Taking Requirement**: After the resolution phase finishes for a
given round, the loop driver **MUST respect the turn-taking checkpoint in
`resolve`**. The driver must remain idle across human turns, only looping back
to Step 2.1 when the user explicitly confirms they wish to run another round of
review.

### Step 3: Output Boundary & Final Checkpoint

Upon completion (converged, cap or churn accepted by the user, or manual halt):

*   **Programmatic Callers**: If running as a subflow of `review`, exit cleanly
    to hand execution back to the parent workflow.
*   **Manual Invocations**: Output a summary of completion in chat: *"The review
    loop has completed after [N] rounds ([converged | accepted at cap |
    halted]). Open findings are in the report. Would you like to proceed to the
    next stage, or do you have any final questions?"*
