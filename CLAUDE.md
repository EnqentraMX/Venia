# Notas para Claude — LicLink

## REGLAS ACTUALES (dic 2026) — mandan sobre lo de abajo
- Al dar de alta: NO hacer imagen de estado, flyer ni QR (solo si él los pide). Entregar solo el enlace del perfil + este mensaje (dic 2026), SIN precio y SIN decir "gratis"; personalizar estado/ciudad:
  "¡Hola, Lic. <Nombre>! 👋 Le escribo de LicLink, la guía de abogados de México. / Estamos eligiendo abogados para formar parte de LicLink y queremos que usted esté dentro. Por eso ya le preparamos su perfil: / 👉 <enlace> / *Al unirse a LicLink, tiene un equipo completo trabajando para usted:* / 🌐 *Su propia página profesional*, lista para compartir y hecha para aparecer en Google. / 📍 *Presencia en la guía de <Estado>*, donde las personas buscan abogado por su problema. / 📲 *Clientes directo a su WhatsApp*, sin intermediarios ni comisiones. / 🎨 *Publicidad nueva cada semana*, diseñada para usted y lista para publicar. / 📢 *Difusión en redes sociales* para atraer personas que necesitan un abogado. / 🔐 *Su panel privado*, donde recibe sus diseños y nos pide cambios cuando quiera. / Usted se dedica a sus casos; nosotros nos encargamos de que lo encuentren. / ¿Qué le parece cómo quedó su perfil? 😊"
- **Mensaje OFICIAL (14 dic 2026, 4:10 pm):** quién (Hugo, de LicLink) → problema (conseguir clientes cuesta tiempo y dinero; entre audiencias no queda tiempo) → enlace → promo + 3 ✅ (Google y guía de <Estado>, diseños semanales, WhatsApp directo sin comisiones) → "¿Qué le parece cómo quedó? 😊". Antes, versión aún más corta: "🎁 *Página web, anuncios y difusión en redes: 2 meses por $249.*" → "¿Qué le parece cómo quedó? 😊". En `mensaje()` de wa.py. La versión larga (0 respuestas de 10) era: abre con el problema (sin tiempo para buscar clientes, enero flojo) → página ya preparada → "🎁 *Página web, marketing, difusión y anuncios: 2 meses por $249*" + 4 ✅ → "Sin comisiones ni contratos…" → "¿Qué le parece cómo quedó su página? 😊". Está en `mensaje()` de wa.py; no cambiarlo sin que él lo pida.
- Anterior (11 dic 2026, 4 pm): EXACTAMENTE el del 10 dic que sí vendió — "totalmente gratis para que lo pruebe", 3 ✅ (guía de <Estado>, WhatsApp directo, "Nosotros lo promocionamos durante 2 meses para atraerle clientes") y "Sin costo y sin compromiso. ¿Qué le parece cómo quedó? 😊". Sin mencionar publicidad pagada. Está en `mensaje()` de wa.py; no cambiarlo sin que él lo pida.** Versión anterior (lista de 6 beneficios, 0 respuestas en 20 envíos): "¡Hola, Lic.! 👋 Le escribo de LicLink, la guía de abogados de México. / Estamos eligiendo abogados para formar parte de LicLink y queremos que *<Despacho>* esté dentro, por eso ya le preparamos su perfil: / 👉 <enlace> / *Al unirse a LicLink, tiene un equipo completo trabajando para usted:* / 🌐 Su propia página profesional, lista para compartir y para aparecer en Google / 📍 Presencia en la guía de <Estado>, donde las personas buscan abogado / 📲 Clientes directo a su WhatsApp, sin comisiones / 🎨 Publicidad nueva cada semana para sus redes, 100% personalizada / 📢 Difusión en redes sociales para atraer nuevos clientes / 🔐 Panel privado para pedir cambios, y mucho más. / Usted atiende sus casos; nosotros hacemos que lo encuentren. / ¿Qué le parece cómo quedó? 😊"
  (Versión corta disponible: mismos puntos en una línea cada uno, sin la explicación.) Precio actual de alta que él maneja: $249 y sin mensualidades hasta marzo 2027 — solo si el abogado pregunta.
