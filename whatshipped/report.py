import html


def _by_id(evidence):
    return {e.id: e for e in evidence}


def markdown(sections, evidence, title="What shipped"):
    ev = _by_id(evidence)
    lines = [f"# {title}", ""]
    for heading, bullets in sections.items():
        lines += [f"## {heading}", ""]
        for b in bullets:
            refs = ", ".join(f"[{ev[c].ref or c}]({ev[c].url})" if ev[c].url else (ev[c].ref or c) for c in b.cites[:4])
            more = f" +{len(b.cites) - 4}" if len(b.cites) > 4 else ""
            lines.append(f"- {b.text} ({refs}{more})")
        lines.append("")
    return "\n".join(lines)


def html_page(sections, evidence, title="What shipped"):
    ev = _by_id(evidence)
    out = [f"<!doctype html><meta charset=utf-8><title>{html.escape(title)}</title>",
           "<style>body{font:16px/1.5 system-ui;max-width:760px;margin:2rem auto;padding:0 1rem}"
           "a{color:#2557d6}.c{font-size:.8em;color:#666}</style>", f"<h1>{html.escape(title)}</h1>"]
    for heading, bullets in sections.items():
        out.append(f"<h2>{html.escape(heading)}</h2><ul>")
        for b in bullets:
            refs = " ".join(
                (f'<a href="{html.escape(ev[c].url)}">{html.escape(ev[c].ref or c)}</a>' if ev[c].url else html.escape(ev[c].ref or c))
                for c in b.cites[:4])
            out.append(f'<li>{html.escape(b.text)} <span class=c>{refs}</span></li>')
        out.append("</ul>")
    return "\n".join(out)
