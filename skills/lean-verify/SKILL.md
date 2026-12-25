---
name: lean-verify
description: Use for requests to prove a mathematical claim, even when the user does not mention Lean or formal verification. Also use for formal verification of claims such as program properties and algorithm correctness, or to construct or check Lean 4 proofs. Skip requests for intuition or definitions alone, or when the user asks not to use Lean.
---

# Lean Verification

Verify the intended claim, not only a simpler replacement that Lean can prove.

## Choose the Verification Scope

- For a mathematical proof request that does not ask for formal verification, give a readable proof and check the claim with the Lean setup already available, when possible.
  Use an installed toolchain and available imports, and run the check from standard input with `lean --stdin` without creating or modifying files or installing anything.
  Inspect the checked theorem's axiom dependencies with `#print axioms`.
  In the reply, distinguish a Lean check of the claim from the written proof, and say if the claim was not checked.
- For explicit formal-verification or Lean proof requests, follow the workspace and reporting steps below.

## Define the Claim

1. Identify the claim, its domain, hypotheses, and required conclusion.
2. Inspect the relevant definitions, specifications, and source files before choosing a formal model.
3. For code-related claims, record the source revision or file hashes and explain how the Lean model corresponds to that source.
   - Account for relevant differences such as natural numbers versus integers, overflow, floating-point arithmetic, side effects, and termination.
   - A proof about a handwritten model does not by itself prove the original implementation correct.
4. For explanation or planning requests, report without creating a workspace or installing tools.

## Prepare the Workspace

1. Treat `~/.lean/` as a container, not a Lean project.
   Choose the workspace by verification target, not by the current directory or session.
   - For a Git repository, use `~/.lean/<repo>/` with the repository name from `origin` or, if unavailable, the repository root directory name.
     If the name is `standalone` or another project already uses it, use `~/.lean/<owner>/<repo>/` without moving the existing project.
   - For a project outside Git, use `~/.lean/<project-name>/`.
   - Reserve `~/.lean/standalone/` for formal proofs with no target project.
   - If the workspace is ambiguous or belongs to another project, ask before writing.
2. Read [installation and project setup](references/installation.md) before installing tools, initializing a project, or changing dependencies.
3. Keep the Lean 4 project and verification artifacts in that workspace.
4. Reuse the selected project's proofs and dependencies across sessions without overwriting unrelated work.
5. Choose a unique Lean module and namespace for each task, such as `Verifier/TaskName.lean` and `Verifier.TaskName` in a newly initialized project.
   - For an existing project, follow its library layout instead.
6. Use Lean core and Std when sufficient; add mathlib, CSLib, or Batteries only for definitions or tactics the task needs.

## Formalize and Prove

1. Write the definitions and theorem statements before developing the proofs.
2. Check that each statement matches the original claim and that its hypotheses are meaningful and jointly satisfiable.
3. Search the installed libraries for existing definitions and lemmas before creating replacements.
4. If a proof attempt fails, try another argument or look for a counterexample under the original hypotheses.
   Explain and get agreement on any change to the claim or model before proving a substitute.
5. Do not substitute `sorry`, `admit`, new axioms, or unsafe declarations for a proof.
   If the user asks for an incomplete sketch or a statement with placeholders, supply it separately as unverified and list the missing obligations.
   Keep it out of the verified build.

## Check the Result

Run commands from the verification project root.
Replace example module paths and theorem names with the actual task names.

1. At the end of each new module, add `#print axioms Verifier.TaskName.claim` for each final theorem.
2. Build any missing dependencies, then run `lake env lean Verifier/TaskName.lean` for each new module.
   Check the proof diagnostics and each theorem's transitive axiom dependencies in the same run.
   - Reject `sorryAx` and unapproved custom axioms, including those hidden in helper lemmas.
   - Disclose standard axioms such as `propext`, `Classical.choice`, and `Quot.sound` when present.
   - Disclose additional trust in evaluators or compiled code, such as `native_decide`; do not describe such a result as ordinary kernel-only checking.
3. Only after the direct checks pass, add the new modules to the library's import graph.
   Run `lake build` and inspect the diagnostics for the task modules, not only the exit status.
4. Recheck the theorem statements and source correspondence after the final edits.
   - Sample executions, `#eval`, and a successful build alone do not establish the intended claim.
5. If proof checking fails or setup is blocked, report the exact failure and the remaining obligation instead of claiming verification.
   - If a task module fails after you import it, remove only the imports you added to include the failed attempt in the shared build.
     Keep the proof sources for recovery and rerun `lake build` to check the remaining project.
   - Distinguish a demonstrated counterexample from an incomplete proof attempt.

## Report

- State whether the claim was proved under stated assumptions, refuted by a checked counterexample, or remains unverified.
- Give the theorem names, absolute artifact paths, and the claim-to-model correspondence.
- Include the Lean version, resolved dependency revisions, commands run, and results.
- List assumptions, axiom dependencies, additional trust, and any gap between the model and the original implementation.
