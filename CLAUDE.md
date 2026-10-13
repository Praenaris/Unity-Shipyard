# CLAUDE.md

Guidance for Claude Code when working in this repository.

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

## Repo conventions

- `.gitattributes` routes Unity binary assets through Git LFS, sets
  `unityyamlmerge` for Unity YAML, and forces LF for `.cs`/`.sh`, CRLF for `.bat`/`.cmd`.
  Note `*.zip` is LFS-tracked — don't commit generated build zips.
- Config files carry a "Dragon Resonance … Copyright © 2022-2026" footer banner with a
  date-version stamp (`YYYY.MM.DD.N`); preserve it and bump the stamp when editing those files.
- Commit messages: short imperative sentences ("Fix …", "Prepare script for …").

## Known loose ends

- `README.md` references `./Logo.png`, which isn't in the repo, and its Issues link
  points to `Praenaris/Shipyard` rather than this repo (`Praenaris/unity-shipyard`).
- No argument validation: running a script without a path raises `IndexError`.
