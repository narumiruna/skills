---
name: lean-optimize-tests
description: Reduce test suite runtime with Lean 4 equivalence proofs and benchmarks. Use when finding redundant or low-value tests, removing duplicates, merging repeated setup, prioritizing edge cases, or selecting tests within a CI time budget. Skip routine test writing and debugging individual failures.
compatibility: Formal checks require the lean-verify skill and Lean 4 with Lake. Replay and timing require the target test runner.
---

# Optimize a test suite with Lean 4

**Reduce elapsed test time without changing which implementations pass.**
The agent proposes changes, Lean checks the model, and benchmarks measure the result.
Keep the original tests unless every affected run preserves its checks and independent measurements confirm a speedup.
Recommend changes by default.
Get authorization before editing tests or CI, installing Lean, or adding dependencies.
Do not change production behavior to speed up tests.

## Establish the baseline

1. Identify the full suite and each affected run profile from repository instructions and CI configuration.
   A profile is a supported invocation with its job, environment, command, filters, and shard selection.
   Record these profiles before changing tests, including PR and nightly runs.
   A request for a fast subset is a scheduling decision, not permission to remove tests.
2. Record the source revision or hashes and inspect tests, parameter rows, fixtures, implementation, and available contracts or bug reports.
   For each profile, record mandatory checks, collected test IDs, outcomes, skips, retries, and unstable results.
   Do not hide pre-existing failures or bypass project gates.
3. For a reduction, define the elapsed-time metric, target runs, and acceptance rule before searching.
   Use the project's benchmark protocol and threshold when available.
   Record baseline timings, run conditions, and available coverage and fixture costs.
   Use these timings for search, not final acceptance.
   If safe timing is unavailable, continue the analysis but keep the original suite.

## Find candidates

1. For each test ID, trace the source location, setup, inputs, dependencies, and assertions to specific failures it can detect.
   For example, “reject an expired entry at the exact expiry time” is more useful than “covers expiry code.”
   Check whether apparently empty or tautological tests still detect crashes, timeouts, or side effects.
2. Group tests with overlapping checks or expensive shared steps.
   Look for a known regression or a small faulty behavior that distinguishes them.
   Equal line coverage, similar code, or identical results on sampled faults do not prove redundancy.
3. Check input limits and decision boundaries at and on both sides of the threshold.
   Use the nearest representable values for floating-point inputs and include invalid cases where specified.
   Consider interior values, intersections of constraints, and combinations of interacting parameters, not only corners.
   A sudden output change can guide exploration but does not establish a bug.
   Derive expected results from an independent requirement and name the distinct failure each new case could expose.
   Keep new checks separate from claims of equivalence.

### Search for a cheaper full suite

Keep mandatory tests and their dependencies.
Use the test-to-failure map to find cheaper sets that preserve each obligation in every profile that checked it.
When costs are additive, this is a minimum-cost set cover problem.
Otherwise, estimate the cost of the group, including shared setup and parallel execution.
Prioritize low-risk changes with high potential time savings, not the largest drop in test count.
When independent reporting or parallelism matters, share only safe setup and keep separately named tests.
Check the most promising candidates in Lean rather than asking Lean to search the space.

### Select a run under a budget

Distinguish a hard completion deadline from an expected runtime target and from the time allowed for optimization.
Ask if the limit or its meaning is unclear and affects the choice.
Start with mandatory tests and include dependencies for every selection.
If mandatory work exceeds the budget, report the conflict instead of dropping it.

- Assign each obligation its agreed risk weight, or state that all weights are equal.
  Maximize the sum of weights of distinct covered obligations within the budget.
  Account for shared setup, cleanup, and parallel scheduling when estimating incremental cost.
  Use justified upper bounds for hard deadlines and estimated means for expected runtime.
- Compare feasible subsets directly for small sets.
  For larger sets, use an available solver or repeatedly choose the feasible addition with the most new weight per unit of extra cost.
  Recompute after each choice, taking useful zero-cost additions first.
  Label greedy results as heuristic.
- Keep deferred tests in the full suite and report uncovered risks.
  Get agreement on any loss of optional coverage before changing what CI runs.
  Low marginal value for one run is not proof of redundancy.

## Verify the proposed change

Load `lean-verify` for the proof workspace, source correspondence, checks, and evidence.
For filtered runs, timing models, assumptions, or shared state, read [proof patterns](references/proof-patterns.md).
For a worked reduction and budgeted selection, read [Shipping.lean](references/Shipping.lean) and run `lean references/Shipping.lean` from this skill directory.

