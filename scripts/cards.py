"""Generates the profile banner and project cards (assets/*.svg).

Edit PROJECTS below, then run:  python3 scripts/cards.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from icons import ICONS  # noqa: E402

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
    """Header: username on the left, a small terminal typing commands on the right (10 s loop)."""
    W, H, T = 900, 230, 10
    tx, ty = 540, 34          # terminal position
    lines = [  # (text, color, appears at (s), typed?)
        ("~ $ whoami", TITLE, 0.4, True),
        ("mathis bichet · 42 lyon", MUTED, 1.4, False),
        ("~ $ ls projects/", TITLE, 2.0, True),
        ("sourcia  rag  call-me-maybe", MUTED, 3.1, False),
        ("fly-in  codexion  pac-man", MUTED, 3.2, False),
        ("~ $", TITLE, 3.8, False),
    ]
    k = lambda t: f"{t / T:.4f}"
    body, defs = "", ""
    for i, (text, color, t, typed) in enumerate(lines):
        y = ty + 62 + i * 22
        txt = esc(text).replace("~ $", f'<tspan fill="{ACCENT}">~ $</tspan>')
        if typed:  # reveal letter by letter with a growing clip
            w = len(text) * 8.5 + 4
            defs += (f'<clipPath id="c{i}"><rect x="{tx + 20}" y="{y - 14}" height="20" width="0">'
                     f'<animate attributeName="width" dur="{T}s" repeatCount="indefinite" '
                     f'values="0;0;{w:.0f};{w:.0f};0" keyTimes="0;{k(t)};{k(t + .7)};.94;1"/></rect></clipPath>')
            body += f'<text x="{tx + 20}" y="{y}" clip-path="url(#c{i})" font-family="{MONO}" font-size="14" xml:space="preserve" fill="{color}">{txt}</text>'
        else:
            body += (f'<text x="{tx + 20}" y="{y}" font-family="{MONO}" font-size="14" xml:space="preserve" fill="{color}" opacity="0">{txt}'
                     f'<animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" calcMode="discrete" '
                     f'values="0;1;0" keyTimes="0;{k(t)};.94"/></text>')
    cy = ty + 62 + 5 * 22
    body += (f'<rect x="{tx + 58}" y="{cy - 13}" width="8" height="16" fill="{ACCENT}" opacity="0">'
             f'<animate attributeName="opacity" dur="{T}s" repeatCount="indefinite" calcMode="discrete" '
             f'values="0;1;0;1;0;1;0;1;0;1;0" keyTimes="0;{k(3.8)};{k(4.4)};{k(5)};{k(5.6)};{k(6.2)};{k(6.8)};{k(7.4)};{k(8)};{k(8.6)};.94"/></rect>')
    term = (f'<rect x="{tx}" y="{ty}" width="330" height="{H - 2 * ty}" rx="10" fill="#141210" stroke="{BORDER}"/>'
            f'<path d="M{tx} {ty + 30}h330" stroke="{BORDER}"/>'
            + "".join(f'<circle cx="{tx + 18 + j * 16}" cy="{ty + 15}" r="5" fill="{c}"/>'
                      for j, c in enumerate(("#57534e", "#57534e", ACCENT)))
            + f'<text x="{tx + 165}" y="{ty + 20}" text-anchor="middle" font-family="{MONO}" font-size="11" fill="#78716c">zsh</text>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{STYLE}'
            f'<title>JusDeTomat</title><defs>{defs}</defs>'
            f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="{BG}" stroke="{BORDER}"/>'
            f'<text x="48" y="84" font-family="{MONO}" font-size="14" letter-spacing="3" fill="{ACCENT}">STUDENT DEVELOPER · 42 LYON</text>'
            f'<text x="45" y="144" font-family="{SANS}" font-size="54" font-weight="700" fill="{TITLE}">JusDeTomat</text>'
            f'<text x="48" y="182" font-family="{MONO}" font-size="16" fill="{MUTED}">C · Python · LLMs</text>'
            f'{term}{body}</svg>')

def stack():
    """Row of language logos, each one lighting up in turn."""
    names = list(ICONS)
    W, H, T = 900, 120, len(names) * 1.2
    gap = (W - 80) / len(names)
    out = ""
    for i, name in enumerate(names):
        cx = 40 + gap * (i + .5)
        a, b = i / len(names), (i + 1) / len(names)
        anim = (f'<animate attributeName="fill" dur="{T:.1f}s" repeatCount="indefinite" calcMode="discrete" '
                f'values="{MUTED};{TITLE};{MUTED}" keyTimes="0;{a:.4f};{b:.4f}"/>')
        out += (f'<g transform="translate({cx - 16:.1f} 26) scale(1.3333)"><path d="{ICONS[name]}" fill="{MUTED}">{anim}</path></g>'
                f'<text x="{cx:.1f}" y="92" text-anchor="middle" font-family="{MONO}" font-size="12" fill="#78716c">{esc(name)}</text>'
                f'<rect x="{cx - 10:.1f}" y="102" width="20" height="3" rx="1.5" fill="{ACCENT}" opacity="0">'
                f'<animate attributeName="opacity" dur="{T:.1f}s" repeatCount="indefinite" calcMode="discrete" '
                f'values="0;1;0" keyTimes="0;{a:.4f};{b:.4f}"/></rect>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
            f'<title>C, Python, JavaScript, HTML, CSS, Git, Linux</title>'
            f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="{BG}" stroke="{BORDER}"/>{out}</svg>')

def chips_row(chips, x, y):
    out = ""
    for c in chips:
        w = len(c) * 7.4 + 20
        out += (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="24" rx="12" fill="{CHIP_BG}"/>'
                f'<text x="{x + w / 2:.0f}" y="{y + 16}" text-anchor="middle" font-family="{MONO}" font-size="12" fill="{CHIP_TX}">{esc(c)}</text>')
        x += w + 8
    return out

def featured():
    """Wide card for Sourcia: a question, an answer citing [1], and the cited passage lighting up."""
    W, H = 900, 270
    L, G = "#57534e", "#3a3532"
    pulse = '<animate attributeName="opacity" values="{a};1;1;{a}" keyTimes="0;.3;.7;1" dur="3.2s" repeatCount="indefinite"/>'
    art = (
        # chat panel
        f'<rect x="470" y="34" width="190" height="202" rx="10" fill="#231f1d" stroke="{G}"/>'
        f'<rect x="530" y="52" width="114" height="22" rx="11" fill="{G}"/>'
        f'<path d="M544 63h86" stroke="{L}" stroke-width="4" stroke-linecap="round"/>'
        f'<path d="M486 98h150M486 114h130M486 130h96" stroke="{L}" stroke-width="4" stroke-linecap="round"/>'
        f'<rect x="588" y="122" width="26" height="16" rx="8" fill="{ACCENT}" opacity=".35">{pulse.format(a=".35")}</rect>'
        f'<text x="601" y="134" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="700" fill="{TITLE}">1</text>'
        f'<path d="M486 158h140M486 174h112" stroke="{L}" stroke-width="4" stroke-linecap="round"/>'
        f'<rect x="486" y="204" width="158" height="18" rx="9" fill="{G}"/>'
        # link
        f'<path d="M614 130 C 660 130, 660 132, 690 132" fill="none" stroke="{ACCENT}" stroke-width="1.5" stroke-dasharray="3 4" opacity=".35">{pulse.format(a=".35")}</path>'
        # document panel
        f'<rect x="690" y="34" width="180" height="202" rx="10" fill="#231f1d" stroke="{G}"/>'
        f'<path d="M706 54h60" stroke="{TITLE}" stroke-width="5" stroke-linecap="round" opacity=".7"/>'
        f'<path d="M706 80h148M706 96h140M706 156h148M706 172h120M706 198h144M706 214h90" stroke="{L}" stroke-width="4" stroke-linecap="round"/>'
        f'<rect x="700" y="112" width="160" height="34" rx="4" fill="{ACCENT}" opacity=".12">{pulse.format(a=".12").replace(";1;1;", ";.35;.35;")}</rect>'
        f'<path d="M706 121h146M706 137h110" stroke="{ACCENT}" stroke-width="4" stroke-linecap="round" opacity=".5">{pulse.format(a=".5")}</path>'
    )
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{STYLE}'
            f'<title>Sourcia</title>'
            f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="18" fill="{BG}" stroke="{BORDER}"/>'
            f'<text x="44" y="64" font-family="{MONO}" font-size="13" letter-spacing="3" fill="{ACCENT}">FEATURED PROJECT</text>'
            f'<text x="42" y="118" font-family="{SANS}" font-size="44" font-weight="700" fill="{TITLE}">Sourcia</text>'
            f'<text x="44" y="152" font-family="{SANS}" font-size="16" fill="{MUTED}">Ask your company\'s documents.</text>'
            f'<text x="44" y="174" font-family="{SANS}" font-size="16" fill="{MUTED}">Answers always cite their sources. 100% local.</text>'
            f'{chips_row(["Python", "JavaScript", "RAG", "Ollama"], 44, 202)}{art}</svg>')

if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    (OUT / "banner.svg").write_text(banner())
    (OUT / "stack.svg").write_text(stack())
    (OUT / "sourcia.svg").write_text(featured())
    for slug, title, line, chips, glyph in PROJECTS:
        (OUT / f"{slug}.svg").write_text(card(title, line, chips, glyph))
    print("written:", sorted(p.name for p in OUT.glob("*.svg")))
