---
name: write-plans
description: Draft, revise, or track implementation plan files for non-trivial work with sequencing, tradeoffs, unknowns, or risks, including completion evidence, external handoff, and user-requested cleanup of completed plans; use execute-plans for implementation-to-PR delivery.
---

# Writing Plans

This skill owns plan authoring, progress tracking, handoff, and cleanup, not implementation.
For a request to execute a plan, use `execute-plans`, which opens a PR by default after required local checks pass.
Do not infer implementation or publication permission from a request to draft, revise, or track a plan.

Save a drafted plan to a file unless the user requests chat-only output.
Save new plans directly in `/tmp/plans/` as `.md` files by default, without repository subdirectories.
Create `/tmp/plans/` with mode `0700` and use it only if it is a directory owned by the current user, has mode `0700`, and is not a symlink.
The system can clear `/tmp`; use a persistent path if the user requests one.
Update saved plans in place during authorized execution.
Use `<type>_<scope>_<topic>.md`, where `type` describes the work, such as `feat`, `fix`, `refactor`, or `docs`.
The scope is optional; use a module, package, or skill name when useful, or omit it and use `<type>_<topic>.md`.
For a new plan, choose a more specific scope or topic if the filename or its attachment directory is already in use.
Do not use placeholder scopes such as `general` or `misc`.
Separate fields with underscores and use concise lowercase kebab-case within each field; do not include dates in the filename.

## Clarify the Intended Outcome

When drafting or revising a plan, check the request and repository evidence for the user's priorities.
If several outcomes still fit and the choice would change the scope or acceptance criteria, you may use `explore-and-rank` to explain the tradeoffs.
If you rank alternatives, ask which outcome the user wants instead of treating the highest score as their decision.

## Plan Content

For new plans, start from the [implementation plan template](assets/PLAN.md), including for chat-only drafts.
Replace every required placeholder.
Fill optional placeholders only when a value applies; otherwise remove them and any text or markup used only for those fields.
Remove template comments, unused sections, and `(optional)` markers.

Below the plan title, include `Created: YYYY-MM-DD` and `Updated: YYYY-MM-DD`, each on its own line.
Set both fields to the current local date when creating the plan.
Keep `Created` unchanged and set `Updated` to the current local date whenever the plan changes.

Ground the plan in relevant repository evidence and state assumptions or unknowns only when they affect execution or validation.
Always include `Goal`, `Plan`, and `Completion Checklist`.
Use the template's optional sections only when useful.
Use `Architecture` for system boundaries, ownership, data flow, APIs, state, permissions, storage, or deployment.
Include `Rollback / Recovery` for production data, migrations, infrastructure, releases, or public APIs.

## References and Attachments

When drafting or revising, identify the inputs another agent would need to implement or verify the plan without this conversation.
In `References`, state what to follow or ignore in each input, such as using a prototype's layout but not its colors.
Cite stable repository files by repository-relative path instead of copying them.
For chat-only plans, cite or describe the inputs in chat without creating files.

For saved plans, copy only required inputs that might otherwise change or disappear, such as a selected prototype, uploaded image, or sample dataset.
Create `<plan-stem>.assets/` beside the plan only when a copy is needed.
Do not use symlinks for attachment files or directories.
Link attachments relative to the plan, for example `[Prototype](./feat_dashboard.assets/index.html)` in `feat_dashboard.md`.
Preserve the original format and the relative paths of required local dependencies.
For example, keep an interactive HTML draft with its stylesheets, scripts, and images, not just a screenshot or localhost URL.

On revision, update affected copies and links without modifying originals or overwriting unrelated files.
Verify that each attachment link resolves from the plan's directory and the copy works without the original temporary files or preview server.
If a required input cannot be preserved or verified, record how to recover it and block only the tasks that depend on it.

## Tasks

When drafting or revising, preserve the phases, order, dependencies, and deliverables the user specified unless the user approves a change.
Group technical tasks under the relevant phase or deliverable instead of replacing the requested structure.
List shared prerequisites once and reference them where needed.
For each deliverable, specify checks that verify its acceptance criteria and rule out explicitly excluded alternatives.

