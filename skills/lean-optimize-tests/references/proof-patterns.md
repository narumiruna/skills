# Proof patterns for test reductions

## Check the premises, not just the theorem

For each changed test, match its source location to the modeled input, fixture, operation, and expected result.
Say which parts come from verified definitions, which you checked against the source, and which remain assumptions.
A trial run can expose a mismatch but cannot establish this mapping for every implementation.

A generic theorem that takes `∀ w, B w → A w` as a hypothesis can show how to remove A.
It does not prove that B subsumes A in this project.
Prove that hypothesis from the test definitions and independently justified domain constraints.

For example, let A check `f 0 = 0` and B check `f 1 = 0`.
The function with `f 0 = 1` and `f 1 = 0` defeats the proposed removal.
Assuming `f 0 = f 1` hides the fault unless an independent constraint actually rules it out.
The same problem occurs when two inputs belong to the same partition of the current implementation.

## Check each run profile

In the shipping example, the nightly job runs all five checks.
The PR filter selects only `below`, `responds`, and `above`.
The replacement `combined` has no PR marker.

- `reduction` proves that the three remaining checks give the same nightly verdict as the original five.
- `quickRegression` shows why applying that reduction to both jobs loses a failure.
  A missing response at 10 escapes the two remaining PR checks at 9 and 11.
- `preserveBothProfiles` keeps `responds` in both jobs and merges only `fee` and `badge` in the nightly job.
  The Boolean `full` selects the job; the proof covers both values.

Confirm the runner collects those checks for each command.
The proof does not verify CI configuration or test discovery.

## Relate the states before sharing setup

When fixture states differ, define a relation between the original and proposed states.
Show that each admitted run starts in related states and that the relation preserves the observations the next step uses.
Do not assume identical initial states if one fixture is reused.

For example, suppose C consumes an item in a seeded queue and D checks its initial length.
With fresh queues both pass; with a shared queue D sees one fewer item.
To share the setup, prove that each check sees an equivalent snapshot and that cleanup leaves the required state for later tests.
If the checks interact, compare the original and proposed execution sequences, including errors and early exits.
Keep separate named tests if isolation, parallel execution, or individual results cannot be preserved.

## Check what the runner reports

In the shipping example, `sameVerdict` proves that checking the fee and badge gives the same overall verdict whether the runner stops at the first failure or not.
For an order of 10, `hiddenFailure` shows how the reports differ when free shipping starts at 11 instead of 10:

| Execution | Fee | Badge |
| --- | --- | --- |
| Independent checks | Failed | Failed |
| Stop after the first failure | Failed | Not run |

If both results matter, share only an immutable response and keep independent checks, or collect both results before reporting failure.
Check this behavior with a case where both assertions fail, not just a passing run.

## Separate a cost model from elapsed time

`bestForFive` checks a fixed cost table, not how long CI will take.
Suppose three serial runs measure A at 1, 1, and 4 seconds and B at 4, 1, and 1 seconds.
Adding the per-test medians predicts 2 seconds.
The paired totals are 5, 2, and 5 seconds, with a mean of 4 seconds.
This misses a 3-second mean target and violates a 3-second deadline twice.
