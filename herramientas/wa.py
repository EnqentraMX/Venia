#!/usr/bin/env python3
"""Enlaces cortos para mandar el mensaje de prospección por WhatsApp.

Crea public/w/<slug>/index.html: al abrir liclink.com.mx/w/<slug> se abre
WhatsApp con el chat del abogado y el mensaje oficial ya escrito.

Uso:
  python3 herramientas/wa.py <slug> [<slug> ...]
  Los enlaces sirven hoy y mañana; cada vez que se corre, borra los vencidos
  (salvo "fijo": true en wa_ajustes.json).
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
            "Sabemos que entre audiencias y expedientes casi no queda tiempo para buscar clientes, y que enero suele ser un mes flojo. "
            "Por eso armamos una promoción para que su despacho se mantenga visible sin que usted tenga que hacer nada.\n\n"
            f"Ya le preparamos su página para que la vea:\n👉 https://liclink.com.mx/{slug}/\n\n"
            "🎁 *Página web, marketing, difusión y anuncios: 2 meses por $249*\n"
            "✅ Su página profesional, lista para compartir y aparecer en Google\n"
            f"✅ Presencia en la guía de abogados de {estado}\n"
            "✅ Diseños nuevos cada semana para sus redes, con su nombre y WhatsApp\n"
            "✅ Difusión en redes para atraer personas que necesitan abogado\n\n"
            "Sin comisiones ni contratos: los clientes le escriben directo a su WhatsApp.\n\n"
            "¿Qué le parece cómo quedó su página? 😊")


def pagina(slug):
    import datetime, zoneinfo
    g = guia[slug]
    url = f"https://wa.me/{g['whatsapp']}?text=" + up.quote(mensaje(slug))
    hoy = datetime.datetime.now(zoneinfo.ZoneInfo("America/Mexico_City")).date()
    vence = (hoy + datetime.timedelta(days=1)).isoformat()  # sirve hoy y mañana; luego se borra
    return f"""<!doctype html><html lang="es"><head><meta charset="utf-8">
<meta name="robots" content="noindex,nofollow"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Abriendo WhatsApp…</title></head>
<body style="font-family:sans-serif;text-align:center;padding:40px">
<p id="m">Abriendo WhatsApp…</p><p><a id="a" href="#" style="display:none">Toca aquí si no se abre</a></p>
<script>
var u={json.dumps(url)},v="{vence}";
var h=new Date().toLocaleDateString("en-CA",{{timeZone:"America/Mexico_City"}});
if(h<=v){{var a=document.getElementById("a");a.href=u;a.style.display="inline";location.replace(u);}}
else{{document.getElementById("m").textContent="Este enlace ya venció.";}}
</script></body></html>"""


def borrar_vencidos():
    """Borra public/w/<slug> creados antes de ayer (vencidos)."""
    import datetime, zoneinfo, re, shutil
    hoy = datetime.datetime.now(zoneinfo.ZoneInfo("America/Mexico_City")).date().isoformat()
    base = os.path.join(RAIZ, "public/w")
    if not os.path.isdir(base):
        return
    for s in os.listdir(base):
        f = os.path.join(base, s, "index.html")
        m = re.search(r'v="(\d{4}-\d{2}-\d{2})"', open(f).read()) if os.path.exists(f) else None
        if s in ajustes and ajustes[s].get("fijo"):
            continue
        if not m or m.group(1) < hoy:
            shutil.rmtree(os.path.join(base, s))
            print("borrado (vencido):", s)


if __name__ == "__main__":
    borrar_vencidos()
    for s in sys.argv[1:]:
        d = os.path.join(RAIZ, "public/w", s)
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, "index.html"), "w").write(pagina(s))
        print(f"{guia[s]['nombre']} - liclink.com.mx/w/{s}")
