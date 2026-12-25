# Command reference

```
$ terminal-browser help
Usage: terminal-browser [url] [options]
       terminal-browser <command> [args]

  open                 Open the browser in a terminal pane
  ls                   List running browsers and their tabs
  setup                Configure terminals and agents so terminal-browser works best
  upgrade              Upgrade to the latest release
  new-tab              Open a tab here, and a browser too if there is none
  clear-browsing-data  Clear cookies, site data and cache, like a browser's Clear browsing data
  shutdown             Stop the daemon
  config               Get and set settings and shortcuts
  action               Use the open browser through the agent-browser CLI

terminal-browser <command> --help for one command's options
terminal-browser --version prints the installed version
```

```
$ terminal-browser open --help
Usage: terminal-browser open [url] [options]

Opens the browser in the current pane. Pass --split to open it in a new
split pane instead.

The url can be a normal url, a localhost port, or a path to an html file.

Options:
  --split <direction>   Open in a new pane: right, left, down, up
  --size <fraction>     How much of the space the split takes (0.2 to 0.95)
  --ssh <user@host>     Perform all network requests through a remote server, then
                        proxy the result back to the local terminal-browser instance
  --allow-clipboard-read
                        Lets websites read from clipboard.
  --transparent         Draw websites with no background colors as transparent pixels

Examples:
  terminal-browser open localhost:3000
  terminal-browser open ./report.html --split right
  terminal-browser open github.com/zenbu-labs --split down --size 0.4
  terminal-browser open --ssh dev@build-box localhost:8080
```

```
$ terminal-browser ls --help
Usage: terminal-browser ls [options]

Lists the browsers running in this terminal tab, each with its tabs. The tab
ids it prints are what --tab takes in terminal-browser action.

Options:
  --all               Every browser, not just this terminal tab
  --json              Machine readable, including cdp ports and pane ids
```

```
$ terminal-browser setup --help
Usage: terminal-browser setup

Sets up configuration to make terminal-browser work best, this includes:
- installing agent skills
```

```
$ terminal-browser upgrade --help
Usage: terminal-browser upgrade

Checks this install's release channel and installs the latest version. Does
nothing when already up to date.
```

```
$ terminal-browser new-tab --help
Usage: terminal-browser new-tab [url] [options]

Opens a tab in a browser already open. By default, if there is a single
browser open in the current terminal tab, it will open a tab in that browser.
If there are no browsers, a new browser will be opened with the specified tab
as the initial (if ran from a shell without a TTY, it will open in a split to
the right). If there are multiple browsers, new-tab will error and a
--browser <key> is a required argument (<key> can be found by running
terminal-browser ls)

Options:
  --browser <key>     A browser key from terminal-browser ls

Examples:
  terminal-browser new-tab github.com
  terminal-browser new-tab --browser 90107-1 localhost:3000
```

```
$ terminal-browser clear-browsing-data --help
Usage: terminal-browser clear-browsing-data [options]

Clears cookies and site data, and cached images and files, for every site in
every terminal-browser window, signing you out. Asks first when run in a
terminal; otherwise needs --yes. Reload open pages to see the change.

Options:
  -y, --yes           Clear without asking
  --cookies           Only clear cookies and site data
  --cache             Only clear cached images and files
  --browser <key>     A browser key from terminal-browser ls

Examples:
  terminal-browser clear-browsing-data
  terminal-browser clear-browsing-data --yes --cookies
```

```
$ terminal-browser shutdown --help
Usage: terminal-browser shutdown

Every browser in a terminal pane shares one browser process as an optimization. To
fully quit terminal-browser operations, you can use this shutdown command. This will
close all open browsers.
```

```
$ terminal-browser config --help
Usage: terminal-browser config <list|get|set|unset|path> [key] [value]

Reads and writes the settings.json and shortcuts.json files.

Settings are addressed by their settings.json key. Shortcuts are addressed as
shortcuts.<command> and take a comma separated list of key chords, or none to
unbind. unset restores the default.

Commands:
  list                 List every setting and shortcut with its current value
  get <key>            Print the value of one key
  set <key> <value>    Set a key
  unset <key>          Restore a key to its default
  path                 Print the paths of the config files

Examples:
  terminal-browser config list
  terminal-browser config get search.engine
  terminal-browser config set telemetry.usage off
  terminal-browser config set updates.check off
  terminal-browser config set shortcuts.tab.new "cmd+t,ctrl+t"
  terminal-browser config set shortcuts.record.toggle none
  terminal-browser config unset render.fps
  terminal-browser config path
```

```
$ terminal-browser action --help
Usage: terminal-browser action [selectors] -- <command>

An agent-browser compatible CLI for the browser you already have open.
Everything after -- is an agent-browser command. With no selectors it targets
the browser in this terminal tab and that browser's active tab.

Selectors:
  --browser <key>     A browser key from terminal-browser ls
  --tab <id>          A tab id from terminal-browser ls
  --target <id>       A CDP target id
  --follow            Bring the tab to the front before running the command

Examples:
  terminal-browser action -- snapshot
  terminal-browser action -- click @e14
  terminal-browser action -- eval "document.title"
  terminal-browser action --browser 90107-1 --tab 2 -- fill @e3 "hello"
  terminal-browser action done
```