- **Enlaces de un clic para mandar el mensaje (11 dic 2026):** `python3 herramientas/wa.py <slug> ...` crea `liclink.com.mx/w/<slug>` (abre WhatsApp del abogado con el mensaje oficial ya escrito; noindex, `Disallow: /w/`). Ajustes por abogado (saludo "Lic. Erick", quien "usted", estado, "la": true para abogadas) en `prospectos/wa_ajustes.json`. Cuando pida los mensajes, entregar la lista "Nombre - liclink.com.mx/w/<slug>". **Los enlaces vencen al día siguiente** (dejan de abrir y wa.py los borra en su siguiente corrida) salvo que él pida conservar alguno ("fijo": true).
- Si el abogado dice que sí o pregunta precio: "Precio de lanzamiento: un solo pago de $299 por 3 meses completos: página, guía + Google, promoción, flyers y QR; sin comisiones ni pagos extra."
- Plan Básico: solo ficha en `guia.json` (+ `public/<slug>/logo.jpg` si hay logo), sin página; enlace = `/abogados/<ciudad>/`.
- Pasar a Básico: en abogados.json renombrar slug a `<slug>-premium-pausado`, `estado "borrar"`; en guia.json `plan "basico"`, quitar `pagina` y `resena`; regenerar y borrar todo en `public/<slug>/` menos `logo.jpg`.
- Si un número ya existía y estaba dado de baja, reactivarlo (`estado "vendido"` y volver a poner su ficha en guia.json; el logo se recupera del historial de git).
- Sin ciudad y con número 55/56 → `cdmx` con `otras_ciudades ["edomex"]`. Sin logo usable (marca de agua, foto de modelo) → tarjeta de texto con iniciales.
- Ahorrar tokens: no revisar en navegador salvo que haga falta.

## Colores por abogado (12 dic 2026)
- Campo opcional `"tema"` en abogados.json: `bosque` (verde + arena), `esmeralda`, `marino`, `vino`, `plata`, `negro` (sin campo = dorado normal). Definidos en `TEMAS` de `herramientas/perfil4.py`; solo cambian acentos y fondos oscuros. Idea: ofrecerlo a los que pagan. Ejemplo: `astrea-legal` (bosque, como su tarjeta). Perfiles también aceptan `"tiktok"`.

## Paneles privados (desde 10 dic 2026) — solo abogados que pagan
- Lista en `prospectos/panel.json` (`{"slug": "clave"}`); enlaces en `prospectos/panel_enlaces.txt`. Página: `/panel/<clave>/` (noindex, robots `Disallow: /panel/`). Generador: `herramientas/panel.py` (+ `public/assets/panel.css`, `panel.js`).
- Agregar a alguien: `python3 herramientas/panel.py --agregar <slug>`. Quitar: borrar su línea de panel.json y correr `panel.py`.
- **Publicidad semanal** (él la hace en otro chat; NO la hagas tú salvo que la pida): archivos en `publicidad/<slug>/<AAAA-MM-DD>/` (fecha = domingo en que aparece): imágenes .jpg/.png + `texto.txt` (opcional `<imagen>.txt` por pieza). Para todos: `publicidad/_todos/<fecha>/`. Luego `python3 herramientas/panel.py`, commit y push. Aparece sola ese domingo; antes muestra "Tu primera publicidad llega el domingo…".
- **Publicidad semanal automática (13 dic 2026):** fotos base en `publicidad/_fotos/<fecha>/<clave>.png` (claves en `PIEZAS` de `herramientas/publicidad_semana.py`: mazo, sobre, negocio, llaves, rejas, mesa, manos, caja). `python3 herramientas/publicidad_semana.py <fecha>` arma para cada abogado con panel sus piezas personalizadas (logo, nombre, WhatsApp, enlace; solo las de sus materias) + `.txt` de cada post + `texto.txt` con calendario (1 al día, primero la de fin de año si tiene). Luego `panel.py`, commit y push.
- **Demo para prospectos:** despacho ficticio `despacho-muestra` (Morales Ríos Abogados, estado "propuesta" = noindex y fuera de la guía, WhatsApp = el de LicLink). Perfil: `/despacho-muestra/`. Panel: `/panel/muestra/` — se muestra con el logo, nombre y perfil REALES de JOPA (override en panel.py), aviso "Panel de muestra" y solo 2 piezas de ejemplo con su texto (`publicidad/despacho-muestra/2026-12-06/`: JOPA "No estás sola" y Macías "Los juzgados descansan").
- **Aviso al abrir el panel (13 dic 2026):** `public/assets/aviso.js` + `aviso.css` (cargados por panel.py). Pantalla completa con destellos dorados; se ve 1 vez al día por teléfono entre `desde` y `hasta` (el navideño: solo 13 y 14 dic 2026). Para cambiar el mensaje (p. ej. aviso de pago) edita el objeto `AVISO` (cambia `id` para que lo vuelvan a ver). `?aviso` en la URL lo fuerza. Botón "Responder a LicLink" abre WhatsApp con "Ya vi mi panel" = forma de saber quién lo vio.
- El panel tiene: publicidad (descargar/compartir/copiar texto, semanas anteriores), su perfil + QR, y "Pedidos y sugerencias" que abre WhatsApp a LicLink (529511836468).

