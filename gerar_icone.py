# -*- coding: utf-8 -*-
"""Gera o icone do programa Lista de Desejos & Controle de Despesas.
Saida: icon-app.png (1024), icon-app.ico (multi-tamanho) e favicon embutido no HTML.
"""
import base64, io, os, re
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
HTML = os.path.join(HERE, "lista-de-desejos-e-despesas.html")
W = 2048  # render (supersample 2x)

def lerp(a, b, t):
    return tuple(int(round(a[i] + (b[i] - a[i]) * t)) for i in range(3))

# ---------------------------------------------------------------- fundo
bg = Image.new("RGB", (W, W))
d = ImageDraw.Draw(bg)
top, bot = (0x1A, 0x28, 0x50), (0x3B, 0x86, 0xFF)
for y in range(W):
    d.line([(0, y), (W, y)], fill=lerp(top, bot, (y / (W - 1)) ** 0.85))

def radial(cx, cy, r0, color, alpha, gamma=1.6, blur=80, steps=80):
    m = Image.new("L", (W, W), 0)
    md = ImageDraw.Draw(m)
    for i in range(steps, 0, -1):
        t = i / steps
        r = r0 * t
        md.ellipse([cx - r, cy - r, cx + r, cy + r], fill=int(alpha * (1 - t) ** gamma))
    m = m.filter(ImageFilter.GaussianBlur(blur))
    return Image.composite(Image.new("RGB", (W, W), color), bg_holder[0], m)

bg_holder = [bg]
bg = radial(int(W * .27), int(W * .20), int(W * .62), (255, 255, 255), 52, 2.0, 80)
bg_holder[0] = bg
bg = radial(int(W * .88), int(W * .93), int(W * .72), (0x0D, 0x17, 0x31), 80, 1.5, 90)
bg_holder[0] = bg

icon = Image.new("RGBA", (W, W), (0, 0, 0, 0))
icon.paste(bg, (0, 0))

# ---------------------------------------------------------------- cartao
PAD = 340
cw, ch = int(W * .56), int(W * .60)
card = Image.new("RGBA", (cw + 2 * PAD, ch + 2 * PAD), (0, 0, 0, 0))
box = [PAD, PAD, PAD + cw, PAD + ch]
rad = int(cw * .11)

sh = Image.new("RGBA", card.size, (0, 0, 0, 0))
ImageDraw.Draw(sh).rounded_rectangle(
    [box[0] + 8, box[1] + 46, box[2] + 8, box[3] + 46], radius=rad, fill=(5, 12, 30, 160))
sh = sh.filter(ImageFilter.GaussianBlur(48))
card = Image.alpha_composite(card, sh)

cd = ImageDraw.Draw(card)
cd.rounded_rectangle(box, radius=rad, fill=(255, 255, 255, 255))

blue = (0x2F, 0x6D, 0xF6, 255)
rr = int(cw * .085)
bar_x0 = PAD + int(cw * .34)
bar_x1 = PAD + int(cw * .87)
fractions = [1.0, .86, .70]

