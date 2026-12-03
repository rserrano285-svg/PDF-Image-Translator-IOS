"""Genera los iconos iOS (RS PDF Image) en todas las resoluciones.

Uso: python tools/make_icons.py
Requiere Pillow. Fuentes: Segoe UI (Windows).
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
SS = 4  # supermuestreo para antialiasing
FONT = "C:/Windows/Fonts/segoeuib.ttf"

TOP = (9, 15, 26)
BOTTOM = (18, 35, 60)
BLUE = (96, 165, 250)
LIGHT = (219, 233, 255)
BORDER = (37, 74, 124)


def render(size):
    s = size * SS
    img = Image.new("RGB", (s, s))
    px = img.load()
    for y in range(s):
        t = y / (s - 1)
        color = tuple(round(TOP[i] + (BOTTOM[i] - TOP[i]) * t) for i in range(3))
        for x in range(s):
            px[x, y] = color

    mask = Image.new("L", (s, s), 0)
    ImageDraw.Draw(mask).rounded_rectangle(
        (0, 0, s - 1, s - 1), radius=int(s * 0.22), fill=255
    )
    canvas = Image.new("RGB", (s, s), (7, 11, 18))
    canvas.paste(img, (0, 0), mask)

    d = ImageDraw.Draw(canvas)
    pad = 2 * SS
    d.rounded_rectangle(
        (pad, pad, s - 1 - pad, s - 1 - pad),
        radius=int(s * 0.22) - pad,
        outline=BORDER,
        width=2 * SS,
    )

    f_rs = ImageFont.truetype(FONT, int(s * 0.30))
    f_sub = ImageFont.truetype(FONT, int(s * 0.095))

    d.text((s / 2, s * 0.40), "RS", font=f_rs, fill=BLUE, anchor="mm")
    d.line(
        (s * 0.35, s * 0.525, s * 0.65, s * 0.525),
        fill=BORDER,
        width=max(1, int(s * 0.006)),
    )
    d.text((s / 2, s * 0.64), "PDF IMAGE", font=f_sub, fill=LIGHT, anchor="mm")

    return canvas.resize((size, size), Image.Resampling.LANCZOS)


def main():
    targets = [
        ("apple-touch-icon.png", 180),
        ("icon-192.png", 192),
        ("icon-512.png", 512),
        ("V8/apple-touch-icon-v8.png", 180),
        ("V8/icon-192-v8.png", 192),
        ("V8/icon-512-v8.png", 512),
    ]
    for rel, size in targets:
        out = ROOT / rel
        render(size).save(out, optimize=True)
        print(f"{rel}: {size}x{size}")


if __name__ == "__main__":
    main()
