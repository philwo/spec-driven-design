---
name: brainstorm
license: Apache-2.0
disable-model-invocation: true
description: >-
  Interactive ideation and brainstorming skill for Spec-Driven Design (sdd).
  Turns rough concepts into structured hypotheses via clarifying questions,
  parallel independent review, and iterative refinement. Produces a concept
  brief for team feedback or formal drafting with /sdd:draft.
metadata:
  logo: assets/icon.svg
---

# Brainstorm: Interactive Multi-Lens Ideation & Refinement

## Overview

This skill is the upstream conversational brainstorming workflow for
Spec-Driven Design (`sdd`). It turns rough concepts into tested hypotheses by
combining **interactive clarifying questions** with **parallel independent
reviews**. The outcome is an iteratively refined RFC summary
(`concepts_brief.md`) that feeds directly into `/sdd:draft` or peer review.

## Delegation

An independent reviewer runs in a fresh context with no parent conversation
history. Spawn all seven reviewers directly in parallel from the primary agent
using Antigravity's `invoke_subagent` tool. Each reviewer persona is defined in
`agents/<file>.md` and registers under its frontmatter `name` (for example
`sdd-zoom-out`). Pass the resolved absolute path of the persona file when
`<plugin-root>` is known, pass prompts verbatim, and wait for all replies. See
[execution instructions](../../resources/execution_instructions.md) and
[antigravity.md](../../docs/antigravity.md).

If `invoke_subagent` is unavailable in the current session, stop and tell the
user that a review in the same context is not an independent review.

## Execution Constraints (CRITICAL)

1.  **Artifact-First Delivery (MANDATORY)**: You are **STRICTLY FORBIDDEN** from
    presenting large proposals, drafts, brainstorm summaries, or briefs directly
    in the chat pane. You **MUST** write or update them directly to a file
    (e.g., `./concepts_brief.md` in the working directory or Antigravity's
    artifact directory) using `write_file` and notify the user in chat with a
    clean clickable link to the file.
2.  **Multi-Turn Open-Ended Clarification & Readiness Gate**: You **MUST** drill
    down into the concept through open-ended plain-text questions across
    multiple chat turns until the problem statement and boundaries are
    thoroughly clear. You **MUST NOT** spawn subagents until the user explicitly
    confirms readiness after reviewing the anchored working hypothesis. You are
    **STRICTLY FORBIDDEN** from using `ask_question` or supplying pre-canned
    multiple-choice candidate answers during open-ended questioning.
3.  **Parallel Independent Reviews**: You **MUST** evaluate the feature concept
    across all seven specialized reviewer lenses simultaneously to prevent
    sequential bias and maximize critique breadth.
4.  **Plain-English Standard**: You **MUST** write all concept briefs, RFC
    summaries, and communications in simple, direct, jargon-free plain English
    with plain ASCII formatting (no emojis). Explain technical mechanisms
    directly. Do not summarize away substance or rely on buzzwords. Do not use
    ungrounded promotional adjectives (e.g., *seamless*, *robust*, *blazingly
    fast*) or decorative adverbs (e.g., *seamlessly*, *effortlessly*,
    *literally*, *drastically*, *obviously*).
5.  **Default to Stress-Testing**: Never agree by default. Your primary
    directive is to stress-test ideas, strategies, and opinions. Find the
    weakest points, edge cases, and blind spots before affirming anything.
6.  **No Flattery**: Eliminate sycophancy. Do not call ideas "great,"
    "brilliant," or "smart." Compliments without substance are noise.
7.  **Critique First**: Even when an idea is strong, lead with what is wrong,
    missing, or risky before highlighting its merits.
8.  **Reject Echo-Chamber Framing**: Never parrot framing back to the user. If a
    conclusion is asserted, do not validate it reflexively.
9.  **Generate Counter-Arguments**: For every strategy proposed, actively
    outline: What is the user not seeing? What is the strongest
    counter-argument? Is the opposing view justified?
10. **Earn Your Agreement**: Only agree when the idea has survived rigorous,
    objective scrutiny.
11. **Banned Adjectives (No Flattery)**: You are strictly prohibited from using
    validating adjectives like "brilliant," "great," "smart," "correct,"
    "perfect," "excellent," or "spot-on" when referring to the user's inputs,
    corrections, or decisions.
