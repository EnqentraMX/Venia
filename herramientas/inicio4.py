"""Inicio v4 (estilo app) — OFICIAL desde 10 dic 2026 (lo llama guia.py). Genera public/index.html.
Reutiliza los datos y el buscador (PAL, clasifica) del inicio v3.
    python3 herramientas/inicio4.py
"""
import hashlib, json, pathlib, re
from html import escape as e

RAIZ = pathlib.Path(__file__).resolve().parent.parent
PUB = RAIZ / "public"
g = json.loads((RAIZ / "prospectos/guia.json").read_text(encoding="utf-8"))
ab = {a["slug"]: a for a in json.loads((RAIZ / "prospectos/abogados.json").read_text(encoding="utf-8"))}
src = (RAIZ / "herramientas/guia.py").read_text(encoding="utf-8")
ns = {}
for nombre in ("CIUDADES", "MATERIAS", "ICONOS"):
    exec(re.search(nombre + r" = \{.*?\n\}\n" if nombre != "CIUDADES" else r"CIUDADES = \{.*?\}\n", src, re.S).group(0), ns)
CIU = {k: v[0] for k, v in ns["CIUDADES"].items()}
MATS, ICONOS = ns["MATERIAS"], ns["ICONOS"]

L = []
for a in g:
    if a.get("estado") != "activo": continue
    x = ab.get(a["slug"], {})
    L.append({"s": a["slug"], "n": a["nombre"], "r": a.get("rol", ""), "c": a["ciudad"], "oc": a.get("otras_ciudades", []),
              "m": a.get("materias", []), "p": a["plan"], "f": a.get("foto", ""), "l": bool(a.get("logo")), "bg": a.get("fondo") or x.get("fondo_logo") or "#15120e",
              "i": a.get("iniciales", ""), "w": a.get("whatsapp", ""), "u": a.get("pagina", "") or f"/{a['slug']}/",
              "q": a.get("consulta", ""), "fr": x.get("frase", ""),
              "h": bool(x.get("horario")) and all(v and v[0] == "00:00" and v[1] >= "23:59" for v in x["horario"].values()) and len(x["horario"]) == 7,
              "en": bool(re.search(r"virtual|whatsapp|l[ií]nea|videollamada", " ".join(c["modo"].lower() for c in x.get("consultas", [])))),
              "z": (x.get("modalidad", "").replace("Atención en ", "") if x.get("modalidad", "").startswith("Atención en ") else ""),
              "lc": re.sub(r",.*", "", x.get("ciudad", "")) or CIU.get(a["ciudad"], "")})
ciu = {k: v for k, v in CIU.items() if any(a["c"] == k or k in a["oc"] for a in L)}
cuenta = lambda k: sum(1 for a in L if a["c"] == k or k in a["oc"])
c0 = max(ciu, key=cuenta)

gns = {}
exec((RAIZ / "herramientas/guias_legales.py").read_text(encoding="utf-8"), gns)
GUIAS = [{"s": x["slug"], "t": x["titulo"], "d": x["resumen"], "m": x["materia"]} for x in gns["GUIAS"]]

# --- partes escritas en el HTML (Google las lee) ---
prem = [a for a in L if a["p"] == "premium"]
prem.sort(key=lambda a: (not (a["c"] == c0 or c0 in a["oc"]), a["n"]))

def circulo(a):
    st = (f"background-color:{a['bg']};background-size:80%;" if a["l"] else "") + f"background-image:url('{a['f']}')" if a["f"] else ""
    corto = re.sub(r"^(Lic\.|Licda\.|Mtra\.|Mtro\.)\s*", "", a["n"])
    return f'<a class="hi" href="{a["u"]}"><span class="hi-led"><span class="hi-f" style="{st}"></span></span><b>{e(corto)}</b></a>'

def tarjeta(a):
    st = (f"background-color:{a['bg']};" if a["l"] else "") + f"background-image:url('{a['f']}')" if a["f"] else ""
    MC = {"sucesiones": "herencias"}
    tags = " · ".join(e(MC.get(m, m).capitalize()) for m in a["m"][:2])
    return (f'<article class="tc"><a class="tc-img{" lg" if a["l"] else ""}" href="{a["u"]}" style="{st}"><span class="tc-s">★ Destacado</span></a>'
            f'<a class="tc-n" href="{a["u"]}">{e(a["n"])}</a><p>{tags}</p>' + (f'<p class="tc-q">{e(a["q"])}</p>' if a["q"] else "") + '</article>')

