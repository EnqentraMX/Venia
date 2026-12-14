"""Perfil v4 (estilo app / red social): portada con frase, foto redonda, bio, pestañas y barra fija.

Por ahora genera MUESTRAS en /muestra/<slug>/ (noindex) para revisarlas antes de cambiar todos los perfiles.
    python3 herramientas/perfil4.py legal-doctor-mx [otro-slug ...]
"""
import hashlib, html, json, pathlib, re, sys, urllib.parse
WAMSG = urllib.parse.quote("Hola, lo encontré en LicLink. Necesito asesoría.")

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PUB = RAIZ / "public"
E = html.escape
URL = "https://liclink.com.mx"

I = {  # iconos lineales (24x24, trazo)
 "atras": '<path d="M15 5l-7 7 7 7"/>',
 "compartir": '<path d="M12 3v12M7 8l5-5 5 5M5 13v6a2 2 0 002 2h10a2 2 0 002-2v-6"/>',
 "guardar": '<path d="M12 20s-7-4.4-7-10a4 4 0 017-2.6A4 4 0 0119 10c0 5.6-7 10-7 10z"/>',
 "lugar": '<path d="M12 21s-6-5.6-6-11a6 6 0 0112 0c0 5.4-6 11-6 11z"/><circle cx="12" cy="10" r="2.2"/>',
 "reloj": '<circle cx="12" cy="12" r="8.5"/><path d="M12 7.5V12l3 2"/>',
 "precio": '<path d="M20 12l-8 8-8-8V4h8z"/><circle cx="8.5" cy="8.5" r="1.3"/>',
 "tel": '<path d="M5 4h3l2 5-2.5 1.5a11 11 0 005 5L14 13l5 2v3a2 2 0 01-2 2A15 15 0 013 6a2 2 0 012-2"/>',
 "fb": '<path d="M14 8h2.5V4.5H14A3.5 3.5 0 0010.5 8v2.5H8V14h2.5v6.5H14V14h2.5l.5-3.5h-3V8.6c0-.4.2-.6.6-.6z"/>',
 "tt": '<path d="M14 4v10.5a3.5 3.5 0 1 1-3.5-3.5"/><path d="M14 4c.6 2.6 2.4 4 5 4.2"/>',
 "ig": '<rect x="4" y="4" width="16" height="16" rx="4.5"/><circle cx="12" cy="12" r="3.6"/><circle cx="16.8" cy="7.2" r=".6"/>',
 "estrella": '<path d="M12 3.5l2.6 5.3 5.9.9-4.3 4.1 1 5.8L12 16.9l-5.2 2.7 1-5.8L3.5 9.7l5.9-.9z"/>',
 "flecha": '<path d="M9 5l7 7-7 7"/>',
 "familia": '<circle cx="8" cy="7.5" r="2.6"/><circle cx="16.5" cy="9" r="2.1"/><path d="M3.5 19a4.5 4.5 0 019 0M13 19a3.6 3.6 0 017 0"/>',
 "maletin": '<rect x="3.5" y="7.5" width="17" height="11.5" rx="2.5"/><path d="M9 7.5V6a1.5 1.5 0 011.5-1.5h3A1.5 1.5 0 0115 6v1.5M3.5 12.5h17"/>',
 "escudo": '<path d="M12 3.5l7 2.6v5.4c0 4.3-3 7.6-7 9-4-1.4-7-4.7-7-9V6.1z"/><path d="M9 12l2 2 4-4"/>',
 "documento": '<path d="M7 3.5h7l4 4V20a.5.5 0 01-.5.5h-10.5a.5.5 0 01-.5-.5V4a.5.5 0 01.5-.5z"/><path d="M14 3.5V8h4M9 12.5h6M9 16h6"/>',
 "edificio": '<path d="M4.5 20.5V5.5l7-2v17M11.5 8.5l8 2.5v9.5M3 20.5h18M7.5 8.5h1M7.5 12h1M7.5 15.5h1M15 13h1M15 16.5h1"/>',
 "acuerdo": '<path d="M3 12l4-4 3 1 3-2 4 4M21 12l-4 4-3-1M7 8l-4 4 5 5 2-1 2 2 3-2"/>',
 "balanza": '<path d="M12 4v16M7 20h10M5 7h14M5 7l-2.5 6a3 3 0 005 0zM19 7l-2.5 6a3 3 0 005 0z"/>',
 "lupa": '<circle cx="10.5" cy="10.5" r="6"/><path d="M15 15l5 5"/>',
 "usuario": '<circle cx="12" cy="8" r="3.6"/><path d="M5 20a7 7 0 0114 0"/>',
}
WA = '<svg viewBox="0 0 24 24" class="ic-wa" aria-hidden="true"><path fill="currentColor" d="M12 2.2a9.8 9.8 0 00-8.4 14.8L2.3 21.8l4.9-1.3A9.8 9.8 0 1012 2.2zm0 17.8a8 8 0 01-4.1-1.1l-.3-.2-2.9.8.8-2.8-.2-.3A8 8 0 1112 20zm4.4-6c-.2-.1-1.4-.7-1.7-.8-.2-.1-.4-.1-.5.1l-.8.9c-.1.2-.3.2-.5.1a6.6 6.6 0 01-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.5-.4h-.5a.9.9 0 00-.7.3 2.8 2.8 0 00-.9 2.1 4.9 4.9 0 001 2.6 11.2 11.2 0 004.3 3.8c1.6.7 2.2.7 3 .6a2.6 2.6 0 001.7-1.2 2.1 2.1 0 00.1-1.2c0-.1-.2-.2-.4-.3z"/></svg>'


