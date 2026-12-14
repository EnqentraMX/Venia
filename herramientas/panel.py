"""Paneles privados de abogados que pagan (LicLink).

Cada abogado del panel tiene una página privada /panel/<clave>/ (no aparece en Google) con:
  - su publicidad de cada semana (imágenes + texto para Facebook), que aparece sola el domingo indicado;
  - su enlace, QR y botones para compartir su perfil;
  - una caja de pedidos y sugerencias que llega por WhatsApp a LicLink.

QUIÉN TIENE PANEL: prospectos/panel.json  ->  {"slug": "clave"}.  Para agregar a alguien:
    python3 herramientas/panel.py --agregar <slug>

CÓMO SUBIR LA PUBLICIDAD (desde cualquier chat):
  1. Pon los archivos en  publicidad/<slug>/<AAAA-MM-DD>/   (la fecha es el DOMINGO en que debe aparecer)
       - imágenes .jpg o .png (publicación 1080x1350, estado 1080x1920, o cualquier tamaño)
       - texto.txt  con el texto para Facebook/WhatsApp de esa semana
         (opcional: <nombre-imagen>.txt para un texto distinto por imagen)
     Para que la misma pieza le llegue a todos: publicidad/_todos/<AAAA-MM-DD>/  (sin datos personales).
  2. python3 herramientas/panel.py
  3. git add -A && commit && push.  Aparece en su panel ese domingo (antes no se muestra).

Los enlaces privados quedan en prospectos/panel_enlaces.txt (para mandarlos por WhatsApp).
"""
import html, json, pathlib, re, secrets, shutil, sys, hashlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PUB = RAIZ / "public"
E = html.escape
LICLINK_WA = "529511836468"
IMG = (".jpg", ".jpeg", ".png", ".webp")


def ver(*archivos):
    return hashlib.md5(b"".join((PUB / "assets" / f).read_bytes() for f in archivos)).hexdigest()[:8]


def cargar():
    p = RAIZ / "prospectos" / "panel.json"
    return json.loads(p.read_text(encoding="utf-8")) if p.exists() else {}


def guardar(d):
    (RAIZ / "prospectos" / "panel.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")


def semanas(slug, destino):
    """Copia publicidad/<slug>/<fecha>/ y publicidad/_todos/<fecha>/ al panel y devuelve la lista de semanas."""
    res = {}
    for origen in (RAIZ / "publicidad" / "_todos", RAIZ / "publicidad" / slug):
        if not origen.is_dir(): continue
        for dfecha in sorted(origen.iterdir()):
            if not (dfecha.is_dir() and re.fullmatch(r"\d{4}-\d{2}-\d{2}", dfecha.name)): continue
            sem = res.setdefault(dfecha.name, {"fecha": dfecha.name, "texto": "", "piezas": []})
            t = dfecha / "texto.txt"
            if t.exists() and not sem["texto"]: sem["texto"] = t.read_text(encoding="utf-8").strip()
            (destino / dfecha.name).mkdir(parents=True, exist_ok=True)
            for f in sorted(dfecha.iterdir()):
                if f.suffix.lower() not in IMG: continue
                nombre = ("todos-" if origen.name == "_todos" else "") + f.name
                shutil.copy2(f, destino / dfecha.name / nombre)
                tf = f.with_suffix(".txt")
                sem["piezas"].append({"img": f"{dfecha.name}/{nombre}", "texto": tf.read_text(encoding="utf-8").strip() if tf.exists() else ""})
    return [s for s in sorted(res.values(), key=lambda s: s["fecha"], reverse=True) if s["piezas"]]