for i, frac in enumerate(fractions):
    cy = PAD + int(ch * (.27 + .235 * i))
    cx = PAD + int(cw * .195)
    checked = i < 2
    if checked:
        cd.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=blue)
        s = rr * .46
        pts = [(cx - s * .95, cy + s * .05), (cx - s * .22, cy + s * .78),
               (cx + s * 1.02, cy - s * .66)]
        cd.line(pts, fill=(255, 255, 255, 255), width=int(rr * .30), joint="curve")
        for p in (pts[0], pts[2]):
            w = int(rr * .30)
            cd.ellipse([p[0] - w / 2, p[1] - w / 2, p[0] + w / 2, p[1] + w / 2],
                       fill=(255, 255, 255, 255))
    else:
        w = int(rr * .30)
        cd.ellipse([cx - rr, cy - rr, cx + rr, cy + rr],
                   outline=(0xC5, 0xD4, 0xEA, 255), width=w)
    bx1 = bar_x0 + int((bar_x1 - bar_x0) * frac)
    bh = int(rr * .92)
    fill = (0xDF, 0xE7, 0xF5, 255) if checked else (0xEB, 0xF1, 0xFA, 255)
    cd.rounded_rectangle([bar_x0, cy - bh // 2, bx1, cy + bh // 2],
                         radius=bh // 2, fill=fill)

card = card.rotate(-5, resample=Image.BICUBIC, expand=False)
icon.alpha_composite(card, (int(W * .47) - card.width // 2,
                            int(W * .455) - card.height // 2))

# ---------------------------------------------------------------- moeda
Rc = int(W * .158)
pad = 90
size = 2 * Rc + 2 * pad
coin = Image.new("RGBA", (size, size), (0, 0, 0, 0))
cc = size // 2

# sombra
sh = Image.new("RGBA", (size, size), (0, 0, 0, 0))
ImageDraw.Draw(sh).ellipse([cc - Rc + 8, cc - Rc + 34, cc + Rc + 8, cc + Rc + 34],
                           fill=(5, 12, 30, 170))
sh = sh.filter(ImageFilter.GaussianBlur(34))
coin = Image.alpha_composite(coin, sh)

# disco com gradiente dourado
grad = Image.new("RGBA", (size, size), (0, 0, 0, 0))
gd = ImageDraw.Draw(grad)
g_top, g_bot = (0xFF, 0xDF, 0x8A), (0xE0, 0x9C, 0x14)
for y in range(size):
    gd.line([(0, y), (size, y)], fill=lerp(g_top, g_bot, (y / (size - 1)) ** 0.9) + (255,))
disc = Image.new("L", (size, size), 0)
ImageDraw.Draw(disc).ellipse([cc - Rc, cc - Rc, cc + Rc, cc + Rc], fill=255)
coin.paste(grad, (0, 0), disc)

cd = ImageDraw.Draw(coin)
# aro
cd.ellipse([cc - Rc, cc - Rc, cc + Rc, cc + Rc],
           outline=(0xB8, 0x7D, 0x0B, 255), width=int(Rc * .075))
cd.ellipse([cc - Rc * .84, cc - Rc * .84, cc + Rc * .84, cc + Rc * .84],
           outline=(255, 255, 255, 120), width=int(Rc * .045))
# brilho
hl = Image.new("RGBA", (size, size), (0, 0, 0, 0))
ImageDraw.Draw(hl).ellipse([cc - Rc * .78, cc - Rc * .80, cc + Rc * .10, cc - Rc * .05],
                           fill=(255, 255, 255, 90))
hl = hl.filter(ImageFilter.GaussianBlur(26))
coin = Image.alpha_composite(coin, hl)
cd = ImageDraw.Draw(coin)

# "R$"
font = None
for name in ("segoeuib.ttf", "arialbd.ttf", "verdanab.ttf"):
    p = os.path.join(r"C:\Windows\Fonts", name)
    if os.path.exists(p):
        try:
            font = ImageFont.truetype(p, int(Rc * .95))
            break
        except Exception:
            pass
label = "R$"
if font:
    bb = cd.textbbox((0, 0), label, font=font)
    tw, th = bb[2] - bb[0], bb[3] - bb[1]
    tx, ty = cc - tw / 2 - bb[0], cc - th / 2 - bb[1]
    cd.text((tx + Rc * .022, ty + Rc * .028), label, font=font, fill=(0xA9, 0x6F, 0x06, 140))
    cd.text((tx, ty), label, font=font, fill=(255, 255, 255, 255))

icon.alpha_composite(coin, (int(W * .745) - size // 2, int(W * .775) - size // 2))

# ---------------------------------------------------------------- acabamento
# borda interna suave
bd = ImageDraw.Draw(icon)
bd.rounded_rectangle([6, 6, W - 7, W - 7], radius=int(W * .226),
                     outline=(255, 255, 255, 26), width=int(W * .0075))

# recorta com a mascara arredondada (cantos transparentes)
mask = Image.new("L", (W, W), 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, W - 1, W - 1],
                                       radius=int(W * .226), fill=255)
icon.putalpha(mask)

big = icon.resize((1024, 1024), Image.LANCZOS)
png_path = os.path.join(HERE, "icon-app.png")
big.save(png_path, "PNG", optimize=True)

ico_path = os.path.join(HERE, "icon-app.ico")
big.save(ico_path, "ICO",
         sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])

# favicon embutido no HTML (evita arquivo extra e funciona em file://)
fav = big.resize((192, 192), Image.LANCZOS)
buf = io.BytesIO()
fav.save(buf, "PNG", optimize=True)
b64 = base64.b64encode(buf.getvalue()).decode("ascii")

tags = ('<link rel="icon" type="image/png" sizes="192x192" href="data:image/png;base64,%s">\n'
        '<link rel="apple-touch-icon" href="data:image/png;base64,%s">\n'
        '<meta name="theme-color" content="#2f6df6">' % (b64, b64))

with open(HTML, "r", encoding="utf-8") as f:
    html = f.read()

if "__ICONE_ICONES__" in html:
    html = html.replace("__ICONE_ICONES__", tags)
else:
    # re-injecao idempotente
    html = re.sub(r'<link rel="icon"[^>]*>\s*(?:<link rel="apple-touch-icon"[^>]*>\s*)?'
                  r'(?:<meta name="theme-color"[^>]*>\s*)?',
                  tags + "\n", html, count=1)
    if tags.split("\n")[0] not in html:
        html = html.replace("</title>", "</title>\n" + tags, 1)

with open(HTML, "w", encoding="utf-8") as f:
    f.write(html)

print("PNG :", png_path, os.path.getsize(png_path), "bytes")
print("ICO :", ico_path, os.path.getsize(ico_path), "bytes")
print("favicon base64:", len(b64), "chars")
print("HTML atualizado:", HTML)
