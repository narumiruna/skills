# RFC 001 — Outcome-First Planning

**Confirm the expected outcome before planning the implementation.**

RFC draft 0.1 · For discussion by `skills` maintainers

## Problem

A user asks, “Can you improve CLI search?” They may need to see a few options before they realize they want text output by default and an interactive picker only occasionally. If the agent starts planning a picker that opens on every search, the mismatch may not surface until the user reviews the task list.

[write-plans](https://github.com/narumiruna/skills/blob/main/skills/write-plans/SKILL.md) requires the agent to explain how behavior will change when presenting a plan, but not to confirm the outcome before breaking the work into tasks. The `Goal` section of the [plan template](https://github.com/narumiruna/skills/blob/main/skills/write-plans/assets/PLAN.md) can describe the purpose, but it does not require the agent to keep the example that helped the user decide. Readers who return to the plan may have to infer the intended behavior from the implementation steps.

## Goals and non-goals

- Show users a concrete outcome before planning the implementation so they can choose, combine, revise, or reject proposals.
- Tell readers in the opening section what will change, what will stay the same, and how to judge success.
- Reuse confirmed choices that still apply. Confirming an outcome authorizes only further planning. The existing rules for implementation and publication still apply.
- Do not add a `research-codebase` skill or require scores, HTML previews, or separate documents for every request.

## Proposal

### What the first response should look like

Consider a hypothetical CLI that only lists search results. The user asks, “Improve search so I can pick a package faster.” Here is a preview of two possible outcomes:

| Action | A: Interactive by default | B: Interactive only with a flag |
| --- | --- | --- |
| Run `app search py` in a terminal | Use the arrow keys to select a package right away | See the usual text list |
| Select a package with the keyboard | No extra flag needed | Add `--interactive` |
| Pipe regular search results to another program | Keep text output | Keep text output |

> I recommend A if you usually select a package. If you often copy the list, B lets you keep working as you do now. What would you like to see when you run `app search py` without a flag?

Pause here. If the user says, “B, but let me select more than one package,” update the preview so they can check the new behavior.

```text
$ app search py --interactive
[x] python
[ ] python-dev
[x] python-pip
Press Space to toggle selection, then Enter to confirm.

python
python-pip
```

> Regular search stays the same. In interactive mode, pressing Enter prints the selected package names, one per line. It does not install any packages. Is that what you expected?

Choosing B confirms only the differences shown in the table. The output format for multiple selections is still a proposal. Wait for the user to confirm the updated preview before planning the implementation.

### Workflow and responsibilities

```mermaid
flowchart TD
    R["write-plans checks the request and current behavior"] --> K{"Does a confirmed outcome still apply?"}
    K -->|Yes| P["Record the example and success criteria, then break the work into tasks"]
    K -->|No| V["Show the outcome and key differences"]
    O["User explicitly invokes propose-ranked-options"] --> V
    V --> D{"User feedback"}
    D -->|Revise or combine| V
    D -->|Confirm outcome| P
    D -->|Defer| S["Stop without creating an implementation plan"]
    P -->|A constraint changes the outcome| V
    P -->|Separate authorization to execute| E["execute-plans verifies each outcome"]
```

**Preview.** Check the current behavior and constraints first. If the direction is clear, show one example. Use the same scenario and data to show any differences in user actions, output, or scope. Use Mermaid for workflows or dependencies. If users need to try the options to tell them apart, a local HTML preview can simulate the interaction. Clearly label what the preview simulates.

**Comparison.** For the first version, we recommend that `write-plans` handle brief comparisons. When this RFC was drafted, users had to invoke [propose-ranked-options](https://github.com/narumiruna/skills/blob/main/skills/propose-ranked-options/SKILL.md) explicitly. We recommend keeping full scoring and ranking available on request. If the user has already chosen a fully specified option, carry that choice forward. A top ranking, silence, or a stated preference alone does not count as confirmation.

**Handoff.** Add `Expected Outcome` after `Goal` in `PLAN.md` to record the example and scope the user confirmed. The text must describe the expected behavior well enough to reproduce it even if the temporary HTML preview is no longer available. Use the existing `Completion Checklist` to give each success criterion a corresponding check. If the user already approved the same outcome through `resolve-github-issues`, reuse that approval and retain its original delivery constraints.

### Skill architecture

```mermaid
flowchart LR
    U["User"] --> W["write-plans"]
    U -->|Explicit request| O["propose-ranked-options"]
    W -.->|Automatic invocation under discussion| O
    O -->|User's chosen outcome| W
    W -->|Write after confirmation| P["PLAN.md"]
    P -->|Separate authorization to execute| E["execute-plans"]
```

### Interaction sequence

```mermaid
sequenceDiagram
    actor U as User
    participant W as write-plans
    participant O as propose-ranked-options
    U->>W: Describe the request
    W->>W: Check current behavior and constraints
    opt User requests a full comparison
        U->>O: Explore possible approaches
        O-->>U: Show rankings and previews
        U->>W: Share the choice and any changes
    end
    loop Until confirmed
        W-->>U: Show the expected behavior
        U->>W: Revise, combine, or confirm options
    end
    W->>W: Plan implementation and verification
    W-->>U: Present the plan
```

### Example plan opening: option B with multiple selections confirmed

> **Goal** Let users select multiple packages at once while keeping the existing search behavior.
>
> **Expected Outcome** The text output of `app search py` stays the same. Adding `--interactive` lets users select multiple packages. If a user selects `python` and `python-pip` and presses Enter, the command prints only those two names, one per line. Search does not install any packages.

To verify the outcome, compare regular search output before and after the change using the same test data. Then repeat the steps from the preview. Check that the output lists only the selected packages, one per line, and that no packages were installed. If a technical constraint forces a change to the outcome, return to the preview first. If only the internal implementation changes, keep the confirmed outcome.

### How to organize the plan

| Section | Contents |
| --- | --- |
| Outcome summary | Goal, Expected Outcome, and Success Criteria. Include Key Decisions and Non-Goals when needed. |
| Implementation and verification | Context, Architecture, Plan, and Completion Checklist. Include Rollback / Recovery and External Handoff when needed. |

Success criteria describe observable behavior. The completion checklist records how to check that behavior and what evidence the checks produced.

## Alternatives and trade-offs

| Approach | What users gain | Trade-off |
| --- | --- | --- |
| Change only `PLAN.md` | Readers can find the outcome more easily when they return to the plan. | The agent may still finish the entire plan before the user confirms the direction. |
| Have `write-plans` preview the outcome first and let the user request a full ranking (recommended) | Users can confirm the outcome in one place and still use a separate comparison tool. | The two skills may develop inconsistent preview guidance over time. |
| Let `write-plans` invoke ranking automatically when needed | Users get a full comparison without switching skills manually. | Maintainers must revisit the explicit invocation rule and decide when to trigger ranking. Scoring may add work even for simple decisions. |
| Have users invoke both skills manually | Users can explore options in any order. | Calling `write-plans` alone may still skip outcome confirmation. |
| Merge the two skills | Users have a single starting point. | The agent must load planning instructions even when users only want to compare names or designs. |

## Questions for reviewers

1. When the options lead to substantially different outcomes, is a brief comparison enough? When should the agent automatically provide a full ranking?
2. If the user explicitly chooses an option after seeing it in full, does that count as confirmation? We recommend asking again only if the proposal adds behavior or an unresolved assumption could affect the outcome.
3. Which decisions need numerical scores? Should we require a full ranking only when the scores help users weigh the trade-offs?
4. Which interactive previews are worth keeping long term? If the HTML preview expires, can readers reproduce the chosen outcome from the text and examples in the plan?
