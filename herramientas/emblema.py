"""Emblema con iniciales para despachos sin logo (fondo oscuro, iniciales doradas, doble marco).
Uso: python3 herramientas/emblema.py <slug> <INICIALES>
"""
import sys, pathlib
from PIL import Image, ImageDraw, ImageFont
from fontTools.ttLib import TTFont

RAIZ = pathlib.Path(__file__).resolve().parent.parent
TTF = pathlib.Path("/tmp/pjs700.ttf")


def fuente():
    if not TTF.exists():
        from fontTools.varLib.instancer import instantiateVariableFont
        f = TTFont(RAIZ / "herramientas/fuentes/plus-jakarta-sans-latin-wght-normal.woff2")
        f.flavor = None
        instantiateVariableFont(f, {"wght": 700}, inplace=True)
        f.save(TTF)
    return str(TTF)


def emblema(slug, ini, fondo="#15120e"):
    W = 1000
    im = Image.new("RGB", (W, W), fondo)
    d = ImageDraw.Draw(im)
    oro, oro2 = (216, 184, 116), (176, 138, 69)
    d.ellipse((120, 120, W - 120, W - 120), outline=oro, width=10)
    d.ellipse((150, 150, W - 150, W - 150), outline=oro2, width=3)
    ini = ini[:3].upper()
    tam = 330 if len(ini) <= 2 else 250
    f = ImageFont.truetype(fuente(), tam)
    b = d.textbbox((0, 0), ini, font=f)
    d.text(((W - (b[2] - b[0])) / 2 - b[0], (W - (b[3] - b[1])) / 2 - b[1] - 10), ini, font=f, fill=oro)
    f2 = ImageFont.truetype(fuente(), 44)
    t = "DESPACHO JURÍDICO"
    b = d.textbbox((0, 0), t, font=f2)
    d.text(((W - (b[2] - b[0])) / 2, 690), t, font=f2, fill=oro2)
    carpeta = RAIZ / "public" / slug
    carpeta.mkdir(parents=True, exist_ok=True)
    im.save(carpeta / "logo.jpg", quality=90)


if __name__ == "__main__":
    emblema(sys.argv[1], sys.argv[2])
