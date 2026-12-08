# -*- coding: utf-8 -*-
"""Icone estilo 'gato da sorte' (maneki-neko) com moeda R$.
Desenhado do zero com PIL. Coordenadas em espaco 1024, render em 2048 (2x).
"""
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
S = 2                      # supersampling
U = 1024                   # unidade de projeto
W = U * S

BG    = (0xF7, 0xC7, 0x3C)
INK   = (0x16, 0x16, 0x16)
WHITE = (0xFF, 0xFF, 0xFF)
RED   = (0xE2, 0x38, 0x2C)
GOLD  = (0xF3, 0xB3, 0x2B)
GOLD_D= (0xD8, 0x93, 0x12)

OUT = 16        # meia-largura do contorno (espaco 1024)

def X(v):  return int(round(v * S))
def BX(b): return [X(b[0]), X(b[1]), X(b[2]), X(b[3])]
def PS(p): return [(X(a), X(b)) for a, b in p]
def L(v):  return max(1, int(round(v * S)))

def rr(d, b, r, fill=None, outline=None, width=1):
    d.rounded_rectangle(BX(b), radius=X(r), fill=fill, outline=outline, width=L(width))

def ellipse(d, b, fill=None, outline=None, width=1):
    d.ellipse(BX(b), fill=fill, outline=outline, width=L(width))

def poly(d, pts, fill=None, width=0):
    p = PS(pts)
    if width:
        d.line(p + [p[0]], fill=fill, width=L(width), joint="curve")
        r = L(width) / 2
        for x, y in p:
            d.ellipse([x - r, y - r, x + r, y + r], fill=fill)
    if fill is not None:
        d.polygon(p, fill=fill)

# ------------------------------------------------------------------ pecas
HEAD   = ("rr", (185, 250, 839, 700), 175)
BODY   = ("rr", (248, 600, 776, 958), 165)
EAR_L  = ("poly", [(212, 380), (262, 150), (450, 300)])
EAR_R  = ("poly", [(812, 380), (762, 150), (574, 300)])
BASE   = [BODY, EAR_L, EAR_R, HEAD]

PAW_L  = ("rr", (150, 566, 372, 838), 106)
PAW_R  = ("rr", (652, 566, 874, 838), 106)
PAWS   = [PAW_L, PAW_R]

BALL_C, BALL_R = (512, 158), 100

def paint(d, parts, color, infl=0):
    """Pinta as pecas. infl>0 expande (para gerar o contorno)."""
    for kind, *a in parts:
        if kind == "rr":
            b, r = a
            if infl:
                b = (b[0] - infl, b[1] - infl, b[2] + infl, b[3] + infl)
                r = r + infl
            rr(d, b, r, fill=color)
        elif kind == "poly":
            pts = a[0]
            if infl:
                poly(d, pts, fill=color, width=infl * 2)
            else:
                poly(d, pts, fill=color)

# ------------------------------------------------------------------ canvas
img = Image.new("RGBA", (W, W), BG + (255,))
d = ImageDraw.Draw(img)

# silhueta base: contorno + preenchimento branco
paint(d, BASE, INK + (255,), OUT)
paint(d, BASE, WHITE)

# moeda por cima
ellipse(d, [BALL_C[0] - BALL_R - OUT, BALL_C[1] - BALL_R - OUT,
            BALL_C[0] + BALL_R + OUT, BALL_C[1] + BALL_R + OUT], fill=INK)
ellipse(d, [BALL_C[0] - BALL_R, BALL_C[1] - BALL_R,
            BALL_C[0] + BALL_R, BALL_C[1] + BALL_R], fill=WHITE)

# ------------------------------------------------------------------ detalhes
# interior das orelhas
poly(d, [(239, 351), (276, 188), (410, 306)], fill=RED)
poly(d, [(785, 351), (748, 188), (614, 306)], fill=RED)

# olhos fechados (arco sorridente)
def eye(cx, cy, rx, ry):
    b = [cx - rx, cy - ry, cx + rx, cy + ry]
    d.arc(BX(b), 186, 354, fill=INK, width=L(24))
    for ang in (186, 354):
        import math
        px = cx + rx * math.cos(math.radians(ang))
        py = cy + ry * math.sin(math.radians(ang))
        r = L(12)
        d.ellipse([X(px) - r, X(py) - r, X(px) + r, X(py) + r], fill=INK)

eye(410, 452, 70, 58)
eye(614, 452, 70, 58)

# nariz
poly(d, [(487, 508), (537, 508), (512, 536)], fill=RED, width=6)

# boca (w)
d.arc(BX([452, 528, 516, 584]), 0, 180, fill=RED, width=L(14))
d.arc(BX([508, 528, 572, 584]), 0, 180, fill=RED, width=L(14))

# bigodes
whiskers = [
    [(228, 478), (278, 464), (325, 456)],
    [(222, 512), (274, 514), (325, 518)],
    [(230, 546), (280, 560), (325, 572)],
]
for w in whiskers:
    d.line(PS(w), fill=RED, width=L(9), joint="curve")
    d.line(PS([(1024 - a, b) for a, b in w]), fill=RED, width=L(9), joint="curve")

# coleira (atrás das patas)
rr(d, (300, 698, 724, 776), 39, fill=INK)
rr(d, (307, 705, 717, 769), 33, fill=RED)

# sino
ellipse(d, (458, 728, 566, 836), fill=INK)
ellipse(d, (466, 736, 558, 828), fill=GOLD)
d.line(BX([474, 780, 550, 780])[:2] + [X(550), X(780)], fill=INK, width=L(7))
ellipse(d, (494, 786, 530, 822), fill=INK)
ellipse(d, (500, 792, 524, 816), fill=GOLD_D)

# patas por cima (contorno proprio, como na referencia)
paint(d, PAWS, INK + (255,), OUT)
paint(d, PAWS, WHITE)

# dedos das patas
for base_x, sinal in ((261, 1), (763, -1)):
    for dx in (-48, 0, 48):
        x0 = base_x + dx
        d.line(PS([(x0, 626), (x0 + 4 * sinal, 668), (x0 + 2 * sinal, 712)]),
               fill=RED, width=L(11), joint="curve")

# cifrao na moeda
def centered_text(cx, cy, text, size, fill, outline=None, ow=0):
    path = None
    for name in ("segoeuib.ttf", "arialbd.ttf", "verdanab.ttf"):
        p = os.path.join(r"C:\Windows\Fonts", name)
        if os.path.exists(p):
            path = p
            break
    f = ImageFont.truetype(path, X(size)) if path else ImageFont.load_default()
    bb = d.textbbox((0, 0), text, font=f)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    x, y = X(cx) - tw / 2 - bb[0], X(cy) - th / 2 - bb[1]
    if outline:
        for ox, oy in ((-ow, 0), (ow, 0), (0, -ow), (0, ow), (-ow, -ow), (ow, ow), (-ow, ow), (ow, -ow)):
            d.text((x + ox, y + oy), text, font=f, fill=outline)
    d.text((x, y), text, font=f, fill=fill)

centered_text(BALL_C[0], BALL_C[1] + 4, "$", 124, INK)

# ------------------------------------------------------------------ acabamento
mask = Image.new("L", (W, W), 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, W - 1, W - 1], radius=X(226), fill=255)
img.putalpha(mask)

big = img.resize((1024, 1024), Image.LANCZOS)
out = os.path.join(HERE, "icon-app.png")
big.save(out, "PNG", optimize=True)
big.save(os.path.join(HERE, "icon-app.ico"), "ICO",
         sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
print("ok:", out, os.path.getsize(out), "bytes")
