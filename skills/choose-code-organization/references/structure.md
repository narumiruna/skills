# Evaluate structural decisions

Read applicable repository instructions, manifests, documentation, source files, and tests.
For an existing project, sample recent relevant changes when history is available.

```sh
git log -n 20 --no-merges --name-status -- path/to/package
```

Inspect diffs to distinguish shared responsibilities from incidental co-edits, mandatory registration, formatting, generated output, and bulk migrations.

For a new project, derive likely tasks from the requirements and label them as hypothetical.
For a directory-tree-only review, mark dependencies and verification costs as unknown unless other evidence establishes them.

## Trace representative changes

Choose two or three tasks, including a common local change and a change that crosses boundaries.

For each task, identify:

- The entry point, behavior owner, collaborators, and public contract.
- The paths a contributor must understand versus those they must edit.
- The implementation details callers must know.
- The smallest meaningful verification command and its dependencies.

Identify why the change spreads.
Check whether the problem is navigation, ownership, coupling, registration, or verification rather than directory structure.

If the current layout supports these tasks without meaningful friction, retain it.

## Compare viable alternatives

Compare the current layout with the strongest one or two alternatives using the same tasks.
For a new project, include the simplest viable layout as the baseline.

Evaluate human fit and AI agent fit separately.

- **Human fit:** Predictable ownership, vocabulary, review scope, cognitive load, and onboarding effort.
- **AI agent fit:** Searchable names, clear entry points, relevant examples, required cross-module reads, and focused verification.
  Account for available search, symbol, and reference tools.

For both, consider information hiding, boundary enforcement, change coupling, and verification costs.

| Rating | Meaning |
| --- | --- |
| High | Routine tasks have a predictable owner and a focused verification path. |
| Medium | Routine tasks require an additional lookup or coordination step. |
| Low | Routine tasks repeatedly involve unrelated modules or ambiguous ownership. |
| Unknown | Available evidence cannot establish the cost. |

Support each rating with a concrete task, path, or constraint.
Evaluate migration cost separately, including public imports, compatibility, test setup, and churn.

Prefer observed correctness, regression, and verification results over proxy metrics such as file counts or token usage.
Report measurements only when supported by evidence.

Do not rank organization strategies universally.
Prefer the current layout in a tie.
