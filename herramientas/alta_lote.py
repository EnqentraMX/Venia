"""Alta en lote de perfiles Premium muestra (despachos encontrados en Google Maps + Facebook).
Uso: python3 herramientas/alta_lote.py prospectos/busqueda/lote-AAAA-MM-DD.json
Cada renglón del lote: {nombre, telefono, direccion, colonia, alcaldia, ciudad ("cdmx"|"edomex"), materias[], facebook, web}
Solo usa datos públicos del despacho; los textos son generales por materia (sin años, cifras ni reseñas inventadas).
"""
import json, re, sys, pathlib, unicodedata
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from emblema import emblema

RAIZ = pathlib.Path(__file__).resolve().parent.parent
import datetime
HOY = datetime.date.today().isoformat()

AREAS = {
    "penal": ("Derecho penal", "escudo", "Defensa y asesoría en asuntos penales.",
              ["Detenciones", "Carpetas de investigación", "Audiencias", "Denuncias y querellas"]),
    "familiar": ("Derecho familiar", "familia", "Soluciones para tu familia, con trato cercano.",
                 ["Divorcios", "Pensión alimenticia", "Guarda y custodia", "Convivencias"]),
    "laboral": ("Derecho laboral", "maletin", "Defensa de tus derechos en el trabajo.",
                ["Despido injustificado", "Finiquito y liquidación", "Conciliación laboral", "Demandas laborales"]),
    "civil": ("Derecho civil", "documento", "Protege tu patrimonio y tus contratos.",
              ["Contratos", "Arrendamiento", "Juicios civiles", "Propiedades"]),
    "mercantil": ("Derecho mercantil", "edificio", "Asesoría legal para negocios y cobranza.",
                  ["Cobranza y pagarés", "Contratos mercantiles", "Juicios mercantiles", "Asesoría a empresas"]),
    "fiscal": ("Derecho fiscal", "lupa", "Asesoría frente al SAT y en temas fiscales.",
               ["Requerimientos del SAT", "Créditos fiscales", "Defensa fiscal", "Cumplimiento"]),
    "migratorio": ("Derecho migratorio", "documento", "Trámites y defensa migratoria en México.",
               ["Residencia temporal y permanente", "Visas", "Regularización migratoria", "Naturalización"]),
    "amparo": ("Juicio de amparo", "balanza", "Protección de tus derechos frente a la autoridad.",
               ["Amparo directo", "Amparo indirecto", "Suspensiones"]),
    "sucesiones": ("Sucesiones", "acuerdo", "Herencias y testamentos en orden.",
                   ["Juicios sucesorios", "Testamentos", "Intestados"]),
}
SITUACIONES = {
    "penal": [("Detuvieron a un familiar", True), ("Tengo una carpeta de investigación", True)],
    "familiar": [("Me quiero divorciar", False), ("Necesito pensión alimenticia", False)],
    "laboral": [("Me despidieron sin pagarme", True), ("Quiero saber cuánto me toca de finiquito", False)],
    "civil": [("Tengo un problema con un inquilino o un contrato", False), ("Tengo un problema con una propiedad", False)],
    "mercantil": [("Me deben dinero (pagaré o factura)", False), ("Necesito asesoría para mi negocio", False)],
    "amparo": [("Necesito un amparo", True)],
    "fiscal": [("Tengo un problema con el SAT", True)],
    "migratorio": [("Necesito arreglar mi situación migratoria", False)],
    "sucesiones": [("Necesito arreglar una herencia", False)],
}
NOMBRE_MAT = {"penal": "penales", "familiar": "familiares", "laboral": "laborales", "civil": "civiles",
              "mercantil": "mercantiles", "amparo": "de amparo", "fiscal": "fiscales", "migratorio": "migratorios", "sucesiones": "sucesorios"}


def slugify(t):
    t = unicodedata.normalize("NFKD", t).encode("ascii", "ignore").decode().lower()
    t = re.sub(r"\b(s\.?\s?c\.?|s\.?a\.?|despacho juridico|despacho|bufete|abogados?|y asociados|asociados)\b", " ", t)
    t = re.sub(r"[^a-z0-9]+", "-", t).strip("-")
    return t or "despacho"


def iniciales(n):
    pal = [p for p in re.findall(r"[A-Za-zÁÉÍÓÚÑáéíóúñ]+", n)
           if p.lower() not in {"y", "de", "del", "la", "las", "los", "abogados", "abogado", "despacho", "juridico",
                                 "jurídico", "bufete", "asociados", "sc", "lic", "legal", "firma"}]
    return ("".join(p[0] for p in pal[:2]) or n[:2]).upper()


def lista(m):
    m = [NOMBRE_MAT[x] for x in m]
    return m[0] if len(m) == 1 else ", ".join(m[:-1]) + " y " + m[-1]