# Colores por abogado (campo "tema" en abogados.json). Solo cambia acentos y fondos oscuros; la estructura es igual para todos.
# (oscuro, acento, acento claro, brillo claro, texto sobre acento)
TEMAS = {
    "bosque":    ("#1d3a30", "#a8906a", "#e6d6bb", "#f6eedf", "#1d3a30"),
    "esmeralda": ("#0b2a21", "#2f7d5b", "#e9d6b4", "#f6ead2", "#0b2a21"),
    "marino":    ("#0e1b2b", "#3d5f8f", "#d8b874", "#f3dca0", "#0e1b2b"),
    "vino":      ("#2a0f14", "#8c2f3d", "#e2b98a", "#f6dcc0", "#2a0f14"),
    "plata":     ("#16181c", "#7d8590", "#d9dde3", "#f4f6f8", "#16181c"),
    "negro":     ("#0d0d0d", "#9a7b3c", "#d8b874", "#f3dca0", "#1d160b"),
}

def _rgba(h, a):
    h = h.lstrip("#"); return f"rgba({int(h[0:2],16)},{int(h[2:4],16)},{int(h[4:6],16)},{a})"

def tema_css(nombre):
    if nombre not in TEMAS: return ""
    o, ac, ac2, cl, tx = TEMAS[nombre]
    return ("<style>:root{--oro:%s;--oro2:%s}"
        ".pf-portada,.pf-caso,.pf-cierre{background:%s}"
        ".pf-brillo,.pf-caso-b{background:radial-gradient(60%% 90%% at 85%% 10%%,%s,transparent 60%%),radial-gradient(50%% 70%% at 0%% 100%%,%s,transparent 70%%)}"
        ".pf-led{background:linear-gradient(135deg,%s,%s)}"
        ".pf-led::before{background:conic-gradient(from 0deg,transparent 0deg,transparent 200deg,%s 250deg,%s 300deg,%s 330deg,#fff 342deg,%s 350deg,transparent 360deg)}"
        ".pf-sello,.pf-pasos li::before{color:%s;background:linear-gradient(135deg,%s,%s 55%%,%s)}"
        ".pf-btn.oro{background:linear-gradient(135deg,%s,%s 50%%,%s);color:%s}"
        ".pf-caso textarea{background:rgba(255,255,255,.07);border-color:rgba(255,255,255,.16)}.pf-caso .chip{border-color:rgba(255,255,255,.2)}</style>") % (
        ac, ac2, o, _rgba(ac2, .30), _rgba(ac, .22), cl, ac, _rgba(ac2, .6), ac2, cl, ac2,
        tx, cl, ac2, cl, cl, ac2, ac, tx)

