---
name: choose-code-organization
description: Choose how to organize code when adding features, deciding where code belongs, splitting files or modules, extracting shared logic, or evaluating a project structure. Apply suitable organization strategies based on ownership, change patterns, dependencies, and verification costs. Use during implementation when a meaningful organization decision is needed, or when explicitly asked to recommend a layout. Skip routine edits with an obvious existing home.
---

# Choose Code Organization

Choose the simplest organization that helps humans and AI agents find, understand, change, review, and verify code correctly.
Preserve repository conventions unless there is evidence that they interfere with the requested work.

Keep recommendations read-only unless implementation is requested.
During implementation, limit structural changes to the authorized work.

## Choose the scope

- **Local decision:** When adding or changing code, inspect nearby implementations, callers, dependencies, and tests.
  Apply the relevant principles and strategies below.
  Do not produce an architecture report for routine decisions.
- **Structural decision:** When choosing or reconsidering a project layout, follow the [structural evaluation steps](references/structure.md).
  Evaluate one package at a time unless workspace boundaries are part of the decision.

## Optimize for correct changes

Use these principles together rather than optimizing any one in isolation.

| Principle | Decision question |
| --- | --- |
| Locality of change | Can related behavior change without editing unrelated modules? |
| Discoverability | Can a contributor find the owner from the task description? |
| Information hiding | Can callers use the behavior without understanding its implementation? |
| Enforced boundaries | Can invalid dependencies or access be detected automatically? |
| Fast feedback | Can the affected behavior be verified with a focused check? |

Prefer predictable ownership and cohesive modules over arbitrary limits on file size, directory depth, or file count.

## Choose a grouping strategy

Identify what changes together and why.
Choose the primary grouping that best matches that responsibility.

| Strategy | Use when | Watch for |
| --- | --- | --- |
| Flat | A small, cohesive package has few entry points. | Unrelated responsibilities accumulating. |
| By feature | Product capabilities are recognizable and change independently. | Duplicated business rules. |
| By responsibility | A runtime, SDK, or library has stable technical duties. | Vague managers and overlapping ownership. |
| By domain | Business areas have distinct vocabulary, rules, or owners. | Premature boundaries. |
| By component | Consumers depend on a cohesive component through a stable API. | Access to private implementation details. |
| By use case | Individual operations have distinct workflows. | Duplicated invariants across operations. |
| By layer | Dependency direction or technical layer changes dominate maintenance. | Routine feature changes crossing every layer. |
| By type | Framework discovery or homogeneous artifact workflows require it. | Unrelated features sharing generic buckets. |

Combine strategies when they solve different problems.
For example, organize by domain and enforce layers within each domain.

Add another grouping level only when it improves navigation, ownership, or dependency control.
Keep directory grouping separate from architectural patterns, dependency direction, and deployment boundaries.

## Place and extract code

- Start with the module that owns the behavior.
  Inspect actual imports and callers rather than relying on filenames.
- Colocate private helpers, types, fixtures, and tests with their consumers where tooling permits.
- Keep code together when it changes for the same reason.
  Separate responsibilities that evolve independently.
- Use a vertical slice when a feature or use case can own its end-to-end behavior and verification.
  A feature directory alone does not establish a vertical slice.
- Extract shared logic when consumers share the same rule or invariant, not merely similar code.
  Give that rule one explicit owner and a small interface.
- Keep implementation details private.
  Prefer interfaces that hide meaningful complexity over wrappers that merely forward calls.
- Name shared modules after the responsibility they own.
  Avoid generic containers such as `utils` or `common` when a more specific responsibility can be identified.

A directory move alone does not remove a dependency.

## Preserve boundaries

Identify public entry points, permitted dependencies, and private implementation details.
Distinguish documented conventions from constraints enforced by visibility, package exports, types, linters, or automated tests.
Check for dependency cycles, unintended public APIs, and consumers reaching into private modules.

Prefer the simplest available mechanism that enforces the intended boundary.
When proposing a new rule, explain what it rejects and how a contributor should correct a violation.
Do not weaken existing checks to accommodate a proposed layout.

Apply relevant language and framework constraints:

- **Python:** Package exports, import cycles, test discovery, and mirrored test trees.
- **Go:** Package identity, import paths, exported identifiers, internal visibility, and import cycles.
- **Rust:** Module declarations, visibility, re-exports, and crate boundaries.
- **TypeScript:** Package exports, path aliases, framework routing, test globs, and runtime import cycles.

For parallel work, check shared interfaces, mutable state, schemas, events, and configuration as well as overlapping files.
Establish changing contracts before parallelizing dependent work.
Verify the integrated behavior afterward.

## Verify and report

Derive verification commands from project configuration.
Distinguish focused checks from integration and contract tests.
Identify required external services or infrastructure.

For an authorized implementation, run relevant checks and confirm that the resulting ownership and dependencies match the decision.
Report failures and checks that could not run.

For a structural recommendation:

1. Lead with one recommendation, its scope, and the strongest reason.
2. Distinguish observed behavior from assumptions.
3. Compare candidates in a table with Strategy, Human fit, AI agent fit, Migration cost, and Decisive trade-off.
4. Show a compact directory tree using real names and mark new paths.
5. Walk one task through the current and proposed layouts, including verification.
6. Identify the owner of shared behavior, private dependencies, and how important boundaries are enforced.
7. Give the smallest reversible next step and a condition for keeping or reverting it.

Mark unexecuted verification commands as proposed.
If retaining the current layout, name a concrete trigger for reconsideration.

Keep the response proportional to the decision and use the user's language.
