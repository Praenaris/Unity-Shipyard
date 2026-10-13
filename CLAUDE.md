# CLAUDE.md

Guidance for Claude Code when working in this repository.

## Cloud session git workflow (mandatory)

- **Start of every cloud session:** fetch the development branch and merge it into
  your working branch so you are up to date, e.g.
  `git fetch origin master && git merge origin/master`.
  The development branch is currently **`master`**. A `develop` branch will be created
  at some point; once it exists, merge from `develop` instead (check for it with
  `git ls-remote --heads origin develop` at session start) and update this section.
- Stay on the branch the session assigned you (e.g. `claude`) unless told otherwise.
  On that branch you may freely work, commit and push.
- Do **not** create, check out, push to, merge into, delete, open PRs against, or
  otherwise manage any other branch unless explicitly requested. Fetching the
  development branch for the start-of-session merge is the only exception.

## What this is

**Shipyard** — game-development automation scripts by Praenaris, licensed Apache 2.0.
It is early-stage: a set of small Python CLI scripts that post-process **Unity player
build output** before shipping. There is no Unity project or C# code in this repo yet,
even though `.editorconfig` and `.gitattributes` are pre-configured for Unity/C#.

## Layout

```
src/
  list_builds.py    # find build folders (contain build.properties) and parse them
  remove_donots.py  # delete "DoNotShip"-style folders inside each build folder
  zip_builds.py     # zip each build folder as <name>-v<version>-<folder>.zip
.idea/              # PyCharm project (Python 3.10 SDK, venv/ excluded)
```

## Running

Stdlib only — no dependencies, no `requirements.txt`, no virtualenv needed.
Target interpreter is Python 3.10 (per `.idea/misc.xml`); code uses PEP 585
generics (`dict[str, str]`), so 3.9+ is the floor.

Each script takes one argument, a root directory, and walks it recursively:

```bash
python src/list_builds.py   <root>   # print (folder_name, path, properties) per build
python src/remove_donots.py <root>   # DESTRUCTIVE: rmtree matching folders, no prompt
python src/zip_builds.py    <root>   # write zips next to each build folder
```

Scripts import each other as top-level modules (`from list_builds import find_builds`),
which works because Python puts the script's own directory on `sys.path`. Keep new
scripts in `src/` and import siblings the same way; there is no package/`__init__.py`.

There are no tests, linter config, or CI. Validate changes by running the scripts
against a throwaway directory tree, for example:

```
<root>/Builds/Windows/build.properties              # application_name=Game
                                                     # application_version=1.2.0
<root>/Builds/Windows/Data/...
<root>/Builds/Windows/Game_BurstDebugInformation_DoNotShip/
```

Never point `remove_donots.py` at a real directory while testing.

## Behaviour details

- **Build detection** (`list_builds.find_builds`): any directory containing a file
  named `build.properties`. Returns `(basename, dirpath, props)` tuples. Properties
  are `key=value` lines; blank lines and `#` comments are skipped; whitespace trimmed.
- **Do-not folders** (`remove_donots`): only *immediate child directories* of a build
  folder whose name matches `.*([Dd]o[Nn]ot|[Dd]ont).*` (e.g. Unity's
  `*_BurstDebugInformation_DoNotShip`, `*_BackUpThisFolder_ButDontShipItWithYourGame`).
- **Zipping** (`zip_builds`): requires `application_name` and `application_version`
  in `build.properties` (a missing key raises `KeyError`). The zip is written to the
  build folder's **parent** directory, with paths stored relative to the build folder.
  Run `remove_donots.py` before `zip_builds.py`.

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
- Each script ends with an `if __name__ == "__main__":` block that reads `sys.argv[1]`
  and prints one `">   <item>"` line per processed item.
- For any future C# / Unity files, follow `.editorconfig`: UTF-8, LF, **tabs**
  (width 4), no final newline.

### License footer

Append to the end of every code file, separated from the code by two blank lines,
and nothing after the last line (no final newline). The text mirrors `NOTICE.md`;
use the language's line-comment syntax. Python:

```python


#
#   Copyright 2026, Praenaris
#
#   Licensed under the Apache License, Version 2.0 (the "License");
#   you may not use this file except in compliance with the License.
#   You may obtain a copy of the License at
#
#       http://www.apache.org/licenses/LICENSE-2.0
#
#   Unless required by applicable law or agreed to in writing, software
#   distributed under the License is distributed on an "AS IS" BASIS,
#   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
#   See the License for the specific language governing permissions and
#   limitations under the License.
#
```

For C# use `//` in place of `#`. Update the year range (e.g. `2026-2027`) when a file
is edited in a later year.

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
  points to `Praenaris/Shipyard` rather than this repo (`Praenaris/unity-shipyard`).
- No argument validation: running a script without a path raises `IndexError`.
- The existing scripts in `src/` don't carry the license footer yet.
- `.editorconfig` and `.gitattributes` end with a footer banner naming another project;
  it must be replaced (e.g. with the Praenaris license footer) before distribution.