def pagina(a, g, clave, sems):
    s = a.get("_real") or a["slug"]
    demo = a["slug"] == "despacho-muestra"
    nombre = a["nombre"]
    saludo = re.sub(r"^(Lic\.|Licda\.|Mtra\.|Mtro\.|Abogad[oa])\s*", "", nombre).split()[0] if nombre else ""
    trato = nombre if re.match(r"(Lic|Licda|Mtra|Mtro|Abogad|Dr)", nombre) else nombre
    img = g.get("foto") or f"/{s}/{a.get('imagen_vista') or 'logo.jpg'}"
    fondo = g.get("fondo") or a.get("fondo_logo") or "#15120e"
    perfil = f"https://liclink.com.mx/abogados/{g.get('ciudad', '')}/" if a.get("_basico") else f"https://liclink.com.mx/{s}/"
    qr = f"/{s}/qr.png" if (PUB / s / "qr.png").exists() else ""
    datos = {"nombre": nombre, "slug": s, "perfil": perfil, "wa": LICLINK_WA, "semanas": sems}
    vv = ver("v3.css", "panel.css", "panel.js", "aviso.css", "aviso.js")
    return f"""<!DOCTYPE html>
<html lang="es-MX"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex, nofollow, noarchive"><meta name="referrer" content="no-referrer">
<title>Mi panel · LicLink</title><meta name="theme-color" content="#15120e">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%230c0b0a'/%3E%3Ctext x='32' y='44' font-family='Arial' font-weight='800' font-size='36' text-anchor='middle' fill='%23d4b06a'%3EL%3C/text%3E%3C/svg%3E">
<link rel="stylesheet" href="/assets/v3.css?v={vv}"><link rel="stylesheet" href="/assets/panel.css?v={vv}"><link rel="stylesheet" href="/assets/aviso.css?v={vv}">
</head><body>
<header class="pn-cab"><a class="wm" href="{perfil}">Lic<b>Link</b></a><span class="pn-pill">Mi panel</span></header>
<section class="pn-hola"><div class="pn-av" style="background-color:{E(fondo)};background-image:url('{E(img)}')"></div>
 <div><div class="kick">Panel privado</div><h1>Hola, {E(trato)}</h1><p>Cada domingo aparece aquí tu publicidad nueva, lista para descargar y publicar.</p></div></section>

{'<div class="pn-demo">👀 <b>Panel de muestra.</b> Así se ve el panel privado de cada abogado en LicLink: cada domingo recibe aquí su publicidad nueva.</div>' if demo else ""}
<main class="pn">
 <section class="pn-sec"><div class="pn-tit"><h2>Tu publicidad <span>de esta semana</span></h2><small id="semAct"></small></div><div id="actual"></div></section>
 <section class="pn-sec" id="antSec" hidden><div class="pn-tit"><h2>Semanas <span>anteriores</span></h2></div><div id="anteriores"></div></section>

 <section class="pn-sec"><div class="pn-tit"><h2>Tu <span>perfil</span></h2></div>
  <div class="pn-perfil">{f'<img src="{qr}" alt="QR de tu perfil" class="pn-qr">' if qr else ''}<div><b>{E(perfil.replace("https://", ""))}</b><p>Compártelo en tus redes, tu tarjeta y tu estado de WhatsApp.</p>
   <div class="pn-btns"><a class="btn btn-tinta" href="{perfil}" target="_blank" rel="noopener">Ver mi perfil</a><button class="btn btn-linea" id="bCopiaPerfil">Copiar enlace</button>{f'<a class="btn btn-linea" href="{qr}" download="QR-{s}.png">Descargar QR</a>' if qr else ''}</div></div></div></section>

 <section class="pn-sec"><div class="pn-tit"><h2>Pedidos <span>y sugerencias</span></h2></div>
  <div class="pn-pedido"><p>¿Necesitas un cambio en tu perfil, un diseño especial o tienes una idea? Escríbenos y te respondemos por WhatsApp.</p>
   <div class="pn-tipos" id="tipos"><button data-t="Cambiar mi foto o logo">Cambiar foto o logo</button><button data-t="Actualizar mis datos (horario, precio, dirección)">Actualizar mis datos</button><button data-t="Pedir un diseño especial">Diseño especial</button><button data-t="Sugerencia">Sugerencia</button></div>
   <textarea id="pedido" rows="4" placeholder="Escribe aquí tu pedido o sugerencia…"></textarea>
   <button class="btn btn-oro" id="bPedido">Enviar a LicLink</button></div></section>
 <p class="pn-nota">Este enlace es solo tuyo. No lo compartas: con él se entra a tu panel.</p>
</main>
<div class="pn-toast" id="toast"></div>
<script>window.PANEL={json.dumps(datos, ensure_ascii=False)};</script>
<script src="/assets/panel.js?v={vv}"></script>
<script src="/assets/aviso.js?v={vv}"></script>
</body></html>"""


def main():
    args = sys.argv[1:]
    claves = cargar()
    if args[:1] == ["--agregar"]:
        for s in args[1:]:
            claves.setdefault(s, secrets.token_hex(5))
        guardar(claves)
    ab = {a["slug"]: a for a in json.loads((RAIZ / "prospectos" / "abogados.json").read_text(encoding="utf-8"))}
    gu = {a["slug"]: a for a in json.loads((RAIZ / "prospectos" / "guia.json").read_text(encoding="utf-8"))}
    (PUB / "panel").mkdir(exist_ok=True)
    # quitar paneles de quien ya no está en la lista
    vigentes = set(claves.values())
    for d in (PUB / "panel").iterdir():
        if d.is_dir() and d.name not in vigentes: shutil.rmtree(d)
    (PUB / "panel" / "index.html").write_text('<!DOCTYPE html><meta charset="utf-8"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url=/"><title>LicLink</title>', encoding="utf-8")
    lineas = []
    for s, clave in claves.items():
        a = ab.get(s); g = gu.get(s, {})
        if s == "despacho-muestra":  # la demo se muestra con un despacho real (logo y perfil de JOPA)
            a = dict(ab["jopa-abogados"], slug="despacho-muestra", _real="jopa-abogados"); g = gu.get("jopa-abogados", {})
        if not a and g:  # plan Básico: solo tiene ficha en la guía
            a = {"slug": s, "nombre": g["nombre"], "telefono": g.get("telefono", ""), "_basico": True}
        if not a: print("OJO: no existe", s); continue
        destino = PUB / "panel" / clave
        if destino.exists(): shutil.rmtree(destino)
        destino.mkdir(parents=True)
        sems = semanas(s, destino)
        (destino / "index.html").write_text(pagina(a, g, clave, sems), encoding="utf-8")
        lineas.append(f"{a['nombre']} | {a.get('telefono','')} | https://liclink.com.mx/panel/{clave}/ | semanas: {len(sems)}")
    (RAIZ / "prospectos" / "panel_enlaces.txt").write_text("\n".join(lineas) + "\n", encoding="utf-8")
    print(f"Paneles listos: {len(lineas)}")
    print("\n".join(lineas))


if __name__ == "__main__":
    main()
