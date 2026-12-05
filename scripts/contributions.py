"""Draw one GitHub-style contribution heatmap from several accounts.

Fetches each account's contribution calendar for the last year, adds the
daily counts together and writes assets/contributions-{light,dark}.svg.

Counts come from the GraphQL API when a token is available (GH_TOKEN or
GITHUB_TOKEN). Private contributions are included only where that account
has "Include private contributions on my profile" switched on, the same as
the graph on its profile page.

Usage: python scripts/contributions.py alesplana AmielBumble
No dependencies beyond the standard library.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import re
import sys
import urllib.request
from collections import defaultdict
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"

QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar {
        weeks { contributionDays { date contributionCount } }
      }
    }
  }
}
"""

# GitHub's own heatmap colours, so it looks native in both themes.
THEMES = {
    "light": {"levels": ["#ebedf0", "#9be9a8", "#40c463", "#30a14e", "#216e39"],
              "text": "#59636e", "border": "#1f23280d"},
    "dark": {"levels": ["#151b23", "#033a16", "#196c2e", "#2ea043", "#56d364"],
             "text": "#9198a1", "border": "#0104090d"},
}
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"


def fetch_graphql(login: str, token: str) -> dict[str, int]:
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "User-Agent": "profile-heatmap"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        body = json.load(r)
    if body.get("errors") or not body.get("data", {}).get("user"):
        raise RuntimeError(f"GraphQL error for {login}: {body.get('errors')}")
    weeks = body["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return {d["date"]: d["contributionCount"] for w in weeks for d in w["contributionDays"]}


def fetch_html(login: str) -> dict[str, int]:
    """Fallback: read the public contributions fragment that profile pages load."""
    req = urllib.request.Request(
        f"https://github.com/users/{login}/contributions",
        headers={"User-Agent": "profile-heatmap"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        html = r.read().decode()
    ids = dict(re.findall(r'data-date="(\d{4}-\d\d-\d\d)"[^>]*?id="([^"]+)"', html))
    tips = dict(re.findall(r'<tool-tip[^>]*for="([^"]+)"[^>]*>([^<]*)</tool-tip>', html))
    out = {}
    for date, cell in ids.items():
        m = re.match(r"(\d[\d,]*) contribution", tips.get(cell, ""))
        out[date] = int(m.group(1).replace(",", "")) if m else 0
    if not out:
        raise RuntimeError(f"No contribution data found for {login}")
    return out


def combined(logins: list[str]) -> dict[str, int]:
    token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
    total: dict[str, int] = defaultdict(int)
    for login in logins:
        days = None
        if token:
            try:
                days = fetch_graphql(login, token)
            except Exception as e:  # fall back to the public page
                print(f"GraphQL failed for {login} ({e}); using public page", file=sys.stderr)
        if days is None:
            days = fetch_html(login)
        print(f"{login}: {sum(days.values())} contributions", file=sys.stderr)
        for d, n in days.items():
            total[d] += n
    return dict(total)


def levels(counts: list[int]) -> list[int]:
    """Quartiles of the non-zero days, like GitHub."""
    nz = sorted(c for c in counts if c > 0)
    if not nz:
        return [0] * len(counts)
    q = [nz[int(len(nz) * f) - 1 if int(len(nz) * f) else 0] for f in (0.25, 0.5, 0.75)]
    def lv(c):
        if c == 0:
            return 0
        return 1 if c <= q[0] else 2 if c <= q[1] else 3 if c <= q[2] else 4
    return [lv(c) for c in counts]


def render(days: dict[str, int], theme: str, logins: list[str]) -> str:
    c = THEMES[theme]
    end = dt.date.fromisoformat(max(days))
    start = end - dt.timedelta(days=364)
    start -= dt.timedelta(days=(start.weekday() + 1) % 7)  # back to Sunday
    dates = [start + dt.timedelta(days=i) for i in range((end - start).days + 1)]
    counts = [days.get(d.isoformat(), 0) for d in dates]
    lv = levels(counts)
    year_total = sum(days.get((end - dt.timedelta(days=i)).isoformat(), 0) for i in range(365))

    cell, gap, left, top = 10, 3, 32, 44
    step = cell + gap
    weeks = (len(dates) + 6) // 7
    W = left + weeks * step + 8
    H = top + 7 * step + 34
    p = []
    p.append(f'<text x="0" y="16" font-size="14" fill="{c["text"]}">'
             f'{year_total:,} contributions in the last year</text>')
    # month labels
    marks, last_month = [], None
    for i, d in enumerate(dates):
        if d.weekday() == 6 and d.month != last_month:
            marks.append((i // 7, f"{d:%b}"))
            last_month = d.month
    for k, (wk, name) in enumerate(marks):
        nxt = marks[k + 1][0] if k + 1 < len(marks) else weeks
        if nxt - wk >= 3:  # no room for a label, as on GitHub
            p.append(f'<text x="{left + wk * step}" y="{top - 8}" font-size="10" fill="{c["text"]}">{name}</text>')
    for row, name in ((1, "Mon"), (3, "Wed"), (5, "Fri")):
        p.append(f'<text x="0" y="{top + row * step + 9}" font-size="10" fill="{c["text"]}">{name}</text>')
    for i, (d, n, l) in enumerate(zip(dates, counts, lv)):
        x, y = left + (i // 7) * step, top + (i % 7) * step
        p.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="2" '
                 f'fill="{c["levels"][l]}" stroke="{c["border"]}">'
                 f'<title>{n} on {d:%-d %B %Y}</title></rect>')
    # legend
    ly = top + 7 * step + 14
    lx = W - 8 - 5 * step - 34
    p.append(f'<text x="{lx - 30}" y="{ly + 9}" font-size="10" fill="{c["text"]}">Less</text>')
    for k in range(5):
        p.append(f'<rect x="{lx + k * step}" y="{ly}" width="{cell}" height="{cell}" rx="2" '
                 f'fill="{c["levels"][k]}" stroke="{c["border"]}"/>')
    p.append(f'<text x="{lx + 5 * step + 4}" y="{ly + 9}" font-size="10" fill="{c["text"]}">More</text>')
    label = f"{year_total} contributions in the last year across {', '.join(logins)}"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
            f'font-family="{FONT}" role="img" aria-label="{label}"><title>{label}</title>\n'
            + "\n".join(p) + "\n</svg>\n")


def main():
    logins = sys.argv[1:]
    if not logins:
        sys.exit(__doc__)
    if os.environ.get("HEATMAP_SAMPLE"):  # offline test data
        import random
        random.seed(1)
        today = dt.date.today()
        days = {(today - dt.timedelta(days=i)).isoformat(): random.choice([0, 0, 1, 2, 3, 5, 9])
                for i in range(371)}
    else:
        days = combined(logins)
    OUT.mkdir(exist_ok=True)
    changed = False
    for theme in THEMES:
        f = OUT / f"contributions-{theme}.svg"
        svg = render(days, theme, logins)
        if not f.exists() or f.read_text(encoding="utf-8") != svg:
            f.write_text(svg, encoding="utf-8")
            changed = True
    if changed:
        update_readme(logins)
        print("Heatmap changed: wrote SVGs and README note", file=sys.stderr)
    else:
        print("Heatmap unchanged", file=sys.stderr)


def update_readme(logins: list[str]):
    """Rewrite the small print under the heatmap: account links and update time."""
    readme = OUT.parent / "README.md"
    text = readme.read_text(encoding="utf-8")
    start, end = "<!-- heatmap-note:start -->", "<!-- heatmap-note:end -->"
    if start not in text or end not in text:
        return
    now = dt.datetime.now(dt.timezone.utc)
    links = " and ".join(f'<a href="https://github.com/{l}">@{l}</a>' for l in logins)
    note = (f"<sub>Combined contributions from {links}. "
            f"Last updated {now:%-d %b %Y}, {now:%H:%M} UTC.</sub>")
    a, b = text.index(start) + len(start), text.index(end)
    readme.write_text(text[:a] + "\n" + note + "\n" + text[b:], encoding="utf-8")


if __name__ == "__main__":
    main()
