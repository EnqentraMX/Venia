#!/usr/bin/env python3
"""Arma la publicidad semanal personalizada para todos los abogados con panel.

Uso:
  python3 herramientas/publicidad_semana.py 2026-12-13 [--solo slug] [--muestra]

Lee las fotos de publicidad/_fotos/<fecha>/<clave>.(png|jpg) (una por pieza de PIEZAS)
y crea en publicidad/<slug>/<fecha>/ cada pieza (1080x1350) con su texto (.txt) y un
texto.txt con el calendario sugerido para publicar (sin subir todo junto).
Cada pieza solo se le da a los abogados que atienden esa materia.
"""
import json, re, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

RAIZ = Path(__file__).resolve().parent.parent
PUB = RAIZ / "public"
FU = Path("/tmp")
W, H = 1080, 1350
CREMA, ORO, ORO2 = (246, 238, 222), (216, 184, 116), (190, 150, 80)

# clave: (materias que deben coincidir o None=todos, título, frase dorada, subtítulo, emoji, texto del post)
PIEZAS = {
    "mazo": (None, "¿Tienes un problema legal?", "No lo enfrentes solo.", "Te orientamos desde el primer mensaje.", "⚖️",
             "Un problema legal se resuelve mejor cuando lo atiendes a tiempo y con quien sabe. Cuéntanos tu caso y te orientamos."),
    "sobre": (None, "¿Te llegó un citatorio", "o una notificación?", "No la dejes pasar: los plazos corren.", "✉️",
              "Una notificación, un citatorio o una demanda tienen plazos. Si te llegó un documento y no sabes qué hacer, escríbenos antes de que se venza."),
    "negocio": ({"mercantil", "fiscal"}, "Tu negocio también", "necesita respaldo legal.", "Contratos, cobranza y problemas con el SAT.", "🏪",
                "Contratos, clientes que no pagan, requerimientos del SAT… Protege tu negocio antes de que un problema crezca."),
    "llaves": ({"civil", "sucesiones"}, "¿Vas a comprar, vender", "o rentar una casa?", "Hazlo con respaldo legal.", "🔑",
               "Antes de firmar, revisa bien. Te ayudamos con contratos de compraventa, arrendamiento, escrituras y herencias para que tu patrimonio quede seguro."),
    "rejas": ({"penal", "amparo"}, "¿Detuvieron a", "un familiar?", "Cada hora cuenta. Escríbenos ya.", "🚨",
              "Si detuvieron a un familiar, actúa rápido: los primeros momentos son clave para su defensa. Escríbenos y te orientamos de inmediato."),
    "mesa": ({"familiar"}, "La pensión de tus hijos", "no puede esperar.", "Pensión alimenticia: inicio, aumento o cobro.", "👟",
             "Tus hijos tienen derecho a una pensión alimenticia. Te ayudamos a solicitarla, aumentarla o cobrarla."),
    "manos": ({"familiar"}, "Tus hijos merecen", "estabilidad.", "Guarda, custodia y convivencias.", "🤝",
              "Guarda y custodia, convivencias y patria potestad: te acompañamos para proteger lo más importante, tus hijos."),
    "caja": ({"laboral"}, "¿Te despidieron?", "Conoce lo que te corresponde.", "Finiquito, liquidación y demandas laborales.", "📦",
             "Si te despidieron, no firmes nada sin asesoría. Revisamos tu caso y te decimos cuánto te corresponde."),
}
ORDEN = ["mazo", "rejas", "caja", "mesa", "llaves", "sobre", "manos", "negocio"]
DIAS = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]


def fuente(n, t, peso=None):
    f = ImageFont.truetype(str(FU / f"{n}.ttf"), t)
    if peso: f.set_variation_by_name(peso)
    return f


def tel_bonito(t):
    t = re.sub(r"\D", "", t or "")[-10:]
    return f"{t[:2]} {t[2:6]} {t[6:]}" if t[:2] in ("55", "56", "33", "81") else f"{t[:3]} {t[3:6]} {t[6:]}"