## Quién y cómo
- Proyecto de un emprendedor **sin experiencia en programación**. Háblale en español sencillo, sin jerga. Tú haces todo lo técnico; él solo manda datos e imágenes y copia los textos que le das.
- **LicLink — "la guía de abogados de México"** (estilo Doctoralia). La gente busca abogado por ciudad y materia y le escribe directo por WhatsApp. Los abogados pagan suscripción.
- Dominio: **https://liclink.com.mx** (comprado en GoDaddy, DNS en Cloudflare). El sitio se publica solo: cada `git push` a `main` de `EnqentraMX/Venia` lo despliega un Worker de Cloudflare llamado "liclink" (tarda ~1–2 min). Netlify ya no se usa; `netlify.toml` solo redirige todo a liclink.com.mx.
- Commits: `git -c user.name="LicLink" -c user.email="noreply@anthropic.com" commit` (más las líneas de atribución que indique el sistema).
- Sitio estático, sin frameworks ni pasos de compilación. `public/` se publica tal cual.

## Planes y precios (actualizado 26 nov 2026)
- **Básico:** $99 de alta + $49 al mes.
- **Premium:** **$499 de alta** + $149 al mes. "Socios fundadores" conservan ese precio mientras sigan activos.
- **Promoción de lanzamiento: NO se cobran mensualidades hasta marzo de 2027** (la primera mensualidad se cobra en marzo 2027). Solo se cobra el alta.
- Meta de él: llenar primero **CDMX y Estado de México hasta 100 abogados**, después pasar al siguiente estado.

## Flujo típico: "da de alta a este abogado"
Él manda capturas de Facebook (logo, banner, anuncio) y datos (teléfono, ciudad, materias, redes).
1. Crea `public/<slug>/` y guarda las imágenes (con PIL desde los adjuntos):
   - `logo.jpg` (cuadrado ~1000px). Si el logo tiene fondo negro con bordes/rayos de luz grises, límpialo (oscurece lo casi negro y recorta al contenido) para que no se vea un cuadro.
   - `foto.jpg` si hay **foto real** del abogado. **Nunca uses fotos de modelos/bancos de imágenes** de sus anuncios.
