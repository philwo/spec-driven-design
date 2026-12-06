# Antigravity Setup and Architecture

Spec-Driven Design (`sdd`) is built exclusively for Antigravity. All skills in
`skills/`, read-only reviewer personas in `agents/`, and shared rules and
standards in `resources/` load from root `plugin.json`.

## Install

Install the complete plugin. Copying `skills/` alone breaks `sdd`, because
skills read `agents/` and `resources/document_standards/` at runtime.

| Surface | Install | Support Status |
| :--- | :--- | :--- |
| Antigravity CLI (`agy`) | `agy plugin install <path-or-repo-url>` | Supported |
| Antigravity App | Run `/plugin` or install manually into `~/.gemini/config/plugins/sdd/` | Supported |
| Antigravity for IDEs (VS Code extension) | Run `/plugin` or install manually into `~/.gemini/config/plugins/sdd/` | Supported |
| Antigravity IDE (standalone) | Not supported for independent reviews | Unsupported (lacks `invoke_subagent`) |

### Manual Installation

The Antigravity App and Antigravity for IDEs share the global plugin directory
`~/.gemini/config/plugins/<name>/`. For a fresh manual installation without
`agy plugin install`, copy the runtime files into `~/.gemini/config/plugins/sdd/`
(remove an existing directory first so obsolete files do not remain):

```sh
rm -rf ~/.gemini/config/plugins/sdd
mkdir -p ~/.gemini/config/plugins/sdd
cp -R plugin.json README.md LICENSE NOTICE skills agents resources docs assets ~/.gemini/config/plugins/sdd/
```

Reload the window (or restart the Antigravity App), then confirm that `sdd`
appears in the plugin list and its eight skills (`/sdd:brainstorm`,
`/sdd:draft`, `/sdd:review`, `/sdd:review-loop`, `/sdd:resolve`,
`/sdd:bootstrap`, `/sdd:lite`, `/sdd:drift-report`) are available.

## Plugin Layout

Root `plugin.json` is the single manifest for Antigravity:

*   **Skills (`skills/<name>/SKILL.md`)**: Eight user-invoked skills
    (`disable-model-invocation: true`), namespaced under `/sdd:<name>`.
*   **Reviewer Personas (`agents/*.md`)**: Eight read-only independent reviewer
    subagents registered under `sdd-*` names (`sdd-zoom-out`, `sdd-design`,
    `sdd-comprehension`, `sdd-structural`, `sdd-style`, `sdd-codebase-details`,
    `sdd-implementation-readiness`, `sdd-inventive-catalyst`).
*   **Shared Resources (`resources/`)**: Shared execution rules
    ([execution_instructions.md](../resources/execution_instructions.md)) and
    five document standards under `resources/document_standards/`.

Validate the plugin locally at any time:

```sh
agy plugin validate --strict .
```

## Subagent Delegation and Isolation

Antigravity runs plugin-bundled subagents in `agents/*.md` with read-only tools.
Because bundled reviewers cannot write files or spawn nested subagents:

*   **Direct parallel dispatch**: For `/sdd:brainstorm`, `/sdd:review`, and
    `/sdd:review-loop`, the primary agent spawns all reviewers for a stage
    directly in parallel via `invoke_subagent`, collects their replies,
    deduplicates findings, and writes reports with `write_file`.
*   **Bootstrap workers**: `/sdd:bootstrap` defines read-only `codebase-scout`
    subagents (and optional writable `bootstrap-worker` subagents when `> 5`
    pruned directories are present) via `define_subagent`, or runs sequentially
    from the primary agent if `define_subagent` is unavailable.
*   **No same-context fallback for reviews**: An independent review requires a
    fresh subagent context. If `invoke_subagent` is unavailable (such as in
    standalone Antigravity IDE), `/sdd:brainstorm`, `/sdd:review`,
    `/sdd:review-loop`, and `/sdd:lite` review steps stop rather than running
    in the same conversation.

### Known Context Boundary

Fresh subagent delegation isolates parent conversation turns. It does not
guarantee that workspace-level instruction files (such as project `AGENTS.md`
or `GEMINI.md`) are excluded from child contexts. Keep stable workspace
conventions in instruction files, and state assumptions that reviewers must
challenge explicitly in the design document or review criteria.

## Artifact Directory

Skills write briefs, drafts, checklists, and review reports to the working
directory or Antigravity's conversation artifact directory. Commit approved
specifications under `docs/designs/` so teammates and future sessions share the
same versioned files. Keep scratch drafts and intermediate review reports out
of version control until approved.
