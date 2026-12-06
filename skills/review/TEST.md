# Test Plan: Review Skill

Frontmatter and link checks run in `pytest tests/unit` (see [TESTING.md](../../TESTING.md)).

## Protocol Verification Checklist

When evaluating or exploring `review` interactively in chat, verify:

-   **Step 1 (Intake):** Gathers `TargetFile` and optional `ReviewContext`.
    Before the first stage that takes `ReviewContext`, adds linked files inside
    the working directory, asks before adding links that resolve outside it or
    URLs, and saves each URL in `ReviewContext` as a file.
-   **Step 2 (Preset Selection):** Offers the four review presets (interactive,
    consolidated, feature spec only, implementation plan only), or maps an
    explicit `Step` argument to its corresponding preset or individual stage
    subflow.
-   **Step 3 (Semantic Split):** Discovers the split line between Feature Spec
    and Detailed Implementation Plan.
-   **Stage 5 (Initial Zoom Out Review):** Spawns `sdd-zoom-out` and
    `sdd-inventive-catalyst` in parallel via `invoke_subagent` to audit altitude
    and false architectural compromises.
-   **Subflows:** Properly delegates Initial Zoom Out Review, Comprehension
    Test, Critic Review, Intermediate Zoom Out, and Implementation Readiness
    Test.
