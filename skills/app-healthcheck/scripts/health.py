"""Render a local, standalone application health review."""
import argparse
from html import escape, unescape
from pathlib import Path
import re


AREAS = (
    "1. Data protection and privacy",
    "2. Data residency",
    "3. Clinical safety and classification",
    "4. AI governance",
    "5. Cyber security",
    "6. Infrastructure, ownership and IP",
    "7. Deployment",
    "8. Records integrity",
    "9. Resilience and continuity",
    "10. Technology leadership",
)


TABS = (
    ("areas", "Ten areas", ("What matters most", "Improvement plan", "Review by area",
                            "How the evidence maps to the ten areas")),
    ("engineering", "Tests and code risk", ("What the tests showed", "Code coverage risk",
                                            "How the engineering evidence maps to the ten areas")),
    ("architecture", "Well-Architected", ("How the app runs and recovers",)),
)


def tabbed(review):
    """Group level-two sections into tabs. Unlisted sections stay visible below the tabs."""
    first, *parts = re.split(r'(?=<h2 id="section-\d+">)', review)
    groups = {key: [] for key, _, _ in TABS}
    shared = []
    for part in parts:
        title = unescape(re.match(r"<h2[^>]*>(.*?)</h2>", part)[1])
        key = next((k for k, _, names in TABS if title in names), None)
        (groups[key] if key else shared).append(part)
    groups["areas"].insert(0, first)
    buttons, panels = [], []
    for key, label, _ in TABS:
        if not "".join(groups[key]).strip():
            continue
        buttons.append(f'<button role="tab" aria-controls="tab-{key}" aria-selected="false">{label}</button>')
        panels.append(f'<section class="tabpanel" id="tab-{key}" role="tabpanel">{"".join(groups[key])}</section>')
    return "".join(buttons), "".join(panels) + f'<section class="shared">{"".join(shared)}</section>'


def inline(value):
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", escape(value))
    return re.sub(r"`([^`]+)`", r"<code>\1</code>", text)


def markdown(source):
    """Render the review's limited Markdown format without allowing raw HTML."""
    lines = iter(source.splitlines())
    out = []
    for line in lines:
        if line.startswith("|"):
            rows = [line]
            for row in lines:
                if not row.startswith("|"):
                    if row.strip():
                        raise ValueError("Leave a blank line after each table")
                    break
                rows.append(row)
            out.append('<div class="scroll"><table>')
            for index, row in enumerate(rows):
                if index == 1 and re.fullmatch(r"[| :\-]+", row):
                    continue
                tag = "th" if index == 0 else "td"
                out.append("<tr>" + "".join(
                    f"<{tag}>{inline(cell.strip())}</{tag}>"
                    for cell in re.split(r"(?<!\\)\|", row.strip().strip("|"))
                ) + "</tr>")
            out.append("</table></div>")
        elif line.startswith("#"):
            level = min(5, max(2, len(line) - len(line.lstrip("#"))))
            out.append(f"<h{level}>{inline(line.lstrip('# '))}</h{level}>")
        elif line.startswith("- "):
            out.append('<p class="bullet">• ' + inline(line[2:]) + '</p>')
        elif line.strip():
            out.append("<p>" + inline(line) + "</p>")
    return "\n".join(out)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    for field in ("review", "html", "title", "scope", "lead"):
        cli.add_argument("--" + field, required=True)
    cli.add_argument("--bar", action="append", nargs=3, default=[], metavar=("LABEL", "COUNT", "TOTAL"))
    cli.add_argument("--chart-title", default="Measured results")
    cli.add_argument("--chart-note", default="")
    cli.add_argument("--source-priorities", action="store_true",
                     help="Show supplied action priorities instead of area ratings")
    args = cli.parse_args()
    source = Path(args.review).read_text(encoding="utf-8")
    labels = {"Red": "High priority", "Amber": "Needs attention",
              "Green": "Positive evidence", "Unknown": "Not established"}
    if args.source_priorities:
        labels = {f"P{i}": f"Areas with P{i} actions" for i in range(4)}
    categories = []
    for line in source.splitlines():
        if not line.startswith("|"):
            if categories:
                break
            continue
        cells = [v.strip() for v in line.strip("|").split("|")]
        if len(cells) == 3 and cells[0] in AREAS:
            categories.append(cells)
    if tuple(row[0] for row in categories) != AREAS:
        cli.error("Use the ten numbered areas in template order in the overview")
    headings = [line[4:] for line in source.splitlines()
                if line.startswith("### ") and line[4:] in AREAS]
    if tuple(headings) != AREAS:
        cli.error("Give each numbered area one matching ### heading in order")
    stats, cards = [], []
    review = markdown(source)
    for i, (name, status, finding) in enumerate(categories, 1):
        codes = status.split(" / ") if args.source_priorities else [status]
        if not finding or not set(codes) <= labels.keys():
            cli.error(f"Check the status and finding for {name}")
        badge = "".join(f'<span class="pill {code}">{code}</span>' for code in codes)
        title = escape(name)
        cards.append(f'<a class="category" href="#area-{i}"><strong>{title}</strong>'
                     f'<span class="badges">{badge}</span></a>')
        review = review.replace(f"<h3>{title}</h3>",
                                f'<h3 id="area-{i}">{title}</h3>{badge}', 1)
    for status, caption in labels.items():
        n = sum(status in row[1].split(" / ") for row in categories)
        suffix = "" if args.source_priorities else " " + status.lower()
        stats.append(f'<div><small>{caption}</small><b><i class="dot {status}"></i>{n}{suffix}</b></div>')
    chart = []
    for label, count, total in args.bar:
        n, d = int(count), int(total)
        if d <= 0 or not 0 <= n <= d:
            cli.error("Bars require a count between zero and a positive denominator")
        chart.append(f'<div class="measure"><div class="row"><span>{escape(label)}</span><strong>{n} / {d}</strong></div><meter min="0" max="{d}" value="{n}">{n} / {d}</meter></div>')
    if not chart:
        urgent = {"P0", "P1"} if args.source_priorities else {"Red", "Amber"}
        chart = [f"<p>{inline(row[2])}</p>" for row in categories
                 if urgent.intersection(row[1].split(" / "))][:3]
        if not chart:
            chart = [f"<p>{inline(row[2])}</p>" for row in categories[:3]]
    links = []
    def heading(match):
        number = len(links) + 1
        links.append(f'<a href="#section-{number}">{match[1]}</a>')
        return f'<h2 id="section-{number}">{match[1]}</h2>'
    review = re.sub(r"<h2>(.*?)</h2>", heading, review)
    review = re.sub(r"<td>(Red|Amber|Green|Unknown)</td>", r'<td><span class="pill \1">\1</span></td>', review)
    tabs, review = tabbed(review)
    values = {k: escape(v) for k,v in vars(args).items() if isinstance(v,str)}
    values.update(stats="".join(stats), categories="".join(cards), bars="".join(chart), links="".join(links), review=review, tabs=tabs)
    template = Path(__file__).with_name("health.html").read_text(encoding="utf-8")
    with Path(args.html).open("x", encoding="utf-8") as out:
        out.write(re.sub(r"@@(\w+)@@", lambda m: values[m[1]], template))


if __name__ == "__main__":
    main()
