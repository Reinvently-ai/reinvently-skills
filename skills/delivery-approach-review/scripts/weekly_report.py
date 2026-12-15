"""Build a private, self-contained activity and delivery review."""
from datetime import datetime, timedelta, timezone
from html import escape
from pathlib import Path
import json
import re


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


def sections(review):
    """Each top-level heading starts a labelled page in the local report."""
    chunks = re.split(r"^# (.+)$", review, flags=re.M)
    pages = list(zip(chunks[1::2], chunks[2::2]))
    if chunks[0].strip() or not pages:
        pages.insert(0, ("Overview", chunks[0]))
    links, panels = [], []
    for i, (title, body) in enumerate(pages):
        key = "overview" if i == 0 else f"detail-{i}"
        links.append(f'<a href="#{key}">{escape(title)}</a>')
        content = markdown(body.strip())
        if i == 0:
            targets = {escape(label): f"detail-{j}" for j, (label, _) in enumerate(pages) if j}
            targets["Developer activity"] = "activity"

            def link(match):
                label = match[1]
                return f'<a href="#{targets[label]}">{label}</a>' if label in targets else label

            content = re.sub(r"\[\[([^<>\]]+)\]\]", link, content)
            item = r"<h3>[^<]+</h3>\s*<p>.*?</p>\s*<p>.*?</p>"
            def guide(match):
                blocks = re.findall(item, match[0])
                return '<div class="guide">' + "".join(f"<section>{b}</section>" for b in blocks) + "</div>"

            content = re.sub(r"(?:" + item + r"\s*){3}", guide, content, count=1)

            def cards(match):
                rows = re.findall(r"<tr><td>(.*?)</td><td>(.*?)</td></tr>", match[0])
                if not rows:
                    return match[0]
                return '<div class="stats headlines">' + "".join(
                    f"<div><small>{label}</small><b>{value}</b></div>" for label, value in rows
                ) + "</div>"
            content = re.sub(r'<div class="scroll"><table><tr><th>Metric</th><th>Result</th></tr>.*?</table></div>',
                             cards, content, count=1)
        panels.append(f'<article class="page" id="{key}"><div class="eyebrow">{escape(title)}</div>{content}</article>')
    return "".join(links), "".join(panels)


def render(args, authors, names, skipped, missing, scenarios, sessions):
    def day(stamp):
        return datetime.fromtimestamp(stamp, timezone.utc).date()

    def monday(d):
        return d - timedelta(days=d.weekday())

    first = args.since or day(min(min(ts) for ts in authors.values()))
    last = args.until - timedelta(days=1) if args.until else day(max(max(ts) for ts in authors.values()))
    weeks = []
    start = monday(first)
    while start <= last:
        end = start + timedelta(days=6)
        weeks.append(dict(label=start.strftime("%d %b"), partial=start < first or end > last))
        start += timedelta(days=7)

    def week(stamp):
        return (day(stamp) - monday(first)).days // 7

    people = []
    labels = set()
    for key in sorted(authors, key=lambda k: (names[k].casefold(), k)):
        name = names[key].strip()
        if not name or "@" in name:
            name = f"Developer {len(people)+1}"
        label = name
        suffix = 1
        while label in labels:
            suffix += 1
            label = f"{name} ({suffix})"
        labels.add(label)
        times = sorted(authors[key])
        counts = [0] * len(weeks)
        for t in times:
            counts[week(t)] += 1
        models = []
        for gap, allowance in scenarios:
            seconds = [0] * len(weeks)
            count = 0
            for a, b in sessions(times, gap):
                count += 1
                seconds[week(a)] += allowance * 60
                while a < b:
                    boundary = monday(day(a)) + timedelta(days=7)
                    stop = min(b, int(datetime.combine(boundary, datetime.min.time(), timezone.utc).timestamp()))
                    seconds[week(a)] += stop - a
                    a = stop
            models.append(dict(hours=[n / 3600 for n in seconds], sessions=count))
        people.append(dict(name=label, commits=counts, models=models))
    review = Path(args.analysis).read_text(encoding="utf-8").strip()
    if not review:
        raise ValueError("A completed review is required")
    payload = json.dumps(dict(weeks=weeks, people=people, scenarios=scenarios)).replace("<", "\\u003c")
    template = Path(__file__).with_name("weekly_report.html").read_text(encoding="utf-8")
    tabs, panels = sections(review)
    values = dict(tabs=tabs, title=escape(args.title), dates=f"{first:%d %b %Y} – {last:%d %b %Y}",
                  data=payload, review=panels, exclusions=f"{skipped} excluded · {missing} missing email")
    html = re.sub(r"@@(\w+)@@", lambda m: values[m[1]], template)
    with Path(args.html).open("x", encoding="utf-8") as output:
        output.write(html)
