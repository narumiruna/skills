---
name: blood-cookbook
description: Write, review, debug, build, and test Blood programs with runnable examples and troubleshooting recipes. Use for .blood scripts, packages (package.blood), workspaces (workspace.blood), Blood compiler diagnostics, and native, VM, or WASI workflows with the blood CLI.
---

# Blood cookbook

## Check the target

1. Read the project instructions and identify the relevant script, package, or workspace.
   Check the entry point, dependencies, and CI commands before choosing how to run it.
2. Check the `toolchain` pin in `workspace.blood`, or in `package.blood` for a standalone package.
   A missing pinned version can trigger a download; set `BLOOD_TOOLCHAIN_AUTO=0` before invoking Blood when downloads are not authorized.
   Run `blood --version` from the target directory.
   Do not change the pin or global default to make a local check pass.
3. Use that version's `blood guide` for the core rules and `blood guide list` to find specific topics.
   If Blood is unavailable, use the project's source and CI configuration and identify what remains unverified.

## Write or review code

- For a standalone script, put statements in `pub fn main()`, not at file scope.
  Blood 0.0.22 accepts scripts without a namespace or manifest.
- Check unfamiliar syntax with `blood guide language`, borrowing with `blood guide ownership`, and services or failures with `blood guide effects`.
  Do not assume Rust or Go syntax or library names.
- Look up APIs with `blood guide std`.
  In a project, confirm the exact signature with a command such as `blood show --sig std.num.parse_u64`.
  Check argument ownership, required services, and possible failures before choosing how to call it.
- Use [recipes](references/recipes.md) for common decisions and runnable examples:
  - [CLI arguments and mutable parameters](references/examples/basics.blood)
  - [Optional input, typed failures, and exit codes](references/examples/error_handling.blood)
  - [Concurrent JSON decoding](references/examples/concurrency.blood)
- For diagnostics, start with the first error and its source location.
  Consult `blood guide traps` and [troubleshooting](references/troubleshooting.md) for known symptoms.
  When fixing an error, rerun the command that reproduced it.

## Verify the result

For read-only work, do not edit files or run code that changes project state.
For changes, follow the project checks and use the [toolchain guide](references/toolchain.md) for the relevant targets.

- Run a trusted standalone script with `blood run FILE.blood -- ARGS`.
  Check output and exit status for normal input and a relevant edge case.
- In a package or workspace, run focused tests while iterating, then `blood check`, `blood test`, and `blood lint`.
  Confirm the intended tests ran and build affected entry points; tests can miss code reachable only from `main`.
- Report the Blood version, checks and targets exercised, and any failures or skipped checks.
  Distinguish a successful build from a successful run.

## Keep reusable findings

Verify new findings with a minimal example on the affected Blood version and target.
Keep project-specific rules in the project and prefer a `blood guide` lookup over copying an API catalog.

- If authorized to maintain this skill, update the relevant recipe, toolchain note, or diagnostic.
  Record the version, target, symptom, cause, fix, command, and observed result.
- Otherwise, offer the finding without editing the skill.
- Recheck older workarounds before recommending them on a different version.
