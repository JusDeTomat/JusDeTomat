"""Generates the profile banner and project cards (assets/*.svg).

Edit PROJECTS below, then run:  python3 scripts/cards.py
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
BG, BORDER, TITLE, MUTED, ACCENT, CHIP_BG, CHIP_TX = (
    "#1c1917", "#34302c", "#fafaf7", "#a8a29e", "#e5484d", "#2a2522", "#d6d3d1")
SANS = "'Segoe UI',Ubuntu,'Helvetica Neue',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'JetBrains Mono',Menlo,Consolas,monospace"

# ---------------------------------------------------------------- glyphs (drawn top-right, 64x64 box)
def g_rag():
    return ('<rect x="6" y="4" width="34" height="44" rx="4" fill="none" stroke="#57534e" stroke-width="2.5"/>'
            '<path d="M13 16h20M13 24h20M13 32h12" stroke="#57534e" stroke-width="2.5" stroke-linecap="round"/>'
            '<g class="float"><circle cx="40" cy="38" r="11" fill="none" stroke="%s" stroke-width="3"/>'
            '<path d="m48 46 9 9" stroke="%s" stroke-width="3.5" stroke-linecap="round"/></g>' % (ACCENT, ACCENT))

def g_call():
    return ('<text x="32" y="44" text-anchor="middle" font-family="%s" font-size="40" font-weight="700" fill="#57534e">{ }</text>'
            '<rect class="blink" x="29" y="22" width="6" height="22" fill="%s"/>' % (MONO, ACCENT))

def g_maze():
    w = ('M4 4h56v56H4z M16 4v32 M16 48v12 M28 16v32 M28 16h20 M40 28v32 M52 16v32 M4 36h12')
    return ('<path d="%s" fill="none" stroke="#57534e" stroke-width="3" stroke-linecap="square"/>'
            '<path class="draw" d="M10 10v38h12V10h12v12h12v32h12" fill="none" stroke="%s" stroke-width="3" '
            'stroke-linejoin="round" pathLength="1"/>' % (w, ACCENT))

def g_fly():
    pts = [(6, 52), (22, 20), (38, 40), (58, 10)]
    lines = "".join(f'<path d="M{a[0]} {a[1]}L{b[0]} {b[1]}" stroke="#57534e" stroke-width="2.5"/>'
                    for a, b in zip(pts, pts[1:]))
    nodes = "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="{BG}" stroke="#57534e" stroke-width="2.5"/>' for x, y in pts)
    d = "M" + "L".join(f"{x} {y}" for x, y in pts)
    return (lines + nodes + f'<circle r="4.5" fill="{ACCENT}"><animateMotion dur="3s" repeatCount="indefinite" path="{d}"/></circle>')

def g_threads():
    out = ""
    for i, y in enumerate((12, 28, 44, 60)):
        out += f'<path d="M4 {y-4}H60" stroke="#57534e" stroke-width="2.5" stroke-linecap="round"/>'
        out += (f'<rect y="{y-8}" width="14" height="8" rx="2" fill="{ACCENT}">'
                f'<animate attributeName="x" values="4;46;4" dur="{2 + i * 0.6:.1f}s" repeatCount="indefinite"/></rect>')
    return out

def g_sort():
    hs = [40, 18, 52, 28, 46, 12]
    out = ""
    for i, h in enumerate(hs):
        target = sorted(hs)[i]
        out += (f'<rect x="{4 + i * 10}" width="7" rx="1.5" fill="{ACCENT if i == 2 else "#57534e"}" y="{60 - h}" height="{h}">'
                f'<animate attributeName="height" values="{h};{target};{target};{h}" keyTimes="0;.4;.8;1" dur="4s" repeatCount="indefinite"/>'
                f'<animate attributeName="y" values="{60 - h};{60 - target};{60 - target};{60 - h}" keyTimes="0;.4;.8;1" dur="4s" repeatCount="indefinite"/></rect>')
    return out

def g_pac():
    dots = "".join(f'<circle cx="{x}" cy="32" r="3" fill="#57534e"/>' for x in (40, 50, 60))
    return (dots + f'<path fill="#f5c518"><animate attributeName="d" dur=".4s" repeatCount="indefinite" '
            'values="M24 32 L42 21 A18 18 0 1 0 42 43Z;M24 32 L42 31 A18 18 0 1 0 42 33Z;M24 32 L42 21 A18 18 0 1 0 42 43Z"/></path>')

def g_net():
    n = [(32, 8), (8, 34), (56, 34), (20, 58), (44, 58)]
    e = [(0, 1), (0, 2), (1, 3), (2, 4), (3, 4), (1, 2)]
    out = "".join(f'<path d="M{n[a][0]} {n[a][1]}L{n[b][0]} {n[b][1]}" stroke="#57534e" stroke-width="2.5"/>' for a, b in e)
    out += "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="{BG}" stroke="{ACCENT if i == 0 else "#57534e"}" stroke-width="2.5"/>'
                   for i, (x, y) in enumerate(n))
    return out

# ---------------------------------------------------------------- data
PROJECTS = [
    ("rag", "RAG against the machine", "Ask questions about a codebase", ["Python", "BM25", "LLM"], g_rag),
    ("call-me-maybe", "Call Me Maybe", "LLM function calling, always valid JSON", ["Python", "PyTorch"], g_call),
    ("a-maze-ing", "A-Maze-ing", "Maze generator and solver", ["Python", "Graphs"], g_maze),
    ("fly-in", "Fly-in", "Drone fleet pathfinding in 3D", ["Python", "Dijkstra"], g_fly),
    ("codexion", "Codexion", "Threads fighting for resources", ["C", "pthreads"], g_threads),
    ("push-swap", "push_swap", "Sorting with two stacks", ["C", "Algorithms"], g_sort),
    ("pac-man", "Pac-Man", "Playable arcade game", ["Python", "Pygame"], g_pac),
    ("netpractice", "NetPractice", "Network configuration puzzles", ["TCP/IP"], g_net),
]

STYLE = ("<style>.float{animation:f 3s ease-in-out infinite}@keyframes f{50%{transform:translate(-3px,-3px)}}"
         ".blink{animation:b 1.1s steps(1) infinite}@keyframes b{50%{opacity:0}}"
         ".draw{stroke-dasharray:1;stroke-dashoffset:1;animation:d 4s ease-in-out infinite}"
         "@keyframes d{60%,85%{stroke-dashoffset:0}100%{stroke-dashoffset:-1}}"
         "@media (prefers-reduced-motion:reduce){*{animation:none!important}}</style>")

def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;")

def card(title, line, chips, glyph):
    W, H = 420, 170
    x, out = 24, ""
    for c in chips:
        w = len(c) * 7.4 + 20
        out += (f'<rect x="{x}" y="122" width="{w:.0f}" height="24" rx="12" fill="{CHIP_BG}"/>'
                f'<text x="{x + w / 2:.0f}" y="138" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{CHIP_TX}">{esc(c)}</text>')
        x += w + 8
    size = 22 if len(title) < 20 else 19
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{STYLE}'
            f'<title>{esc(title)}</title>'
            f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="14" fill="{BG}" stroke="{BORDER}"/>'
            f'<rect x="24" y="28" width="28" height="3" rx="1.5" fill="{ACCENT}"/>'
            f'<text x="24" y="64" font-family="{SANS}" font-size="{size}" font-weight="700" fill="{TITLE}">{esc(title)}</text>'
            f'<text x="24" y="92" font-family="{SANS}" font-size="14" fill="{MUTED}">{esc(line)}</text>'
            f'{out}<g transform="translate({W - 88} 22)">{glyph()}</g></svg>')

def banner():
    W, H = 900, 220
    cells = ""
    import random
    random.seed(42)
    for i in range(14):
        for j in range(6):
            if random.random() < .45:
                d = random.random() * 4
                cells += (f'<rect x="{620 + i * 18}" y="{40 + j * 24}" width="12" height="12" rx="2" fill="{ACCENT}" opacity=".15">'
                          f'<animate attributeName="opacity" values=".12;.75;.12" dur="4s" begin="{d:.2f}s" repeatCount="indefinite"/></rect>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{STYLE}'
            f'<title>Mathis Bichet</title>'
            f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="{BG}" stroke="{BORDER}"/>{cells}'
            f'<text x="48" y="78" font-family="{MONO}" font-size="15" letter-spacing="3" fill="{ACCENT}">STUDENT DEVELOPER · 42 LYON</text>'
            f'<text x="46" y="140" font-family="{SANS}" font-size="56" font-weight="700" fill="{TITLE}">Mathis Bichet</text>'
            f'<text x="48" y="178" font-family="{MONO}" font-size="16" fill="{MUTED}">C · Python · LLMs</text>'
            f'<rect class="blink" x="218" y="164" width="9" height="18" fill="{ACCENT}"/></svg>')

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    (OUT / "banner.svg").write_text(banner())
    for slug, title, line, chips, glyph in PROJECTS:
        (OUT / f"{slug}.svg").write_text(card(title, line, chips, glyph))
    print("written:", sorted(p.name for p in OUT.glob("*.svg")))
