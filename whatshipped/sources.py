"""Collect evidence from a local git clone (no network) or the GitHub REST API."""
import re
import subprocess
from .evidence import Evidence

SEP = "\x1f"
REC = "\x1e"


def from_local_git(path, since=None, until=None, limit=200, repo_url=""):
    """Read commits from a local clone with `git log`. Works offline."""
    fmt = SEP.join(["%H", "%an", "%ad", "%s", "%b"]) + REC
    cmd = ["git", "-C", path, "log", f"--max-count={limit}", "--date=short", f"--pretty=format:{fmt}", "--no-merges"]
    if since:
        cmd.append(f"--since={since}")
    if until:
        cmd.append(f"--until={until}")
    out = subprocess.run(cmd, capture_output=True, text=True, check=True).stdout
    evidence = []
    for i, rec in enumerate(r for r in out.split(REC) if r.strip()):
        sha, author, date, subject, body = (rec.strip("\n").split(SEP) + [""] * 5)[:5]
        url = f"{repo_url}/commit/{sha}" if repo_url else ""
        evidence.append(Evidence(id=f"C{i + 1}", kind="commit", title=subject.strip(), url=url,
                                 author=author, date=date, body=body.strip(), ref=sha[:7]))
    return evidence


def from_github(repo, token=None, since=None, limit=100, session=None):
    """Read commits, merged PRs and closed issues through the GitHub REST API."""
    import requests
    s = session or requests.Session()
    s.headers.update({"Accept": "application/vnd.github+json"})
    if token:
        s.headers["Authorization"] = f"Bearer {token}"
    base = f"https://api.github.com/repos/{repo}"
    params = {"per_page": min(limit, 100)}
    if since:
        params["since"] = since
    evidence = []
    commits = s.get(f"{base}/commits", params=params, timeout=30)
    commits.raise_for_status()
    for i, c in enumerate(commits.json()):
        msg = c["commit"]["message"].split("\n", 1)
        evidence.append(Evidence(id=f"C{i + 1}", kind="commit", title=msg[0], url=c["html_url"],
                                 author=(c.get("author") or {}).get("login", c["commit"]["author"]["name"]),
                                 date=c["commit"]["author"]["date"][:10],
                                 body=msg[1].strip() if len(msg) > 1 else "", ref=c["sha"][:7]))
    prs = s.get(f"{base}/pulls", params={"state": "closed", "per_page": params["per_page"],
                                          "sort": "updated", "direction": "desc"}, timeout=30)
    prs.raise_for_status()
    n = 0
    for p in prs.json():
        if not p.get("merged_at"):
            continue
        n += 1
        evidence.append(Evidence(id=f"P{n}", kind="pr", title=p["title"], url=p["html_url"],
                                 author=p["user"]["login"], date=p["merged_at"][:10],
                                 body=(p.get("body") or "").strip(), ref=f"#{p['number']}"))
    issues = s.get(f"{base}/issues", params={"state": "closed", "per_page": params["per_page"]}, timeout=30)
    issues.raise_for_status()
    n = 0
    for it in issues.json():
        if "pull_request" in it:
            continue
        n += 1
        evidence.append(Evidence(id=f"I{n}", kind="issue", title=it["title"], url=it["html_url"],
                                 author=it["user"]["login"], date=(it.get("closed_at") or "")[:10],
                                 body=(it.get("body") or "").strip(), ref=f"#{it['number']}"))
    return evidence


THEMES = [
    ("Features", re.compile(r"^(feat|add|implement|support|introduce|new)\b", re.I)),
    ("Fixes", re.compile(r"^(fix|bug|resolve|correct|patch|hotfix)\b", re.I)),
    ("Performance", re.compile(r"^(perf|optimi[sz]e|speed|faster|cache)\b", re.I)),
    ("Docs", re.compile(r"^(docs?|readme|document)\b", re.I)),
    ("Tests and CI", re.compile(r"^(test|ci|build|chore\(ci\))\b", re.I)),
    ("Refactoring and maintenance", re.compile(r"^(refactor|chore|clean|bump|update|upgrade|deps?|remove|drop|rename)\b", re.I)),
]


def theme_of(title):
    t = re.sub(r"^\w+\(([^)]*)\):?\s*", lambda m: m.group(0).split("(")[0] + " ", title).strip()
    t = re.sub(r"^(\w+)!?:\s*", r"\1 ", t)
    if not re.match(r"^(fix|bug|resolve|perf)\b", t, re.I) and re.search(r"\b(tests?|matrix|ci)\b", t, re.I):
        return "Tests and CI"
    for name, rx in THEMES:
        if rx.search(t):
            return name
    return "Other changes"
