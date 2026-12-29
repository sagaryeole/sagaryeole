"""Build the profile images: a statement, then each project as a span in an agent trace.

Blue = what the project does. Yellow = the guard that keeps it in check.
Bar lengths are layout, not measurements. Run: python3 build_hero.py
"""
from html import escape
from pathlib import Path

NAME = "Darshan Yeole"
# project, what it does, its guard, bar start, does-width, guard-width (0-100)
SPANS = [
    ("agentic-ai-tutorials", "learn", "evals", 0, 27, 15),
    ("agentkit", "build", "approvals + budgets", 14, 24, 32),
    ("ai-task-orchestrator", "run", "verification gates", 32, 24, 30),
    ("PG-Studio", "inspect", "read-only", 54, 19, 17),
    ("crypto-paper-trading", "simulate", "paper money", 62, 18, 20),
]
THEMES = {
    "dark": dict(ink="#f0f3f6", dim="#9aa4af", line="#2b323b", does="#2f6fd0", does_ink="#ffffff", guard="#f4c542", guard_ink="#1d1a0c"),
    "light": dict(ink="#14202e", dim="#56616d", line="#d5dbe1", does="#1f5fbf", does_ink="#ffffff", guard="#f4c542", guard_ink="#1d1a0c"),
}
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"


def text(x, y, value, size, fill, font=MONO, weight=400, extra=""):
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{font}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}"{extra}>{escape(value)}</text>')


CALM = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def svg(w, height, label, css, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {height}" role="img" '
            f'aria-label="{escape(label)}"><style>{css}{CALM}</style>{"".join(body)}</svg>\n')


def statement(c, mobile):
    w, big, small = (480, 50, 24) if mobile else (1000, 82, 27)

    def line(y, value, width, fill, cls=""):
        # textLength keeps the strike and the right edge in place whatever font the reader has.
        return text(0, y, value, big, fill, SANS, 700,
                    f' textLength="{width}" lengthAdjust="spacingAndGlyphs"' + (f' class="{cls}"' if cls else ""))

    out = [text(0, 30, NAME, small, c["dim"], SANS, 600)]
    if mobile:
        out += [line(98, "I build agents that", 446, c["ink"]), line(160, "do anything", 272, c["dim"]),
                line(226, "do one job,", 262, c["ink"], "a"), line(288, "inside limits.", 304, c["ink"], "a")]
        strike, width, height = "M-2 145L276 140", 8, 308
    else:
        out += [line(128, "I build agents that", 680, c["ink"]), line(218, "do anything", 432, c["dim"]),
                line(308, "do one job, inside limits.", 920, c["ink"], "a")]
        strike, width, height = "M-2 194L438 186", 12, 334
    out.append(f'<path class="k" d="{strike}" pathLength="1" fill="none" stroke="{c["guard"]}" '
               f'stroke-width="{width}" stroke-linecap="round" stroke-dasharray="1 2"/>')
    css = ("@keyframes draw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}"
           "@keyframes rise{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}"
           ".k{animation:draw .5s ease-out .7s backwards}.a{animation:rise .5s ease-out 1.25s backwards}")
    return svg(w, height, f"{NAME}. I build agents that do one job, inside limits.", css, out)


def trace(c, mobile):
    w = 480 if mobile else 1000
    size = 17 if mobile else 18
    left, track = (0, w) if mobile else (270, w - 270)
    bar_h, row_h = (34, 76) if mobile else (36, 54)
    top = 44
    out, x = [], left
    for color, label in ((c["does"], "what it does"), (c["guard"], "what keeps it in check")):
        out.append(f'<rect x="{x}" y="{6}" width="14" height="14" rx="3" fill="{color}"/>')
        out.append(text(x + 22, 18, label, 16, c["dim"]))
        x += 22 + len(label) * 9.7 + 26
    height = top + row_h * len(SPANS) + 4
    if not mobile:
        for i in range(5):
            gx = left + track * i / 4 - (1 if i == 4 else 0)
            out.append(f'<path d="M{gx:.1f} {top - 6}V{height - 4}" stroke="{c["line"]}"/>')
    for i, (repo, does, guard, start, dw, gw) in enumerate(SPANS):
        y = top + i * row_h
        by = y + 26 if mobile else y + 6
        if mobile:
            # Narrow track: start further left and widen so labels stay inside.
            start, dw, gw = start * 0.42, dw * 0.35 + 16, max(gw * 0.9 + 20, 27)
        out.append(text(0, y + 17 if mobile else by + 24, repo, size, c["ink"], weight=600))
        bx, bw, gx_w = left + track * start / 100, track * dw / 100, track * gw / 100
        base = by + bar_h / 2 + 6
        delay = 1.6 + i * 0.22
        for cls, rx, rw, fill, ink, label, d in (
            ("s", bx, bw, c["does"], c["does_ink"], does, delay),
            ("s", bx + bw + 3, gx_w - 3, c["guard"], c["guard_ink"], guard, delay + 0.3),
        ):
            out.append(f'<g class="{cls}" style="animation-delay:{d:.2f}s"><rect x="{rx:.1f}" y="{by}" '
                       f'width="{rw:.1f}" height="{bar_h}" rx="4" fill="{fill}"/>'
                       + text(rx + 11, base, label, size - 1, ink, weight=600) + "</g>")
    css = ("@keyframes open{from{clip-path:inset(0 100% 0 0)}to{clip-path:inset(0 0 0 0)}}"
           ".s{animation:open .45s cubic-bezier(.2,.7,.2,1) backwards}"
           "")
    return svg(w, height, "Projects drawn as spans in an agent trace, each with the guard that keeps it in check.", css, out)


if __name__ == "__main__":
    assets = Path(__file__).parent / "assets"
    for theme, colors in THEMES.items():
        for mobile in (False, True):
            for kind, draw in (("statement", statement), ("trace", trace)):
                name = f"{kind}-{theme}{'-mobile' if mobile else ''}.svg"
                (assets / name).write_text(draw(colors, mobile), encoding="utf-8")
                print(name)
