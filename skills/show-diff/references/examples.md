# Examples

The repository examples use fictional changes and generic identifiers.

## Current local changes

Request: “Show diff.”

High-level diff (summary, not a patch):

```diff
diff --git a/docs/setup.md b/docs/quickstart.md
rename from docs/setup.md
rename to docs/quickstart.md
@@ First-run setup @@ Setup works with defaults.
- Ask readers to edit the configuration before the first run.
+ Start with defaults and document configuration as optional.
```

## Changes proposed by a branch

Request: “Show what `feature/export` adds to `origin/main` for the PR.”

`origin/main...feature/export` (summary, not a patch):

```diff
diff --git a/docs/export.md b/docs/export.md
@@ Export formats @@ Export adds JSON support.
- Export supports CSV only.
+ Export also supports JSON.
```

## Actual changes after a PR merges

Request: “What changed on the target branch when this PR merged?”
For a verified merge commit `M` on the target branch, compare `M^1` with `M`.

Target branch before → after (summary, not a patch):

```diff
diff --git a/config/retention.conf b/config/retention.conf
@@ Log retention @@ Application logs now expire after 30 days instead of 7.
- Keep application logs for 7 days.
+ Keep application logs for 30 days.
  Audit logs still expire after 7 days.
```

## Follow-up asking for exact lines

Request: “Show the exact lines for log retention.”

Partial diff (`config/retention.conf` only):

```diff
@@ -3 +3,2 @@
-log_days=7
+application_log_days=30
+audit_log_days=7
```

For “Show the full raw patch,” show the complete actual diff for the same comparison, not this excerpt.

## Showing an added route in one Mermaid diagram

Request: “Use Mermaid to show the invoice workflow before and after adding CSV export.”

Filtering and manual copying stay the same; the plan adds another way to get the filtered results.

```mermaid
flowchart LR
    Filter[Filter invoices] -->|Retained| Copy[Copy results manually]
    Filter -. Proposed addition .-> Export[Click Export CSV]
    Export -.-> Download[Download filtered invoices]
```

## Comparing alternatives across shared criteria

Request: “Compare Python and Rust.”

| Criterion | Python | Rust |
| --- | --- | --- |
| Type checking | Dynamic by default; optional type hints can be checked with separate tools. | Static; the compiler checks types before the program runs. |
| Memory management | The runtime manages object lifetimes automatically. | Ownership and borrowing rules are checked at compile time. |
| Typical uses | Automation, data analysis, and prototyping. | Native CLI tools, system components, and performance-sensitive services. |

## Comparing two algorithms in diff format

Request: “Show diff between Adam and RMSProp.”

Concept comparison (original Adam vs. basic RMSProp without optional momentum):

```diff
--- Adam
+++ RMSProp
@@ Gradient for the update @@ Adam averages gradients; RMSProp uses the current gradient.
- Uses a moving average of gradients before per-parameter scaling.
+ Uses the current gradient before per-parameter scaling.

@@ Bias correction @@ Only Adam corrects the initial bias.
  Both track a moving average of squared gradients to scale each parameter's step.
- Corrects the initial bias of both moving averages.
+ Does not apply Adam-style bias correction.
```

## Comparing two systems of government

Request: “Show diff between a parliamentary system and a presidential system.”

Concept comparison (typical systems; constitutional details vary):

```diff
--- Parliamentary system
+++ Presidential system
@@ Executive leadership @@ Only the prime minister needs the legislature's confidence.
- A prime minister leads the government, which depends on the legislature's confidence.
+ A separately elected president leads the executive without needing the legislature's confidence to stay in office.

@@ Early removal @@ Loss of legislative support alone cannot remove a president.
- A vote of no confidence can bring down the government.
+ Loss of legislative support alone does not end the president's fixed term; early removal follows a separate constitutional process.
```
