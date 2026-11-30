"""Pone el logo real a un perfil: recorta cuadrado 1000px, toma el color del borde como fondo y regenera.
Uso: python3 herramientas/cambiar_logo.py <slug> <imagen>
"""
import json, sys, pathlib, subprocess
from PIL import Image

RAIZ = pathlib.Path(__file__).resolve().parent.parent
slug, ruta = sys.argv[1], sys.argv[2]
im = Image.open(ruta).convert("RGB")
w, h = im.size; s = min(w, h)
im = im.crop(((w - s) // 2, (h - s) // 2, (w - s) // 2 + s, (h - s) // 2 + s)).resize((1000, 1000), Image.LANCZOS)
col = "#%02x%02x%02x" % im.getpixel((10, 10))
im.save(RAIZ / "public" / slug / "logo.jpg", quality=92)
for f, k, ind in (("prospectos/abogados.json", "fondo_logo", 2), ("prospectos/guia.json", "fondo", 1)):
    D = json.load(open(RAIZ / f, encoding="utf-8"))
    for x in D:
        if x["slug"] == slug:
            x[k] = col
    json.dump(D, open(RAIZ / f, "w", encoding="utf-8"), ensure_ascii=False, indent=ind)
for c in (["generar.py"], ["compartir.py", slug], ["guia.py"]):
    subprocess.run(["python3", str(RAIZ / "herramientas" / c[0]), *c[1:]], cwd=RAIZ, check=True, stdout=subprocess.DEVNULL)
print(slug, col)
