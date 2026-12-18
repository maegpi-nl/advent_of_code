#!/usr/bin/env python3

import datetime
import json
import os
import sys

import browser_cookie3
import matplotlib.pyplot as P
import requests
from dotenv import load_dotenv
from matplotlib.patches import Rectangle

load_dotenv("./../.env")
SESSION_COOKIE = os.getenv("SESSION_COOKIE")
LEADERBOARD_URL = os.getenv("LEADERBOARD_URL")

# Colors
BACKGROUND = "#000810"
EMPTY = "#2a2f36"
PART1 = "#c0c0c0"  # silver
PART2 = "#ffd700"  # gold
TEXT = "#ffffff"
TEXT_DIM = "#8a9099"
BORDER_FULL = "#ffffff"

# Default options
OPTS = {
    "day_min": 1,  # First day shown
    "days_total": 12,  # Last day of the event (12 in 2026, 25 in earlier years)
    "figure_size": None,  # (width, height); sized from the grid when None
    "display_names": True,
    "figure_title_override": None,
    "order_mode": "id",  # "id" or "stars"
}

NAME_MAX = 20
CELL_W = 0.9
CELL_H = 0.7


def main():
    if not LEADERBOARD_URL:
        raise ValueError("LEADERBOARD_URL is missing. Check your .env file.")

    input_filenames = getOptions()
    members, event = readData(input_filenames)
    ordered = orderMembers(members)
    plotGrid(ordered, event)

    if not os.path.exists("./../Leaderboard-Map/"):
        os.makedirs("./../Leaderboard-Map/")
    path = f"./../Leaderboard-Map/leaderboard_map_{datetime.datetime.now().strftime('%y%m%d')}.png"
    P.savefig(path, bbox_inches="tight", dpi=100, facecolor=BACKGROUND)
    print(f"Saved {path}")

    removeLeaderboardFile()


def removeLeaderboardFile():
    if os.path.isfile("./leaderboard.json"):
        os.remove("./leaderboard.json")


def getSessionCookie():
    """
    Uses SESSION_COOKIE from .env if set, otherwise reads the adventofcode.com
    session cookie from the browsers you are already logged in with.
    """
    if SESSION_COOKIE:
        return SESSION_COOKIE
    try:
        for cookie in browser_cookie3.load(domain_name="adventofcode.com"):
            if cookie.name == "session":
                return cookie.value
    except Exception as e:
        raise ValueError(f"Could not read browser cookies ({e}). "
                         "Set SESSION_COOKIE in .env instead.")
    raise ValueError("No adventofcode.com session found in your browsers. "
                     "Log in to adventofcode.com, or set SESSION_COOKIE in .env.")


def getLatestLeaderboard():
    headers = {"Cookie": f"session={getSessionCookie()}"}

    # The JSON data lives at the same URL with a .json suffix
    url = LEADERBOARD_URL.rstrip("/")
    if not url.endswith(".json"):
        url += ".json"
    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        raise ValueError(f"Status Code: {response.status_code}")
    try:
        content = response.json()
    except ValueError:
        raise ValueError("Response was not JSON. Your session cookie is likely "
                         "expired/invalid, or LEADERBOARD_URL is wrong.")
    with open("leaderboard.json", "w") as json_file:
        json.dump(content, json_file, indent=4)
    print("Leaderboard saved to ./leaderboard.json")


def getOptions():
    """
    Overwrites the OPTS table with whatever options are set by sys.argv.
    Also returns a list of input filenames.
    """
    getLatestLeaderboard()
    input_filenames = ["leaderboard.json"]

    for a in sys.argv[1:]:
        if a.startswith("-t"):
            OPTS["days_total"] = int(a[2:])
        elif a.startswith("-i"):
            OPTS["day_min"] = int(a[2:])
        elif a.startswith("-s"):
            w, h = a[2:].split("x")
            OPTS["figure_size"] = (float(w), float(h))
        elif a.startswith("-o"):
            m = a[2:]
            if m == "i":
                OPTS["order_mode"] = "id"
            elif m == "s":
                OPTS["order_mode"] = "stars"
            else:
                raise Exception("Unknown order mode (use -oi or -os)")
        elif a == "-n":
            OPTS["display_names"] = False
        elif a.startswith("-T"):
            OPTS["figure_title_override"] = a[2:]
        else:
            # Filename, can be multiple
            input_filenames.append(a)
    return input_filenames


