<!-- Copyright 2026 Google LLC. SPDX-License-Identifier: Apache-2.0 -->

# Data Handling

Spec-Driven Design (`sdd`) is a local collection of Antigravity skills,
read-only reviewer personas, and document review standards. It does not operate
a hosted service, database, analytics client, or telemetry endpoint, and it does
not require a separate account or credentials.

## Inputs and Outputs

Antigravity reads the project files, design documents, prompts, and explicit
review context supplied for the active task. Provide only the files needed for
the review.

Skills write briefs, design documents, checklists, README contracts, and review
reports to your workspace or Antigravity's artifact directory. Outputs can quote
or summarize input files and persist locally until you delete them.

## Processing and External Services

Antigravity processes prompts, files, model responses, and subagent calls under
your configured Antigravity account and model provider settings.

`/sdd:bootstrap` can run local discovery commands and an existing
project-configured formatter. Inspect and authorize shell commands through
Antigravity's normal permission controls. This plugin declares no MCP servers
and installs no permission-approval hooks.
