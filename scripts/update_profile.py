"""Refresh public profile cards together. Never rewrite the README or supplied portrait."""

import json
import os
import re
from collections import Counter
from datetime import date, timedelta
from urllib.request import Request, urlopen

from generate_assets import (
    GR,
    MONO,
    C,
    M,
    P,
    W,
    box,
    img,
    path,
    roadmap,
    save,
    svg,
    txt,
)

USER = "VarsshanCoder"
FEATURED = {
    "Swaro-Muisc-App": "SWARO",
    "College-LMS": "College LMS",
    "JARVIS-OS-Agentic-AI-Assistant-for-Android": "JARVIS",
    "Student-OS-AI": "Student OS AI",
    "Custom-Computer-Use-Mcp-Server": "Computer Use MCP",
}


def fetch(url):
    headers = {"User-Agent": "VarsshanCoder-profile", "Accept-Language": "en-US"}
    if url.startswith("https://api.github.com/") and os.getenv("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    with urlopen(Request(url, headers=headers), timeout=30) as response:
        return response.read()


def api(route):
    return json.loads(fetch("https://api.github.com/" + route))


def calendar():
    html = fetch(f"https://github.com/users/{USER}/contributions").decode()
    cells = {}
    counts = {}
    for tag, attrs, body in re.findall(r"<(td|tool-tip)\b([^>]*)>([^<]*)", html):
        att = dict(re.findall(r'([\w-]+)="([^"]*)"', attrs))
        if tag == "td" and "data-date" in att:
            cells[date.fromisoformat(att["data-date"])] = att["id"]
        if tag == "tool-tip" and "for" in att:
            match = re.match(r"(No|[\d,]+) contributions? on ", body.strip())
            if match:
                counts[att["for"]] = int(match[1].replace("No", "0").replace(",", ""))
    days = {d: counts[cells[d]] for d in sorted(cells)}
    if not 360 <= len(days) <= 378 or len(days) != (max(days) - min(days)).days + 1:
        raise ValueError("Missing contribution days")
    if abs((max(days) - date.today()).days) > 2:
        raise ValueError("Stale calendar")
    return days


def snake(days, dark):
    bg, muted, ink = ("#0D1526", "#1C2B45", W) if dark else ("#F5F9FF", "#DBE5F2", "#192541")
    palette = [muted, "#226CC8", "#388BFD", "#A855F7", "#00BCD9"]
    first = min(days)
    start = first - timedelta(days=(first.weekday() + 1) % 7)
    points = []
    blocks = ""
    last_month = None
    for day, count in days.items():
        col, row = divmod((day - start).days, 7)
        x, y = 28 + col * 17, 68 + row * 17
        if row == 0 and day.month != last_month and col < 51 and day.day <= 7:
            blocks += txt(x - 5, 43, day.strftime("%b"), 15, ink, 500, MONO)
            last_month = day.month
        level = sum(count >= n for n in (1, 3, 6, 10))
        blocks += box(x - 6, y - 6, 13, 13, 3, palette[level])
        if count:
            points.append((x, y))
    if points:
        # Visit only active dates. Return below the board for a continuous loop.
        route = "M" + " ".join(f"{x} {y}" for x, y in points)
        route += f" L{points[-1][0]} 194 H{points[0][0]}Z"
        blocks += f'<defs><path id="route" d="{route}"/></defs><g class="motion">'
        for i in reversed(range(9)):
            color = ink if i == 0 else C if i < 5 else P
            blocks += f'<rect x="-6" y="-6" width="13" height="13" rx="5" fill="{color}" stroke="{bg}"><animateMotion dur="30s" begin="-{2 - i * 0.14:.2f}s" repeatCount="indefinite"><mpath xlink:href="#route"/></animateMotion></rect>'
        blocks += "</g>"
    return svg(
        950, 210, USER + " · Contribution calendar", box(0, 0, 950, 210, 18, bg) + blocks, frame=False
    )


def stats(days, repos, user, mobile=False):
    series = list(days.values())
    streak = 0
    for n in reversed(series if series[-1] else series[:-1]):
        if not n:
            break
        streak += 1
    months = Counter()
    for d, n in days.items():
        months[d.strftime("%Y-%m")] += n
    months = list(months.items())[-12:]
    languages = Counter(r["language"] for r in repos if r["language"] and not r["fork"])
    summary = [
        (len(repos), "Public repos"),
        (sum(r["stargazers_count"] for r in repos), "Stars received"),
        (user["followers"], "Followers"),
        (sum(series), "Contributions"),
        (streak, "Day streak"),
    ]
    body = txt(30, 40, "@" + USER, 24, W, 700) + txt(
        504 if mobile else 870,
        40,
        f"{min(days)}  —  {max(days)}",
        17,
        M,
        500,
        MONO + ' text-anchor="end"',
    )
    for i, (n, label) in enumerate(summary):
        x = 30 + 172 * (i % 3 if mobile else i)
        offset = 92 if mobile and i >= 3 else 0
        body += txt(x, 100 + offset, n, 40, C if i in (0, 3) else W, 700) + txt(
            x, 131 + offset, label, 19, M
        )
    if mobile:
        body += '<g transform="translate(0 92)">'
    body += path("M30 157H500" if mobile else "M30 157H870", "#2D4165", 1)
    body += txt(30, 198, "Monthly contributions", 23, W, 600)
    maximum = max(1, max(v for k, v in months))
    for i, (k, n) in enumerate(months):
        x = 46 + 39 * i
        h = int(105 * n / maximum)
        body += box(x - 11, 344 - h, 23, h, 4, GR) + txt(
            x, 335 - h, n, 15, M, 500, MONO + ' text-anchor="middle"'
        )
        body += txt(
            x, 372, date.fromisoformat(k + "-01").strftime("%b"), 15, M, 400, 'text-anchor="middle"'
        )
    if mobile:
        body += '</g><g transform="translate(-500 326)">'
    body += txt(530, 198, "Top repo languages", 23, W, 600)
    for i, (lang, n) in enumerate(languages.most_common(5)):
        y = 235 + 34 * i
        body += (
            txt(530, y, lang, 19)
            + box(710, y - 13, 125, 11, 5, "#223555")
            + box(710, y - 13, 125 * n / languages.most_common(1)[0][1], 11, 5, GR)
        )
        body += txt(866, y, n, 18, M, 500, MONO + ' text-anchor="end"')
    if mobile:
        body += "</g>"
    return svg(
        530 if mobile else 900,
        732 if mobile else 400,
        "Public GitHub statistics and contribution activity",
        body,
    )


def activity(repos, events, avatar, mime):
    body = (
        '<clipPath id="av"><circle cx="51" cy="49" r="25"/></clipPath><g clip-path="url(#av)">'
        + img(avatar, 26, 24, 50, 50, mime)
        + "</g>"
    )
    body += txt(93, 57, "Recent public activity", 25, W, 700)
    verbs = {
        "PushEvent": "Pushed code",
        "CreateEvent": "Created",
        "PullRequestEvent": "Pull request",
        "IssuesEvent": "Issue",
        "IssueCommentEvent": "Commented",
        "ReleaseEvent": "Released",
        "PullRequestReviewEvent": "Reviewed",
    }
    rows = []
    for event in events:
        if not event["public"] or event["type"] not in verbs:
            continue
        repo = event["repo"]["name"].split("/")[-1]
        if repo == USER:
            continue
        label = verbs[event["type"]]
        if event["type"] == "CreateEvent":
            label += " " + event["payload"]["ref_type"]
        line = (event["created_at"][:10], label, FEATURED.get(repo, repo)[:32])
        if line not in rows:
            rows.append(line)
        if len(rows) == 3:
            break
    if not rows:
        body += txt(30, 110, "No recent public development events in the GitHub feed.", 20, M)
    for i, (day, verb, name) in enumerate(rows):
        y = 109 + i * 32
        body += txt(30, y, day, 18, M, 400, MONO) + txt(201, y, verb, 20, C) + txt(450, y, name, 20)
    y = 150 + 32 * len(rows)
    body += path(f"M30 {y - 18}H870", "#31425B", 1)
    for x, label in [
        (30, "Featured repositories"),
        (420, "Stars"),
        (540, "Forks"),
        (691, "Last push · UTC"),
    ]:
        body += txt(x, y + 19, label, 19, M, 600)
    by_name = {r["name"]: r for r in repos}
    for slug, name in FEATURED.items():
        r = by_name[slug]
        y += 34
        for x, value in [
            (30, name),
            (428, r["stargazers_count"]),
            (550, r["forks_count"]),
            (691, r["pushed_at"][:10]),
        ]:
            body += txt(x, y + 22, value, 20, W, 500)
    return svg(900, y + 54, "Recent events and featured repository statistics", body)


def main():
    user = api("users/" + USER)
    repos = []
    for page in range(1, 100):
        batch = api(f"users/{USER}/repos?type=owner&per_page=100&page={page}")
        repos.extend(r for r in batch if not r["private"])
        if len(batch) < 100:
            break
    if len(repos) != user["public_repos"]:
        raise ValueError("Incomplete public repo list")
    events = api("users/" + USER + "/events/public?per_page=100")
    college = api("repos/BIHER-LMS/College-LMS")
    if not user["avatar_url"].startswith("https://avatars.githubusercontent.com/"):
        raise ValueError("Unexpected avatar host")
    avatar = fetch(user["avatar_url"] + "&s=112")
    mime = "png" if avatar.startswith(b"\x89PNG") else "jpeg" if avatar.startswith(b"\xff\xd8") else None
    if not mime or not 128 < len(avatar) < 500000:
        raise ValueError("Unexpected avatar data")
    days = calendar()
    outputs = {
        "github-stats": stats(days, repos, user),
        "activity": activity(repos + [college], events, avatar, mime),
        "github-stats-mobile": stats(days, repos, user, True),
        "career-roadmap-mobile": roadmap(date.today().year, True),
        "snake-dark": snake(days, True),
        "snake-light": snake(days, False),
        "career-roadmap": roadmap(date.today().year),
    }
    for name, data in outputs.items():
        save(name, data)
    print(len(repos), "public repos,", sum(days.values()), "contributions,", len(days), "calendar days")


if __name__ == "__main__":
    main()