2. Agrega su entrada a `prospectos/abogados.json` (copia la estructura de uno parecido, p. ej. `yulieth-alejandra` con foto o `servicio-juridico-sp` con logo). Campos clave: `slug, nombre, despacho, sufijo, despacho_largo, titulo, iniciales, foto, logo (bool), imagen_vista, fondo_logo, plantilla "v2", estilo "claro", ciudad, telefono, telefonos_extra [{numero, whatsapp}], direccion, referencia, correo, facebook, instagram, descripcion, modalidad, horario, nota_horario, portada [3 líneas], texto_portada, frase, compromisos, situaciones [{texto, urgente}], areas [{nombre, icono, texto, puntos}], equipo [{nombre, rol}], estado "vendido", plan "premium"|"basico", alta, fuente`.
   - Costo de consulta (opcional, solo si el abogado lo da): `"consultas": [{"modo": "Asesoría por WhatsApp", "precio": 0}, {"modo": "Asesoría presencial", "precio": 500, "unidad": "la hora"}]` (precio 0 = Gratis). En `guia.json` pon `"consulta": "Consulta desde $300"` o `"Asesoría gratis por WhatsApp"`.
   - Iconos válidos: `familia, maletin, escudo, documento, edificio, acuerdo, balanza, lupa`.
   - Horario 24/7: cada día `["00:00","23:59"]`.
   - Usa SOLO datos que él dio; no inventes direcciones, cédulas ni teléfonos.
3. Agrega su ficha a `prospectos/guia.json` (`slug, nombre, rol, ciudad, materias, plan, foto, logo, fondo, iniciales, whatsapp "52…", telefono, verificada false, pagina, redes, estado "activo", alta, vence, pago`).
   - Ciudades: `cdmx, edomex, guadalajara, puebla, monterrey, tijuana, leon, chihuahua, san-luis-potosi, los-cabos, yucatan, queretaro, gomez-palacio, hermosillo, chiapas, cancun, veracruz, obregon, tabasco, tamaulipas, cuernavaca, oaxaca, campeche, torreon` (+ `otras_ciudades`). Para agregar una ciudad nueva: `CIUDADES` en `herramientas/guia.py`, `CIUDADES_GUIA` en `herramientas/generar.py` y `CIUDAD_PAL` en `public/assets/guia.js`.
   - Materias: `penal, familiar, laboral, civil, mercantil, sucesiones, amparo, fiscal, agrario, migratorio`.
4. Genera:
   ```
   cd /home/claude/venia-repo   (o donde esté clonado)
   python3 herramientas/generar.py          # perfiles + qr.png de cada uno
   python3 herramientas/compartir.py <slug> # vista previa al compartir (compartir.png)
   python3 herramientas/guia.py             # guía, listados, sitemap
   ```
5. Revisa en teléfono:
   ```
   (python3 -m http.server 8097 -d public >/dev/null 2>&1 &); sleep 1.5
   python3 herramientas/revisar_v2.py <slug>   # capturas en capturas/v2_<slug>_1.png
   ```
   Mira también `public/<slug>/compartir.png`.
6. Commit + push.
7. Imagen para su estado con QR:
   ```
   python3 herramientas/estado.py <slug> --titulo "Frase con <em>parte dorada.</em>" --chips "Penal,Familiar,Civil"
   ```
   Para que se vea llamativa (como la de Morningstar) pasa SIEMPRE: `--etiqueta "NOMBRE · CIUDAD"`, un `--titulo` largo de 2–3 líneas con buena parte en `<em>` dorado (p. ej. "Defensa jurídica estratégica. <em>Resultados con integridad.</em>"), 4–6 `--chips` y un `--info "Ciudad<br>frase gancho"`. Si la foto real tiene fondo revuelto (letreros, salón), usa `--modo logo` para que salga en tarjeta con marco dorado.
   Sale en `estados/Estado-<Slug>.png` y comprueba el QR. Modo `foto` si tiene foto real, `logo` si no (automático según `"logo"`). Míralo antes de enviarlo con SendUserFile.
7b. Flyer para su Facebook (1080×1350, crema, con su WhatsApp y QR):
   ```
   python3 herramientas/flyer.py <slug> --titulo "Frase <em>dorada.</em>" --servicios "A,B,C,D,E,F" --etiqueta "MÉRIDA · ATENCIÓN 24/7"
   ```
   Sale en `estados/Flyer-<Slug>.png`.
