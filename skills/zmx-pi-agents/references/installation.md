# Install zmx and Pi

Check the host and account that will run the agent.
For SSH, run these checks on the remote host.
For WSL, use the same Linux distribution for both tools.

```bash
command -v zmx && zmx version
command -v pi && pi --version
```

Reuse working installations.
Ask before installing or upgrading software unless the user has already authorized it.

## zmx

With Homebrew, use the [official zmx tap](https://zmx.sh/getting-started#homebrew):

```bash
brew install neurosnap/tap/zmx
```

Without Homebrew, check `uname -sm` and select the matching [macOS or Linux binary](https://zmx.sh/getting-started#binaries).
For example, `Darwin arm64` maps to `macos-aarch64`.
Compare `shasum -a 256` on macOS or `sha256sum` on Linux with the archive digest for the same [release](https://github.com/neurosnap/zmx/releases).
Only extract `zmx` into a directory on `PATH` if the digests match.

Run `zmx version`, `zmx help`, and `zmx list` from the shell that will manage the agents.
Check that `run` supports `-d` and that `send` and `history --screen` are available.
An empty session list is normal on a new installation.

## Pi

Follow the [Pi installation guide](https://docs.earendil.com/pi/latest/quickstart) or, with Node.js 22.19 or later and npm, run:

```bash
npm install -g --ignore-scripts @earendil-works/pi-coding-agent
pi --version
```

If Pi needs a provider login, have the user run `/login` in an interactive Pi session on that host.
Do not send credentials through `zmx send` or include them in captured output.
