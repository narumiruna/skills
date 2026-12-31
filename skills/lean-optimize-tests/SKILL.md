---
name: lean-optimize-tests
description: Reduce test suite runtime without losing checks. Use when finding redundant or low-value tests, removing duplicates, merging repeated setup, prioritizing edge cases, or selecting tests within a CI time budget. Check baseline health and look for counterexamples before Lean 4 proofs and benchmarks. Skip routine test writing and debugging individual failures.
compatibility: Formal checks require the lean-verify skill and Lean 4 with Lake. Replay and timing require the target test runner.
---

# Optimize a test suite with Lean 4

Recommend changes by default.
Get authorization before editing tests or CI, installing Lean, or adding dependencies.
Do not change production behavior to speed up tests.

## Separate the decisions

Share evidence across the requested tasks, not acceptance criteria.

- **Reliability:** reproduce an unstable result and identify its cause.
  Verify a repair under the original failing conditions without relaxing deadlines, adding retries or skips, or moving tested work outside the deadline.
  Preventing a timeout from breaking the next test does not fix the timeout.
- **Coverage:** identify a missing check and the fault it detects.
  A stronger test is not an equivalent replacement.
- **Runtime:** permanently reduce work only if Lean verifies equivalence and fresh measurements confirm a speedup.
  Selecting a subset for one run is a scheduling decision, not permission to remove tests.

Do not mix repairs or new checks into a performance comparison.
If the starting suite changes, establish a new baseline before comparing reductions.

## Budget the investigation

Distinguish the user's limit on optimization work from the runtime target for CI.
Before expensive work, estimate analysis and proof effort, agent time and tokens, and runner time for replay, warm-ups, and confirmation.
Use reports from the same revision and profile when available.
Mark missing estimates as unknown.
For a reduction, compare the likely savings per run and run frequency with verification and maintenance costs.
Compare like units: saving 2 runner-seconds per run takes 900 runs to recover 30 runner-minutes, before maintenance.

Check the remaining budget before starting a proof or benchmark.
If verification cannot fit or the likely savings do not justify the work, stop at recommendations and identify missing evidence.
Do not reduce the required checks to fit the budget.

## Check baseline health

1. Identify the full suite and each affected run profile from repository instructions and CI configuration, including PR and nightly jobs.
   Record the revision or hashes, job, command, filters, and shard selection before changing tests.
   Check the actual tools and versions used by the runner and its children, relevant environment settings, worker count, isolation, and cache policy.
2. Inventory all collected test IDs and mandatory checks for the full suite and each affected profile.
   Record outcomes, skips and reasons, retries, setup or cleanup errors, timing, and available coverage and fixture costs.
   Distinguish an environment mismatch, a reproducible failure, an intermittent failure, and missing evidence.
   A passing full suite does not clear a failing shard.
3. Block performance confirmation and acceptance if any required profile uses the wrong environment, misses mandatory checks, fails, is unstable, or lacks evidence.
   Report the affected profiles and the smallest useful diagnostic or repair first.
   Continue independent analysis where safe.
   Preserve failed runs; do not retry until green or bypass project gates.
   After correcting the cause, recheck the affected profiles under the intended conditions.
4. For a reduction, define the elapsed-time metric, target runs, and acceptance rule before searching.
   Use the project's benchmark protocol and threshold when available.
   Use baseline timings for search, not final acceptance.

## Focus the analysis

Use the full inventory to locate costly groups, shared setup, and overlapping checks.
On large suites, start with work that can affect elapsed time, not a line-by-line review of every test.
For each candidate, map the relevant test IDs to specific failures they can detect.
Trace parameter rows, fixtures, dependencies, and assertions to the implementation, contracts, and known regressions.
Include replacement checks and tests affected through shared state, ordering, or cleanup.
Expand the analysis whenever independence is uncertain.
An apparently empty test can still detect a crash, timeout, or side effect.

### Identify missing coverage

Use an independent requirement to derive expected results at each boundary and on both sides.
Use the nearest representable values for floating-point inputs and include invalid cases where specified.
Consider interior values, intersections of constraints, and interacting parameters.
A sudden output change can guide exploration but does not establish a bug.
Name the distinct failure each new case exposes and, where safe, replay it against correct and faulty behavior.
Report the added cost separately.

### Search for a cheaper full suite

Keep mandatory tests and their dependencies.
Use the test-to-failure map to find cheaper sets that preserve each obligation in every profile that checked it.
When costs are additive, this is a minimum-cost set cover problem.
Otherwise, estimate the cost of the group, including shared setup and parallel execution.
Prioritize low-risk changes with high potential time savings, not the largest drop in test count.
When independent reporting or parallelism matters, share only safe setup and keep separately named tests.

### Try to disprove a reduction first

Before modeling the change in Lean, look for a counterexample.
Check known regressions, profiles that omit the replacement, and errors during collection, execution, or cleanup.
For example, importing a factory directly can skip initialization that used to fail when its host was broken.
Where authorized, replay the same fault on both versions in isolation and compare the failure reasons and individual results.

Reject the candidate if one reproducible example shows that the change alters a profile's verdict or hides a required result.
Record the profile, trigger, and observations, then skip that candidate's proof and benchmark.
An unexplained intermittent failure is not a counterexample.
Equal coverage or agreement on sampled faults is not a proof of equivalence.

### Select a run under a budget

Distinguish a hard completion deadline from an expected runtime target.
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

Only proceed for a promising reduction that survived screening or a feasible budgeted selection.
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
  Justify why any unchanged tests outside the detailed analysis have the same selection, behavior, and interactions on both sides.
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
   Run the full suite and each affected profile on both versions and compare collected IDs with the modeled selections.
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
   Recheck the full suite and affected profiles after applying the change; if they regress, undo only your own edits.

Stop when the agreed optimization time expires or no remaining candidate has both a verified guarantee and a reproducible net benefit.

## Report the decision

Lead with what to keep, change, or defer and any unresolved risk.
Separate reliability, coverage, and runtime conclusions.
Distinguish the investigation cost from measured CI savings or the selected run's budget.
For each removal, merge, deferral, or new case, give the test IDs, the failure at stake, and the surviving check or reason for the tradeoff.
Report proof and replay status per profile, including coverage changes and unresolved risks.
Separate Lean assumptions, search timings, and fresh confirmation results.
For measured reductions, report the confirmation median and range for each version.
Include the revision, commands, results, and blocked checks.
Include theorem names and proof paths for completed proofs.
If you stopped early, state why.