def entrada(d, slug):
    mats = d["materias"]
    d.setdefault("alcaldia", "CDMX" if d["ciudad"] == "cdmx" else "Edomex")
    zona = f'{d["colonia"]}, {d["alcaldia"]}' if d.get("colonia") else d["alcaldia"]
    ciudad_txt = {"cdmx": "Ciudad de México", "edomex": "Estado de México", "puebla": "Puebla", "guadalajara": "Guadalajara, Jalisco"}.get(d["ciudad"], d["ciudad"].title())
    ini = iniciales(d["nombre"])
    asuntos = lista(mats)
    situ = [{"texto": t, "urgente": u} for m in mats for t, u in SITUACIONES[m]][:6]
    areas = [{"nombre": AREAS[m][0], "icono": AREAS[m][1], "texto": AREAS[m][2], "puntos": AREAS[m][3]} for m in mats]
    a = {
        "slug": slug, "nombre": d["nombre"], "despacho": d["nombre"], "sufijo": "Despacho jurídico",
        "despacho_largo": f'{d["nombre"]} | Abogados en ' + (ciudad_txt if d["alcaldia"] in ("CDMX", "Edomex", "Puebla", "Guadalajara") else f'{d["alcaldia"]}, {ciudad_txt}'),
        "titulo": "Despacho jurídico", "iniciales": ini,
        "foto": "logo.jpg", "logo": True, "imagen_vista": "logo.jpg", "fondo_logo": "#15120e",
        "plantilla": "v2", "estilo": "claro",
        "ciudad": ciudad_txt if d["alcaldia"] in ("CDMX", "Edomex", "Puebla", "Guadalajara") else f'{d["alcaldia"]}, {ciudad_txt}',
        "telefono": d["telefono"], "telefonos_extra": [{"numero": x, "whatsapp": True} for x in d.get("extra", [])],
        "direccion": d.get("direccion", ""),
        "facebook": d["facebook"],
        "referencia": f'{d["nombre"]}: asuntos {asuntos} en {zona}, {ciudad_txt}.',
        "descripcion": f'{d["nombre"]} es un despacho jurídico ubicado en {zona}, {ciudad_txt}. '
                       f'Atiende asuntos {asuntos}. Escríbenos por WhatsApp, cuéntanos tu caso y te orientamos sobre los pasos a seguir.',
        "portada": [f"Asuntos {asuntos.split(' y ')[0] if len(mats) > 2 else asuntos}", f"en {d['alcaldia']},", "con atención directa."],
        "texto_portada": f'Despacho jurídico en {zona}. Cuéntanos tu caso por WhatsApp.',
        "frase": f"Asuntos {asuntos} atendidos con seriedad.",
        "compromisos": ["Atención directa por WhatsApp", ("Atención en " + d['alcaldia']), "Te explicamos tu caso con claridad"],
        "situaciones": situ, "areas": areas,
        "estado": "vendido", "plan": "premium", "alta": HOY,
        "fuente": d.get("fuente", f"Google Maps y Facebook (muestra Premium), {HOY}"),
    }
    if d.get("web"):
        a["web"] = "https://" + d["web"].replace("https://", "").replace("http://", "")
    g = {
        "slug": slug, "nombre": d["nombre"],
        "rol": f'{", ".join(AREAS[m][0].replace("Derecho ", "").replace("Juicio de ", "") for m in mats[:3]).capitalize()} · {d["alcaldia"] if d["alcaldia"] in ("CDMX", "Edomex", "Puebla", "Guadalajara") else d["alcaldia"] + ", " + ("CDMX" if d["ciudad"] == "cdmx" else "Edomex")}',
        "ciudad": d["ciudad"], **({"otras_ciudades": d["otras"]} if d.get("otras") else {}), "materias": mats, "plan": "premium",
        "foto": f"/{slug}/logo.jpg", "logo": True, "fondo": "#15120e", "iniciales": ini,
        "whatsapp": "52" + d["telefono"], "telefono": d["telefono"],
        "verificada": False, "verificada_fecha": "", "pagina": f"/{slug}/",
        "redes": {"facebook": d["facebook"]}, "resena": "",
        "estado": "activo", "alta": HOY, "vence": "", "pago": "pendiente",
    }
    return a, g, ini


def main(ruta):
    lote = json.load(open(ruta, encoding="utf-8"))
    A = json.load(open(RAIZ / "prospectos/abogados.json", encoding="utf-8"))
    G = json.load(open(RAIZ / "prospectos/guia.json", encoding="utf-8"))
    usados = {x["slug"] for x in A} | {x["slug"] for x in G}
    tels = {re.sub(r"\D", "", x.get("telefono") or "")[-10:] for x in A + G}
    hechos = []
    for d in lote:
        d["telefono"] = re.sub(r"\D", "", d["telefono"])[-10:]
        if d["telefono"] in tels:
            print("REPETIDO, se salta:", d["nombre"]); continue
        base = d.get("slug") or slugify(d["nombre"]); slug = base; i = 2
        while slug in usados:
            slug = f"{base}-{i}"; i += 1
        usados.add(slug); tels.add(d["telefono"])
        a, g, ini = entrada(d, slug)
        if d.get("logo_src"):
            from PIL import Image
            im = Image.open(d["logo_src"]).convert("RGB"); w, h = im.size; m = min(w, h)
            im = im.crop(((w-m)//2, (h-m)//2, (w-m)//2+m, (h-m)//2+m)).resize((1000, 1000), Image.LANCZOS)
            (RAIZ / "public" / slug).mkdir(parents=True, exist_ok=True); im.save(RAIZ / "public" / slug / "logo.jpg", quality=90)
        else:
            emblema(slug, ini)
        A.append(a); G.append(g); hechos.append(slug)
    json.dump(A, open(RAIZ / "prospectos/abogados.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    json.dump(G, open(RAIZ / "prospectos/guia.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("\n".join(hechos))


if __name__ == "__main__":
    main(sys.argv[1])
