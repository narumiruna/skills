---
name: prune-docs
description: Use only when the user explicitly invokes prune-docs to compare documentation with repository code and directly remove or simplify redundant, conflicting, outdated, or overly detailed implementation claims without changing code.
---

# Prune Docs

Reduce documentation maintenance for AI coding agents by keeping information that cannot be reliably reconstructed from code.
Run only on explicit invocation, which authorizes in-scope documentation edits without further confirmation.
Review the entire repository unless the user narrows the documentation scope.
Search the repository for relevant implementation evidence even when the documentation scope is narrower.
Edit documentation files only.
Do not create commits unless explicitly requested.

## Workflow

1. **Discover** documentation files in scope and inspect the working tree for existing user changes.
2. **Extract** independently verifiable claims with their document paths and line numbers.
   Preserve qualifiers that determine when each claim applies.
3. **Trace** each claim to specific paths and lines in source code, configuration, schemas, or tests.
4. **Verify** actual behavior on the applicable code paths and under the relevant defaults and conditions.
   Treat code as authoritative for implementation behavior.
   Require concrete evidence of a semantic match or contradiction rather than relying on similar wording, names, comments, or isolated declarations.
   Check implementation history when needed to verify that behavior was removed or superseded.
   If the first search fails, trace the relevant entry point or configuration before classifying the claim as `NO_CODE_MATCH`.
   Keep unresolved claims during evidence-based pruning and continue verifying the rest.
5. **Classify** each claim using the table below.
6. **Modify** documentation according to the classification.
   Capture each file's working-tree contents before editing so you can verify and summarize only this run's edits.
   Preserve existing user edits and report any finding you cannot apply without disturbing them.
   Prefer deletion to restatement, but preserve unique intent, rationale, trade-offs and external constraints during pruning.
   Delete a section or file if no meaningful content would remain.
   Keep remaining headings, links, and surrounding prose usable without unrelated reformatting.
   If the user explicitly requests removing specific unique or unresolved content, treat that as a separate editorial decision.
   Flag any loss of essential guidance and distinguish the user's decision from what the code proves.
7. **Report** after checking that the diff contains only intended documentation edits and each pruning decision has supporting evidence.

## Classifications

| Classification | Criteria | Default action |
| --- | --- | --- |
| `DUPLICATE` | Fully and reliably derivable from code with no unique information | Remove the claim. |
| `REDUCIBLE` | Contains both reliably derivable details and unique information | Remove only the redundant details. |
| `IRREDUCIBLE` | Contains necessary information that cannot be reliably derived from code | Keep it. |
| `OUTDATED` | Verified evidence shows that the claim once applied but no longer applies to the documented version or scope | Delete a wholly outdated document; otherwise delete only the outdated claims. |
| `CONFLICT` | Contradicts verified implementation behavior and does not meet `OUTDATED` criteria | Remove the contradicted claim instead of rewriting it to match code. |
| `NO_CODE_MATCH` | Insufficient evidence to establish a relationship to code | Keep it and report it as unresolved. |

Distinguish expensive reconstruction from uncertain reconstruction.
Do not keep reliably derivable details solely to save exploration time, tokens, or effort.

## Output

- **Summary:** List changed files and classification counts using the table's labels; identify user-directed removals separately.
- **Changes:** Show a high-level Git-style diff of this run's edits only.
  Label it as a summary, not a patch, and use one fenced `diff` block with `diff --git` headers for repository-relative paths.
  Group related edits under `@@ <scope> @@ <key difference>` and use `-` and `+` lines to summarize what was removed or simplified and what remains, if anything.
  Do not show raw patch hunks, hunk line numbers, or unchanged context.
  Cite the supporting code paths and lines outside the block, including commit IDs when relying on implementation history.
  If nothing changed, say so instead of showing an empty diff.
- **Unresolved:** List unverified claims and evidence gaps, plus any edits skipped to preserve user changes.

Omit other unchanged claims from the detailed report unless they affect the outcome.
