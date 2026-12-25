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
| `syntax_error`: `let test = true` | `test` is a keyword. Rename it to `condition` or use `r#test`. Rerun `blood check` before investigating downstream `unbound_name` errors. |
| `old_syntax`: `let mut count: u64 = 0` | Write `let count: u64 = 0`. Keep `mut` for exclusive borrows. |
| `unknown_field`: `args.len` | Call the method: `args.len()`. |
| `dot_call`: no method `.iter` on a vector | Borrow elements directly with `for item in items { ... }`. |
| `dot_call`: no method `.accepts` after moving the caller to another file in the same namespace | For `priv fn Item.accepts`, keep `item.accepts(n)` in the method's file or use a `priv` function called as `accepts(item, n)` across files. |
| `service_wiring`: `std.os.args()` needs `std.sys.Env` | Declare the service in `needs` and ensure the caller supplies it. Check the package's allowed capabilities before expanding access. |
| `unhandled_failure`: matching `.Some` on `items.get(i)` | `Vec.get` can fail with `NotFound`. Use `get_view` for an optional borrow, or propagate the failure when absence is an error. |
| `unhandled_failure`: `std.num.parse_u64(text)?` | Check the full signature, not just the first reported type. Handle or declare both `std.Malformed` and `std.Overflow`. |

### `unsupported_pattern` with `is` alternatives

`item is .A | .B` can test the variant, but `blood check` rejects `item is .A { index, .. } | .B { index, .. }` even when both alternatives bind the same name.
Bind the field in separate `if` statements:

```blood
@derive(Copy)
priv enum Item { A { index: u64 }, B { index: u64 } }

priv fn index_of(item: Item) -> Option<u64> {
    if item is .A { index, .. } { return .Some(index) }
    if item is .B { index, .. } { return .Some(index) }
    .None
}
```

## Test and execution errors

- **`no matching tests` (exit 2):** verify the qualified name with `blood test --list` and narrow the filter again.
  A selection failure is not a passing run.
- **`VM byte cap spent (67108864)`:** `blood test --engine vm` can refuse a test that passed on native.
  For example, two batches of 36 calls to `std.bytes.Bytes.zeroed(1048576)` hit this cap in one test but passed in separate `test` blocks.
  Split only independent cases, keep the original sizes and assertions, and rerun both engines.
  If a single case still exceeds the cap, investigate its allocations instead of shrinking the input.
- **`--engine vm cannot capture output`:** remove `--show-output` for VM tests or use `--engine native --show-output`.
- **`test wants vm or native`:** build for `wasm32-wasip1` and execute the module in a WASI runtime.
  On a host that cannot launch Wasm directly, even `blood run --target wasm32-wasip1` can build successfully and then fail to start the module.