def ic(n, cls="ic"):
    return f'<svg viewBox="0 0 24 24" class="{cls}" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">{I[n]}</svg>'


def ver():
    return hashlib.md5((PUB / "assets" / "perfil4.css").read_bytes() + (PUB / "assets" / "perfil4.js").read_bytes()).hexdigest()[:8]


def portada_html(a):
    lineas = a.get("portada") or [a.get("titulo") or a["nombre"]]
    if len(lineas) > 1:
        frase = E(" ".join(lineas[:-1])) + f" <em>{E(lineas[-1])}</em>"
    else:
        frase = E(lineas[0])
    zona = zona_de(a) + (" · 24/7" if horario_txt(a.get("horario")) else "")
    return f'''<div class="pf-portada"><div class="pf-brillo"></div>
  <div class="pf-frase"><span class="pf-zona">{E(zona.upper())}</span><p id="frase" aria-label="{E(" ".join(lineas))}">{frase}</p></div></div>'''


def zona_de(a):
    m = a.get("modalidad", "")
    return m.replace("Atención en ", "") if m.startswith("Atención en ") else a.get("ciudad", "")


def horario_txt(h):
    if not h: return ""
    if all(v and v[0] == "00:00" and v[1] >= "23:59" for v in h.values()) and len(h) == 7: return "Atiende 24/7"
    return ""


