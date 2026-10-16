# CLAUDE.md

Guidance for Claude Code when working in this repository.

## Local session git rule (mandatory)

When working **locally** (not in a cloud session), **never touch git**: do not stage,
unstage, commit, merge, pull, push, checkout, stash, reset, tag, or otherwise modify the
repository or index unless explicitly asked. Only edit files and report what changed.
Read-only commands (`git status`, `git diff`, `git log`) are fine. The cloud workflow
below applies to cloud sessions only.

## Cloud session git workflow (mandatory)

- **Start of every cloud session:** fetch the development branch and merge it into
  your working branch so you are up to date, e.g.
  `git fetch origin develop && git merge origin/develop`.
  The development branch is **`develop`**. `master` is the release branch: it is only
  updated by the `Auto Merge & Tag` workflow (see below), never by hand.
- Stay on the branch the session assigned you (e.g. `claude`) unless told otherwise.
  On that branch you may freely work, commit and push.
- Do **not** create, check out, push to, merge into, delete, open PRs against, or
  otherwise manage any other branch unless explicitly requested. Fetching the
  development branch for the start-of-session merge is the only exception.

## What this is

**Shipyard** — game-development automation scripts by Praenaris, licensed Apache 2.0.
It is early-stage: a set of small Python CLI scripts that post-process **Unity player
build output** before shipping. It is laid out as a Unity (UPM) package
(`package.json`, name `com.praenaris.shipyard`), but there is no C# code yet, even though
`.editorconfig` and `.gitattributes` are pre-configured for Unity/C#.

## Layout

```
tools/              # MAIN FOLDER: user-facing executable scripts live here
  list_builds.py    # find build folders (contain build.properties) and parse them
  remove_donots.py  # delete "DoNotShip"-style folders inside each build folder
  zip_builds.py     # zip each build folder as <name>-v<version>-<folder>.zip
  download_steamworks_achievements_loctable.py  # sheet TSV -> <appid>-achievements-localization.csv
  util/             # libraries / helper modules used by the tools (not run directly)
    shipyard_config.py  # locate + load the host project's .shipyard file
    console.py          # pause_on_exit(): "Press Enter to exit..." on manual runs
    system_paths.py     # desktop_path(): the user's desktop folder
    vdf.py              # dumps(): nested dicts -> Valve KeyValues (VDF) text
  legacy/           # READ-ONLY reference of an older tool (see "Roadmap")
.github/
  FUNDING.yml                       # sponsor links
  workflows/auto-merge-and-tag.yml  # release automation (see below)
.idea/              # PyCharm project (Python 3.10 SDK, venv/ excluded)
package.json        # UPM package manifest; "version" drives releases
```

## Roadmap

`tools/legacy/` holds an older tool kept only as a **reference of capabilities** Shipyard
should progressively match and surpass. Never import from it, edit it, or copy its
naming; reimplement features cleanly in `tools/` / `tools/util/` following this file's
conventions.
Work happens **step by step as the user requests it** — do not start roadmap items on
your own initiative.

Legacy capabilities to carry over (improved):

- **Single CLI entry point** with subcommands (legacy: `--remove-donots`, `--push-itchio`)
  instead of one script per task, with argument validation and a usage message.
- **Safe deletion**: list matches first, report "nothing to remove", then confirm before
  deleting (legacy used a 3 s countdown; prefer `--dry-run` / `--yes`).
- **DoNot matching of files too**, at any depth (legacy), while keeping the current
  scoping to build folders.
- **itch.io upload** via `butler push <dir> <user>/<product>:<channel> --userversion <v>`
  plus pass-through extra arguments; refuse missing/empty directories.
- **Steam upload** (legacy only had an empty placeholder) — e.g. via `steamcmd` and a
  generated app-build `.vdf`.

Legacy flaws **not** to reproduce:

- External process results ignored (no return-code check, stderr discarded), so failed
  uploads look successful. Always check exit codes and surface output.
- Version read from an external `contexter` CLI, silently empty if missing. Use
  `build.properties` (`application_version`) and fail loudly when absent.
- Mutable class-level attributes shared between instances (`matches: list[str] = []`).
- Walking into directories that were already matched/deleted (prune `os.walk`).
- Unvalidated positional arguments (`IndexError`), bare `exit()` builtin.

## Releases

`package.json` `version` is the single source of truth. On every push to `develop`, the
`Auto Merge & Tag` workflow checks whether tag `v<version>` exists; if not, it merges
`develop` into `master` (`--no-ff`) and tags the merge `v<version>`. Pushes that don't
bump the version do nothing. So: to release, bump `version` on `develop`; never push
to `master` or create `v*` tags by hand. The version must be `MAJOR.MINOR.PATCH`.

## Running

Stdlib only — no dependencies, no `requirements.txt`, no virtualenv needed.
Target interpreter is Python 3.10 (per `.idea/misc.xml`); code uses PEP 585
generics (`dict[str, str]`), so 3.9+ is the floor.

Each script takes an optional root directory and walks it recursively; without it they
fall back to `builds_path` from `.shipyard`:

```bash
python tools/list_builds.py   [root]   # print name, path, properties per build
python tools/remove_donots.py [root]   # DESTRUCTIVE: rmtree matching folders, no prompt
python tools/zip_builds.py    [root]   # write zips next to each build folder
```

### Where code goes

- **`tools/`** (and future subfolders of it) is where almost all scripts and utilities
  are created. Files directly in a tools folder are **executables the user runs**; each
  ends with an `if __name__ == "__main__":` block.
- Tools put their CLI logic in `main()` and end with
  `if __name__ == "__main__":` → `pause_on_exit()` then `main()`. The pause is
  registered with `atexit`, so it shows after any exit message or traceback, and only
  when stdin and stdout are both a console (double-click / manual terminal run); piped,
  CI or script-driven runs never block.
- **`tools/util/`** holds the **libraries and helper modules** those tools use. They are
  imported, never run by the user, and have no `__main__` block.
- Tools import helpers as `from util.<module> import <name>`; this works because Python
  puts the running script's directory (`tools/`) on `sys.path`, and `util/` is an
  implicit namespace package (no `__init__.py`). Modules inside `util/` import each other
  the same way (`from util.<module> import …`), never relatively.
- Exception: `list_builds.py` is both a tool and a semi-utility; it stays in `tools/`
  and other tools import it directly (`from list_builds import find_builds,
  resolve_builds_path`). Other shared logic belongs in `util/`.

There are no tests, linter config, or CI checks (the only workflow is release
automation). Validate changes by running the scripts
against a throwaway directory tree, for example:

```
<root>/Builds/Windows/build.properties              # application_name=Game
                                                     # application_version=1.2.0
<root>/Builds/Windows/Data/...
<root>/Builds/Windows/Game_BurstDebugInformation_DoNotShip/
```

Never point `remove_donots.py` at a real directory while testing.

## Host project configuration (`.shipyard`)

Shipyard is meant to live inside bigger projects (e.g. as a subfolder). The host project
places a `.shipyard` file at (or above) its root: simple `key = value` lines, `#`
comments, values optionally wrapped in `"` or `'`. Path values are relative to the
`.shipyard` file's folder, e.g.:

```
builds_path = "./Builds"
project_path = "./<UnityProject>"
self_path = "./Shipyard"
steamworks_appid = "<appid>"
steamworks_achievements_loctable_link = "<spreadsheet TSV export URL>"
```

