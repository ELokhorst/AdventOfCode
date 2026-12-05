I upload my own solutions for Advent of Code here. My goal is to learn and improve.

If I do not understand a part, I will mention it in a comment at the top of a file.
If I borrow a function from someone else's implementation, I will mention it in a comment above the function.


## Setup

The project is managed with [uv](https://docs.astral.sh/uv/) and uses Python 3.14 (pinned in `.python-version`). All commands below are given for both **cmd** and **Git Bash**; run them from the repo root.

### 1. Install uv (once)

Same command in cmd and Git Bash:

```
winget install --id=astral-sh.uv -e
```

Afterwards open a **new** terminal so `uv` is on the PATH. In VS Code, close *all* VS Code windows and start it again; a new terminal tab is not enough, VS Code keeps the PATH from when it started.

### 2. Create the environment

cmd:
```
cd /d C:\Workspaces\Python\AdventOfCode
uv sync
```

Git Bash:
```bash
cd /c/Workspaces/Python/AdventOfCode
uv sync
```

`uv sync` downloads Python 3.14 if needed, creates `.venv` in the repo root, installs the locked dependencies from `uv.lock` and installs the `aoc` helpers in editable mode. You rarely need to run it by hand: `uv run` and `uv add` sync automatically.

In VS Code, pick the interpreter once via `Ctrl+Shift+P` > **Python: Select Interpreter** > `.venv\Scripts\python.exe`.

### 3. Session token

To download your personal puzzle input, the helpers need your Advent of Code session cookie:

1. Log in on https://adventofcode.com.
2. Open the browser dev tools (`F12`) > **Application** (Chrome/Edge) or **Storage** (Firefox) > **Cookies** > `https://adventofcode.com`.
3. Copy the value of the `session` cookie (a long hex string).

The token is valid for about a month; if downloads start failing with a 400/500 error, copy a fresh one. Treat it like a password: it gives access to your account.

Put it in a file called `.env` in the repo root (it is in `.gitignore`). The easiest way is to copy the template and fill in the value in your editor:

| cmd | Git Bash |
|---|---|
| `copy .env.example .env` | `cp .env.example .env` |

```
AOC_SESSION=53616c7465645f5f...
AOC_CONTACT=https://github.com/your-name
```

- `AOC_SESSION` is required for downloading inputs.
- `AOC_CONTACT` is optional. The creator of Advent of Code asks automated tools to identify themselves; if set, it is added to the User-Agent of every request (e.g. your GitHub URL or e-mail).

The helpers read `.env` themselves, so this works the same in cmd, Git Bash, `uv run` and the VS Code run button, without restarting anything. A real environment variable with the same name takes precedence over the `.env` file, which is handy for a one-off override (`set AOC_SESSION=...` in cmd, `export AOC_SESSION=...` in Git Bash).

Puzzle inputs are not committed (Advent of Code asks not to share them); the helpers download them once and cache them.

## Usage

The commands are the same in cmd and Git Bash, except for the path separator when running a file (`2025\day09.py` in cmd, `2025/day09.py` in Git Bash; cmd also accepts `/`).

```
uv run aoc new            # today's puzzle: creates YYYY/dayNN.py and fetches input + example
uv run aoc new 2025 3     # a specific day
uv run aoc fetch 2024 7   # only fetch input + example
uv run 2025/day09.py      # run a solution
uv add <package>          # add a dependency
```

Optionally activate the environment so you can type `python` / `aoc` without `uv run`:

| cmd | Git Bash |
|---|---|
| `.venv\Scripts\activate` | `source .venv/Scripts/activate` |

Inside a solution:

```python
from aoc import example_path, input_path, get_input

part1(input_path())    # year/day are derived from the file name, e.g. 2025/day09.py
part1(example_path())  # first code block on the puzzle page -> dayNN_example.txt
get_input(2024, 1)     # input as a string
```

Files are only downloaded once and are stored as `YYYY/dayNN_input.txt` / `YYYY/dayNN_example.txt`. The example is taken from the first code block of the puzzle text, which is usually but not always the right one; edit the file by hand if needed (it is never overwritten), or use `example_path(index=1)` for another block.