7c. Flyer estilo despacho (oscuro/dorado, más impactante, el que prefiere él):
   ```
   python3 herramientas/flyer_despacho.py <slug> --titulo "¿Detuvieron a un familiar?" --dorado "Cada hora cuenta." --sub "..." --servicios "A,B,C,D"
   ```
   Título = dolor del cliente + frase dorada concreta. Sale en `estados/Flyer-Despacho-<Slug>.png`.
8. Entrégale: el enlace `https://liclink.com.mx/<slug>/`, la imagen del estado y el **texto de muestra** (abajo).

Otros pedidos frecuentes:
- **"Da de baja"** (por teléfono o nombre): en `abogados.json` pon `"estado": "borrar"`; en `guia.json` quita su ficha. Regenera todo y haz push.
- **"Activar premium"**: `plan: "premium"` en ambos archivos.
- Cambiar logo, número o promoción: edita el JSON y regenera.

## Textos que funcionan (él copia y pega)
- **Mensaje de prospección** (el que sí vende, ~1 de cada 6): cercano, nada invasivo, que despierte curiosidad, **sin precio**. Idea central: *"Lic., ya no busque clientes. Nosotros lo hacemos por usted. Sea parte de LicLink…"*. Que diga que le conseguimos/atraemos clientes, pero sin prometer resultados garantizados.
- **Texto de muestra** — formato que él prefiere (nov 2026): cada punto en una frase completa y **personalizada con lo real de su perfil** (su estado/ciudad en la guía y en Google, "con su foto/logo, sus servicios, su horario…, sus N números" solo si es cierto). Ejemplo:
  "⚖️ Aparece en la guía de abogados de Yucatán, donde la gente busca abogado por ciudad y por materia. / 📲 Sus clientes le escriben directo a su WhatsApp con un solo toque, sin intermediarios. / ⭐ Perfil Premium destacado, con su foto, sus servicios, su horario 24/7 y sus 3 números. / 🔎 Su perfil está hecho para aparecer en Google cuando alguien busca abogado en Mérida. / 📢 Nosotros promocionamos la guía para atraerle clientes. / 🖼️ Incluye su código QR para estados y redes." Cierre: "*Plan Premium: $499 de alta y sin mensualidades hasta marzo de 2027.* Después, $149 al mes; como socio fundador conserva ese precio mientras siga activo. Si le gusta, se lo dejo activo hoy mismo. Si quiere cambiar algo, dígame y lo ajustamos."
- Formato anterior (más corto), con emojis:
  saludo + enlace → "Lo que gana con su espacio en LicLink":
  - ⚖️ aparece en la guía de su estado
  - 📲 clientes le escriben directo a su WhatsApp
  - ⭐ perfil Premium destacado
  - 🔎 hecho para aparecer en Google
  - 📢 nosotros promocionamos la guía
  - 🖼️ incluye QR para estados

  Después: "Plan Premium: $499 de alta y sin mensualidades hasta marzo de 2027; después $149 al mes. Como socio fundador conserva ese precio mientras siga activo." y "Si le gusta, se lo dejo activo hoy mismo…". Trata de "usted" al abogado.
- **Texto para que el abogado suba su imagen/flyer** (formato que él pidió, promociona LicLink): "⚖️ <dolor del cliente>? <frase concreta>. / En <Despacho> te <qué hacen, servicios clave y zona>. / Orgullosamente Despacho Destacado en LicLink, la guía de abogados de México ⭐ / 📲 Escríbenos por WhatsApp: 55-4849-9539 / 👉 liclink.com.mx/<slug>". Corto, sin listas largas ni hashtags.
- Textos dentro de las páginas (para clientes): de tú, verbo primero en botones.

