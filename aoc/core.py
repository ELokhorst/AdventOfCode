"""Download and cache Advent of Code puzzle inputs and examples.

Files are stored next to the solutions, following the existing layout:

    <repo>/<year>/dayNN_input.txt
    <repo>/<year>/dayNN_example.txt

Each file is downloaded only once; after that the local copy is used.

Only uses the standard library (Python 3.14+).
"""

import html
import inspect
import os
import re
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENV_FILE = ROOT / ".env"
BASE_URL = "https://adventofcode.com"

# Puzzles unlock at midnight US Eastern time (UTC-5 in December).
EST = timezone(timedelta(hours=-5))


def _read_env_file(path: Path) -> dict[str, str]:
    """Minimal .env parser: KEY=VALUE lines, # comments, optional quotes."""
    values: dict[str, str] = {}
    if not path.exists():
        return values
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.removeprefix("export ").strip()
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "'\"":
            value = value[1:-1]
        values[key] = value
    return values


def _setting(name: str) -> str | None:
    """Value from the environment, falling back to the .env file."""
    value = os.environ.get(name) or _read_env_file(ENV_FILE).get(name, "")
    return value.strip() or None


def _user_agent() -> str:
    # The creator of AoC asks automated tools to identify themselves;
    # set AOC_CONTACT (e.g. your GitHub URL or e-mail) to include contact info.
    contact = _setting("AOC_CONTACT")
    return "personal-aoc-input-fetcher (python urllib)" + (
        f"; contact: {contact}" if contact else ""
    )


_PATH_PATTERN = re.compile(r"(\d{4})[\\/]day(\d{1,2})[^\\/]*\.py$")

type YearDay = tuple[int, int]


# --------------------------------------------------------------------------- #
# Helpers
# --------------------------------------------------------------------------- #
def _require_session() -> str:
    if token := _setting("AOC_SESSION"):
        return token
    raise RuntimeError(
        "No Advent of Code session token found.\n"
        "Log in on https://adventofcode.com, open the browser dev tools "
        "(Application/Storage > Cookies), copy the value of the 'session' "
        f"cookie and add it to {ENV_FILE} as: AOC_SESSION=<token>"
    )


def unlock_time(year: int, day: int) -> datetime:
    return datetime(year, 12, day, tzinfo=EST)


def _check_unlocked(year: int, day: int) -> None:
    remaining = unlock_time(year, day) - datetime.now(EST)
    if remaining > timedelta(0):
        raise RuntimeError(
            f"Puzzle {year} day {day} is not available yet "
            f"(unlocks in {str(remaining).split('.')[0]})."
        )


def _http_get(url: str, *, auth: bool) -> str:
    headers = {"User-Agent": _user_agent()}
    token = _require_session() if auth else _setting("AOC_SESSION")
    if token:
        headers["Cookie"] = f"session={token}"

    request = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return response.read().decode("utf-8")
    except urllib.error.HTTPError as err:
        match err.code:
            case 400 | 500 if auth:
                raise RuntimeError(
                    f"Advent of Code refused the request ({err.code}). Your session "
                    "token is probably expired or wrong; copy a fresh one."
                ) from err
            case 404:
                raise RuntimeError(f"Not found: {url} (puzzle not available?)") from err
            case _:
                raise


def resolve_day(year: int | None = None, day: int | None = None) -> YearDay:
    """Return (year, day). Missing values are taken from the calling script's
    path, e.g. ``.../2025/day09.py`` -> (2025, 9)."""
    if year is not None and day is not None:
        return year, day

    package_dir = str(Path(__file__).resolve().parent)
    for frame in inspect.stack():
        if frame.filename.startswith(package_dir):
            continue
        if match := _PATH_PATTERN.search(frame.filename):
            return year or int(match[1]), day or int(match[2])

    raise ValueError(
        "Could not determine year/day from the script name; "
        "pass them explicitly, e.g. input_path(2025, 9)."
    )


def _day_file(year: int, day: int, suffix: str) -> Path:
    return ROOT / str(year) / f"day{day:02d}_{suffix}.txt"


def _write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    # newline="\n": keep Unix line endings on Windows too.
    path.write_text(text, encoding="utf-8", newline="\n")


def extract_examples(page_html: str) -> list[str]:
    """All <pre><code> blocks of a puzzle page, as plain text."""
    blocks = re.findall(r"<pre><code>(.*?)</code></pre>", page_html, flags=re.S)
    return [html.unescape(re.sub(r"<[^>]+>", "", block)) for block in blocks]


# --------------------------------------------------------------------------- #
# Public API
# --------------------------------------------------------------------------- #
def input_path(year: int | None = None, day: int | None = None) -> str:
    """Path to the puzzle input; downloads it the first time."""
    year, day = resolve_day(year, day)
    path = _day_file(year, day, "input")
    if not path.exists():
        _check_unlocked(year, day)
        _write(path, _http_get(f"{BASE_URL}/{year}/day/{day}/input", auth=True))
        print(f"[aoc] downloaded input -> {path.relative_to(ROOT)}")
    return str(path)


def example_path(year: int | None = None, day: int | None = None, index: int = 0) -> str:
    """Path to an example from the puzzle text; scraped the first time.

    ``index`` selects which code block on the page to use (0 = the first one).
    The first block is usually, but not always, the example input; if it is
    wrong, just edit the file by hand, it will not be overwritten.
    index 0 -> dayNN_example.txt, index 1 -> dayNN_example1.txt, ...
    """
    year, day = resolve_day(year, day)
    path = _day_file(year, day, "example" if index == 0 else f"example{index}")
    if not path.exists():
        _check_unlocked(year, day)
        examples = extract_examples(_http_get(f"{BASE_URL}/{year}/day/{day}", auth=False))
        if index >= len(examples):
            raise RuntimeError(
                f"Puzzle page has {len(examples)} code blocks; index {index} does not exist."
            )
        _write(path, examples[index])
        print(f"[aoc] saved example -> {path.relative_to(ROOT)}")
    return str(path)


def get_input(year: int | None = None, day: int | None = None) -> str:
    """Puzzle input as a string."""
    year, day = resolve_day(year, day)
    return Path(input_path(year, day)).read_text(encoding="utf-8")


def get_example(year: int | None = None, day: int | None = None, index: int = 0) -> str:
    """Example from the puzzle text as a string."""
    year, day = resolve_day(year, day)
    return Path(example_path(year, day, index)).read_text(encoding="utf-8")
