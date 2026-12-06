# Test Plan: Brainstorm Skill

Frontmatter and link checks run in `pytest tests/unit` (see [TESTING.md](../../TESTING.md)).

## Protocol Verification Checklist

When evaluating or exploring `brainstorm` interactively in chat, verify:

-   **Step 1 (Open-Ended Clarification & Gate):** Drills down into rough
    concepts using open-ended chat questions (without `ask_question` or
    multiple-choice lists) and enforces a user readiness checkpoint gate before
    subagent invocation.
-   **Step 2 (Upstream Multi-Lens Ideation):** Dispatches the 7 specialized
    independent reviewer lenses in parallel via `invoke_subagent`
    (Contrarian/YAGNI, Cost/Quota Economics, UX Ergonomics, Migration &
    Compatibility, Observability & SRE, Tech Debt & Maintenance, Inventive
    Catalyst).
-   **Step 3 & 4 (Concept Brief Deliverable & Handoff):** Compiles and saves the
    synthesized `concepts_brief.md` artifact for user review and handoff to
    `/sdd:draft`.
