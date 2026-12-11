"""Da a cada abogado una frase distinta (la que sale en su tarjeta del inicio).
Solo cambia frases repetidas o genéricas ("…atendidos con seriedad"). No promete resultados ni inventa datos.
    python3 herramientas/frases.py
"""
import json, pathlib, re, collections, hashlib
RAIZ = pathlib.Path(__file__).resolve().parent.parent
F = {
 "penal": ["Si detienen a un familiar, cada hora cuenta: te orientamos desde el primer momento.",
  "Defensa penal clara y cercana, de la denuncia a la sentencia.",
  "Te explicamos tu situación penal sin rodeos y con estrategia.",
  "Acompañamiento penal para ti y tu familia en los momentos difíciles.",
  "¿Te citaron o te denunciaron? No declares sin antes hablar con nosotros.",
  "Defensa penal con estrategia, discreción y trato humano.",
  "Tu libertad merece una defensa seria y preparada.",
  "Te acompañamos ante el Ministerio Público y en cada audiencia.",
  "Atención penal urgente: escríbenos y te decimos qué hacer.",
  "Defendemos tus derechos desde la primera llamada."],
 "familiar": ["Divorcio, pensión o custodia: te acompañamos con respeto y claridad.",
  "Protegemos lo más importante: tu familia y tus hijos.",
  "Asuntos familiares tratados con empatía y discreción.",
  "Te ayudamos a cerrar etapas difíciles de la mejor manera.",
  "Pensión alimenticia y convivencia: hacemos valer los derechos de tus hijos.",
  "Divorcios con orientación clara, sin pleitos innecesarios.",
  "Escuchamos tu historia y te explicamos tus opciones.",
  "Acompañamiento familiar cercano, paso a paso."],
 "laboral": ["¿Te despidieron? Revisamos lo que te corresponde por ley.",
  "Defendemos tu trabajo, tu salario y tu liquidación.",
  "Finiquitos, liquidaciones y despidos: te orientamos paso a paso.",
  "No firmes nada sin asesoría: revisamos tu caso laboral.",
  "Asesoría laboral para trabajadores y patrones.",
  "Hacemos valer tus derechos laborales con claridad."],
 "civil": ["Rentas, contratos y propiedades: cuidamos tu patrimonio.",
  "¿Te demandaron o quieres demandar? Te explicamos tus opciones.",
  "Protegemos tu casa, tu terreno y tus contratos.",
  "Resolvemos conflictos civiles con estrategia y orden.",
  "Escrituras, arrendamientos y juicios civiles con atención directa.",
  "Tu patrimonio en buenas manos.",
  "Te ayudamos a recuperar lo que es tuyo.",
  "Asuntos civiles explicados en palabras claras."],
 "mercantil": ["Cobra lo que te deben: pagarés, cheques y contratos.",
  "Protegemos tu negocio con asesoría legal clara.",
  "Contratos y cobranza para que tu empresa trabaje tranquila.",
  "Asesoría mercantil para emprendedores y empresas.",
  "¿Un cliente no te paga? Te decimos cómo recuperarlo.",
  "Respaldo legal para cada decisión de tu negocio."],
 "sucesiones": ["Herencias y testamentos sin conflictos innecesarios.",
  "Te guiamos para recibir lo que te corresponde por herencia.",
  "Haz tu testamento y protege a los tuyos.",
  "Juicios sucesorios explicados paso a paso."],
 "amparo": ["Cuando una autoridad te afecta, el amparo te protege.",
  "Defendemos tus derechos frente a cualquier autoridad.",
  "Amparos con estrategia y a tiempo.",
  "Si una autoridad abusa, no estás solo."],
 "fiscal": ["Problemas con el SAT: te ayudamos a responder a tiempo.",
  "Asesoría fiscal para personas y empresas.",
  "Créditos fiscales y multas: revisamos tus opciones."],
 "migratorio": ["Trámites migratorios con orientación clara.",
  "Te acompañamos en tu proceso migratorio.",
  "Visas, residencias y regularización: te orientamos."],
 "agrario": ["Ejidos, parcelas y tierras: defendemos tu patrimonio.",
  "Asesoría agraria clara para ejidatarios y comuneros."],
}
GEN = ["Asesoría legal clara y cercana para tu caso.", "Te escuchamos y te explicamos tus opciones.",
       "Atención jurídica directa, sin intermediarios.", "Resolvemos tus dudas legales con claridad."]

def main():
    pa = RAIZ / "prospectos/abogados.json"; pg = RAIZ / "prospectos/guia.json"
    ab = json.loads(pa.read_text(encoding="utf-8")); gu = {g["slug"]: g for g in json.loads(pg.read_text(encoding="utf-8"))}
    vivos = [a for a in ab if a["estado"] == "vendido"]
    cuenta = collections.Counter(a.get("frase", "") for a in vivos)
    usadas = {a.get("frase", "") for a in vivos if cuenta[a.get("frase", "")] == 1 and not re.search(r"con seriedad", a.get("frase", ""))}
    cambios = 0
    for a in sorted(vivos, key=lambda a: hashlib.md5(a["slug"].encode()).hexdigest()):
        f = a.get("frase", "")
        if f and cuenta[f] == 1 and not re.search(r"con seriedad", f): continue
        mats = gu.get(a["slug"], {}).get("materias", []) or ["civil"]
        opciones = [x for m in mats for x in F.get(m, [])] + GEN
        nueva = next((x for x in opciones if x not in usadas), None)
        if not nueva:
            zona = re.sub(r",.*", "", a.get("ciudad", "")) or "tu ciudad"
            nueva = next((x[:-1] + f" en {zona}." for x in opciones if x[:-1] + f" en {zona}." not in usadas), opciones[0])
        usadas.add(nueva); a["frase"] = nueva; cambios += 1
    pa.write_text(json.dumps(ab, ensure_ascii=False, indent=2), encoding="utf-8")
    print("frases cambiadas:", cambios, "| repetidas ahora:", sum(1 for f, n in collections.Counter(a["frase"] for a in vivos).items() if n > 1))

if __name__ == "__main__":
    main()