## Perfil estilo app (v4, oficial desde 10 dic 2026)
- `herramientas/perfil4.py` + `public/assets/perfil4.css`/`perfil4.js`. `generar.py` lo usa con `USAR_V4 = True` (False = volver a v3). Muestras sin indexar: `python3 herramientas/perfil4.py <slug>` → `/muestra/<slug>/`.
- Orden: barra (se vuelve crema al bajar) → portada baja con la frase (`portada`) que se escribe sola y se queda → foto/logo redondo con luz dorada (tocar = ver grande) + llamar, WhatsApp → nombre + sello Destacado → franja de datos útiles (solo reales: 24/7 o Abierto/Cerrado, consulta, en línea/presencial, zonas, teléfonos; nunca "Áreas" ni relleno) → bio → caja oscura "¿Qué te pasó?" (ejemplos de `situaciones` que se escriben y borran, empiezan cuando termina la portada; botón "Enviar por WhatsApp") → pestañas que saltan: Servicios (con iconos), Costos, Cómo funciona, Contacto (teléfonos, mapa solo si la dirección tiene número) → cierre "Tu caso merece la mejor defensa" → pie.
- **Inicio estilo app (OFICIAL desde 10 dic 2026):** `herramientas/inicio4.py` + `inicio4.html` + `public/assets/inicio4.css/js` → `public/index.html` (lo llama guia.py con `INICIO_V4 = True`; False = volver a inicio3). Reutiliza PAL/EJ/TIPS de inicio3.html. Barra abajo (Inicio · Buscar · Soy abogado; él NO quiere "Guardados" ni ❤️), titular que se escribe solo, caja con ejemplos, texto "Encuentra a tu abogado en 3 pasos" (qué es LicLink + 3 pasos), luego UNA FILA POR MATERIA (Penal, Familiar, Laboral, Civil, Mercantil…, 3–8 fichas cada una, avanzan solas cada 4.2 s); cada abogado aparece en una sola fila, reparto distinto cada día (JS `pinta()` en inicio4.js); fichas con nombre, zona, frase, datos reales (consulta, 24/7, en línea) y botones, calculadora, consejo, guías, "Busca por materia" (iconos) justo después de las filas, luego calculadora, consejo, guías, preguntas, para abogados, pie con aviso de privacidad.
- **Frases de tarjetas** (`frase` en abogados.json): todas distintas. `python3 herramientas/frases.py` cambia las repetidas o genéricas por frases del banco por materia (sin prometer resultados). Correrlo después de dar de alta varios.
- 10 dic 2026: se dieron de baja 202 perfiles con logo de iniciales generado (`prospectos/depurados-2026-12-10.json`).

