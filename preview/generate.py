import base64, io
from PIL import Image

BG, CARD, LINE = "#0e0e0e", "#111111", "#262626"
WHITE, TXT, MUTED, DIM = "#f5f5f5", "#d4d4d4", "#8a8a8a", "#525252"
SANS = "'Helvetica Neue',Helvetica,Arial,sans-serif"
MONO = "'SFMono-Regular',Menlo,Consolas,monospace"

def icon_b64(size=320):
    im = Image.open("../meum.png").convert("RGBA").resize((size, size), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "PNG", optimize=True)
    return base64.b64encode(buf.getvalue()).decode()

def svg(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'{body}</svg>')

def label(x, y, t, fill=MUTED, size=11):
    return (f'<text x="{x}" y="{y}" fill="{fill}" font-family="{MONO}" font-size="{size}" '
            f'letter-spacing="1.6">{t.upper()}</text>')

def motif(x, y, s=10):
    # echoes the icon: one light, one dark block
    return (f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{MUTED}"/>'
            f'<rect x="{x+s+4}" y="{y}" width="{s*3}" height="{s}" fill="{DIM}"/>')

def card(w, h, title, body):
    return svg(w, h,
        f'<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="4" fill="{CARD}" stroke="{LINE}"/>'
        + label(28, 40, title) + motif(w-28-34, 31, 8)
        + f'<line x1="28" y1="56" x2="{w-28}" y2="56" stroke="{LINE}"/>' + body)

# ---------- banner
banner = svg(900, 240,
    f'<rect x=".5" y=".5" width="899" height="239" rx="4" fill="{BG}" stroke="{LINE}"/>'
    f'<image x="36" y="40" width="160" height="160" href="data:image/png;base64,{icon_b64()}"/>'
    f'<line x1="228" y1="52" x2="228" y2="188" stroke="{LINE}"/>'
    + label(256, 86, "Engenharia de Software · IDP")
    + f'<text x="254" y="138" fill="{WHITE}" font-family="{SANS}" font-size="42" font-weight="700" letter-spacing="-1">Miguel Chagas Maciel</text>'
    f'<text x="256" y="170" fill="{MUTED}" font-family="{SANS}" font-size="16">Backend, segurança e ferramentas para quem desenvolve.</text>'
    + motif(256, 190, 10))
open("banner.svg", "w").write(banner)

# ---------- sobre
rows = [("Formação", "Eng. de Software · 4º período · IDP"),
        ("Desde", "Fevereiro de 2025"),
        ("Monitoria", "Estrutura de Dados e TAA · IDP"),
        ("Foco", "Go, segurança e infraestrutura"),
        ("Ambiente", "Arch Linux, Docker e terminal")]
b = "".join(label(28, 94+i*34, k, MUTED, 10) +
            f'<text x="130" y="{94+i*34}" fill="{TXT}" font-family="{SANS}" font-size="14">{v}</text>'
            for i, (k, v) in enumerate(rows))
open("sobre.svg", "w").write(card(440, 260, "Sobre", b))

# ---------- agora
now = [("Omni", "Go", "Monitoramento e segurança"),
       ("WebFVM", "Go", "Linux desktop no navegador"),
       ("BenTester", "Python", "Pentester com IA, em equipe")]
b = ""
for i, (n, l, d) in enumerate(now):
    y = 94 + i*44
    b += (f'<rect x="28" y="{y-10}" width="6" height="6" fill="{WHITE if i==0 else MUTED if i==1 else DIM}"/>'
          f'<text x="46" y="{y}" fill="{WHITE}" font-family="{SANS}" font-size="15" font-weight="600">{n}</text>'
          f'<text x="46" y="{y+18}" fill="{MUTED}" font-family="{SANS}" font-size="13">{d}</text>'
          + label(412, y, l, DIM, 10).replace('<text', '<text text-anchor="end"'))
b += label(28, 238, "Atualizado automaticamente · 28/11/2026", DIM, 9)
open("agora.svg", "w").write(card(440, 260, "Agora", b))

# ---------- stack
groups = [("Linguagens", ["Go", "Python", "C", "C++", "JavaScript", "TypeScript", "Java"]),
          ("Back-end", ["Node.js", "Express", "FastAPI", "Docker"]),
          ("Front-end", ["React", "HTML", "CSS"]),
          ("Dados", ["MySQL", "Supabase", "Prisma", "Sequelize"]),
          ("Ferramentas", ["Git", "GitHub", "Linux", "Notion", "npm"])]
y, out = 94, ""
for g, items in groups:
    out += label(28, y+4, g, MUTED, 10)
    x = 170
    for it in items:
        w = int(len(it)*7.6 + 28)
        out += (f'<rect x="{x}" y="{y-13}" width="{w}" height="26" rx="2" fill="#161616" stroke="{LINE}"/>'
                f'<text x="{x+w/2}" y="{y+4}" text-anchor="middle" fill="{TXT}" font-family="{SANS}" font-size="13">{it}</text>')
        x += w + 8
    y += 42
open("stack.svg", "w").write(card(900, y-8, "Stack", out))
