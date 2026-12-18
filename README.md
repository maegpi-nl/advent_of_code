# advent_of_code
A collection of AoC attempts

## Tools

### Requirements

- [uv](https://docs.astral.sh/uv/) (installs Python and dependencies as needed)

### How to Use

#### Setup .env

1. Copy the .env.example file
```bash
cp ./.env.example ./.env
```
2. Edit the .env with your text editor of choice and set your [Advent of Code Session
Cookie](https://github.com/wimglenn/advent-of-code-wim/issues/1), Year of puzzle inputs, and Private Leaderboard URL
  - Year is required for the Puzzle Downloader tool only
  - Private Leaderboard URL is required for the Leaderboard Map generator only
  - Session Cookie is required for the Puzzle Downloader. The Leaderboard Map reads it automatically from your
    browser (Chrome, Firefox, etc.) if you are logged in to adventofcode.com, so it is optional there. Set it to
    override or if browser access fails (e.g. a locked cookie store)
```bash
SESSION_COOKIE="532c13....ff3" // Quoatations required around the cookie
PUZZLE_YEAR=2024
LEADERBOARD_URL=https://adventofcode.com/2024/leaderboard/private/view/4499709
```
### Install Dependencies

Dependencies are declared in `pyproject.toml` and locked in `uv.lock`. From the repo root:
```bash
uv sync
```
`uv run` also syncs automatically, so this step is optional. No manual venv activation is needed.
To add a package: `uv add <package>`.

Run the scripts from the `./Tools/` directory (they use relative paths).

### Puzzle Downloader

The puzzle downloader will download all available puzzle inputs for the given year. Puzzle inputs are saved in
`../advent_of_code/{PUZZLE_YEAR}/inputs/` as text files. If the directories do not exist they will be created
automatically.

```bash
cd Tools
uv run GetPuzzle.py
```

### Leaderboard Map

The Leaderboard Map generator saves a png showing every member of your private leaderboard as a row and every puzzle
day as a column. Each cell is split in two: the left half is Part 1 (silver), the right half is Part 2 (gold), and
missing parts are dark grey. A day with both parts done gets a white border. Column headers show how many members
finished each part, and the right-hand column is each member's star total. Images are saved in
`../advent_of_code/Leaderboard-Map/`. If the directory does not exist it will be created automatically.

```bash
cd Tools
uv run LeaderboardMap.py
```

Rows are ordered by member ID. Members with 0 stars are listed at the bottom and move into their ID position once they
earn a star. Options (combine freely):

| Option | Effect |
| --- | --- |
| `-t<N>` | Last puzzle day (default 12; use `-t25` for earlier years) |
| `-i<N>` | First puzzle day shown (default 1) |
| `-o<i\|s>` | Row order: `i` member ID (default), `s` most stars first |
| `-n` | Hide member names |
| `-T<title>` | Override the figure title |
| `-s<W>x<H>` | Figure size in inches (default: sized from the grid) |
| `<file.json>` | Extra leaderboard JSON files to merge in |

`LEADERBOARD_URL` may be the normal leaderboard page URL; `.json` is added automatically.

### Leaderboard Waves

An alternative view that tells a progression story. Each member is a wavy ribbon flowing left to right through the
puzzle days, ending in a star with their name and star total. The ribbon is thick gold over days with both parts done,
thinner silver over days with only Part 1, and dim teal over a day that was skipped on the way to a later one, so
out-of-order solving shows up as a gap. Two beads per day (Part 1 left, Part 2 right) are filled when done and hollow
when not. A dotted track shows the full event for every member; members with 0 stars show only the track.

```bash
cd Tools
uv run LeaderboardWaves.py
```

It accepts the same options as the Leaderboard Map and saves `leaderboard_waves_{date}.png` in `Leaderboard-Map/`.