## Estilo visual (diseño v3, 18 nov 2026; perfiles ya en v4)
- **Perfiles:** `herramientas/v3.py` (landing de cada abogado: portada con foto o logo en tarjeta dorada, pestañas, caja "Cuéntanos brevemente qué te pasó" (texto libre + ejemplos de sus situaciones que llenan la caja; abre WhatsApp con "Mi caso: …"), servicios desplegables, costos, mapa de Google, barra fija de WhatsApp; en computadora dos columnas con tarjeta fija). `generar.py` lo usa solo para los perfiles `plantilla: "v2"` (`USAR_V3 = True`). Estilos: `public/assets/v3.css` + `perfil3.css`.
- Logos de perfil con "luz LED" dorada que recorre el contorno (`.led` en perfil3.css, vuelta cada 6 s).
- **Inicio:** `herramientas/inicio3.html` + `inicio3.py` (lo llama `guia.py`, `INICIO_V3 = True`): "Cuéntanos qué pasó" con detección de materia por palabras clave, destacados Premium que corren solos (y se pueden mover con el dedo o con flechas ‹ ›) y cambian de orden cada día, consejo legal del día, situaciones (+ "Otro asunto"), guías, confianza, preguntas frecuentes.
- Colores originales: crema `#f5efe4`, tinta `#15120e`, oro `#b08a45`/`#d8b874`. Tipografía: **Plus Jakarta Sans** (la original; él rechazó serif tipo Lexia, Caslon y Gloock). Fuentes servidas desde `public/assets/fuentes/`.
- Los CSS llevan `?v=hash` (el sitio cachea /assets 1 h; sin versión el celular muestra diseño viejo).
- Diseño anterior (v2) respaldado en `respaldo/diseno-anterior/` (cómo volver: LEEME.md). `/nuevo/` redirige a `/` (`public/_redirects`).
- Listados, guías, para-abogados y legales siguen generándose con `guia.py` + `guia.css`, pero `public/assets/unifica3.css` les da el look v3 (franja oscura con brillo dorado, tarjetas redondeadas, botones píldora).
- **Calculadora de finiquito/liquidación**: `herramientas/calculadora.py` → `/calculadora-finiquito/` (la llama guia.py). Salario mínimo 2026: $315.04 general, $440.87 frontera norte (actualizar cada enero). Su botón manda al inicio con `?caso=laboral&texto=...` y el inicio abre la recomendación de abogados laborales.
- Vista previa al compartir (`compartir.png`, 1200×630): crema, logo grande con marco dorado a la derecha.
- Imagen de estado: oscura, sello dorado "★ DESPACHO DESTACADO", tarjeta crema con QR.
- **Rediseño 22 nov 2026** (tras analizar Doctoralia, Top Doctors, Louverdi, Jusbrasil, Avvo, elAbogado): inicio en orden portada (titular más chico + selector de *estado* dentro de la caja) → Cómo funciona (3 pasos + línea "Abogados en N estados · 10 materias · Sin comisiones") → Destacados → Busca por materia (tarjetas que muestran abogados del estado ahí mismo) → calculadora → consejo + guías → confianza → preguntas → para abogados → pie con estados y materias. Destacados, materias, guías, preguntas (con FAQPage) y pie van **escritos en el HTML** desde `inicio3.py` para que Google los lea. Se quitaron la cinta de materias, "¿Qué te pasó?" y el cierre "Actuar a tiempo" (repetían).
- **Página de cada estado** (`/abogados/<ciudad>/`): filas deslizables estilo Airbnb (`tarjeta_html`/`fila_html` en guia.py, CSS en unifica3.css, JS al final de guia.js): primero "Destacados en <estado>" (solo Premium, avanza solo cada 3.5 s), luego una fila por materia con "Ver todos →". **Sin repetir**: cada día (JS en guia.js) Destacados toma 3–6 Premium al azar y cada abogado restante aparece en UNA sola fila de sus materias (balanceado; filas vacías se ocultan). Las filas son `<section class="fila">` y llevan `padding:0` para no dejar huecos. Las páginas por materia (`/abogados/<ciudad>/<materia>/`) siguen como lista completa.
- **Listados por ciudad/materia:** los Premium rotan de orden cada día (JS al final de `public/assets/guia.js`); los Básicos siempre abajo.
- **Temporada navideña** (`public/assets/temporada.css` + `temporada.js`, cargados en inicio, perfiles, listados/guías y calculadora): cinta vino con texto dorado "Felices fiestas…", destellos dorados que caen y brillo vino en portadas oscuras. Se activa sola del 25 nov al 6 ene (fechas en temporada.js); `?sin-temporada` en la URL la apaga para ver el sitio normal.
- **Nunca mostrar cuántos abogados hay** (en ninguna página). Solo estados/municipios por ahora: **no** agregar municipios hasta que haya más abogados.
- Para abogados: planes en dos tarjetas de precio + tabla comparativa (`planes_html`); "sin contratos" aparece una vez en "Lo que nos hace distintos".
- Fichas Básico sin foto/logo muestran una balanza dorada (no iniciales). En perfiles v3, "Atiende" muestra solo 2 materias.
- Ideas aprobadas para después: caja de preguntas al abogado (enlace privado por WhatsApp para responder, moderación) y contador de visitas/clics para reportes; ambas requieren base de datos en Cloudflare (D1) en el Worker "liclink".

## Pendientes que él tiene (recuérdaselos si viene al caso)
- Borrar o redesplegar el sitio viejo de Netlify (salía duplicado en Google).
- Dar de alta liclink.com.mx en Google Search Console y mandar `sitemap.xml`.
- Cloudflare Web Analytics para reportes de visitas por abogado.
- Verificar cédulas; nombre legal en el aviso de privacidad; cobro (Mercado Pago); correo de contacto.