Use dependency-ordered Markdown checkboxes that each name one action, its object, expected result, and acceptance evidence.
Use checkboxes in `Plan` and `Completion Checklist` only for work the agent can perform with available tools, safely prepared dependencies, and granted authorization.
Keep checks in scope when the agent can safely prepare their environment; do not classify work by test type alone.
Turn material unknowns into early discovery tasks.
State which later tasks depend on the answer and which can proceed independently.
If an external prerequisite prevents safe progress, keep the deliverable in its phase and mark dependent tasks as blocked.
Link those tasks to the specific action needed in `External Handoff`.

## External Handoff

Put actions that require human intervention or are otherwise outside the agent's capabilities or authorization in `External Handoff`, using the template's bullets instead of checkboxes.
This includes human-operated physical-device tests, subjective visual or usability acceptance, unavailable platform or native UI checks, account-owner actions such as MFA and credential setup, unauthorized external or costly operations, and external approvals or upstream dependencies.
Create agent tasks to prepare available evidence, such as before/after captures for visual review, and the handoff, not to wait for another actor.
Record acceptance explicitly required by the user or higher-priority instructions as an external gate, even when it blocks completion.
Do not add a user acceptance gate merely to close the coding plan.
External handoff does not authorize external writes, costly operations, or requests for secrets in chat.

## Present the Plan

Lead with the goal and what will change for users, operators, or maintainers.
When revising a plan, explain which new evidence or requirement changes the approach or acceptance checks.
Unless the user requests another format, use a short `diff` block with `-` for current behavior and `+` for expected behavior, and label it as a summary, not a patch.
Pair the summary with one compact Mermaid diagram when the diagram clarifies relationships the summary alone does not show.
Choose the diagram type that fits the change, such as an architecture diagram for components and dependencies, a sequence diagram for message order, or a flowchart for steps and decisions.
Show shared context once when practical, and label proposed additions, changes, or removals in the diagram.
Use color or dashed lines only as a secondary cue, without changing the diagram type's normal arrow meanings.
Name any external prerequisite that must be met for the expected change to take effect, and describe the change as expected, not verified.

## Tracking and Completion

While tracking authorized implementation:

- Report progress by requested deliverable, separating completion of the authorized scope from completion of the whole plan.
  Do not count a placeholder as a finished deliverable unless the user explicitly requested the placeholder itself.
- Check a task only after its acceptance method passes, adding concise evidence when completion is not obvious from repository state.
- Leave failed or unavailable agent checks open; use External Handoff only for work outside the agent's capabilities or authorization.
- Mark genuinely inapplicable tasks as `- [x] Not applicable: <reason>` and reopen tasks whose evidence is invalidated; lack of access is not evidence that a check passed or is inapplicable.
- Keep change-caused failures and unresolved implementation correctness or safety questions blocking; an unavailable external check alone is not evidence of an implementation defect.
- For unrelated baseline failures, record evidence and follow repository policy without waiving mandatory gates on your own.
- Track only the current saved plan without inspecting or altering unrelated plans; for a chat-only plan, show updated checkboxes and evidence in chat.

Declare agent-plan completion only when every task and completion check has valid evidence, required gates pass or have an authorized exception, material unknowns and risks have a clear disposition, and external handoff preparation is complete.
Agent-plan completion does not establish product acceptance or release readiness.
Report verified work, unverified external checks, release restrictions, and the retained handoff location when applicable.

## Saved Plan Retention

Keep saved plans and their attachments by default, even after a successful PR.
Only consider deletion if the user explicitly requests deletion of that specific plan.
Before cleanup, reread the entire current file, including phases and deliverables described in prose, tables, or appendices.
If any phase is deferred, blocked, out of scope, incomplete, or unclear, keep the plan intact and report its path and the remaining work.
Checked boxes and a handoff summary do not replace unfinished work.

Never delete a chat-only plan or a saved plan with missing completion evidence.
For an authorized deletion, verify that the whole plan meets the completion criteria above.
Preserve unresolved external items in a retained repository document or an explicitly requested chat-only handoff before deletion.
Prefer an existing acceptance or operations document; do not require a new file or issue for every plan.
Approval to delete the plan does not include its attachments.
Delete only explicitly approved plan files or attachment copies and report their paths.
Never delete original inputs.
