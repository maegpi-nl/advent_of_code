#!/usr/bin/env python3
"""
Wavy-line leaderboard: every member is a ribbon flowing left to right through the
puzzle days. It shows progress as a story, and out-of-order solving shows up as gaps.

  - A faint dotted track runs the full event for every member.
  - The ribbon is lit over each day they have stars on: gold = both parts,
    silver = Part 1 only. A day they skipped, but later passed, stays a dim teal
    stretch, so a gap in the ribbon is a puzzle left behind.
  - Two beads per day (Part 1 left, Part 2 right) are filled when the part is done
    and hollow when it isn't.
  - The ribbon ends where their furthest day ends, with a star and their name.

Shares options, data loading and ordering with LeaderboardMap.py (same -t -i -o -n -T -s flags).
"""

import datetime
import math
import os
import random

import matplotlib.pyplot as P
import numpy as np

import LeaderboardMap as L

BACKGROUND = L.BACKGROUND
SKIPPED = "#1f8a8a"  # a day passed over on the way to a later one
TRACK = "#2a2f36"
WAVE_AMP = 0.2
WAVE_LEN = 1.7  # days per wave cycle


def waveY(x, base, phase):
    return base + WAVE_AMP * np.sin(2 * math.pi * x / WAVE_LEN + phase)


def plotWaves(members, event):
    days = list(range(L.OPTS["day_min"], L.OPTS["days_total"] + 1))
    n_rows = len(members)
    x_min, x_max = days[0] - 0.5, days[-1] + 0.5

    size = L.OPTS["figure_size"] or (2.5 + len(days) * 1.3, 2.4 + n_rows * 0.7)
    fig = P.figure(figsize=size, facecolor=BACKGROUND)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_facecolor(BACKGROUND)
    ax.axis("off")
    ax.set_xlim(x_min - 0.2, x_max + 3.2 if L.OPTS["display_names"] else x_max + 0.7)
    ax.set_ylim(-n_rows + 0.2, 2.9)

    title = L.OPTS["figure_title_override"] or f"AoC Leaderboard {event}"
    ax.text((x_min + x_max) / 2, 2.75, title, color=L.TEXT, fontsize=28,
            ha="center", va="top", fontweight="bold")

    # Legend
    lx = x_min
    for color, label, hollow in ((L.PART2, "Both parts", False),
                                 (L.PART1, "Part 1 only", False),
                                 (SKIPPED, "Skipped day", False),
                                 (L.TEXT_DIM, "Part not done", True)):
        ax.plot([lx], [1.75], "o", color=color, markersize=9,
                markerfacecolor="none" if hollow else color)
        ax.text(lx + 0.15, 1.75, label, color=L.TEXT_DIM, fontsize=11, va="center")
        lx += 2.1

    all_stars = [L.starTimes(m) for m in members]

    # Day separators and headers with completion counts
    for i, day in enumerate(days):
        cx = day
        if i > 0:
            ax.axvline(day - 0.5, ymin=0, ymax=0.78, color=TRACK, linewidth=1, alpha=0.6)
        n1 = sum((day, 1) in s for s in all_stars)
        n2 = sum((day, 2) in s for s in all_stars)
        ax.text(cx, 1.3, str(day), color=L.TEXT, fontsize=15, ha="center", fontweight="bold")
        ax.text(cx, 0.85, f"P1 {n1}/{n_rows}", color=L.PART1, fontsize=9, ha="center")
        ax.text(cx, 0.5, f"P2 {n2}/{n_rows}", color=L.PART2, fontsize=9, ha="center")

    xs_all = np.linspace(x_min, x_max, 600)

    for r, (member, stars) in enumerate(zip(members, all_stars)):
        base = -r
        phase = random.Random(int(member["id"])).uniform(0, 2 * math.pi)

        # Dotted track across the whole event
        ax.plot(xs_all, waveY(xs_all, base, phase), color=TRACK, linewidth=1.5,
                linestyle=(0, (1, 3)), solid_capstyle="round", zorder=1)

        done_days = [d for d in days if (d, 1) in stars or (d, 2) in stars]
        reach = max(done_days) if done_days else None

        if reach is not None:
            # Lit ribbon, one coloured stretch per day up to the furthest day
            for d in days:
                if d > reach:
                    break
                has1, has2 = (d, 1) in stars, (d, 2) in stars
                if has1 and has2:
                    color, width = L.PART2, 5.0
                elif has1 or has2:
                    color, width = L.PART1, 3.5
                else:
                    color, width = SKIPPED, 2.0
                xs = np.linspace(d - 0.5, d + 0.5, 60)
                ax.plot(xs, waveY(xs, base, phase), color=color, linewidth=width,
                        solid_capstyle="round", alpha=0.95, zorder=3)

        # Beads: Part 1 left, Part 2 right of each day's centre
        for d in days:
            if reach is None or d > reach:
                break
            for part, dx, color in ((1, -0.22, L.PART1), (2, 0.22, L.PART2)):
                bx = d + dx
                by = waveY(bx, base, phase)
                if (d, part) in stars:
                    ax.plot([bx], [by], "o", color=color, markersize=8,
                            markeredgecolor=BACKGROUND, markeredgewidth=1.5, zorder=5)
                else:
                    ax.plot([bx], [by], "o", markerfacecolor=BACKGROUND,
                            markeredgecolor=color, markeredgewidth=1.2,
                            markersize=7, alpha=0.7, zorder=4)

        # Head of the ribbon: star and label
        if reach is not None:
            hx = reach + 0.5
            hy = waveY(hx, base, phase)
            ax.plot([hx], [hy], marker="*", color=L.PART2, markersize=18,
                    markeredgecolor=BACKGROUND, markeredgewidth=1, zorder=6)
            label_x, color = hx + 0.25, L.TEXT
        else:
            label_x, color = x_min + 0.1, L.TEXT_DIM
        if L.OPTS["display_names"]:
            ax.text(label_x, base if reach is None else hy,
                    f"{L.displayName(member)}  ·  {member['stars']}★",
                    color=color, fontsize=11, va="center", ha="left", zorder=7,
                    bbox=dict(facecolor=BACKGROUND, edgecolor="none", pad=1.5, alpha=0.8))


def main():
    if not L.LEADERBOARD_URL:
        raise ValueError("LEADERBOARD_URL is missing. Check your .env file.")

    input_filenames = L.getOptions()
    members, event = L.readData(input_filenames)
    ordered = L.orderMembers(members)
    plotWaves(ordered, event)

    os.makedirs("./../Leaderboard-Map/", exist_ok=True)
    path = f"./../Leaderboard-Map/leaderboard_waves_{datetime.datetime.now().strftime('%y%m%d')}.png"
    P.savefig(path, bbox_inches="tight", dpi=100, facecolor=BACKGROUND)
    print(f"Saved {path}")

    L.removeLeaderboardFile()


if __name__ == "__main__":
    main()
