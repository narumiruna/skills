---
name: lean-find-bugs
description: Use when asked to find and prove bugs or report only proven defects in a file, directory, or codebase, even if verification tools are unavailable. Discover the claims to check. Require both a Lean 4 counterexample and reproduction in the original program; execution alone never qualifies. Skip ordinary code review and use lean-verify directly for a supplied claim.
compatibility: Confirming a defect requires the lean-verify skill, Lean 4 with Lake, and a way to run the target code in isolation.
---

# Find Bugs with Lean 4

Report a defect only when a checked Lean counterexample and an execution of the original program demonstrate the **same contract violation**.
Do not present unconfirmed candidates, even in progress updates.
Do not modify the target project or apply fixes.

## Inventory the scope

1. Resolve the requested file or directory relative to the current working directory.
   With no path, start at the current working directory, not the Git root.
   If an explicit path is missing or unreadable, report the error instead of falling back to a wider search.
2. Inventory source files recursively before selecting candidates, including untracked code, not just a diff.
   By default, exclude third-party dependencies, generated files, build outputs, and caches.
   Track which files were inventoried, examined, or skipped so a partial review is visible.
3. Trace entry points, callers, and state changes to find potential violations of boundaries, invariants, or error handling.
   Prioritize reachable paths with the greatest impact and continue after the first confirmed defect.

## Check each candidate

1. Establish the expected behavior independently of the suspect logic from a specification, API contract, test, or caller requirement.
   Discard candidates with ambiguous expectations or no reachable trigger.
   Record the source hashes and reduce the trigger to a small input, initial state, and any relevant environment or event sequence.
2. Load `lean-verify` and follow its workspace and proof checks outside the target project, normally in `~/.agents/lean`.
   Define the contract separately from the implementation model and map each relevant operation to the source, including numeric limits, errors, and state effects.
   Prove that the concrete trigger satisfies the preconditions and that the modeled result violates the contract.
   Do not assume the disputed result or hard-code it in place of the implementation.
3. Run `lake build`, check the proof file directly with `lake env lean`, and inspect `#print axioms` for the final theorem as required by `lean-verify`.
   Reject incomplete proofs, `sorry`, `admit`, and unapproved axioms, including those in dependencies.
   A failed proof, `#eval`, or successful build alone is not evidence of a defect.
4. In an isolated, non-destructive environment, run the unchanged original entry point with the same trigger and capture its actual result.
   A harness may supply inputs and observe outputs, but must not replace the logic under review.
   Check that the source hashes still match and that the observed result matches the modeled violation, not just any failure.
   If the source changed, repeat both checks on one revision or omit the finding.

If a required skill, tool, or safe execution environment is unavailable, report the verification limitation without weakening either check or listing unverified suspicions.

## Report

- Order confirmed defects by impact and group repeated instances of the same cause.
  Include the file and line, source hashes, contract and its basis, minimal trigger, expected and observed behavior, and impact.
  Give a self-contained reproduction command or include the harness it needs.
  Provide the Lean theorem, absolute proof path, versions, check commands and results, axiom dependencies, and any gap between the model and the source.
  Distinguish the proof about the model from the observed execution; neither proves general equivalence.
- If none qualify, say that no defect passed both Lean verification and reproduction in the original program.
  Do not claim the code is correct.
- Summarize coverage, exclusions, unfinished areas, and blockers separately from findings.