For a **budgeted run**, check mandatory constraints, cost, and covered weight in Lean against the recorded inputs.
Claim optimality only within that model and with a checked bound over all feasible alternatives.
After selection, measure the complete run repeatedly under the target CI conditions, including setup and cleanup.
Report the range and how often the run exceeded the limit.
If safe measurement or cost evidence is unavailable, keep the proposal provisional and leave CI unchanged.
If the selection misses the target, reject it and choose another feasible set or report the conflict.

- **Hard deadline:** require a justified upper bound on end-to-end completion time within the limit.
  A timeout, a sample maximum, or a proof about estimates cannot guarantee completion.
  Reject a bound contradicted by any run.
- **Expected runtime:** compare the measured mean with the target and label it an estimate.
  Do not sum per-test medians or promise that every run will finish on time.

For a **permanent reduction**, let `original(r)` and `proposed(r)` be the tests selected by profile `r` before and after the change.
Model `P(T, w)` as “test or suite T passes in world w.”
Quantify over all admissible implementations and initial conditions, including faulty ones.
Prove each implication from the actual checks and show that each original profile can pass.
Do not assume the desired result or restrict the model to the current build.
Use conjunction only for independent checks.
Include relevant errors, timeouts, side effects, and nondeterminism.
For stateful tests, relate the initial states and compare execution sequences through cleanup.

- **Remove A:** for each profile `r` that ran A, prove `P(proposed(r), w) → P(A, w)` for every admissible `w`.
  Neither the reverse implication nor a replacement that runs only in another job is sufficient.
  For a supposedly ineffective test, check whether it always passes even for faulty behavior.
- **Merge C and D into E:** prove `P(E, w) ↔ (P(C, w) ∧ P(D, w))` for independent tests.
  Verify that each check still sees the required state and reports its result even when another check fails.
  Pass/fail equivalence alone cannot establish this.
- **Check the whole reduction:** before adding new checks, prove `∀ r w, admissible r w → (P(proposed(r), w) ↔ P(original(r), w))` for the full suite and every affected profile.
  Two duplicates must not justify deleting each other.
  A witness where the proposed suite passes but the original fails identifies a lost check.
  A failed proof attempt is not a counterexample.

Check each final theorem and its `#print axioms` output as required by `lean-verify`.
Reject `sorry`, `admit`, and unproved custom axioms, including those in dependencies.
A model proof alone does not verify the executable tests.
Identify what connects the model to the source and which parts remain assumptions.
If Lean is unavailable, a proof is incomplete, or that connection is unjustified, mark the reduction unverified and keep the original tests.

## Measure before accepting a reduction

1. For an authorized change, try the candidate in an isolated copy first.
   Match the actual assertions and fixtures to the proof and recheck any changed model.
   Run each recorded profile on both versions and compare collected IDs with the modeled selections.
   Replay known regressions in each profile and confirm both versions detect the same failures for the same reasons.
   Keep the original tests if any affected profile cannot be verified or replayed.
   Rerun existing coverage checks and investigate losses.
2. After ranking candidates, freeze one candidate and the measurement protocol.
   Collect fresh baseline and candidate timings; never reuse samples that informed selection or tuning.
   Benchmark the same scope with the same runner, machine, workers, inputs, cache policy, and warm-up.
   Measure elapsed time including setup and cleanup, not the sum of individual durations.
   Report one-time proof costs separately and include any recurring verification in the CI comparison.
   Follow the project protocol or alternate baseline and candidate runs for a fixed count of at least three pairs.
   Without an agreed threshold, require the slowest candidate run to beat the fastest baseline run.
3. Apply only the verified change if every replay passes and the fresh measurements meet the acceptance rule.
   If confirmation fails, is missing, or is inconclusive, keep the original suite and end this search.
   Do not switch to a runner-up or add trials to obtain a passing result.
   Recheck the affected profiles after applying the change; if they regress, undo only your own edits.

Stop when the agreed optimization time expires or no remaining candidate has both a verified guarantee and a reproducible net benefit.

## Report the decision

Lead with what to keep, change, or defer, the measured time difference or budget used, and what remains uncovered.
For each removal, merge, deferral, or new case, give the test IDs, the failure at stake, and the surviving check or reason for the tradeoff.
Report proof and replay status per profile, including coverage changes and unresolved risks.
Separate Lean assumptions, search timings, and fresh confirmation results.
For reductions, report the confirmation median and range for each version.
Include the theorem names, proof paths, source revision, commands, results, and any blocked checks.
