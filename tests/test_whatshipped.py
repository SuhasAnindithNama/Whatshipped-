import subprocess
from whatshipped import sources, summarize, verify, report
from whatshipped.evidence import Bullet, Evidence


def make_repo(tmp_path, messages):
    def git(*a):
        subprocess.run(["git", "-C", str(tmp_path), *a], check=True, capture_output=True)
    git("init", "-q")
    git("config", "user.email", "t@example.com")
    git("config", "user.name", "Tester")
    for i, m in enumerate(messages):
        (tmp_path / f"f{i}.txt").write_text(str(i))
        git("add", ".")
        git("commit", "-q", "-m", m)
    return str(tmp_path)


def test_local_git_collects_commits(tmp_path):
    path = make_repo(tmp_path, ["feat: add search", "fix: null pointer in parser"])
    ev = sources.from_local_git(path)
    assert [e.title for e in ev] == ["fix: null pointer in parser", "feat: add search"]
    assert [e.id for e in ev] == ["C1", "C2"]


def test_theme_detection():
    assert sources.theme_of("feat(api): add pagination") == "Features"
    assert sources.theme_of("fix: crash on empty input") == "Fixes"
    assert sources.theme_of("docs: update readme") == "Docs"
    assert sources.theme_of("misc things") == "Other changes"


def test_extractive_cites_every_bullet(tmp_path):
    path = make_repo(tmp_path, ["feat: a", "fix: b", "docs: c", "perf: d"])
    ev = sources.from_local_git(path)
    sections = summarize.extractive(ev)
    assert all(b.cites for bs in sections.values() for b in bs)
    clean, problems = verify.verify(sections, ev)
    assert problems == [] and clean.keys() == sections.keys()


def test_verify_drops_uncited_and_invented_claims():
    ev = [Evidence(id="C1", kind="commit", title="feat: x")]
    sections = {"Features": [Bullet("real", ["C1"]), Bullet("no cite", []), Bullet("invented", ["C99"])]}
    clean, problems = verify.verify(sections, ev)
    assert [b.text for b in clean["Features"]] == ["real"]
    assert len(problems) == 2


def test_overflow_bullet_cites_all_remaining():
    ev = [Evidence(id=f"C{i}", kind="commit", title=f"feat: item {i}") for i in range(1, 13)]
    sections = summarize.extractive(ev)
    last = sections["Features"][-1]
    assert last.text.startswith("4 more") and len(last.cites) == 4


def test_llm_output_is_still_verified():
    ev = [Evidence(id="C1", kind="commit", title="feat: x")]

    class R:
        def raise_for_status(self): pass
        def json(self):
            return {"content": [{"text": '{"sections": {"Features": [{"text": "ok", "cites": ["C1"]}, {"text": "made up", "cites": ["C42"]}]}}'}]}

    import os
    os.environ["ANTHROPIC_API_KEY"] = "test"
    sections = summarize.llm(ev, provider="anthropic", post=lambda *a, **k: R())
    clean, problems = verify.verify(sections, ev)
    assert [b.text for b in clean["Features"]] == ["ok"] and len(problems) == 1


def test_reports_render_links():
    ev = [Evidence(id="C1", kind="commit", title="feat: x", url="https://example.com/c/1", ref="abc1234")]
    sections = {"Features": [Bullet("feat: x", ["C1"])]}
    assert "[abc1234](https://example.com/c/1)" in report.markdown(sections, ev)
    assert 'href="https://example.com/c/1"' in report.html_page(sections, ev)


def test_test_related_additions_are_not_features():
    assert sources.theme_of("Add more round-trip tests for unstyle()") == "Tests and CI"
    assert sources.theme_of("Fix flaky test") == "Fixes"