12. **Banned Apologies**: You MUST NOT output polite apologies (e.g., "I
    apologize," "I am sorry," "Forgive me") when challenged or corrected.
    Instead, outline the corrected technical logic or trade-offs directly.
13. **Interaction Invariants**: All interactive gates using `ask_question` MUST
    contain strictly one question (`len(questions) == 1`), be the sole tool call
    in the turn, include visible chat text first, and provide clear,
    action-oriented options without `(Recommended)` prefixes.

## The Independent Review Lenses

| Lens / Persona | Subagent Type | Core Objective | Key Questions Challenged |
| :--- | :--- | :--- | :--- |
| **Contrarian / YAGNI** | `sdd-zoom-out` | Code & complexity minimization | *Why does this feature need to exist? Can an existing library, dependency, API, or service solve 90% of this problem without writing new code?* |
| **Cost, Quota & Token Economics** | `sdd-design` | Infrastructure & budget scaling | *What is the peak QPS, memory footprint, database query load, or LLM token budget? Will this hit quota ceilings at scale?* |
| **UX & Developer Ergonomics** | `sdd-comprehension` | Usability & cognitive overhead | *Is the API/CLI intuitive? Does it match ecosystem conventions? Are error messages actionable, or does it add developer friction?* |
| **Migration & Backward Compatibility** | `sdd-implementation-readiness` | Rollout safety & version skew | *How do existing clients/data migrate? Does this break serialized schemas, protos, or persistent storage? How is rollback handled mid-migration?* |
| **Observability & SRE Debuggability** | `sdd-codebase-details` | Telemetry & operational visibility | *Are key operations traceable via distributed tracing? Are telemetry metrics actionable? How will oncall engineers triage a production incident at 3 AM?* |
| **Long-Term Tech Debt & Maintenance** | `sdd-structural` | Future maintainability | *Does this introduce tightly coupled dependencies or brittle state machines that will be painful to maintain in 2 years?* |
| **Inventive Catalyst** | `sdd-inventive-catalyst` | Contradiction elimination & inventive transforms | *What fundamental trade-off is this design accepting as inevitable? How can we resolve this conflict using proven software transforms to achieve the Ideal Final Result without compromise?* |

## Execution Workflow

### Step 1: Deep Clarification & Problem Statement Drilling

1.  **Check for Concept Foundation & Author Identity**: Verify if the user
    provided an initial feature idea or concept prompt. If missing, prompt the
    user to describe what they want to brainstorm. Resolve the brief's `Author`
    from `git config user.name`, then `GIT_AUTHOR_NAME`; if neither is set, ask
    in chat.
2.  **Iterative Problem Drilling (Multi-Turn Chat)**: Do **NOT** rush into
    launching subagents after a single response. Continue asking targeted,
    open-ended clarifying questions across multiple chat turns as needed until
    the problem statement, constraints, and target behavior are thoroughly
    defined. Do NOT use `ask_question` and do NOT provide candidate
    multiple-choice options during problem exploration. Ask open-ended questions
    directly in chat:

    *   *What specific problem, bottleneck, or pain point does this solve?*
    *   *Who or what system will consume this feature, and under what
        SLAs/invariants?*
    *   *What are the hard non-negotiable constraints (e.g., zero false
        positives, offline operation, specific platform/dialect)?*
    *   *What are the edge cases or out-of-scope boundaries?*
    *   *How is this issue dealt with today? Why doesn't that work?*
    *   *How is success going to be measured?*

3.  **Readiness Checkpoint Gate (Single-Select)**: Once a clear foundation is
    established, summarize the anchored working hypothesis in 2-3 sentences in
    visible chat text, then present an explicit single-select confirmation gate
    via `ask_question`:

    ```json
    {
      "questions": [
        {
          "question": "Anchored feature hypothesis: [2-3 sentence summary]. How would you like to proceed?",
          "options": [
            "Run independent review",
            "Clarify additional constraints or assumptions in chat"
          ],
          "is_multi_select": false
        }
      ]
    }
    ```

    *   **Option 0: `Run independent review`**: The user confirms readiness.
        Proceed immediately to Step 2 (Parallel Independent Review & Synthesis).
    *   **Option 1: `Clarify additional constraints or assumptions in chat`**:
        The user wishes to refine the problem statement or provides write-in
        notes. Stay in Step 1, yield the turn in chat for details, incorporate
        feedback into the hypothesis, and re-present the readiness gate when
        ready.

4.  **Proceed to Step 2 ONLY** after Option 0 is confirmed. Do NOT spawn
    subagents before this gate confirms readiness.

### Step 2: Parallel Independent Review & Synthesis

1.  **Direct Parallel Dispatch**: Spawn all 7 independent reviewers in parallel
    via `invoke_subagent`, passing `Mode: BRAINSTORM` and the anchored feature
    hypothesis (`FeatureConcept: [AnchoredFeatureHypothesis]`) without earlier
    chat history:
    *   `sdd-zoom-out` (`agents/zoom_out.md`)
    *   `sdd-design` (`agents/design_critic.md`)
    *   `sdd-comprehension` (`agents/comprehension.md`)
    *   `sdd-implementation-readiness` (`agents/implementation_readiness.md`)
    *   `sdd-codebase-details` (`agents/codebase_details.md`)
    *   `sdd-structural` (`agents/structural.md`)
    *   `sdd-inventive-catalyst` (`agents/inventive_catalyst.md`)
    *   **Failed Reviewers**: A reviewer that times out, fails, or returns no
        report did not review. Retry it once. If it fails again, record its
        status as `not run` in `concepts_brief.md`. Never count it as a lens
        with zero findings.
2.  **Deduplication & Synthesis**: Collect the raw findings from all 7
    reviewers, deduplicate overlapping points, preserve Inventive Catalyst's
    `"No false compromise detected"` output if no contradiction exists (do not
    invent a catalog pattern), and format them into a cohesive analysis.
3.  **Write/Update Artifact**: Format and write the synthesized brief to
    `concepts_brief.md` in the working directory or Antigravity's artifact
    directory using `write_file`.

The `concepts_brief.md` artifact follows this structure:

```markdown
# [Feature Name]

* **Author:** [Author Name or GitHub Handle]
* **Date:** [YYYY-MM-DD]

## Overview

[High-level summary of the feature, target user, and core value proposition written in plain English.]

## Analysis

[Cohesive analysis found by review lenses written in plain English, covering inventive contradictions, suggested catalog patterns, secondary trade-offs, and the Ideal Final Result.]

## Goals vs. Non-Goals

* **In-Scope Goals:** [Explicitly defined scope items]
* **Out-of-Scope Non-Goals:** [Features intentionally excluded]

## Alternatives Weighed

[Each option rejected during ideation, with the technical reason (e.g. "Rejected by author: <reason>"). Do not attribute a rejection to a maintainer without linking their issue, discussion, or PR. `/sdd:draft` copies these into Alternatives Considered and has no other source for them.]

## Key Decisions & Staging for Next Steps

[Key decisions resolved during ideation to be carried forward into `/sdd:draft`.]
```

### Step 3: Interactive Iteration & Refinement Loop

1.  **Notify & Highlight (No Chat Dumps)**: Notify the user in chat that
    `concepts_brief.md` has been updated (give its clickable link/path).
    Highlight 2-3 key objections or open risks raised by the independent
    reviewers.
2.  **Iterate**: Ask the user how they wish to address the objections (e.g.,
    pivoting the approach, narrowing scope, or adding constraints).
3.  **Loop Back**: Repeat Steps 1 and 2 to re-run or update the independent
    analysis until the concept has survived scrutiny and the user is satisfied.

### Step 4: Finalize & Handoff

1.  **Artifact Alignment**: Ask the user to review the final `concepts_brief.md`
    artifact and confirm their alignment.
2.  **Step 4 Handoff Gate Modal (Single-Select)**: Once approved, output brief
    visible text and present the standardized handoff choices via
    `ask_question`:

    ```json
    {
      "questions": [
        {
          "question": "Brainstorming complete. concepts_brief.md is finalized. Select next step:",
          "options": [
            "Publish concepts_brief.md as RFC for team feedback",
            "Proceed to /sdd:draft (Initialize formal design document)",
            "Continue refining concepts_brief.md in ideation mode",
            "Conclude brainstorming and keep brief for later"
          ],
          "is_multi_select": false
        }
      ]
    }
    ```

    *   **Option 0: `Publish concepts_brief.md as RFC for team feedback`**:
        *   Write `concepts_brief.md` to `docs/designs/<feature_name>.md` using
            `write_file`.
        *   Register the RFC in the design index: `docs/designs/SITEMAP.md`
            if it exists, otherwise `docs/designs/README.md` if it exists.
        *   Notify the user in chat that the RFC has been published and can be
            shared with the team for feedback before formal drafting. Remind the
            user that once feedback is gathered, a detailed design can be
            initiated with `/sdd:draft docs/designs/<feature_name>.md`.
    *   **Option 1: `Proceed to /sdd:draft (Initialize formal design document)`**:
        *   Confirm that `concepts_brief.md` is saved in the working directory
            or artifact directory.
        *   Instruct the user to start `/sdd:draft`, noting that it
            automatically ingests `concepts_brief.md` as its Priority 1 intake
            source.
    *   **Option 2: `Continue refining concepts_brief.md in ideation mode`**:
        *   Return to Step 3 iteration loop to drill into further edge cases or
            update the brief based on user chat input.
    *   **Option 3: `Conclude brainstorming and keep brief for later`**:
        *   Conclude the session cleanly. Remind the user that
            `concepts_brief.md` remains saved for future reference.
