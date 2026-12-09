#!/usr/bin/env python3
"""Genera el icono de la app: un botón de emergencia rojo con un candado."""
from PIL import Image, ImageDraw, ImageFilter
import os

SS = 3
BASE = 512
S = BASE * SS
CX = CY = S / 2
R = 0.455 * S

def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))

img = Image.new("RGBA", (S, S), (0, 0, 0, 0))

# sombra exterior suave
shadow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
ds = ImageDraw.Draw(shadow)
ds.ellipse([CX - R * 1.01, CY - R * 0.98 + 0.04 * S, CX + R * 1.01, CY + R * 1.05],
           fill=(0, 0, 0, 150))
shadow = shadow.filter(ImageFilter.GaussianBlur(0.035 * S))
img.alpha_composite(shadow)

d = ImageDraw.Draw(img)

def circle(r, fill, outline=None, width=0):
    d.ellipse([CX - r, CY - r, CX + r, CY + r], fill=fill, outline=outline, width=width)

# aro metálico
circle(R, (28, 28, 30, 255))
circle(R * 0.985, (54, 56, 60, 255))
circle(R * 0.965, (24, 24, 26, 255))
circle(R * 0.94, (70, 72, 77, 255))

# cúpula roja con degradado radial (highlight arriba-izquierda)
dome = Image.new("RGBA", (S, S), (0, 0, 0, 0))
dp = dome.load()
r_dome = R * 0.925
hx, hy = CX - r_dome * 0.35, CY - r_dome * 0.38
for y in range(S):
    for x in range(S):
        dx, dy = x - CX, y - CY
        dist = (dx * dx + dy * dy) ** 0.5
        if dist > r_dome:
            continue
        hd = ((x - hx) ** 2 + (y - hy) ** 2) ** 0.5
        t = min(1.0, hd / (r_dome * 1.75)) ** 1.25
        col = lerp((255, 92, 84), (109, 4, 4), t)
        dp[x, y] = (col[0], col[1], col[2], 255)
# borde interior oscuro de la cúpula
dd = ImageDraw.Draw(dome)
dd.ellipse([CX - r_dome, CY - r_dome, CX + r_dome, CY + r_dome],
           outline=(60, 0, 0, 255), width=int(0.012 * S))
img.alpha_composite(dome)

# brillo superior
gloss = Image.new("RGBA", (S, S), (0, 0, 0, 0))
dg = ImageDraw.Draw(gloss)
dg.ellipse([CX - r_dome * 0.72, CY - r_dome * 0.86,
            CX + r_dome * 0.55, CY - r_dome * 0.18], fill=(255, 255, 255, 58))
gloss = gloss.filter(ImageFilter.GaussianBlur(0.03 * S))
gloss.putalpha(gloss.getchannel("A").point(lambda a: min(a, 90)))
img.alpha_composite(gloss)

# candado blanco
white = (255, 255, 255, 255)
bw, bh = 0.30 * S, 0.225 * S          # cuerpo
bcx, bcy = CX, CY + 0.075 * S
d.rounded_rectangle([bcx - bw / 2, bcy - bh / 2, bcx + bw / 2, bcy + bh / 2],
                    radius=0.045 * S, fill=white)

# arco (grillete)
aw = 0.205 * S
ah = 0.23 * S
top = bcy - bh / 2 - ah * 0.52
box = [CX - aw / 2, top, CX + aw / 2, top + ah]
d.arc(box, start=180, end=360, fill=white, width=int(0.052 * S))
# patas del grillete
d.rectangle([CX - aw / 2, top + ah / 2 - 0.01 * S, CX - aw / 2 + 0.052 * S, bcy - bh / 2 + 0.01 * S], fill=white)
d.rectangle([CX + aw / 2 - 0.052 * S, top + ah / 2 - 0.01 * S, CX + aw / 2, bcy - bh / 2 + 0.01 * S], fill=white)

# ojo de la cerradura
kr = 0.028 * S
d.ellipse([bcx - kr, bcy - kr - 0.012 * S, bcx + kr, bcy + kr - 0.012 * S], fill=(150, 0, 0, 255))
d.polygon([(bcx - kr * 0.55, bcy + 0.005 * S),
           (bcx + kr * 0.55, bcy + 0.005 * S),
           (bcx + kr * 0.35, bcy + 0.055 * S),
           (bcx - kr * 0.35, bcy + 0.055 * S)], fill=(150, 0, 0, 255))

master = img.resize((BASE, BASE), Image.LANCZOS)

out = {
    "mdpi": 48, "hdpi": 72, "xhdpi": 96, "xxhdpi": 144, "xxxhdpi": 192,
}
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "res")
for dpi, px in out.items():
    dirp = os.path.join(root, "mipmap-" + dpi)
    os.makedirs(dirp, exist_ok=True)
    icon = master.resize((px, px), Image.LANCZOS)
    icon.save(os.path.join(dirp, "ic_launcher.png"))
    icon.save(os.path.join(dirp, "ic_launcher_round.png"))
    print("mipmap-%-7s %3dpx" % (dpi, px))

master.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), "icon-preview.png"))
print("preview -> icon-preview.png")