def pagina(a, g, sitio=False):
    s = a["slug"]
    wa = g.get("whatsapp") or ("52" + a["telefono"])
    tel = a.get("telefono", "")
    tiene_foto = (not a.get("logo")) and a.get("foto") and (PUB / s / a["foto"]).exists()
    img = f"/{s}/{a['foto']}" if tiene_foto else f"/{s}/{a.get('imagen_vista') or 'logo.jpg'}"
    fondo = a.get("fondo_logo") or g.get("fondo") or "#fff"
    es_logo = a.get("logo")
    titular = (a["equipo"][0]["nombre"] if a.get("equipo") else "")
    rol = "Despacho jurídico" if es_logo and not re.match(r"(Lic|Licda|Mtr[oa]|Dr|Dra)\.?\s", a["nombre"]) else ("Abogada" if re.search(r"\b(Abogada|Licda|Mtra)\b", a.get("descripcion","") + a["nombre"]) else "Abogado")
    ciudad = a.get("ciudad", "")
    desc = a.get("descripcion", "")
    materias = [x["nombre"] for x in a.get("areas", [])]
    consulta = ""
    if a.get("consultas"):
        c = a["consultas"][0]
        consulta = f'{c["modo"]}: ' + ("Gratis" if not c["precio"] else f'${c["precio"]:,}'.replace(",", ",") + (f' {c["unidad"]}' if c.get("unidad") else ""))
    hor = horario_txt(a.get("horario"))
    zona = zona_de(a)

    stats = []
    h = a.get("horario") or {}
    if hor: stats.append(("24/7", "Atiende"))
    elif h: stats.append(('<span id="abVal">—</span>', '<span id="abTxt">Horario</span>'))
    if a.get("consultas"):
        c0 = min(a["consultas"], key=lambda c: c["precio"])
        varios = len(a["consultas"]) > 1
        stats.append(("Gratis" if not c0["precio"] else f'${c0["precio"]:,}', ("Consulta desde" if varios and c0["precio"] else "Consulta")))
    modos = " ".join(c["modo"].lower() for c in a.get("consultas", []))
    linea = bool(re.search(r"virtual|whatsapp|l[ií]nea|videollamada|zoom", modos))
    pres = bool(re.search(r"presencial", modos)) or bool(a.get("direccion"))
    if linea and pres: stats.append(("En línea", "y presencial"))
    elif linea: stats.append(("En línea", "Atención"))
    zonas = [z.strip() for z in re.split(r",| y ", zona_de(a)) if z.strip()]
    if len(stats) < 3 and len(zonas) > 1: stats.append((E(zonas[0]) + f" +{len(zonas)-1}", "Zonas"))
    nums = 1 + len(a.get("telefonos_extra", [])) if tel else 0
    if len(stats) < 3 and nums > 1: stats.append((str(nums), "Teléfonos"))
    stats_html = "".join(f"<div><b>{v if v.startswith('<') or v.startswith('$') else E(v)}</b><span>{t if t.startswith('<') else E(t)}</span></div>" for v, t in stats[:3])
    meta = []
    meta.append(f'<li>{ic("lugar")}<span>{E(zona or ciudad)}</span></li>')
    if redes_pre := [(n, a[n]) for n in ("facebook", "instagram", "tiktok") if a.get(n)]:
        meta.append("".join(f'<li><a href="{E(u)}" target="_blank" rel="noopener">{ic({"facebook":"fb","instagram":"ig","tiktok":"tt"}[n])}<span>{"TikTok" if n == "tiktok" else n.capitalize()}</span></a></li>' for n, u in redes_pre))
    redes = []
    if a.get("facebook"): redes.append(f'<a href="{E(a["facebook"])}" target="_blank" rel="noopener" aria-label="Facebook">{ic("fb")}</a>')
    if a.get("instagram"): redes.append(f'<a href="{E(a["instagram"])}" target="_blank" rel="noopener" aria-label="Instagram">{ic("ig")}</a>')
    if a.get("tiktok"): redes.append(f'<a href="{E(a["tiktok"])}" target="_blank" rel="noopener" aria-label="TikTok">{ic("tt")}</a>')

    servicios = "".join(f'''<details class="sv"{" open" if i == 0 else ""}><summary><span class="sv-ic">{ic(ar.get("icono") if ar.get("icono") in I else "balanza")}</span><div><b>{E(ar["nombre"])}</b><span>{E(ar.get("texto",""))}</span></div>{ic("flecha","ic fl")}</summary>
<ul>{"".join(f"<li>{E(p)}</li>" for p in ar.get("puntos", []))}</ul>
<a class="sv-wa" href="https://wa.me/{wa}?text={urllib.parse.quote('Hola, lo encontré en LicLink. Me interesa: ' + ar['nombre'])}" target="_blank" rel="noopener">{WA} Preguntar por {E(ar["nombre"].lower())}</a></details>''' for i, ar in enumerate(a.get("areas", [])))

    chips = "".join(f'<button type="button" class="chip{" urg" if x.get("urgente") else ""}">{E(x["texto"])}</button>' for x in a.get("situaciones", []))

    costos = "".join(f'<li><span>{E(c["modo"])}</span><b>{"Gratis" if not c["precio"] else "$" + format(c["precio"], ",")}{(" <small>" + E(c["unidad"]) + "</small>") if c.get("unidad") else ""}</b></li>' for c in a.get("consultas", []))
    if not costos: costos = '<li><span>Consulta</span><b>Pregunta por WhatsApp</b></li>'

    dias = ["lunes", "martes", "miercoles", "jueves", "viernes", "sabado", "domingo"]
    nom = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
    hrs = ""
    if a.get("horario") and not hor:
        hrs = "".join(f'<li><span>{n}</span><b>{"Cerrado" if not a["horario"].get(d) else E(a["horario"][d][0] + " – " + a["horario"][d][1])}</b></li>' for d, n in zip(dias, nom))
    equipo = "".join(f'<li>{ic("usuario")}<div><b>{E(p["nombre"])}</b><span>{E(p.get("rol",""))}</span></div></li>' for p in a.get("equipo", []))
    mapa = ""
    if re.search(r"\d", a.get("direccion", "")):
        q = urllib.parse.quote(a["direccion"])
        mapa = f'<h3>Ubicación</h3><div class="pf-mapa"><iframe title="Mapa" loading="lazy" referrerpolicy="no-referrer-when-downgrade" src="https://maps.google.com/maps?q={q}&z=14&output=embed"></iframe></div><a class="pf-btn" style="margin-top:10px" target="_blank" rel="noopener" href="https://www.google.com/maps/dir/?api=1&destination={q}">{ic("lugar")} Cómo llegar</a>'
    tels = ""
    if tel:
        todos = [tel] + [t["numero"] for t in a.get("telefonos_extra", [])]
        tels = "".join(f'<li><span>Teléfono {i+1 if len(todos)>1 else ""}</span><b><a href="tel:{t}">{t[:3]} {t[3:6]} {t[6:]}</a></b></li>' for i, t in enumerate(todos))
    compromisos = " · ".join(E(c) for c in a.get("compromisos", [])[:3])

    datos = {"ejemplos": [x["texto"] for x in a.get("situaciones", [])], "wa": wa, "nombre": a["nombre"], "slug": s, "horario": a.get("horario") or {}}
    titulo = f'{a["nombre"]} · {", ".join(materias[:3])} en {ciudad} | LicLink'
    vv = ver()
    if sitio:
        import v3
        cabeza = v3.cabeza_seo(a, img) + f'<link rel="stylesheet" href="/assets/temporada.css?v={v3.TEMP}"><script src="/assets/temporada.js?v={v3.TEMP}"></script>'
    else:
        cabeza = f'<title>{E(titulo)}</title><meta name="robots" content="noindex"><meta name="theme-color" content="#15120e">'
    return f'''<!DOCTYPE html>
<html lang="es-MX"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
{cabeza}
<link rel="manifest" href="/manifest.webmanifest">
<link rel="stylesheet" href="/assets/perfil4.css?v={vv}">
{tema_css(a.get("tema", ""))}
</head><body>
<header class="pf-bar"><a href="{E("/abogados/" + g["ciudad"] + "/" if g.get("ciudad") else "/")}" class="pf-ib" aria-label="Volver" id="bAtras">{ic("atras")}</a><div class="pf-bar-t"><b>{E(a["nombre"])}</b><span>LicLink</span></div><button class="pf-ib" id="bComp" aria-label="Compartir">{ic("compartir")}</button></header>

<main class="pf">
{portada_html(a)}
<section class="pf-id">
  <div class="pf-fila"><div class="pf-led"><div class="pf-av{" logo" if es_logo else ""}" style="background-color:{E(fondo)}"><img src="{E(img)}" alt="{E(a["nombre"])}"></div></div>
   <div class="pf-acc">{f'<a class="pf-ib bd" href="tel:{tel}" aria-label="Llamar">{ic("tel")}</a>' if tel else ""}<a class="pf-btn" href="https://wa.me/{wa}?text={WAMSG}" target="_blank" rel="noopener">{WA} WhatsApp</a></div></div>
  <h1>{E(a["nombre"])} {('<span class="pf-sello">' + ic("estrella") + 'Destacado</span>') if g.get("plan") == "premium" else ""}</h1>
  <p class="pf-rol">{E(rol)}{(" · " + E(titular)) if titular and titular != a["nombre"] else ""}</p>
  {f'<div class="pf-stats">{stats_html}</div>' if len(stats) >= 2 else ""}
  <p class="pf-bio" id="bio">{E(desc)}</p>
  <ul class="pf-meta">{"".join(meta)}</ul>
</section>

<section class="pf-caso"><div class="pf-caso-b"></div><h2>¿Qué te <em>pasó?</em></h2><p class="pf-caso-s">Escríbelo con tus palabras; le llega directo a su WhatsApp.</p>
  <textarea id="caso" rows="2" aria-label="Cuéntanos brevemente qué te pasó"></textarea>
  <div class="pf-chips">{chips}</div>
  <button class="pf-btn oro" id="bCaso">{WA} Enviar por WhatsApp</button></section>

<nav class="pf-tabs" id="tabs"><button class="on" data-p="servicios">Servicios</button><button data-p="costos">Costos</button><button data-p="info">Contacto</button></nav>

<section class="pf-panel" id="p-servicios"><h3 class="pf-h">Servicios</h3>{servicios}</section>


<section class="pf-panel" id="p-costos"><h3 class="pf-h">Costos</h3><ul class="pf-lista">{costos}</ul><p class="pf-sub">Los honorarios del asunto se acuerdan directo con el abogado.</p></section>

<section class="pf-pasos"><h3 class="pf-h">Cómo funciona</h3><ol><li><b>Escríbele</b><span>Cuéntale tu situación por WhatsApp, con tus palabras.</span></li><li><b>Te orienta</b><span>Te explica tus opciones y lo que necesitas.</span></li><li><b>Defiende tu caso</b><span>Si decides avanzar, se encarga de todo el proceso.</span></li></ol></section>

<section class="pf-panel" id="p-info"><h3 class="pf-h">Contacto</h3>
  {f'<h3>Equipo</h3><ul class="pf-equipo">{equipo}</ul>' if equipo else ""}
  <ul class="pf-lista">{tels}<li><span>Zona</span><b>{E(zona or ciudad)}</b></li>{f"<li><span>Horario</span><b>{E(hor)}</b></li>" if hor else ""}{f"<li><span>Dirección</span><b>{E(a['direccion'])}</b></li>" if a.get("direccion") else ""}</ul>
  {f'<h3>Horario</h3><ul class="pf-lista">{hrs}</ul>' if hrs else ""}
  {mapa}
  {f'<h3>Compromiso</h3><p class="pf-sub">{compromisos}</p>' if compromisos else ""}
</section>

<section class="pf-cierre"><div class="pf-caso-b"></div><span class="pf-k">{E(ciudad)}</span><h2>Tu caso merece <em>la mejor defensa.</em></h2><p>Escríbele ahora. La primera conversación es para escucharte.</p>
  <a class="pf-btn oro grande" href="https://wa.me/{wa}?text={WAMSG}" target="_blank" rel="noopener">{WA} Escribir por WhatsApp</a></section>

<footer class="pf-pie"><a class="wm" href="/">Lic<b>Link</b></a><p>La guía de abogados de México</p>
  <div><a href="{E(g.get("pagina_ciudad") or ("/abogados/" + g.get("ciudad", "") + "/" if g.get("ciudad") else "/"))}">Más abogados en {E(ciudad.split(",")[0])}</a><a href="/">Buscar abogado</a><a href="/para-abogados/">Soy abogado</a></div>
  <p class="pf-aviso">La información de este perfil la proporciona {"el despacho" if es_logo else "el abogado"}.</p></footer>
</main>
<div class="pf-foto" id="foto" hidden><img src="{E(img)}" alt="{E(a["nombre"])}" style="background-color:{E(fondo)}"></div>

<div class="pf-fija"><a class="pf-btn grande" href="https://wa.me/{wa}?text={WAMSG}" target="_blank" rel="noopener">{WA} Escribir por WhatsApp</a></div>
<div class="pf-toast" id="toast"></div>
<script>window.PF={json.dumps(datos, ensure_ascii=False)};</script>
<script src="/assets/perfil4.js?v={vv}"></script>
</body></html>'''


_GUIA = None
def guia_de(slug):
    global _GUIA
    if _GUIA is None:
        _GUIA = {x["slug"]: x for x in json.loads((RAIZ / "prospectos/guia.json").read_text(encoding="utf-8"))}
    return _GUIA.get(slug, {})


def main():
    ab = {a["slug"]: a for a in json.loads((RAIZ / "prospectos/abogados.json").read_text(encoding="utf-8"))}
    gu = {a["slug"]: a for a in json.loads((RAIZ / "prospectos/guia.json").read_text(encoding="utf-8"))}
    for s in sys.argv[1:]:
        d = PUB / "muestra" / s
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(pagina(ab[s], gu.get(s, {})), encoding="utf-8")
        print("listo", f"/muestra/{s}/")


if __name__ == "__main__":
    main()
