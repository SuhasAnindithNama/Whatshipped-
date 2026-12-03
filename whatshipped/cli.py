import argparse
import os
import sys
from . import sources, summarize, verify, report


def main(argv=None):
    ap = argparse.ArgumentParser(prog="whatshipped", description=__doc__)
    src = ap.add_mutually_exclusive_group(required=True)
    src.add_argument("--local", help="path to a local git clone (works offline)")
    src.add_argument("--github", help="owner/repo, read through the GitHub API")
    ap.add_argument("--since", help="e.g. 2026-11-01")
    ap.add_argument("--limit", type=int, default=100)
    ap.add_argument("--repo-url", default="", help="base URL so commit links work in local mode")
    ap.add_argument("--llm", action="store_true", help="use a model for the summary (needs an API key)")
    ap.add_argument("--format", choices=["md", "html"], default="md")
    ap.add_argument("--out", help="write to a file instead of stdout")
    a = ap.parse_args(argv)

    if a.local:
        evidence = sources.from_local_git(a.local, since=a.since, limit=a.limit, repo_url=a.repo_url)
    else:
        evidence = sources.from_github(a.github, token=os.environ.get("GITHUB_TOKEN"), since=a.since, limit=a.limit)
    if not evidence:
        print("No evidence found for that range.", file=sys.stderr)
        return 1
    sections = summarize.llm(evidence) if a.llm else summarize.extractive(evidence)
    sections, problems = verify.verify(sections, evidence)
    for p in problems:
        print("warning:", p, file=sys.stderr)
    title = f"What shipped in {a.github or os.path.basename(os.path.abspath(a.local))}"
    text = (report.html_page if a.format == "html" else report.markdown)(sections, evidence, title)
    if a.out:
        open(a.out, "w").write(text)
    else:
        print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