`util/shipyard_config.py` handles it: `load_config(start_path=None)` searches upward
from `start_path` (default: the current working directory, then the module's own
location) and returns a `ShipyardConfig` or `None`. Accessors: `has`, `get(key,
default)`, `require(key)` (raises `KeyError`), `get_path(key)` (absolute, resolved
against the file's folder), `keys()`; raw dict in `.values`.

## Behaviour details

- **Build detection** (`list_builds.find_builds`): any directory containing a file
  named `build.properties`. Returns `Build(name, path, properties)` named tuples
  (index access `[0..2]` still works), sorted by path; `path` is absolute. The walk does
  not descend into a build folder once found (no nested builds). Properties are parsed
  with `util.shipyard_config.parse_config` (same `key = value` format as `.shipyard`).
  `resolve_builds_path(argument)` returns the argument as an absolute path, or the
  `.shipyard` `builds_path`, raising `LookupError` if neither is available.
- **Do-not folders** (`remove_donots`): only *immediate child directories* of a build
  folder whose name contains `[Dd]o[Nn]ot|[Dd]ont` (`DONOT_PATTERN`, e.g. Unity's
  `*_BurstDebugInformation_DoNotShip`, `*_BackUpThisFolder_ButDontShipItWithYourGame`).
  Symlinked folders are skipped. Prints "No DoNot folders to remove" when nothing
  matches; a folder that fails to delete is reported on stderr, the rest continue,
  and the script exits 1 at the end.
- **Zipping** (`zip_builds`): requires `application_name` and `application_version`
  in `build.properties`; a build missing either is skipped with a message. The zip
  (`zip_name(build)`) is written to the build folder's **parent** directory, with paths
  stored relative to the build folder, sorted, and empty folders kept. It is written
  to `<zip>.tmp` and swapped in only on success, so an existing zip is never left
  half-written; `strict_timestamps=False` tolerates pre-1980 file dates. Failures are
  reported, the rest continue, exit code 1 at the end. Run `remove_donots.py` before
 - **Achievements loctable** (`download_steamworks_achievements_loctable`): no
  arguments. Downloads the TSV at `.shipyard` `steamworks_achievements_loctable_link`
  and writes `<steamworks_appid>-achievements-localization.csv` (Steamworks'
  achievements localization import format) to the user's **desktop**
  (`util.system_paths.desktop_path`: the shell's desktop folder on Windows, so
  OneDrive/redirected desktops work; `~/Desktop` elsewhere). If the desktop can't be
  resolved it warns on stderr and writes next to the script (`tools/`) instead.
  Table layout: first column is the key, one column per language; row `__INCLUDE` (`TRUE`/`FALSE`) selects languages, row
  `__STEAMWORKS_LANGKEY` gives the Steamworks language key (`english`, `schinese`, …);
  only rows whose key starts with `ACH_` and ends with `_NAME` / `_DESC` are exported,
  as `api_name` (key without the suffix) + `field` (`name` / `description`).
  Output: header `api_name,field,<langkeys sorted alphabetically>`, achievements sorted
  by `api_name`, `name` before `description`, empty cells kept empty, UTF-8 **with**
  BOM, CRLF. An included language without a langkey and an `ACH_` row without a known
  suffix are skipped with a warning on stderr. All row/key names are constants at the
  top of the file. A missing metadata row, a download or config error exits 1.
  `LEGACY_download_steamworks_achievements_locfile.py` is the previous VDF exporter
  (`<appid>_loc_all.vdf`), the only user of `util.vdf`.
ig error exits 1.
- **VDF writing** (`util.vdf.dumps`): nested `dict[str, str | dict]` → tab-indented
  KeyValues text; escapes `\\`, `"`, newlines and tabs in keys and values.

## Code style

- **Dependencies are always sorted alphabetically**: imports within each block
  (`import os`, `import re`, `import shutil`, `import sys`), and likewise any future
  dependency lists (`requirements.txt`, `using` directives, Unity `manifest.json`
  packages, `.asmdef` references, etc.).
- **Every code file ends with the Praenaris license footer** (see below), with **no
  trailing newline** after it.
- PEP 8 with type hints on all function signatures; module-level constants in
  `UPPER_CASE` with type annotation where helpful.
- Small, single-purpose functions; list comprehensions favoured over loops for
  collection building.
- Two blank lines separate the stdlib import block from local imports (E302/E303 are
  intentionally ignored in the PyCharm inspection profile).
- Each tool has a `main()` (reads its arguments, validates them, exits via
  `sys.exit("<message>")` on errors) and prints one `">   <item>"` line per processed
  item; the `__main__` block only calls `pause_on_exit()` and `main()`.
- For any future C# / Unity files, follow `.editorconfig`: UTF-8, LF, **tabs**
  (width 4), no final newline.

### License footer

Append the Praenaris banner to the end of every code file, separated from the code by
**four blank lines**, with nothing after the last line (no final newline — `W292` is
ignored in the PyCharm inspection profile for this reason). Copy it byte-for-byte from
an existing file in `tools/`; every line is padded to the same width. Python uses
`'''` string literals per line:

````python
'''                                                                                                                '''
'''       `7MM"""Mq.`7MM"""Mq.       db     `7MM"""YMM  `7MN.   `7MF'     db     `7MM"""Mq. `7MMF' .M"""bgd        '''
'''         MM   `MM. MM   `MM.     ;MM:      MM    `7    MMN.    M      ;MM:      MM   `MM.  MM  ,MI    "Y        '''
'''         MM   ,M9  MM   ,M9     ,V^MM.     MM   d      M YMb   M     ,V^MM.     MM   ,M9   MM  `MMb.            '''
'''         MMmmdM9   MMmmdM9     ,M  `MM     MMmmMM      M  `MN. M    ,M  `MM     MMmmdM9    MM    `YMMNq.        '''
'''         MM        MM  YM.     AbmmmqMA    MM   Y  ,   M   `MM.M    AbmmmqMA    MM  YM.    MM  .     `MM        '''
'''         MM        MM   `Mb.  A'     VML   MM     ,M   M     YMM   A'     VML   MM   `Mb.  MM  Mb     dM        '''
'''       .JMML.    .JMML. .JMM.AMA.   .AMMA.JMMmmmmMMM .JML.    YM .AMA.   .AMMA.JMML. .JMM.JMML.P"Ybmmd"         '''
'''                                                                                                                '''
'''                 Licensed under the Apache License, Version 2.0.  See LICENSE.md for more info.                 '''
'''                                     Copyright © 2026. All rights reserved.                                     '''
'''                                                                                                                '''
````

For other languages, keep the same art and text but swap the per-line delimiters for
that language's comment syntax (e.g. `//` for C#, `#` for YAML). Update the year
(e.g. `2026-2027`) when a file is edited in a later year.

## Repo conventions

- `.gitattributes` routes Unity binary assets through Git LFS, sets
  `unityyamlmerge` for Unity YAML, and forces LF for `.cs`/`.sh`, CRLF for `.bat`/`.cmd`.
  Note `*.zip` is LFS-tracked — don't commit generated build zips.
- **This is a generic package distributed publicly.** Never reference any other project,
  product, game or codebase anywhere in the repo — code, comments, config files, docs,
  commit messages, or this file. Use only Shipyard / Praenaris naming.
- Commit messages: short imperative sentences ("Fix …", "Prepare script for …").

## Known loose ends

- `README.md` references `./Logo.png`, which isn't in the repo, and its Issues link
  points to `Praenaris/Shipyard` rather than this repo (`Praenaris/Unity-Shipyard`).
- `.editorconfig` and `.gitattributes` end with a footer banner naming another project;
  it must be replaced (e.g. with the Praenaris license footer) before distribution.
