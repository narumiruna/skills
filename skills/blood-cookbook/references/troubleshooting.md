# Diagnosing Blood failures

These cases were reproduced with Blood 0.0.22 on Linux.
In a project, use `blood --json check` to inspect diagnostic codes and locations.
For a standalone script, reproduce with the same `blood run` command and inputs.

## Project or script?

| Symptom | Cause and fix |
| --- | --- |
| `no_project` from `blood check file.blood` or `blood show --sig` | No enclosing manifest. Run project commands from a package or workspace. For a trusted standalone file, use `blood run file.blood`; use `blood guide std` for signatures outside a project. |
| `syntax_error` on an initial `let` | Script mode still parses declarations. Move the statement into `pub fn main()`; adding a namespace alone does not fix it. |
| `expected exactly one build entry` | Check that the script defines one `main` entry point. A function called `start` is not selected automatically. |

## Language diagnostics

| Diagnostic and failing form | Correction |
| --- | --- |
| `old_syntax`: `let mut count: u64 = 0` | Write `let count: u64 = 0`. Keep `mut` for exclusive borrows. |
| `unknown_field`: `args.len` | Call the method: `args.len()`. |
| `dot_call`: no method `.iter` on a vector | Borrow elements directly with `for item in items { ... }`. |
| `service_wiring`: `std.os.args()` needs `std.sys.Env` | Declare the service in `needs` and ensure the caller supplies it. Check the package's allowed capabilities before expanding access. |
| `unhandled_failure`: matching `.Some` on `items.get(i)` | `Vec.get` can fail with `NotFound`. Use `get_view` for an optional borrow, or propagate the failure when absence is an error. |
| `unhandled_failure`: `std.num.parse_u64(text)?` | Check the full signature, not just the first reported type. Handle or declare both `std.Malformed` and `std.Overflow`. |

## Test and execution errors

- **`no matching tests` (exit 2):** verify the qualified name with `blood test --list` and narrow the filter again.
  A selection failure is not a passing run.
- **`--engine vm cannot capture output`:** remove `--show-output` for VM tests or use `--engine native --show-output`.
- **`test wants vm or native`:** build for `wasm32-wasip1` and execute the module in a WASI runtime.
  On a host that cannot launch Wasm directly, even `blood run --target wasm32-wasip1` can build successfully and then fail to start the module.