def cubrir(im):
    r = max(W / im.width, H / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x, y = (im.width - W) // 2, (im.height - H) // 2
    return im.crop((x, y, x + W, y + H))


def degradados(im):
    a = np.zeros((H, 1), np.float32)
    y = np.arange(H, dtype=np.float32)[:, None]
    a = np.maximum(a, np.clip((560 - y) / 560, 0, 1) * 0.82)
    a = np.maximum(a, np.clip((y - 800) / 480, 0, 1) * 0.94)
    arr = np.asarray(im, np.float32) * (1 - a[..., None])
    return Image.fromarray(arr.clip(0, 255).astype(np.uint8))


def texto_sombra(img, xy, t, f, color, sombra=8):
    capa = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ImageDraw.Draw(capa).text(xy, t, font=f, fill=(0, 0, 0, 170))
    capa = capa.filter(ImageFilter.GaussianBlur(sombra))
    img.alpha_composite(capa)
    ImageDraw.Draw(img).text(xy, t, font=f, fill=color)


def partir(t, f, ancho, d):
    lin, cur = [], ""
    for p in t.split():
        prueba = (cur + " " + p).strip()
        if d.textlength(prueba, font=f) <= ancho or not cur: cur = prueba
        else: lin.append(cur); cur = p
    return lin + [cur]


def pieza(foto, clave, a, g):
    _, tit, oro, sub, _, _ = PIEZAS[clave]
    img = degradados(cubrir(Image.open(foto).convert("RGB"))).convert("RGBA")
    d = ImageDraw.Draw(img)
    fl = fuente("bodoni-moda-latin-500-normal", 46)
    d.text((84, 70), "Lic", font=fl, fill=CREMA); d.text((84 + d.textlength("Lic", font=fl), 70), "Link", font=fl, fill=ORO)
    fe = fuente("plus-jakarta-sans-latin-wght-normal", 22, "SemiBold")
    et = "ASESORÍA LEGAL"; et_s = " ".join(et)
    d.text((W - 84 - d.textlength(et_s, font=fe), 84), et_s, font=fe, fill=ORO)
    ft = fuente("bodoni-moda-latin-500-normal", 82); fi = fuente("bodoni-moda-latin-400-italic", 82)
    y = 200
    for l in partir(tit, ft, 900, d): texto_sombra(img, (84, y), l, ft, CREMA); y += 94
    for l in partir(oro, fi, 900, d): texto_sombra(img, (84, y), l, fi, ORO); y += 94
    fs = fuente("plus-jakarta-sans-latin-wght-normal", 34, "Medium")
    for l in partir(sub, fs, 900, d): texto_sombra(img, (86, y + 34), l, fs, (236, 230, 220), 6); y += 46
    # tarjeta inferior
    s = a.get("_real") or a["slug"]
    lp = PUB / s / ("foto.jpg" if (not a.get("logo") and (PUB / s / "foto.jpg").exists()) else (a.get("imagen_vista") or "logo.jpg"))
    if not lp.exists(): lp = PUB / s / "logo.jpg"
    bx, by, bs = 80, 1095, 176
    if lp.exists():
        lg = Image.open(lp).convert("RGB")
        fondo = a.get("fondo_logo") or g.get("fondo") or "#15120e"
        base = Image.new("RGB", (bs, bs), fondo if fondo.startswith("#") else "#15120e")
        foto_real = not a.get("logo")
        if foto_real: lg = cubrir_cuadro(lg, bs)
        else:
            lg.thumbnail((int(bs * .86), int(bs * .86)), Image.LANCZOS)
        base.paste(lg, ((bs - lg.width) // 2, (bs - lg.height) // 2))
        m = Image.new("L", (bs, bs), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, bs - 1, bs - 1), 30, fill=255)
        img.paste(base, (bx, by), m)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((bx - 3, by - 3, bx + bs + 2, by + bs + 2), 33, outline=ORO, width=5)
    nom = (g.get("nombre") or a["nombre"]).upper()
    tx = bx + bs + 34; anc = W - tx - 60
    tam = 40
    fn = fuente("plus-jakarta-sans-latin-wght-normal", tam, "Bold")
    while d.textlength(nom, font=fn) > anc and tam > 24:
        tam -= 2; fn = fuente("plus-jakarta-sans-latin-wght-normal", tam, "Bold")
    lineas = partir(nom, fn, anc, d)[:2]
    yy = by + (14 if len(lineas) == 1 else -6)
    for l in lineas: texto_sombra(img, (tx, yy), l, fn, (250, 246, 238), 5); yy += tam + 8
    d = ImageDraw.Draw(img)
    d.line((tx, yy + 8, tx + 70, yy + 8), fill=ORO, width=4)
    fw = fuente("plus-jakarta-sans-latin-wght-normal", 32, "Medium")
    texto_sombra(img, (tx, yy + 26), f"WhatsApp {tel_bonito(g.get('telefono') or a.get('telefono'))}", fw, (238, 232, 222), 5)
    fu = fuente("plus-jakarta-sans-latin-wght-normal", 32, "Bold")
    texto_sombra(img, (tx, yy + 70), f"liclink.com.mx/{enlace(a, g)}", fu, ORO, 5)
    return img.convert("RGB")


def cubrir_cuadro(im, t):
    r = max(t / im.width, t / im.height)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    x, y = (im.width - t) // 2, (im.height - t) // 2
    return im.crop((x, y, x + t, y + t))


def enlace(a, g):
    s = a.get("_real") or a["slug"]
    return s if g.get("pagina") else f"abogados/{g['ciudad']}"


def post(clave, a, g):
    _, tit, oro, _, emo, cuerpo = PIEZAS[clave]
    s = enlace(a, g)
    return (f"{emo} {tit} {oro}\n\n{cuerpo}\n— {g.get('nombre') or a['nombre']}\n\n"
            "Orgullosamente Despacho Destacado en LicLink, la guía de abogados de México ⭐\n"
            f"📲 Escríbenos por WhatsApp: {tel_bonito(g.get('telefono') or a.get('telefono'))}\n"
            f"👉 liclink.com.mx/{s}")


def calendario(mias, navidena):
    lista = []
    if navidena: lista.append("tu publicación de fin de año 🎄")
    lista += [f"«{PIEZAS[c][1]} {PIEZAS[c][2]}»" for c in mias]
    filas = "\n".join(f"• {DIAS[i % 7]}: {p}" for i, p in enumerate(lista[:7]))
    resto = len(lista) - 7
    nav = (" Además tienes tu publicación de fin de año: súbela primero, porque es de temporada."
           if navidena else "")
    return ("📅 Cómo publicar esta semana\n\n"
            f"Esta semana te dejamos {len(mias)} publicaciones nuevas.{nav}\n\n"
            "No las subas todas el mismo día: Facebook le enseña menos tus publicaciones a la gente cuando subes muchas juntas, "
            "y tus seguidores se cansan. Sube UNA al día, de preferencia entre 7 y 9 de la noche o entre 12 y 2 de la tarde, "
            "que es cuando más gente está en el celular.\n\n"
            f"Calendario sugerido:\n{filas}"
            + (f"\n\nLas {resto} que sobren guárdalas para la próxima semana." if resto > 0 else "")
            + "\n\nTip: además de Facebook, súbela ese mismo día a tu estado de WhatsApp. Ahí la ven tus contactos y es donde más te escriben.")


def main():
    fecha = sys.argv[1]
    solo = sys.argv[sys.argv.index("--solo") + 1] if "--solo" in sys.argv else None
    fotos = {f.stem: f for f in (RAIZ / "publicidad" / "_fotos" / fecha).iterdir()}
    panel = json.loads((RAIZ / "prospectos" / "panel.json").read_text())
    A = {x["slug"]: x for x in json.loads((RAIZ / "prospectos" / "abogados.json").read_text())}
    G = {x["slug"]: x for x in json.loads((RAIZ / "prospectos" / "guia.json").read_text())}
    for s in panel:
        if s == "despacho-muestra" or s not in G: continue
        if solo and s != solo: continue
        g = G[s]
        a = A.get(s) or {"slug": s, "nombre": g["nombre"], "logo": g.get("logo", True), "telefono": g.get("telefono"), "fondo_logo": g.get("fondo")}
        mat = set(g.get("materias") or [])
        mias = [c for c in ORDEN if c in fotos and (PIEZAS[c][0] is None or PIEZAS[c][0] & mat)]
        dest = RAIZ / "publicidad" / s / fecha; dest.mkdir(parents=True, exist_ok=True)
        navidena = any(p.name.startswith("fin-de-anio") for p in (RAIZ / "publicidad" / s).rglob("*.jpg"))
        for i, c in enumerate(mias, 1):
            nombre = f"semana-{i}-{c}"
            pieza(fotos[c], c, a, g).save(dest / f"{nombre}.jpg", quality=80, optimize=True, progressive=True)
            (dest / f"{nombre}.txt").write_text(post(c, a, g), encoding="utf-8")
        (dest / "texto.txt").write_text(calendario(mias, navidena), encoding="utf-8")
        print(s, len(mias), "navideña" if navidena else "")


if __name__ == "__main__":
    main()
