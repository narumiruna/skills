---
name: lean-find-bugs
description: Find and prove internal contradictions in a file, directory, or codebase without an external specification. Confirm findings with Lean 4 and a replay in the original program. Include unverified leads separately only on explicit request. Skip ordinary code review and use lean-verify directly for a supplied claim.
compatibility: Confirming a contradiction requires the lean-verify skill, Lean 4 with Lake, and a way to run the target code in isolation.
---

# Find Internal Contradictions in Code

Ask **what does the program itself require to be true, and where does its own logic make that false?**
Derive both sides from executable code, not from documentation, names, or guesses about intended behavior.
Keep the code under investigation unchanged and limit project writes to the Lean verification workspace.
By default, omit unconfirmed candidates from progress updates and reports.

## Set the scope

- Resolve relative target paths from the working directory at task start and use that directory as the default scope, not the Git root.
  If the supplied path is missing or unreadable, report the error and stop.
- Inventory source files recursively, including untracked files and code outside the diff.
  Exclude third-party dependencies, generated files, build outputs, and caches by default.
  Distinguish files examined from those merely listed or skipped.
- Trace control flow, data flow, and state changes across callers and callees.
  Prioritize high-impact reachable paths and continue after the first finding.

## Trace both sides of the conflict

Identify what one operation establishes and what another requires of that same value or state.
Show why the two must agree: a branch reaches an assertion, a producer feeds a consumer that assumes its output is valid, or a state transition breaks an invariant the next operation relies on.

For example, `if (n <= 10) assert(n < 10)` reaches a failing assertion at `n = 10`.
Two unrelated functions using `< 10` and `<= 10` are not evidence of a contradiction.
Check for different domains, modes, intervening mutations, conversions, and deliberate rejection paths before treating a difference as a conflict.

Record both source locations and hashes.
Reduce the trigger to the essential input, initial state, environment, and event order.

## Prove and reproduce the same conflict

If the user explicitly asks to skip either check, perform the remaining analysis and label the gap.

1. **Prove a reachable counterexample.** Load `lean-verify` and identify its workspace.
   Before setup or any writes, resolve symbolic links in the target and workspace paths.
   If the paths match or one is inside the other, stop and ask the user how to proceed.
   Otherwise, follow the workspace rules in `lean-verify`.
   Model both operations and the path connecting them, including relevant numeric limits, errors, and state changes.
   Prove that a concrete trigger reaches the check and violates the condition the code requires there.
   For the example, prove `n ≤ 10 ∧ ¬ (n < 10)` at `n = 10`, not that the two comparisons always disagree.
   Do not assume contradictory premises, hard-code the outcome, or treat an unreachable branch alone as a reproduced defect.
2. **Check the proof.** Follow `lean-verify` to check the proof file and inspect `#print axioms` for the final theorem before adding the module to the shared build.
   Confirm that `lake build` checks the module.
   Reject incomplete proofs, `sorry`, `admit`, and unapproved axioms, including those in dependencies.
   Neither `#eval` nor a successful build alone establishes the claim.
3. **Replay the trigger.** Run the unchanged entry point in an isolated, non-destructive environment.
   A harness may supply inputs and observe results, but must not replace the logic under investigation.
   Confirm the same conflict, not just any failure.
   If the source hashes changed, repeat both checks on one revision or omit the finding.

If a proof or replay is blocked for one path, continue checking independent paths.
Report coverage gaps without describing unconfirmed candidates unless the user explicitly requests leads.
Put requested leads in a separate **Unverified leads** section with the missing proof or replay, never among confirmed findings.

## Report confirmed contradictions

Classify a conflict as confirmed only if it passed both Lean verification and replay.
Group findings by cause, order them by impact, and include:

- **Conflict:** both file and line references, source hashes, what each side establishes or requires, why they must agree, and the observed impact.
- **Lean proof:** theorem, absolute proof path in the local report, versions, check commands and results, axiom dependencies, and differences between the model and source.
- **Reproduction:** minimal trigger, observed behavior, runnable command, and any required harness.

The evidence establishes a conflict, not which side should change or whether the model matches the program for every input.
If nothing qualifies, say that no internal contradiction passed both checks, not that the program is consistent.
Report coverage, exclusions, unfinished work, and verification blockers separately.

## Hand off verified evidence for GitHub

For confirmed findings, include the evidence location and these delivery instructions in the handoff to any later fix plan or PR.
Keep fixes and regression tests in the repository.
By default, do not commit one-off proofs, replay scripts, reports, or hash manifests.
Exclude build outputs and caches.

- Put the evidence in the fix PR description, or in the GitHub Issue for an unfixed bug.
  If the evidence is already in one place, link to it from the other instead of duplicating it.
- Use the searchable heading `Lean 4 Verification` and list the source revision, Lean version, and theorem names.
  State that the counterexamples describe the pre-fix model, not the correctness of the fix.
  In separate `<details>` sections, include the full Lean proof source, replay scripts, and verification report with commands, results, limitations, and source and dependency hashes.
  Use fenced code blocks and repository-relative paths.
  Remove secrets and private data before sharing.
- This skill does not grant authorization to create or edit a PR or Issue.
  Without authorization or a safe destination, keep the evidence local and report what remains to publish.
  After publication, verify the saved content and report its URL.
