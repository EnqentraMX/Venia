#!/usr/bin/env python3
"""Enlaces cortos para mandar el mensaje de prospección por WhatsApp.

Crea public/w/<slug>/index.html: al abrir liclink.com.mx/w/<slug> se abre
WhatsApp con el chat del abogado y el mensaje oficial ya escrito.

Uso:
  python3 herramientas/wa.py <slug> [<slug> ...]
  Opcional por abogado en prospectos/wa_ajustes.json:
    {"<slug>": {"saludo": "Lic. Erick", "quien": "usted", "estado": "Michoacán", "la": true}}
"""
import json, sys, os, html, urllib.parse as up

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "herramientas"))
from guia import CIUDADES  # noqa: E402

guia = {x["slug"]: x for x in json.load(open(os.path.join(RAIZ, "prospectos/guia.json")))}
aj_path = os.path.join(RAIZ, "prospectos/wa_ajustes.json")
ajustes = json.load(open(aj_path)) if os.path.exists(aj_path) else {}


def mensaje(slug):
    g = guia[slug]
    a = ajustes.get(slug, {})
    saludo = a.get("saludo", "Lic.")
    quien = a.get("quien", f"*{g['nombre']}*")
    q = "usted" if quien == "usted" else quien
    estado = a.get("estado") or CIUDADES.get(g["ciudad"], (g["ciudad"],))[0]
    lo = "la" if a.get("la") else "lo"
    return (f"¡Hola, {saludo}! 👋 Le escribo de LicLink, la guía de abogados de México.\n\n"
            f"Estamos eligiendo abogados para formar parte de LicLink y queremos que {q} esté dentro, "
            f"por eso ya le preparamos su perfil:\n👉 https://liclink.com.mx/{slug}/\n\n"
            "*Al unirse a LicLink, tiene un equipo completo trabajando para usted:*\n\n"
            "🌐 Su propia página profesional, lista para compartir y para aparecer en Google\n"
            f"📍 Presencia en la guía de {estado}, donde las personas buscan abogado\n"
            "📲 Clientes directo a su WhatsApp, sin comisiones\n"
            "🎨 Publicidad nueva cada semana para sus redes, 100% personalizada\n"
            "📢 Difusión en redes sociales para atraer nuevos clientes\n"
            "🔐 Panel privado para pedir cambios, y mucho más.\n\n"
            f"Usted atiende sus casos; nosotros hacemos que {lo} encuentren.\n"
            "¿Qué le parece cómo quedó? 😊")


def pagina(slug):
    g = guia[slug]
    url = f"https://wa.me/{g['whatsapp']}?text=" + up.quote(mensaje(slug))
    u = html.escape(url, quote=True)
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8">
<meta name="robots" content="noindex,nofollow"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Abriendo WhatsApp…</title><meta http-equiv="refresh" content="0;url={u}">
<script>location.replace({json.dumps(url)});</script></head>
<body style="font-family:sans-serif;text-align:center;padding:40px">
<p>Abriendo WhatsApp…</p><p><a href="{u}">Toca aquí si no se abre</a></p></body></html>"""


if __name__ == "__main__":
    for s in sys.argv[1:]:
        d = os.path.join(RAIZ, "public/w", s)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w").write(pagina(s))
        print(f"{guia[s]['nombre']} - liclink.com.mx/w/{s}")
