"""The grounding check: a bullet survives only if it cites evidence that exists."""
from collections import OrderedDict


def verify(sections, evidence):
    """Return (clean_sections, problems). Bullets with no or unknown citations are dropped and reported."""
    known = {e.id for e in evidence}
    clean, problems = OrderedDict(), []
    for heading, bullets in sections.items():
        kept = []
        for b in bullets:
            if not b.cites:
                problems.append(f"dropped (no citation): {b.text!r}")
            elif any(c not in known for c in b.cites):
                bad = [c for c in b.cites if c not in known]
                problems.append(f"dropped (unknown evidence {bad}): {b.text!r}")
            else:
                kept.append(b)
        if kept:
            clean[heading] = kept
    return clean, problems
