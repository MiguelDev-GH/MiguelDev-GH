"""Generates the floating profile SVGs. No background, no card, no border.
A halo in GitHub's dark background color (#0d1117) keeps text readable on the
light theme and disappears on the dark theme."""
import os
import base64, io, re
from PIL import Image

HALO = "#0d1117"
WHITE, TXT, MUTED, DIM = "#f5f5f5", "#d4d4d4", "#a3a3a3", "#737373"
SANS = "'Helvetica Neue',Helvetica,Arial,sans-serif"
MONO = "'SFMono-Regular',Menlo,Consolas,monospace"
ICONS = os.environ.get("ICONS", "node_modules/simple-icons/icons/").rstrip("/") + "/"

def icon_path(name):
    return re.search(r' d="([^"]+)"', open(ICONS + name + ".svg").read()).group(1)

def icon_b64(size=320):
    im = Image.open("../meum.png").convert("RGBA").resize((size, size), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode()

def svg(w, h, body, lines=''):
    flt = (f'<filter id="halo" filterUnits="userSpaceOnUse" x="0" y="0" width="{w}" height="{h}">'
           '<feMorphology in="SourceAlpha" operator="dilate" radius="1.1" result="d"/>'
           '<feGaussianBlur in="d" stdDeviation="0.8" result="b"/>'
           f'<feFlood flood-color="{HALO}"/><feComposite in2="b" operator="in" result="s"/>'
           '<feMerge><feMergeNode in="s"/><feMergeNode in="s"/><feMergeNode in="s"/>'
           '<feMergeNode in="SourceGraphic"/></feMerge></filter>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<defs>{flt}</defs>{lines}<g filter="url(#halo)">{body}</g></svg>')

def label(x, y, t, fill=MUTED, size=11):
    return (f'<text x="{x}" y="{y}" fill="{fill}" font-family="{MONO}" font-size="{size}" '
            f'letter-spacing="1.6">{t.upper()}</text>')

def motif(x, y, s=10):
    return (f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{MUTED}"/>'
            f'<rect x="{x+s+4}" y="{y}" width="{s*3}" height="{s}" fill="{DIM}"/>')

def section(w, h, title, body):
    return svg(w, h, label(0, 14, title, WHITE, 11) + motif(w-34, 5, 8) + body,
               f'<line x1="0" y1="28" x2="{w}" y2="28" stroke="{DIM}" stroke-opacity=".6"/>')

def ico(name, x, y, s=18):
    return f'<g transform="translate({x},{y}) scale({s/24})"><path d="{icon_path(name)}" fill="{TXT}"/></g>'

# ---------- banner
open("banner.svg", "w").write(svg(900, 220,
    f'<image x="16" y="22" width="176" height="176" href="data:image/png;base64,{icon_b64()}"/>'
    + label(248, 78, "Full-stack developer")
    + f'<text x="246" y="128" fill="{WHITE}" font-family="{SANS}" font-size="42" font-weight="700" letter-spacing="-1">Miguel Chagas Maciel</text>'
    f'<text x="248" y="160" fill="{MUTED}" font-family="{SANS}" font-size="16">Leading tech projects, automating delivery, building agent workflows.</text>'
    + motif(248, 182, 10),
    f'<line x1="220" y1="44" x2="220" y2="176" stroke="{DIM}" stroke-opacity=".6"/>'))

# ---------- about
rows = [("Education", "Software Engineering · IDP"),
        ("TA", "Data Structures and TAA"),
        ("Focus", "Project management, CI/CD, AI agents")]
b = "".join(label(0, 62+i*34, k, MUTED, 10) +
            f'<text x="104" y="{62+i*34}" fill="{TXT}" font-family="{SANS}" font-size="14">{v}</text>'
            for i, (k, v) in enumerate(rows))
y = 62 + len(rows)*34
b += label(0, y, "Setup", MUTED, 10)
b += ico("archlinux", 104, y-14) + f'<text x="130" y="{y}" fill="{TXT}" font-family="{SANS}" font-size="14">Arch Linux</text>'
b += ico("ubuntu", 226, y-14) + f'<text x="252" y="{y}" fill="{TXT}" font-family="{SANS}" font-size="14">Ubuntu</text>'
open("about.svg", "w").write(section(420, 220, "About", b))

# ---------- cool projects (header + one linked SVG per project)
projects = [("Omni", "Go", "Monitoring and security"),
            ("BenTester", "Python", "AI-powered pentester, team project")]
open("cool.svg", "w").write(svg(420, 40, label(0, 14, "Cool Projects", WHITE, 11) + motif(386, 5, 8),
     '<line x1="0" y1="28" x2="420" y2="28" stroke="%s" stroke-opacity=".6"/>' % DIM))
for i, (n, l, d) in enumerate(projects):
    y = 20
    body = (f'<rect x="0" y="{y-10}" width="6" height="6" fill="{WHITE if i==0 else MUTED}"/>'
            f'<text x="18" y="{y}" fill="{WHITE}" font-family="{SANS}" font-size="15" font-weight="600">{n} ↗</text>'
            f'<text x="18" y="{y+18}" fill="{MUTED}" font-family="{SANS}" font-size="13">{d}</text>'
            + label(420, y, l, DIM, 10).replace('<text', '<text text-anchor="end"'))
    open(f"project-{n.lower()}.svg", "w").write(svg(420, 48, body))

# ---------- stack
groups = [("Languages", ["Go", "Python", "C", "C++", "JavaScript", "TypeScript", "Java"]),
          ("Back-end", ["Node.js", "Express", "FastAPI", "Docker"]),
          ("Front-end", ["React", "HTML", "CSS"]),
          ("Data", ["MySQL", "Supabase", "Prisma", "Sequelize"]),
          ("Tools", ["Git", "GitHub", "Linux", "Notion", "npm"])]
y, out = 62, ""
for g, items in groups:
    out += label(0, y, g, MUTED, 10)
    spans = f'<tspan>{items[0]}</tspan>' + "".join(
        f'<tspan dx="11" fill="{DIM}">·</tspan><tspan dx="11">{it}</tspan>' for it in items[1:])
    out += f'<text x="140" y="{y}" fill="{TXT}" font-family="{SANS}" font-size="14">{spans}</text>'
    y += 34
open("stack.svg", "w").write(section(900, y-6, "Stack", out))
