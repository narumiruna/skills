# Skills

Reusable agent skills for coding, writing, and design. This repo is organized for Codex-first workflows and can also be installed as a standard skills repo.

## 🚀 Quick Start

The `./skills/` directory is my global skill collection. `just install` links
it to `~/.agents/skills/`. To install the collection globally without a local
checkout, run:

```shell
npx skills add narumiruna/skills/skills --global
```

Open Codex and run `/skills` to inspect what was installed. Invoke a skill explicitly with `$skill-name`, or describe the task normally and let Codex choose a match.

## 📦 Install

### Standard install with `npx skills`

When using `npx skills`, install the `skills/sim/` group separately if needed.
`just install` includes it.

```shell
npx skills add narumiruna/skills/skills/sim --global
```

### Local checkout with a directory symlink

Use this when you want `~/.agents/skills` to track a local checkout. Install
[just](https://just.systems/) and Bash. The installer uses Bash for path checks
and supports macOS BSD `ln` and GNU `ln`; no additional Coreutils installation
is required. Then run:

```shell
just install
```

This creates one symlink, `~/.agents/skills`, pointing to this checkout's entire
`skills/` directory. GNU Stow is not required.
Running `just install` again leaves the same link unchanged. The
recipes call [`scripts/manage-skills.sh`](scripts/manage-skills.sh) to manage
the symlink.

Installation refuses to replace a directory that contains this checkout or its
source `skills/` directory, including when the target equals either directory.
It also refuses to replace directories inside the source `skills/` directory.
These checks resolve symlinks, ignore `CDPATH`, and run before the menu, backup,
or deletion.

For other existing real directories, `just install` asks how to handle them,
including directories created by the previous Stow-based recipe:

1. Back up: move the entire directory into a uniquely named
   `~/.agents/skills.backup.XXXXXX/` directory, then create the symlink. The backup
   contains the original `skills/` directory, and its location is printed.
2. Delete: permanently remove the directory and all its contents, then create
   the symlink.
3. Cancel: stop without changing the directory.

Pressing Enter, invalid input, or end-of-input also cancels. Cancellation exits
with a nonzero status.

`just reinstall` uses the same installation flow, so it also handles an existing
directory. Existing files and unrelated symlinks are not replaced; move those
aside before installing.

Remove only this checkout's directory symlink, without changing its contents:

```shell
just uninstall
```

`just uninstall` refuses to remove directories or unrelated symlinks. Before
moving the checkout, run `just uninstall`, then run `just install` from its new
location.

## 🧭 How To Use In Codex

- Run `/skills` to inspect the installed collection.
- Type `$review-pull-requests`, `$refine-docs`, or another skill name to invoke one explicitly.
- Describe the task normally and let Codex choose a matching skill.

If Codex does not pick up a local skill change, restart Codex and try again.

## How To Use In Pi

Run Pi from this checkout or use `just install` for global discovery.
Run `/reload` in an open session after adding or renaming a skill.
Use `/skill:<name>` to invoke a skill with arguments:

```text
/skill:explore-and-rank skills/address-pr-feedback/
```

## Explicit instructions and defaults

[`review-changes`](skills/review-changes/SKILL.md#delivery-rules) checks the commit before a push and verifies the remote branch afterward.
Pushing does not trigger review, even when the branch has an open PR.
By default, independent review runs after any required push and before opening a PR (including a draft) or marking a draft ready.
The [review cycle](skills/review-changes/SKILL.md#independent-review) allows up to 3 independent reviews and 2 automatic fix rounds per delivery.
Automatic fixes include Minor findings only for the first review.
From the second review onward, Minor findings are reported but do not block delivery.
If Critical or Major findings remain at the limit, delivery stops.

Name the action and target when changing a workflow default.
For example, “open a draft PR without review” skips independent review for opening the draft, not checks or review when marking it ready.
Skills pass these instructions through handoffs without treating them as permission for unrelated work.
Mandatory repository and platform rules still apply.
Skipped checks, unverified results and user-accepted risks are reported separately from successful verification.

## 🧰 Skill Catalog

### Global Skills

Global skills live under `skills/` and are linked by `just install`.
The two Self-Improvement Memory (SIM) skills are grouped under `skills/sim/`.

| Skill | Use it for |
| --- | --- |
| `address-pr-feedback` | Handling PR comments, publishing in-scope fixes, and processing new feedback in a bounded bot review loop. Out-of-scope fixes need your approval, even for P0 incidents. You can specify a wait limit or ask to wait for a human reviewer. Supports follow-up PRs after merge. |
| `align-expectations` | Agreeing on goals, expected outcomes, and verification before work begins, or confirming a document’s sections and key points before drafting. |
| `audit-agent-context` | Auditing `AGENTS.md`, skills, and agent-facing architecture or spec docs, removing redundant prose, enforcing rules with verified checks, and testing whether the remaining guidance improves agent output. |
| [`blood-cookbook`](skills/blood-cookbook/SKILL.md) | Writing, reviewing, debugging, building, and testing Blood programs with runnable examples and troubleshooting recipes. Covers `.blood` scripts, packages, workspaces, and native, VM, and WASI workflows. |
| [`choose-code-organization`](skills/choose-code-organization/SKILL.md) | Deciding where code belongs, when to split modules or extract shared logic, and how to organize a project for humans and AI agents. Applies during implementation or layout reviews, not routine edits with an obvious home. |
| `collect-evolve-cases` | Explicitly previewing and importing reviewed evolve cases from local Pi sessions for one project. |
| `configure-ghostty` | Configuring, validating, diagnosing, and operating Ghostty with version-aware file, keybinding, runtime, and launch guidance. General explanations and standalone examples do not require access to your settings. |
| `create-docs` | Creating a new architecture overview (`docs/architecture/<topic>.md`), ADR, RFC, PRD, technical feasibility assessment, project `README.md`, glossary (`docs/glossary.md`), contributor guide (`CONTRIBUTING.md`), Jira Task draft, issue draft, or pull request draft from a Markdown template. Replacement, a separate copy, or publication requires an explicit request. |
| `eli5` | Short explanations with no assumed background, including “explain like I’m five” requests or requests for the gist. Leads with one compact visual, then gives the main answer in plain language and uses short steps when needed. |
| `execute-plans` | Executing the authorized phases of a plan on a focused branch. Resumes on the same branch after verifying prior work. By default, runs local checks, pushes the checked commit, then obtains independent review before opening a PR. Honors explicit limits and exceptions for each action. Later phases stay in the plan. Use `write-plans` to draft or track plans. |
| `explore-and-rank` | Finding improvements, ranking your proposals, or choosing a plan goal. Explores independent areas for improvement by default and ranks options out of 100 for each decision. When HTML helps, one preview shows all groups and keeps each design separate from the `minimalist` shell. The [preview builder](skills/explore-and-rank/references/preview.md) bundles color palettes, sliders and decisions in one offline HTML file. Choose a recommendation as is or fine-tune relevant values live. Copy decisions with exact changes back to chat or request new options for one group without losing the others. |
| `improve-agent-harnesses` | Testing and automatically applying measured improvements to skills under `~/.agents/skills/`, including itself, on request or after a reproducible skill failure. Use `write-agent-skills` for direct edits without optimization trials. |
| `lean-find-bugs` | Finding internal contradictions in a file or directory (default: the current working directory). Confirmed findings require both a Lean 4 proof and a replay in the original program. Request unverified leads separately. |
| [`lean-optimize-tests`](skills/lean-optimize-tests/SKILL.md) | Finding redundant tests, repeated setup, and missing boundary checks, or choosing a subset for a CI time budget. Check baseline health and rule out unsafe changes before investing in Lean 4 equivalence proofs and benchmarks for permanent reductions. |
| [`lean-to-markdown`](skills/lean-to-markdown/SKILL.md) | Turning existing Lean 4 proofs, declarations, or `.lean` files into code-free English Markdown for readers who don’t know Lean. Presents the original argument in textbook style and flags proof gaps separately. |
| `lean-verify` | Mathematical proof requests, even without an explicit Lean request, and formal verification of claims such as program properties and algorithm correctness. For ordinary proof requests, check with Lean when an existing setup is sufficient. |
| [`minimalist`](skills/minimalist/SKILL.md) | Applying the Minimalist style to a web page, app screen, or interactive HTML preview when requested by you or another skill. The stylesheet follows the system or uses a fixed light or dark scheme, with an optional accent color. |
| `prompt-gpt` | Creating, revising, and reviewing prompts with GPT-specific behavior, API constraints, and migration references for the user-specified or detected runtime model. Pass just a prompt, file, or directory for a read-only review. |
| `prune-code-comments` | Auditing and pruning source comments, tracking workarounds as issues, moving decisions to ADRs, and preventing new comments with a lint baseline. |
| `prune-docs` | Explicitly pruning documentation by removing or simplifying claims that code confirms are redundant, incorrect, or outdated. Deletes wholly outdated documents, leaves code unchanged, and reports a high-level Git-style diff. |
| `refine-docs` | Polishing wording, reorganizing sections, or removing repeated ideas within or across specified documents (Markdown by default), without changing meaning or verifying claims against code. |
| [`refine-uiux`](skills/refine-uiux/SKILL.md) | Finding what gets in the way in an existing app, web flow, or terminal UI (TUI), then making small fixes or showing comparable samples. You can request source-based edits without a walkthrough; runtime behavior stays unverified. |
| `resolve-github-issues` | Investigating GitHub issues, planning and handing off implementation, then verifying the outcome. Ask to implement directly to skip the plan approval pause. Issue work stays local and uncommitted until you request delivery. Replays of local fixes exclude unrelated edits. Asking to open a PR includes the commits and push needed for that PR. |
| [`review-changes`](skills/review-changes/SKILL.md) | Reviewing changes on request and verifying branch pushes without triggering review. By default, independent review runs before opening a PR (including a draft) or marking a draft ready. Delivery includes minimal safe fixes for blocking checks. You can request an exception for a specific action. Review-only requests stay read-only. |
| `review-pull-requests` | Read-only PR assessments and merge verdicts with pinned commits, base/head bug reproduction, impact, risks, and verification. Explicitly requested follow-up runs after the verdict. |
| [`rex-wsl`](skills/rex-wsl/SKILL.md) | Controlling Windows-hosted Rex from WSL with `rex.exe`, including opening Pi in a split, sending prompts, and verifying terminal output. |
| `show-diff` | Comparing subjects or repository changes, even without a diff request. Chooses a Git-style summary, table, or Mermaid diagram, with versioned format preferences by comparison type. Shows the actual patch on request when available. |
| [`terminal-browser`](skills/terminal-browser/SKILL.md) | Showing websites or local HTML in a terminal split and interacting with open tabs. Requires the [Terminal Browser CLI](https://github.com/zenbu-labs/terminal-browser); this skill comes from [v0.16.3](https://github.com/zenbu-labs/terminal-browser/releases/tag/v0.16.3). |
| `write-agent-skills` | Creating and maintaining Agent Skills, including naming, reviewing, validating, and improving when they load and what they do. |
| `write-agents-md` | Creating, reviewing, and automatically maintaining lean, evidence-backed `AGENTS.md` guidance at the narrowest applicable scope. |
| `write-markdown-templates` | Creating or revising reusable Markdown document templates, including filenames, sections, placeholders, and writing prompts, rather than filling them in. |
| `write-plans` | Drafting, revising, and tracking implementation plan files, including completion evidence and external handoff. Keeps plans by default. Explicitly request deletion of a specific plan, including when abandoning unfinished work. Can use `explore-and-rank` to clarify choices that affect scope or acceptance criteria. Use `execute-plans` for implementation-to-PR delivery. |
| [`zmx`](skills/zmx/SKILL.md) | Keeping terminal jobs running after disconnects, checking results, sending interactive input, and reconnecting to sessions with the [zmx CLI](https://zmx.sh/). |
| [`zmx-pi-agents`](skills/zmx-pi-agents/SKILL.md) | Starting, listing, inspecting, messaging, and closing Pi agents in persistent zmx sessions, including for independent work that can run in parallel. |

This collection’s `blood` skill is now `blood-cookbook` to distinguish it from the `blood` skill bundled with the Blood toolchain.
Use `/skill:blood-cookbook` in Pi or `$blood-cookbook` in Codex.

The former `create-agent-skills` skill is now named `write-agent-skills`.
The former `propose-ranked-options` skill is now named `explore-and-rank`.

## 🗄️ Deprecated Skills

Retired skills are kept in `deprecated/skills/` for reference. `npx skills add`
excludes them by default.

| Skill | Notes |
| --- | --- |
| `apply-imrad` | Legacy workflow for assessing IMRaD fit and reviewing, restructuring, or drafting evidence-based IMRaD documents. |
| `calibrate-writing-style` | Legacy interview for refining English and Taiwan Traditional Chinese writing-style prompts. Use [`explore-and-rank`](skills/explore-and-rank/SKILL.md) to propose and rank alternative phrasings. |
| `rex-pi-agents` | Legacy workflow for managing Pi agents in Rex panes, including from WSL. |
| `give-language-feedback` | Legacy workflow for offering one grammar or wording tip alongside the main task without an explicit request. |
| `apply-asd-ste100` | Legacy workflow for drafting, revising, and reviewing technical documentation using ASD-STE100 Simplified Technical English. Includes an Issue 9 guide. |
| `explain-step-by-step` | Legacy workflow for explaining complex topics step by step with examples and supporting evidence. |
| `apply-google-style` | Legacy workflow for writing, refactoring, and reviewing code and documentation using Google’s style guides. It combined `apply-google-rust-style` and `apply-google-typescript-style`. |
| `harden-code-paths` | Legacy workflow for confirming and fixing edge cases, failure modes, and verified security findings. |
| `improve-codebase-architecture` | Legacy workflow for assessing codebase architecture and refactoring module boundaries without changing behavior. |
| `review-code` | Legacy workflow for reviewing code changes for correctness, security, performance, and integration risks. |
| `design-user-experiences` | Legacy workflow for designing, reviewing, and implementing accessible interfaces and end-to-end digital experiences. |
| `ground-with-google-genai` | Legacy workflow for Gemini research grounded in Google Search, Google Maps, or specific URLs. |
| `author-marp-slides` | Legacy workflow for writing, revising, and validating Marp/Marpit slides. |
| `create-mermaid-diagrams` | Legacy workflow for creating and validating editable Mermaid diagrams with optional SVG rendering. |
| `create-slide-decks` | Legacy workflow for creating and revising complete Marp decks with coordinated narrative, colors, and visuals. |
| `create-svg-illustrations` | Legacy workflow for creating and embedding accessible, portable SVG diagrams and illustrations. |
| `design-slide-colors` | Legacy workflow for designing slide color palettes and checking contrast. |
| `write-git-commits` | Legacy workflow for drafting, validating, or creating focused Conventional Commits from Git diffs. |
| `create-telegraph-pages` | Legacy workflow for preparing and publishing one explicitly authorized Telegra.ph article. |
| `grill-designs` | Legacy interview for stress-testing a plan or design one decision at a time. |
| `write-roadmap` | Legacy workflow for creating, reviewing, and tracking strategic roadmaps and deleting them when complete. |
| `use-jira-cli` | Legacy workflow for inspecting Jira and making explicitly authorized changes with the Jira CLI. |
| `audit-code-security` | Legacy read-only security audit workflow. Install Cloudflare’s [`security-audit`](https://github.com/cloudflare/security-audit-skill) separately for maintained guidance. |
| `checking-cli-help` | Legacy decision rule for focused command-help inspection. |
| `cleaning-atuin-history` | Legacy Atuin audit and exact-approval cleanup preparation. |
| `building-codex-hooks` | Version-sensitive legacy Codex CLI hook reference. |
| `writing-work-logs` | Legacy explicit-only Git-evidence work logs. |
| `naming-agent-skills` | Merged into `write-agent-skills`; retained as a compatibility reference. |
| `scoring-agent-skills` | Merged into `write-agent-skills`; retained as a compatibility reference. |
| `designing-user-interfaces` | Merged into the now-deprecated `design-user-experiences` workflow. |
| `researching-gourmet-venues` | Rarely used city dining workflow retained as a compatibility reference. |
| `syncing-main-branch` | Legacy explicit-only main-branch synchronization workflow. |
| `iterating-ui-improvements` | Legacy explicit-only DevTools audit-fix-commit loop. |
| `building-typer-clis` | Legacy Typer-specific CLI workflow retained as a compatibility reference. |
| `configuring-python-logging` | Legacy Python logging configuration workflow retained as a compatibility reference. |
| `manage-python-with-uv` | Legacy uv project, script, and authorized publishing workflow retained as a compatibility reference. |
| `apply-tdd` | Legacy TDD workflow with production-path and test-isolation boundaries retained as a compatibility reference. |
| `using-peewee-orm` | Legacy Peewee lifecycle workflow retained as a compatibility reference. |
| `managing-git-worktrees` | Legacy loss-aware Git worktree lifecycle workflow retained as a compatibility reference. |
| `maintaining-memory-md` | Legacy repository memory curation workflow retained as a compatibility reference. |
| `resolving-pr-review-comments` | Legacy explicit PR feedback workflow; use `address-pr-feedback` for the active workflow. |
| `using-codebase-memory-cli` | Legacy CLI-only codebase graph workflow retained as a compatibility reference. |
| `running-panel-review-loops` | Legacy multi-reviewer code review and authorized fix loop retained as a compatibility reference. |
| `typesafe-ai` | Legacy TypeSafe System One integration workflow retained as a compatibility reference. |