def readData(input_filenames):
    """
    Reads data from the input files. Returns (members, event year).
    """
    members = {}
    for filename in input_filenames:
        with open(filename) as f:
            data = json.load(f)
        members.update(data["members"])
    return members, data["event"]


def starTimes(member):
    """
    Returns {(day, part): timestamp} for every star the member has.
    """
    times = {}
    for day_str, parts in member["completion_day_level"].items():
        for part_str, info in parts.items():
            times[(int(day_str), int(part_str))] = int(info["get_star_ts"])
    return times


def orderMembers(members):
    """
    Returns members as a list. Members with 0 stars always go last, in ID order.
    """
    def key(m):
        mid = int(m["id"])
        if m["stars"] == 0:
            return (1, 0, 0, mid)
        if OPTS["order_mode"] == "stars":
            return (0, -m["stars"], max(starTimes(m).values()), mid)
        return (0, 0, 0, mid)

    return sorted(members.values(), key=key)


def displayName(member):
    name = member["name"] or f"anonymous user #{member['id']}"
    return name if len(name) <= NAME_MAX else name[:NAME_MAX - 1] + "…"


def plotGrid(members, event):
    days = list(range(OPTS["day_min"], OPTS["days_total"] + 1))
    n_rows = len(members)

    size = OPTS["figure_size"] or (3.5 + len(days) * 0.95, 2.2 + n_rows * 0.6)
    fig = P.figure(figsize=size, facecolor=BACKGROUND)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_facecolor(BACKGROUND)
    ax.axis("off")

    left = -3.2 if OPTS["display_names"] else -0.6
    right = len(days) + 0.4
    ax.set_xlim(left, right + 0.4)
    ax.set_ylim(-n_rows - 0.2, 3.0)

    title = OPTS["figure_title_override"] or f"AoC Leaderboard {event}"
    ax.text((left + right) / 2, 2.85, title, color=TEXT, fontsize=26,
            ha="center", va="top", fontweight="bold")

    # Legend
    lx = left
    for color, label in ((PART1, "Part 1"), (PART2, "Part 2"), (EMPTY, "Not done")):
        ax.add_patch(Rectangle((lx, 1.55), 0.3, 0.3, color=color))
        ax.text(lx + 0.4, 1.7, label, color=TEXT_DIM, fontsize=11, va="center")
        lx += 1.4

    all_stars = [starTimes(m) for m in members]

    # Column headers: day number and how many members finished each part
    for i, day in enumerate(days):
        cx = i + 0.5
        n1 = sum((day, 1) in s for s in all_stars)
        n2 = sum((day, 2) in s for s in all_stars)
        ax.text(cx, 1.3, str(day), color=TEXT, fontsize=14, ha="center", fontweight="bold")
        ax.text(cx, 0.85, f"{n1}/{n_rows}", color=PART1, fontsize=10, ha="center")
        ax.text(cx, 0.45, f"{n2}/{n_rows}", color=PART2, fontsize=10, ha="center")

    ax.text(right + 0.2, 1.3, "★", color=PART2, fontsize=14, ha="center", fontweight="bold")

    # Rows
    for r, (member, stars) in enumerate(zip(members, all_stars)):
        y = -r
        if OPTS["display_names"]:
            ax.text(left + 0.1, y - CELL_H / 2, displayName(member),
                    color=TEXT if member["stars"] else TEXT_DIM,
                    fontsize=12, ha="left", va="center")
        for i, day in enumerate(days):
            x0 = i + (1 - CELL_W) / 2
            has1, has2 = (day, 1) in stars, (day, 2) in stars
            half = CELL_W / 2
            ax.add_patch(Rectangle((x0, y - CELL_H), half, CELL_H,
                                   color=PART1 if has1 else EMPTY, linewidth=0))
            ax.add_patch(Rectangle((x0 + half, y - CELL_H), half, CELL_H,
                                   color=PART2 if has2 else EMPTY, linewidth=0))
            ax.plot([x0 + half] * 2, [y - CELL_H, y], color=BACKGROUND, linewidth=1)
            if has1 and has2:
                ax.add_patch(Rectangle((x0, y - CELL_H), CELL_W, CELL_H, fill=False,
                                       edgecolor=BORDER_FULL, linewidth=2))
        ax.text(right + 0.2, y - CELL_H / 2, str(member["stars"]),
                color=PART2 if member["stars"] else TEXT_DIM,
                fontsize=12, ha="center", va="center")


if __name__ == "__main__":
    main()
