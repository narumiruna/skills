---
name: audit-agent-context
description: Audit repository instructions for AI agents, remove redundant prose, enforce rules with verified checks where possible, and test whether the remaining guidance improves agent output. Use when asked to reduce agent context or measure the value of AGENTS.md, skills, or agent-facing architecture and spec docs. Not for ordinary documentation edits.
---

# Audit Agent Context

Audit only unstructured text intended for agents: `AGENTS.md`, skill instructions, and agent-facing architecture or specification Markdown.
Use the scope named in the request, or the entire repository if none is given.
Keep out-of-scope agent guidance unchanged in both the working tree and every evaluation condition.
Respect repository change rules and ask before costly evaluations or sharing repository data with an external judge.
For a read-only request, report proposed changes without applying them.

## Inventory and prune

1. List every in-scope file and its size in bytes.
   For each claim, record its location and the evidence for its classification.

   | Claim | Action |
   | --- | --- |
   | Restates code or types | Remove the redundant text after verifying the match. |
   | Mechanically enforceable | Add or reuse a type, compiler check, lint, or test, and verify that it catches a violation before removing the prose. |
   | Requires judgment | Keep a concise candidate for evaluation. |

2. Use the verified changes as the shared evaluation baseline.
   If root instructions are in scope, keep only guidance that automated checks cannot enforce as a candidate.
   If no candidates remain, report the verified removals and skip evaluation.

## Test the remaining text

If the user explicitly skips evaluation, go to **Apply the rule and report** without running trials.

1. Choose one or two representative repository tasks that exercise the candidate guidance.
   Before running them, record the objective scoring rubric, automated probes (including edge cases), and the rule for pruning.
   For example, keep a larger text set only if its median score is at least two points higher than the smaller set's.
2. Prepare three clean commits that differ only in their in-scope text.

   | Condition | In-scope text |
   | --- | --- |
   | A — Full | All text remaining after the initial prune. |
   | B — Domain only | Only the domain-specific instructions from A. |
   | C — Minimal | Only minimal root instructions if they are in scope, otherwise no in-scope text. |

3. Run three fresh, isolated replicates per task and condition.
   Hold the task prompt, model version, reasoning effort, harness, tool access, and scoring probes fixed.
   Use disposable workspaces and do not let runs share transcripts or artifacts.
4. Check the traces for text leaks and record which guidance appeared in the initial context and which files the agent actually opened.
   Rerun trials with leaked text or mismatched settings before scoring.
5. Diff each run against its own starting commit so the condition setup is not part of the result.
   Give a separate judge model only those diffs and build artifacts, with condition labels, branch names, commit IDs, and run notes removed.
   Run the same automated probes on every output and use the recorded rubric to combine the results.

## Apply the rule and report

- Apply the recorded prune rule only when the evaluation is valid and edits are authorized.
- Turn recurring failures into tests or lints if the repository permits it and the failures are mechanically detectable.
- Create a new temporary directory with `mktemp -d /tmp/skill-audit-agent-context.XXXXXXXX` for each audit.
- Save a Markdown report in that directory, even if the evaluation is skipped or blocked.
  - If the evaluation ran, include scores for each task and condition, which guidance was never opened, where extra text helped or hurt, and what changed.
  - If evaluation is blocked or skipped, explain why and keep untested candidates by default.
    Apply any specific edits the user directly requested and label them as untested, not as evaluation results.
- Summarize the results in your response and give the absolute path to the report.
