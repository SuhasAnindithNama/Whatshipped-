from dataclasses import dataclass, field


@dataclass(frozen=True)
class Evidence:
    """One piece of source material. `id` is what summaries must cite."""
    id: str            # e.g. C1 (commit), P7 (pull request), I3 (issue)
    kind: str          # "commit" | "pr" | "issue"
    title: str
    url: str = ""
    author: str = ""
    date: str = ""     # ISO date
    body: str = ""
    ref: str = ""      # sha or number as shown to humans


@dataclass
class Bullet:
    text: str
    cites: list = field(default_factory=list)  # evidence ids
