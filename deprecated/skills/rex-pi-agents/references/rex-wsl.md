# Start Pi in Windows-hosted Rex from WSL

Use `rex.exe` for Rex commands and `wsl.exe` to launch Pi.
A bare split can open PowerShell.
Pass the Linux project path to `wsl.exe --cd`, not to Rex's `-c`.

1. Check the live `session_id` and `block_id` with `rex.exe whoami --json`.
   Use `$REX_BLOCK` only if it matches the intended anchor.
2. If the user specifies a distribution, set `distro` to that name in the same Bash call.
   Otherwise use `WSL_DISTRO_NAME`.
   If neither is set, run `wsl.exe -l -q` and confirm the distribution.
   For another distribution, verify that the Linux user and directory exist there first.
3. Run the availability check and split with the same distribution, account, and directory.
   Use `--shell=none` so Rex starts `wsl.exe` directly.
   Keep `-- pi` rather than `--exec pi` when Pi depends on the distribution's shell for its PATH.

```bash
name=review
wsl_args=(-d "${distro:-$WSL_DISTRO_NAME}" -u "$(id -un)" --cd "$PWD")
wsl.exe "${wsl_args[@]}" -- pi --version &&
  rex.exe split -b "$REX_BLOCK" --label "pi-$name" --shell=none --json -- \
    wsl.exe "${wsl_args[@]}" -- pi
```

Read `block_ids[0]` from the JSON directly if `jq` is unavailable.
The process reported by Rex can be `wsl.exe` even when Pi is running.
Confirm Pi is ready with `rex.exe capture -b "$pane" --trim --unwrap` before sending a prompt.
