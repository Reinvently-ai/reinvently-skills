"""Estimate team effort scenarios locally, with optional private weekly HTML."""
import argparse
from collections import defaultdict
from datetime import date, datetime, timezone
import re
import subprocess


def sessions(times, gap):
    start = last = times[0]
    for stamp in times[1:]:
        if stamp - last > gap * 60:
            yield start, last
            start = stamp
        last = stamp
    yield start, last


def estimate(groups, gap, allowance):
    seconds = count = singletons = 0
    for times in groups:
        for start, last in sessions(times, gap):
            seconds += last - start + allowance * 60
            count += 1
            singletons += start == last
    return count, singletons, round(seconds / 3600, 2)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("revision", help="Tip or START..END range")
    parser.add_argument("--since", type=date.fromisoformat)
    parser.add_argument("--until", type=date.fromisoformat, help="Exclusive UTC date")
    parser.add_argument("--exclude-author", action="append", default=[], help="Exact name or email")
    parser.add_argument("--html", help="Local standalone report destination")
    parser.add_argument("--analysis", help="Completed private delivery review in Markdown")
    parser.add_argument("--title", default="Delivery review")
    args = parser.parse_args()
    if args.html and not args.analysis:
        parser.error("--html requires --analysis")
    if args.since and args.until and args.since >= args.until:
        parser.error("Expected since before until")
    if args.revision.startswith("-") or "..." in args.revision:
        parser.error("Expected a tip or two-dot range")
    excluded = {value.casefold() for value in args.exclude_author}
    bots = re.compile(r"^(copilot|github copilot|github-actions|dependabot|renovate)$|\[bot\]$", re.I)
    log = subprocess.check_output(
        ["git", "log", "--no-merges", "--format=%at%x00%aN%x00%aE",
         args.revision, "--"], text=True, errors="replace"
    )
    names = {}
    authors = defaultdict(list)
    skipped = missing = 0
    for line in log.splitlines():
        raw, name, email = line.split("\0")
        stamp = int(raw)
        day = datetime.fromtimestamp(stamp, timezone.utc).date()
        if (args.since and day < args.since) or (args.until and day >= args.until):
            continue
        email = email.strip().casefold()
        if bots.search(name) or name.casefold() in excluded or email in excluded:
            skipped += 1
        elif not email:
            missing += 1
        else:
            names[email] = name
            authors[email].append(stamp)
    groups = [sorted(times) for times in authors.values()]
    print("Eligible commits", sum(map(len, groups)), "excluded", skipped, "missing email", missing)
    if not groups:
        print("Estimated team hours unknown")
        return
    print("Gap_min Allowance_min Sessions Singletons Estimated_team_hours")
    scenarios = [(30, 15), (60, 30), (120, 30), (120, 60)]
    for gap, allowance in scenarios:
        print(gap, allowance, *estimate(groups, gap, allowance))
    if args.html:
        from weekly_report import render
        render(args, authors, names, skipped, missing, scenarios, sessions)


if __name__ == "__main__":
    main()