MC = {"sucesiones": "herencias"}
def ficha(a):
    st = (f"background-color:{a['bg']};background-size:82%;" if a["l"] else "") + f"background-image:url('{a['f']}')" if a["f"] else ""
    mat = MATS.get(a["m"][0], (a["m"][0],))[0] if a["m"] else "Abogado"
    otras = " · ".join(MATS.get(m, (m,))[0] for m in a["m"][1:3])
    datos = "".join(f"<li>{e(t)}</li>" for t in [a["q"], "Atiende 24/7" if a["h"] else "", "Asesoría en línea" if a["en"] else ""] if t)
    wa = f"https://wa.me/{a['w']}?text=Hola%2C%20lo%20encontr%C3%A9%20en%20LicLink.%20Necesito%20asesor%C3%ADa."
    return (f'<article class="fi"><div class="fi-mat"><b>{e(mat)}</b>{("<span>+ " + e(otras) + "</span>") if otras else ""}</div>'
            f'<a class="fi-cab" href="{a["u"]}"><span class="fi-av" style="{st}"></span><span><b>{e(a["n"])}</b><small>{e(a["lc"])}{" · ★ Destacado" if a["p"]=="premium" else ""}</small></span></a>'
            + (f'<q>{e(a["fr"])}</q>' if a["fr"] else "") + (f'<ul>{datos}</ul>' if datos else "")
            + f'<div class="fi-acc"><a class="b2" href="{a["u"]}">Ver perfil</a><a class="b1" target="_blank" rel="noopener" href="{wa}">WhatsApp</a></div></article>')
FICHAS = "".join(ficha(a) for a in prem[:10])
MATS_H = "".join(f'<a class="mt" data-mat="{k}" href="/abogados/{c0}/{k}/"><span><svg viewBox="0 0 24 24">{ICONOS[k]}</svg></span><b>{e(v[0])}</b></a>' for k, v in MATS.items())
GUIAS_H = "".join(f'<a class="gu" href="/guias/{x["s"]}/"><small>{e(MATS.get(x["m"], (x["m"],))[0])}</small><b>{e(x["t"])}</b><span>Leer guía →</span></a>' for x in GUIAS)
FAQ = [("¿Cuánto me cuesta usar LicLink?", "Nada. Buscar y escribirle a un abogado es gratis. Tú acuerdas sus honorarios directamente con él."),
       ("¿LicLink cobra comisión por mi caso?", "No. Hablas directo con el abogado por WhatsApp o por teléfono, sin intermediarios."),
       ("¿Qué pasa con lo que le cuento al abogado?", "Tu mensaje va directo a su WhatsApp. LicLink no guarda ni lee tu caso."),
       ("¿LicLink me da asesoría legal?", "No. LicLink te ayuda a encontrar y contactar abogados. La asesoría la da cada abogado.")]
FAQ_H = "".join(f'<details class="fq"><summary>{e(p)}</summary><p>{e(r)}</p></details>' for p, r in FAQ)
PIE_EDOS = "".join(f'<a href="/abogados/{k}/">{e(v)}</a>' for k, v in CIU.items() if k in ciu)
PIE_MATS = "".join(f'<a href="/abogados/{c0}/{k}/">{e(v[0])}</a>' for k, v in MATS.items())

# JS del buscador del inicio v3 (PAL, EJ, TIPS) — se reutiliza tal cual
h3 = (RAIZ / "herramientas/inicio3.html").read_text(encoding="utf-8")
def bloque(nombre):
    m = re.search(r"const " + nombre + r"=.*?;\n(?=const |/\*|function |let )", h3, re.S)
    return m.group(0)
JS_BASE = bloque("MAT") + bloque("PAL") + bloque("EJ") + bloque("TIPS")

ver = hashlib.md5((PUB / "assets/inicio4.css").read_bytes() + (PUB / "assets/inicio4.js").read_bytes()).hexdigest()[:8]
H = (RAIZ / "herramientas/inicio4.html").read_text(encoding="utf-8")
for k, v in {"__FICHAS__": FICHAS, "__MATERIAS__": MATS_H, "__GUIAS__": GUIAS_H, "__FAQ__": FAQ_H,
             "__PIE_EDOS__": PIE_EDOS, "__FAQLD__": json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": p, "acceptedAnswer": {"@type": "Answer", "text": r}} for p, r in FAQ]}, ensure_ascii=False),
             "__TEMP__": hashlib.md5(b"".join((PUB / "assets" / f).read_bytes() for f in ("temporada.css", "temporada.js"))).hexdigest()[:8],
             "__OGV__": hashlib.md5((PUB / "assets/liclink-compartir.png").read_bytes()).hexdigest()[:8], "__PIE_MATS__": PIE_MATS, "__C0__": c0, "__CIUDAD0__": e(CIU[c0]), "__V__": ver,
             "/*DATOS*/": "const AB=" + json.dumps(L, ensure_ascii=False) + ";const CIU=" + json.dumps(ciu, ensure_ascii=False) + ";\n" + JS_BASE}.items():
    H = H.replace(k, v)
(PUB / "index.html").write_text(H, encoding="utf-8")
import shutil; shutil.rmtree(PUB / "muestra/inicio", ignore_errors=True)
print("Inicio v4 listo:", len(L), "abogados")
