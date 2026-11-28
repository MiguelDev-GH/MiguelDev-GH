"""Gera os SVGs 'flutuantes' do perfil. Sem fundo, sem card, sem borda.
Um halo na cor do fundo do GitHub escuro (#0d1117) garante leitura no tema claro
e some no tema escuro."""
import base64, io, re
from PIL import Image

HALO = "#0d1117"
WHITE, TXT, MUTED, DIM = "#f5f5f5", "#d4d4d4", "#a3a3a3", "#737373"
SANS = "'Helvetica Neue',Helvetica,Arial,sans-serif"
MONO = "'SFMono-Regular',Menlo,Consolas,monospace"
ICONS = "/tmp/claude-0/-home-user/37a68e43-fca8-5d0e-a3e7-cf44e48012f5/scratchpad/icons/node_modules/simple-icons/icons/"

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
    + label(248, 78, "Engenharia de Software · IDP")
    + f'<text x="246" y="128" fill="{WHITE}" font-family="{SANS}" font-size="42" font-weight="700" letter-spacing="-1">Miguel Chagas Maciel</text>'
    f'<text x="248" y="160" fill="{MUTED}" font-family="{SANS}" font-size="16">Backend, segurança e ferramentas para quem desenvolve.</text>'
    + motif(248, 182, 10),
    f'<line x1="220" y1="44" x2="220" y2="176" stroke="{DIM}" stroke-opacity=".6"/>'))

# ---------- sobre
rows = [("Formação", "Eng. de Software · 4º período · IDP"),
        ("Desde", "Fevereiro de 2025"),
        ("Monitoria", "Estrutura de Dados e TAA · IDP"),
        ("Foco", "Go, segurança e infraestrutura")]
b = "".join(label(0, 62+i*34, k, MUTED, 10) +
            f'<text x="104" y="{62+i*34}" fill="{TXT}" font-family="{SANS}" font-size="14">{v}</text>'
            for i, (k, v) in enumerate(rows))
y = 62 + len(rows)*34
b += label(0, y, "Ambiente", MUTED, 10)
b += ico("archlinux", 104, y-14) + f'<text x="130" y="{y}" fill="{TXT}" font-family="{SANS}" font-size="14">Arch Linux</text>'
b += ico("ubuntu", 226, y-14) + f'<text x="252" y="{y}" fill="{TXT}" font-family="{SANS}" font-size="14">Ubuntu</text>'
open("sobre.svg", "w").write(section(420, 220, "Sobre", b))

# ---------- agora
now = [("Omni", "Go", "Monitoramento e segurança"),
       ("WebFVM", "Go", "Linux desktop no navegador"),
       ("BenTester", "Python", "Pentester com IA, em equipe")]
b = ""
for i, (n, l, d) in enumerate(now):
    y = 62 + i*44
    b += (f'<rect x="0" y="{y-10}" width="6" height="6" fill="{WHITE if i==0 else MUTED if i==1 else DIM}"/>'
          f'<text x="18" y="{y}" fill="{WHITE}" font-family="{SANS}" font-size="15" font-weight="600">{n}</text>'
          f'<text x="18" y="{y+18}" fill="{MUTED}" font-family="{SANS}" font-size="13">{d}</text>'
          + label(420, y, l, DIM, 10).replace('<text', '<text text-anchor="end"'))
b += label(0, 210, "Atualizado automaticamente · 28/11/2026", DIM, 9)
open("agora.svg", "w").write(section(420, 220, "Agora", b))

# ---------- stack
groups = [("Linguagens", ["Go", "Python", "C", "C++", "JavaScript", "TypeScript", "Java"]),
          ("Back-end", ["Node.js", "Express", "FastAPI", "Docker"]),
          ("Front-end", ["React", "HTML", "CSS"]),
          ("Dados", ["MySQL", "Supabase", "Prisma", "Sequelize"]),
          ("Ferramentas", ["Git", "GitHub", "Linux", "Notion", "npm"])]
y, out = 62, ""
for g, items in groups:
    out += label(0, y, g, MUTED, 10)
    spans = f'<tspan>{items[0]}</tspan>' + "".join(
        f'<tspan dx="11" fill="{DIM}">·</tspan><tspan dx="11">{it}</tspan>' for it in items[1:])
    out += f'<text x="140" y="{y}" fill="{TXT}" font-family="{SANS}" font-size="14">{spans}</text>'
    y += 34
open("stack.svg", "w").write(section(900, y-6, "Stack", out))
