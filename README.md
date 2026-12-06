# Spec-Driven Design (`sdd`)

*This is my personal fork of
[Elephant-Goldfish-Model](https://github.com/google/elephant-goldfish-model)
with no elephants, goldfish, emojis, peanuts, or hay.*

Develop ideas with context and review specifications with fresh-context
independent reviewers. Spec-Driven Design (`sdd`) is an open-source plugin for
Antigravity.

The **Primary Agent** holds your project context and drafts the specification.
**Independent Reviewers** run in isolated subagents via `invoke_subagent`
without the earlier conversation, surfacing unstated assumptions, clarity gaps,
and implementation risks. **You** make the architectural trade-offs and approve
the specification before implementation begins.

The built-in drafting and design-review workflow targets software
specifications. For other documents, choose reviewers and standards with
`/sdd:review-loop`. Bootstrap and drift reporting apply to software codebases.

## Install

Install the complete plugin so skills can read the bundled reviewer personas
under `agents/` and document standards under `resources/document_standards/`.

### Antigravity CLI

```sh
agy plugin install <path-or-repo-url>
```

### Antigravity App and Antigravity for IDEs

Run `/plugin` to install from a local path or repository URL, or see the
[Antigravity setup guide](docs/antigravity.md) for manual installation into
`~/.gemini/config/plugins/sdd/`.

Start a new session after installation. Then choose a starting point:

- **You have an existing design document, README, or PR plan:**
  [review it against the code](#try-a-60-second-review-on-existing-code).
- **You have an idea and no document yet:**
  [write your first design](#try-your-first-design).

## Try a 60-second review on existing code

Review an existing design document, README, or PR plan against the live code. A
review requires an Antigravity session with `invoke_subagent` enabled; see
[Antigravity setup](docs/antigravity.md).

**Review an existing document**

```text
/sdd:review docs/designs/webhooks.md
```

Use the path to your design doc or a PR plan saved as Markdown. Independent
reviewers check architecture altitude, comprehension, design quality, codebase
accuracy, and implementation readiness.

The review runs in stages. Each stage writes its findings to a report file,
starting with `zoom_out_report.md`, and shares the path. Read the report, then
choose whether to continue to the next stage, resolve findings, update the
document manually, or pause the review.

**Check for drift**

```text
/sdd:drift-report docs/designs/
```

The agent compares each document in the folder with the current source code and
writes the differences to a dated file named `YYYY-MM-DD_DRIFT_REPORT.md`. For
each difference, you decide whether to update the document or the code.

## Try your first design

Open your project in Antigravity and pick a feature that involves real design
trade-offs (for example, webhook delivery: retries, idempotency, and dead-letter
handling).

**Explore the idea**

```text
/sdd:brainstorm Add webhook delivery to this project.
```

Discuss requirements and trade-offs with the primary agent. Seven independent
reviewers stress-test the proposal in parallel, and the agent saves the agreed
direction in `concepts_brief.md`. Review the brief and decide whether to proceed
to drafting, refine it further, or keep it for later.

**Draft the specification**

```text
/sdd:draft
```

The agent turns the brief into `design_draft.md`, pausing after each section for
your approval before writing the next one.

**Review the draft**

```text
/sdd:review design_draft.md
```

Use the path returned by `/sdd:draft`. Independent reviewers check the design
across five stages, writing each stage's findings to a report file and waiting
for your decision. Once you approve the design, ask Antigravity to implement it.

See the [workflow guide](docs/getting_started.md) for the full process,
including saving approved specifications under `docs/designs/`.

## How it works

| Role                      | Context                                                                       | Responsibility                                                                                  |
| :------------------------ | :---------------------------------------------------------------------------- | :---------------------------------------------------------------------------------------------- |
| **Primary Agent**         | Your project, requirements, and earlier conversation                          | Explore the problem, draft specifications, resolve review findings, and build approved plans.   |
| **Independent Reviewers** | The target document and explicit review context, without earlier conversation | Catch missing assumptions, unclear requirements, codebase mismatches, and implementation risks. |
| **You**                   | Product goals and real-world constraints                                      | Resolve trade-offs, approve specifications, and own engineering outcomes.                       |

Independent reviews require fresh subagent contexts (`invoke_subagent`). If your
Antigravity environment cannot create them, the review skills stop rather than
running a same-context review. See [Antigravity setup](docs/antigravity.md).

## Choose a skill

Use any skill on its own or in sequence:

| Skill                                        | Command             | Use it to...                                                                     |
| :------------------------------------------- | :------------------ | :------------------------------------------------------------------------------- |
| [Brainstorm](skills/brainstorm/SKILL.md)     | `/sdd:brainstorm`   | Stress-test an idea across 7 lenses and write a concept brief.                   |
| [Draft](skills/draft/SKILL.md)               | `/sdd:draft`        | Turn a brief or notes into a structured design document.                         |
| [Review](skills/review/SKILL.md)             | `/sdd:review`       | Audit a design with independent subagents across five stages.                    |
| [Review loop](skills/review-loop/SKILL.md)   | `/sdd:review-loop`  | Run a custom group of reviewers and standards iteratively.                       |
| [Resolve](skills/resolve/SKILL.md)           | `/sdd:resolve`      | Classify review findings and apply approved document edits.                      |
| [Bootstrap](skills/bootstrap/SKILL.md)       | `/sdd:bootstrap`    | Generate or update package contracts and directory blueprints across a codebase. |
| [Lite](skills/lite/SKILL.md)                 | `/sdd:lite`         | Fast-track small iterations, spec revisions, refactors, and bug fixes.           |
| [Drift report](skills/drift-report/SKILL.md) | `/sdd:drift-report` | Compare checked-in documents against current source code.                        |

## Learn more

- [Documentation index](docs/index.md): core concepts and guide map.
- [Getting started](docs/getting_started.md): full workflow and project layout.
- [Antigravity setup](docs/antigravity.md): installation, delegation mechanics,
  and known limits.
- [FAQ](docs/faq.md): review cost, velocity trade-offs, and common questions.
- [Data handling](docs/privacy.md): local files and privacy boundaries.
- [Testing](TESTING.md): unit tests, linting, and plugin validation.

## License and attribution

Licensed under [Apache 2.0](LICENSE). See [NOTICE](NOTICE) for upstream
attribution.
