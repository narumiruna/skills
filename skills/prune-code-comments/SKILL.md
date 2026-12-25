---
name: prune-code-comments
description: Audit or prune source-code comments across a codebase or a specified area. Use when asked to remove redundant or stale comments, turn workarounds into issues, move decision rationale into ADRs, enforce a gradual ban on new comments, or estimate how many source lines comment removal would save. Not for PR review comments or ordinary code review.
---

# Prune Code Comments

Review every source comment in the requested scope using a tokenizer or parser for each language.
If a parser fails, try another syntax-aware tool or report the uncovered files and continue with the rest.
By default, preserve notices, tool directives and public API documentation, and defer unclear comments.
For an explicit removal request, verify whether a legal, tooling or API requirement still applies and satisfy it before removal.
If asked only to audit, plan, or estimate, do not make changes.

## Classify and Act

| Category | Meaning | Action |
| --- | --- | --- |
| Tautology | Repeats what the code already shows. | Delete it. |
| Excuse | Justifies a workaround that still needs a fix. | Capture it in a follow-up issue before deleting the comment; leave the workaround unchanged. |
| Stale | Describes something that no longer applies. | Verify, then delete it. |
| Decision Record | Explains an important, non-obvious choice. | Move the rationale to an architecture decision record (ADR) before deleting the comment. |

Reuse an existing issue or draft one if filing is not authorized.
Preserve live warnings in a durable handoff before deletion; if the user explicitly retires the warning, record that decision instead.

## Enforce the Ban

Include enforcement by default for a full prune unless the user excludes it.
For narrower tasks, enforce the ban only on request.
Use a syntax-aware linter for the same scope in a language that fits the project’s tooling.
Add it to the project's pre-commit hook setup.
Baseline only the remaining non-exempt comments and shrink the baseline as they are removed.
Reject new or edited comments, even if the total stays the same, and do not allow the baseline to grow after setup.
Verify through the hook that retained comments pass and new or replacement comments fail.

## Report

Summarize category counts, exceptions, deferrals, issue and ADR references, and verification results.
Report the all-comments upper bound, estimated removable lines, and actual lines removed for the files successfully parsed.
Count only physical source lines occupied entirely by comments: removing an inline comment does not save a line.
