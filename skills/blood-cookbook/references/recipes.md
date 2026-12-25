# Blood recipes

These examples ran with Blood 0.0.22 on Linux.
Run the commands from the skill directory.
Each file is a standalone script, not a workspace member.

## Collect command-line arguments

```sh
blood run references/examples/basics.blood -- '  red  ' '  ' blue
```

Expect `red, blue` on stdout.
With no arguments, expect a blank line.

- `std.os.args()` starts at the first user argument, not the program name.
  Declare `std.sys.Env` for arguments and `std.sys.Stdio` for output.
- Use `let labels: Vec<str> = []` for a mutable local.
  A plain parameter borrows; use `mut` on both the parameter and the argument to let a helper update the caller's vector.
- `labels.push(move label)` transfers the owned string into the vector.
  The method call borrows the receiver mutably without an explicit `mut`.
  Check `blood guide ownership` before cloning to resolve a borrow error.

## Choose how to handle missing data

Choose based on the caller's contract, not on the method name.

| Intent | Blood expression | What the caller handles |
| --- | --- | --- |
| Borrow a vector element if present | `items.get_view(i)` | `Option<view T>` |
| Keep an owned copy if present | `items.get_cloned(i)` | `Option<T>` |
| Propagate a missing element | `items.get(i)?` | `NotFound` in the function's `fails` clause |
| Look up an optional map value | `counts.lookup(key)` | `Option<V>`, unlike `counts.get(key)` which can fail |

Direct indexing traps on an invalid index.
Use it only when the index is known to be in bounds.

## Distinguish missing, malformed, and out-of-range input

```sh
blood run references/examples/error_handling.blood -- 42
```

Run the same script with the arguments below.
Omit the whole `-- 42` suffix for the missing case.

| Argument | Result | Exit |
| --- | --- | --- |
| `42` | stdout: `count=42` | 0 |
| None | stderr: `expected a count` | 2 |
| `many` | stderr: `invalid count` | 1 |
| `18446744073709551616` | stderr: `count too large` | 1 |

Use `let .Some(text) = args.get_view(0) else { ... }` for absence.
Within `try { ... } catch { ... }`, use `?` to send parse failures to the matching handler.
The script handles `std.Malformed` and `std.Overflow` separately and propagates only the output error.
Use `expr ?? fallback` only if the same default is correct for **every** failure of that call.

## Decode independent JSON inputs

```sh
blood run references/examples/concurrency.blood
```

Expect `left=2 right=1` on stdout.
The type annotation `Vec<str>` tells `std.json.decode` what to decode.
The helper declares `needs { std.tasks.Tasks }`; the caller supplies `std.tasks.PoolTasks` with `provide`.
Use `all` when both results are required: it returns them in source order and cancels and joins siblings on failure.
See `blood guide concurrency` for scheduling differences; correct output alone does not demonstrate parallel execution.
