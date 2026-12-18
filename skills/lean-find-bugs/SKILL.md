---
name: lean-find-bugs
description: Find and prove internal contradictions in a file, directory, or codebase. Use when asked where code contradicts itself, within a branch or across functions, without needing an external specification. Report only conflicts proved in Lean 4 and reproduced in the original program. Skip ordinary code review and use lean-verify directly for a supplied claim.
compatibility: Confirming a contradiction requires the lean-verify skill, Lean 4 with Lake, and a way to run the target code in isolation.
---

# Find Internal Contradictions in Code

Ask **what does the program itself require to be true, and where does its own logic make that false?**
Derive both sides from executable code, not from documentation, names, or guesses about intended behavior.
Keep the code under investigation unchanged and limit project writes to the Lean verification workspace.
Omit unconfirmed candidates from progress updates and findings.

## Set the scope

- Record the working directory at task start as `<initial-cwd>`.
  Resolve relative target paths from that directory and use it as the default scope, not the Git root.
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

1. **Prove a reachable counterexample.** Load `lean-verify` and apply its workspace rules using the original `<initial-cwd>`.
   Model both operations and the path connecting them, including relevant numeric limits, errors, and state changes.
   Prove that a concrete trigger reaches the check and violates the condition the code requires there.
   For the example, prove `n ≤ 10 ∧ ¬ (n < 10)` at `n = 10`, not that the two comparisons always disagree.
   Do not assume contradictory premises, hard-code the outcome, or treat an unreachable branch alone as a reproduced defect.
2. **Check the proof.** Run `lake build`, check the proof file with `lake env lean`, and inspect `#print axioms` for the final theorem.
   Reject incomplete proofs, `sorry`, `admit`, and unapproved axioms, including those in dependencies.
   Neither `#eval` nor a successful build alone establishes the claim.
3. **Replay the trigger.** Run the unchanged entry point in an isolated, non-destructive environment.
   A harness may supply inputs and observe results, but must not replace the logic under investigation.
   Confirm the same conflict, not just any failure.
   If the source hashes changed, repeat both checks on one revision or omit the finding.

If a proof or replay is blocked for one path, continue checking independent paths.
Report the coverage gap without describing the unconfirmed candidate.

## Report confirmed contradictions

Report only conflicts that passed both Lean verification and replay.
Group findings by cause, order them by impact, and include:

- **Conflict:** both file and line references, source hashes, what each side establishes or requires, why they must agree, and the observed impact.
- **Lean proof:** theorem, absolute proof path, versions, check commands and results, axiom dependencies, and differences between the model and source.
- **Reproduction:** minimal trigger, observed behavior, runnable command, and any required harness.

The evidence establishes a conflict, not which side should change or whether the model matches the program for every input.
If nothing qualifies, say that no internal contradiction passed both checks, not that the program is consistent.
Report coverage, exclusions, unfinished work, and verification blockers separately.
