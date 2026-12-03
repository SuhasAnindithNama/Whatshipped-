"""Two summarizers. Both return Bullets whose `cites` are evidence ids."""
import json
import os
from collections import OrderedDict
from .evidence import Bullet
from .sources import THEMES, theme_of

MAX_PER_THEME = 8


def extractive(evidence):
    """No model needed: group evidence by theme and cite each item directly."""
    groups = OrderedDict((name, []) for name, _ in THEMES)
    groups["Other changes"] = []
    for e in evidence:
        groups[theme_of(e.title)].append(e)
    sections = OrderedDict()
    for name, items in groups.items():
        if not items:
            continue
        bullets = [Bullet(text=e.title, cites=[e.id]) for e in items[:MAX_PER_THEME]]
        if len(items) > MAX_PER_THEME:
            rest = items[MAX_PER_THEME:]
            bullets.append(Bullet(text=f"{len(rest)} more changes in this area", cites=[e.id for e in rest]))
        sections[name] = bullets
    return sections


PROMPT = """You summarize what shipped in a software project for engineering leaders.
Use ONLY the evidence below. Every bullet must cite the evidence ids it relies on.
Return JSON: {"sections": {"<heading>": [{"text": "...", "cites": ["C1", "P2"]}]}}.
Do not mention anything that is not in the evidence. No marketing language.

EVIDENCE:
"""


def _evidence_block(evidence):
    return "\n".join(f"[{e.id}] ({e.kind}, {e.date}) {e.title}" + (f" - {e.body[:300]}" if e.body else "") for e in evidence)


def llm(evidence, provider=None, model=None, post=None):
    """Optional: ask a model for a tighter summary. Needs ANTHROPIC_API_KEY or OPENAI_API_KEY.
    The result is still run through verify.py, so unsupported citations are rejected."""
    import requests
    post = post or requests.post
    prompt = PROMPT + _evidence_block(evidence)
    provider = provider or ("anthropic" if os.environ.get("ANTHROPIC_API_KEY") else "openai")
    if provider == "anthropic":
        r = post("https://api.anthropic.com/v1/messages",
                 headers={"x-api-key": os.environ["ANTHROPIC_API_KEY"], "anthropic-version": "2023-06-01"},
                 json={"model": model or "claude-sonnet-4-5", "max_tokens": 2000,
                       "messages": [{"role": "user", "content": prompt}]}, timeout=120)
        r.raise_for_status()
        text = r.json()["content"][0]["text"]
    else:
        r = post("https://api.openai.com/v1/chat/completions",
                 headers={"Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}"},
                 json={"model": model or "gpt-4o-mini", "response_format": {"type": "json_object"},
                       "messages": [{"role": "user", "content": prompt}]}, timeout=120)
        r.raise_for_status()
        text = r.json()["choices"][0]["message"]["content"]
    data = json.loads(text[text.index("{"): text.rindex("}") + 1])
    return OrderedDict((h, [Bullet(text=b["text"], cites=list(b.get("cites", []))) for b in bs])
                       for h, bs in data["sections"].items())
