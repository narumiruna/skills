# Rex commands for Pi panes

These examples adapt the installed Rex guide for Pi agents.
For version-specific behavior, run `rex __internal skill` and check `rex COMMAND --help`.
On WSL, use `rex.exe __internal skill` and substitute `rex.exe` for `rex` below.

## Find a pane

A session contains windows (tabs), and each window can contain several blocks (panes).
`rex ls --json` lists sessions, not agents.

| Target | How to identify it |
| --- | --- |
| Beside this terminal | Match `$REX_BLOCK` to the live `block_id` from `rex whoami --json`. |
| Named session or pane | Get the session ID from `rex ls --json`, then run `rex block ls -s "$session_id" --json`. |
| Focused pane | Run `rex session inspect "$session_id" --json` and read `focused_block_id` in the window matching `active_window_id`. |
| Previously opened agent | Check the saved full ID with `rex block inspect "$pane" --json`. |

A pane can keep its ID when it moves, and a label can match several panes.
If Rex cannot identify your pane or more than one target fits, resolve the target before acting.
Ask the user if the listing does not settle it.
Use the literal full ID if shell variables do not persist between calls.

## Choose placement

Put Rex options before `--` and the program and its arguments after it.

- `rex split -b "$anchor"` places a new pane on the right by default.
  Use `--split=below`, `--split=above`, or `--split=left` to change direction.
  `--ratio 30` gives the new pane 30 percent of the split.
- Add `--focus=false` to keep the current pane focused while starting Pi.
- List panes in the confirmed window with `rex block ls -w "$window_id" --json`.
  Compare candidates with `rex block call -b "$pane" size` using each full block ID.
- If the window has no room for another split, replace `rex split -b "$anchor"` and any split options with `rex run`.
  Keep the same launch arguments and use the new pane as the anchor for subsequent agents.
  Omit `--wait` for interactive Pi: it waits for the program to exit, not for a reply.
- To show an existing agent, use `rex focus "$pane"`.
  `rex zoom "$pane" --on` maximizes the pane and `--off` restores the layout.

## Check input and output

- `rex send --submit` pastes the text and presses Enter together.
  Without `--submit`, the text stays in the input field.
  Use `rex send-key` only for a requested key press, not for prompt text.
  If sending times out, inspect the pane before retrying to avoid duplicate prompts.
- `rex capture` includes available scrollback on the normal screen.
  If the last 30 lines do not identify Pi, check the full screen with `rex capture -b "$pane" --trim --unwrap`.
  Check `rex block call -b "$pane" modes` if earlier output is missing.
  When `screen` is `alternate`, only the visible screen is available.
- If a pane remains after a failed launch, check `rex block call -b "$pane" process` for the process state and `last_exit`.
  A live process does not prove Pi is ready or that a task finished.
