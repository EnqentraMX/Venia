/* LicLink · Guía de abogados. Un solo archivo para portada, listados por ciudad y registro. */
(function () {
  "use strict";
  /* ====== CONFIGURACIÓN ====== */
  // Número de WhatsApp de LicLink (10 dígitos con 52 adelante, ej. "5215512345678"). Aquí llegan registros y clientes sin abogado.
  var LICLINK_WA = "529511836468";
  var CIUDADES = window.CIUDADES || { cdmx: "Ciudad de México", edomex: "Estado de México toluca metepec", guadalajara: "Guadalajara", puebla: "Puebla" };
  var MATERIAS = {
    penal: ["Penal", "Detenciones, denuncias y defensa"],
    familiar: ["Familiar", "Divorcio, pensión y custodia"],
    laboral: ["Laboral", "Despidos y liquidaciones"],
    civil: ["Civil e inmobiliario", "Casas, terrenos, rentas y contratos"],
    mercantil: ["Mercantil", "Pagarés, deudas y cobranza"],
    sucesiones: ["Herencias", "Testamentos e intestados"],
    amparo: ["Amparo", "Contra abusos de autoridad"],
    fiscal: ["Fiscal", "SAT, multas y embargos"],
    agrario: ["Agrario y ambiental", "Ejidos, tierras y medio ambiente"],
    migratorio: ["Migratorio", "Visas, residencia y deportaciones"]
  };
  /* =========================== */

  var $ = function (s, c) { return (c || document).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || document).querySelectorAll(s)); };
  var esc = function (t) { return String(t == null ? "" : t).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var quieto = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var wa = function (num, msg) { return "https://wa.me/" + num + "?text=" + encodeURIComponent(msg); };
  var ok = '<svg viewBox="0 0 24 24"><use href="#i-ok"/></svg>';

  /* Enlaces de WhatsApp a LicLink */
  $$(".js-liclink").forEach(function (a) {
    var msg = a.getAttribute("data-msg") || "Hola, quiero información de LicLink.";
    if (LICLINK_WA) { a.href = wa(LICLINK_WA, msg); a.target = "_blank"; a.rel = "noopener"; }
    else if (!a.getAttribute("href")) a.href = "/para-abogados/#registro";
  });

  /* Burbuja de ayuda: se hace pequeña al bajar para no tapar */
  var ay = $(".ayuda");
  if (ay) addEventListener("scroll", function () { ay.classList.toggle("chica", scrollY > 400); }, { passive: true });

  /* Barra con sombra al bajar */
  var barra = $(".barra");
  if (barra) addEventListener("scroll", function () { barra.classList.toggle("bajo", scrollY > 20); }, { passive: true });

  /* ---------- Portada: buscador ---------- */
  /* ---------- Buscador inteligente: entiende el problema en palabras normales ---------- */
  var PALABRAS = {
    penal: "detuv deten arrest carcel cárcel preso ministerio publico público denuncia delito acusa robo fraude golpe lesion lesión homicid policia policía audiencia fiscalia fiscalía querella violacion violación abuso amenaza",
    familiar: "divorci separa esposo esposa pareja pension pensión alimentos hijo hija niño niña custodia visita convivencia paternidad matrimonio boda violencia familiar adopc",
    laboral: "despid corrier corri trabajo patron patrón jefe finiquito liquidac sueldo salario imss infonavit afore renuncia incapacidad accidente de trabajo horas extra aguinaldo utilidad sindicato",
    civil: "casa terreno propiedad renta rentar inquilino arrendat desalojo escritura predio vecino contrato compraventa construcc hipoteca departamento",
    mercantil: "deuda debe deben pagare pagaré prestamo préstamo cobrar cobranza factura cheque negocio empresa socio tarjeta banco",
    sucesiones: "herencia heredar testamento intestado fallec murio murió difunto sucesion sucesión albacea",
    amparo: "amparo autoridad abuso de autoridad suspension suspensión inconstitucional clausura",
    agrario: "ejido ejidal ejidatario parcela comunero comunal tierra agraria agrario ambiental profepa semarnat forestal bosque tala monte",
    migratorio: "migratorio migracion migración migrante visa visas residencia residente deportacion deportación deportar pasaporte estados unidos usa green card asilo refugiado naturalizacion naturalización extranjero inm papeles",
    fiscal: "sat impuesto hacienda multa embargo fiscal credito fiscal crédito fiscal declaracion declaración"
  };
  var CIUDAD_PAL = { cdmx: "cdmx ciudad de mexico ciudad de méxico df iztapalapa coyoacan coyoacán tlalpan gam gustavo madero iztacalco benito juarez cuauhtemoc", edomex: "edomex estado de mexico estado de méxico neza nezahualcoyotl ecatepec toluca naucalpan tlalnepantla lerma cuautitlan texcoco chalco", guadalajara: "guadalajara jalisco zapopan tlaquepaque tonala tonalá", puebla: "puebla cholula", monterrey: "monterrey nuevo leon nuevo león", queretaro: "queretaro querétaro", tamaulipas: "tamaulipas ciudad victoria cd victoria victoria tampico reynosa matamoros nuevo laredo madero altamira mante", cuernavaca: "cuernavaca morelos jiutepec temixco cuautla emiliano zapata yautepec xochitepec", tabasco: "tabasco villahermosa macuspana cardenas cárdenas comalcalco paraiso paraíso cunduacan cunduacán tenosique centro tabasco", obregon: "obregon obregón ciudad obregon ciudad obregón cajeme navojoa guaymas empalme", veracruz: "veracruz boca del rio boca del río xalapa coatzacoalcos cordoba córdoba orizaba poza rica", cancun: "cancun cancún quintana roo qroo playa del carmen riviera maya", chiapas: "chiapas tuxtla gutierrez gutiérrez tapachula san cristobal cristóbal comitan comitán", hermosillo: "hermosillo sonora son puerto peñasco puerto penasco peñasco penasco sonoyta caborca nogales guaymas",  "gomez-palacio": "gomez palacio gómez palacio durango dgo laguna comarca lagunera lerdo torreon torreón saltillo coahuila san pedro de las colonias", yucatan: "yucatan yucatán merida mérida halacho halachó progreso valladolid", oaxaca: "oaxaca oax oaxaca de juarez oaxaca de juárez juchitan juchitán salina cruz tuxtepec huatulco puerto escondido santa lucia del camino tlaxiaco", campeche: "campeche camp san francisco de campeche ciudad del carmen cd del carmen carmen champoton champotón escarcega escárcega calkini calkiní", torreon: "torreon torreón coahuila coah laguna comarca lagunera matamoros coahuila francisco i madero san pedro de las colonias saltillo", sinaloa: "sinaloa sin culiacan culiacán mazatlan mazatlán los mochis ahome guasave navolato guamuchil guamúchil", tijuana: "tijuana baja california bc mexicali ensenada tecate rosarito", michoacan: "michoacan michoacán mich morelia uruapan zamora lazaro cardenas lázaro cárdenas zitacuaro zitácuaro patzcuaro pátzcuaro apatzingan apatzingán", guerrero: "guerrero gro chilpancingo iguala acapulco taxco zihuatanejo ixtapa", zacatecas: "zacatecas zac fresnillo guadalupe jerez sombrerete rio grande río grande", hidalgo: "hidalgo hgo pachuca tulancingo tula huejutla tizayuca ixmiquilpan tepeji actopan", aguascalientes: "aguascalientes ags jesus maria jesús maría calvillo pabellon pabellón rincon de romos rincón de romos", nayarit: "nayarit nay tepic bahia de banderas bahía de banderas compostela santiago ixcuintla xalisco nuevo vallarta" };
  function adivina(t, dic) {
    t = " " + t.toLowerCase() + " "; var mejor = "", pts = 0;
    Object.keys(dic).forEach(function (k) { var n = 0; dic[k].split(" ").forEach(function (w) { if (w.length > 2 && t.indexOf(w) > -1) n += w.length; }); if (n > pts) { pts = n; mejor = k; } });
    return mejor;
  }
  var bt = $("#bTexto");
  if (bt) bt.addEventListener("input", function () {
    var m = adivina(bt.value, PALABRAS), c = adivina(bt.value, CIUDAD_PAL), sg = $("#bSug");
    if (m) $("#bMateria").value = m;
    if (c) $("#bCiudad").value = c;
    sg.hidden = !m; if (m) sg.textContent = "Te recomendamos: " + MATERIAS[m][0] + (c ? " · " + CIUDADES[c] : "");
  });

  var fb = $("#buscar");
  if (fb) fb.addEventListener("submit", function (e) {
    e.preventDefault();
    var c = $("#bCiudad").value, m = $("#bMateria").value;
    location.href = "/abogados/" + c + "/" + (m ? m + "/" : "");
  });
  $$("[data-atajo]").forEach(function (a) {
    a.addEventListener("click", function (e) {
      e.preventDefault();
      var c = ($("#bCiudad") && $("#bCiudad").value) || "cdmx";
      location.href = "/abogados/" + c + "/" + a.getAttribute("data-atajo") + "/";
    });
  });

  /* ---------- Portada: historia en el teléfono ---------- */
  var chat = $("#chat");
  if (chat) {
    var guion = [
      { t: "yo", x: "Buenas noches. Detuvieron a mi hijo hace una hora 😟 ¿Qué hago?", h: "11:42 p.m.", e: 0 },
      { t: "el", x: "Buenas noches, soy el Lic. Ramírez. Tranquila: ¿en qué Ministerio Público está?", h: "11:44 p.m.", e: 1 },
      { t: "yo", x: "En la agencia de Coyoacán", h: "11:44 p.m." },
      { t: "el", x: "Voy en camino. Que no firme nada hasta que yo llegue.", h: "11:45 p.m." },
      { t: "sep", x: "3 horas después" },
      { t: "yo", x: "Ya está en casa. Gracias, licenciado 🙏", h: "2:51 a.m.", e: 2 }
    ];
    var etapas = $$(".etapas li"), pantalla = $(".pantalla");
    var activa = function (i) { etapas.forEach(function (li, k) { li.classList.toggle("activa", k === i); }); pantalla.classList.toggle("calma", i === 2); };
    var corre = false;
    var reproducir = function () {
      if (corre) return; corre = true;
      chat.innerHTML = ""; activa(0);
      var i = 0;
      var paso = function () {
        if (i >= guion.length) { setTimeout(function () { corre = false; reproducir(); }, 4200); return; }
        var g = guion[i++];
        var poner = function () {
          var d = document.createElement("div");
          d.className = "msg " + g.t;
          d.innerHTML = esc(g.x) + (g.h ? "<time>" + g.h + "</time>" : "");
          chat.appendChild(d);
          while (chat.children.length > 6) chat.removeChild(chat.firstChild);
          if (g.e != null) activa(g.e);
          setTimeout(paso, g.t === "sep" ? 900 : 1500);
        };
        if (g.t === "el") {
          var tp = document.createElement("div"); tp.className = "escribiendo"; tp.innerHTML = "<i></i><i></i><i></i>";
          chat.appendChild(tp); setTimeout(function () { tp.remove(); poner(); }, 1300);
        } else poner();
      };
      paso();
    };
    if (quieto) { guion.forEach(function (g) { var d = document.createElement("div"); d.className = "msg " + g.t; d.innerHTML = esc(g.x) + (g.h ? "<time>" + g.h + "</time>" : ""); chat.appendChild(d); }); activa(2); }
    else if ("IntersectionObserver" in window) new IntersectionObserver(function (es, o) { if (es[0].isIntersecting) { reproducir(); o.disconnect(); } }, { threshold: .3 }).observe(chat);
    else reproducir();
  }

  /* ---------- Listado de ciudad ---------- */
  var lista = $("#lista");
  if (lista) {
    var C = document.body.getAttribute("data-ciudad"), M = document.body.getAttribute("data-materia") || "";
    var nc = CIUDADES[C] || C, nm = M ? MATERIAS[M][0] : "";
    $("#filtros").innerHTML = '<a href="/abogados/' + C + '/" class="' + (M ? "" : "si") + '">Todas</a>' +
      Object.keys(MATERIAS).map(function (k) { return '<a href="/abogados/' + C + "/" + k + '/" class="' + (k === M ? "si" : "") + '">' + MATERIAS[k][0] + "</a>"; }).join("");
    var si = $("#filtros .si"); if (si) si.scrollIntoView({ inline: "center", block: "nearest" });
    var hechas = $$(".ficha", lista);
    if (lista.hasAttribute("data-filas")) { /* página de estado con filas deslizables */ }
    else if (hechas.length) {
      // Las fichas ya vienen en el HTML (así Google las lee). Los destacados se alternan en cada visita para que ninguno quede siempre primero.
      var pr = hechas.filter(function (x) { return x.getAttribute("data-plan") === "premium"; });
      for (var q = pr.length - 1; q > 0; q--) { var z = Math.floor(Math.random() * (q + 1)), tt = pr[q]; pr[q] = pr[z]; pr[z] = tt; }
      pr.slice().reverse().forEach(function (x) { lista.insertBefore(x, lista.firstChild); });
    } else {
      lista.innerHTML = '<div class="vacio"><span class="eti">Estamos creciendo</span><h2>Estamos sumando a los primeros ' + esc(document.body.getAttribute("data-plural") || "abogados") + " en " + esc(nc) + ".</h2>" +
        "<p>Mientras tanto, cuéntanos qué pasó y te orientamos para encontrar abogado. Sin costo para ti.</p>" +
        '<div class="acciones"><a class="btn btn-wa js-ayuda" target="_blank" rel="noopener"><svg viewBox="0 0 24 24" fill="currentColor"><use href="#i-wa"/></svg>Pedir orientación por WhatsApp</a>' +
        '<a class="btn btn-linea" href="/para-abogados/">Soy abogado: quiero aparecer</a></div></div>';
      var ay = $(".js-ayuda");
      if (LICLINK_WA) ay.href = wa(LICLINK_WA, "Hola, busco abogado" + (nm ? " de " + nm.toLowerCase() : "") + " en " + nc + ". Mi caso es: ");
      else ay.href = "/para-abogados/";
    }
  }

  function ficha(a) {
    var prem = a.plan === "premium";
    var tags = (a.materias || []).map(function (k) { return "<span>" + esc((MATERIAS[k] || [k])[0]) + "</span>"; }).join("");
    var foto = a.foto ? '<img src="' + esc(a.foto) + '" alt="" loading="lazy" decoding="async" width="72" height="72">' : '<svg class="bal" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v16M7 20h10M5 7h14M5 7l-3 6a3 3 0 006 0zM19 7l-3 6a3 3 0 006 0z"/></svg>';
    var msg = "Hola, lo encontré en LicLink. Necesito asesoría.";
    var redes = prem ? Object.keys(a.redes || {}).filter(function (k) { return a.redes[k]; }).map(function (k) { return '<a href="' + esc(a.redes[k]) + '" target="_blank" rel="noopener" aria-label="' + k + '"><svg viewBox="0 0 24 24"><use href="#i-' + k + '"/></svg></a>'; }).join("") : "";
    return '<article class="ficha rv' + (prem ? " prem" : "") + '">' +
      '<div class="foto' + (a.logo ? " logo" : "") + '">' + foto + "</div><div>" + (prem ? '<span class="sello-p">Destacado</span>' : "") + "<h3>" + esc(a.nombre) + '</h3><div class="rol">' + esc(a.rol || "") + (CIUDADES[a.ciudad] && (a.rol || "").indexOf(CIUDADES[a.ciudad]) < 0 ? " · " + esc(CIUDADES[a.ciudad]) : "") + "</div>" +
      (a.verificada ? '<span class="ver si"><svg viewBox="0 0 24 24"><use href="#i-ok"/></svg>Cédula profesional verificada</span>' : '<span class="ver no">Datos profesionales registrados</span>') +
      (redes ? '<div class="redes">' + redes + "</div>" : "") +
      '<div class="tags">' + tags + "</div></div>" +
      '<div class="acc">' +
      (prem && a.pagina ? '<a class="btn btn-negro uno" href="' + esc(a.pagina) + '">Ver perfil completo</a>' : "") +
      '<a class="btn btn-wa' + (a.telefono ? "" : " uno") + '" target="_blank" rel="noopener" href="' + wa(a.whatsapp, msg) + '"><svg viewBox="0 0 24 24" fill="currentColor"><use href="#i-wa"/></svg>WhatsApp</a>' +
      (a.telefono ? '<a class="btn btn-linea" href="tel:+52' + esc(a.telefono) + '">Llamar</a>' : "") +
      (prem && a.resena ? '<a class="btn btn-linea uno" target="_blank" rel="noopener" href="' + esc(a.resena) + '">★ Ver y dejar reseñas en Google</a>' : "") +
      "</div></article>";
  }

  /* ---------- Portada: abogados destacados (Premium primero, luego al azar) ---------- */
  var dest = $("#destacados");
  if (dest && !dest.children.length) {
    var g = (window.GUIA || []).slice(), prem = g.filter(function (a) { return a.plan === "premium"; }), resto = g.filter(function (a) { return a.plan !== "premium" && a.foto; });
    for (var i = resto.length - 1; i > 0; i--) { var j = Math.floor(Math.random() * (i + 1)), t = resto[i]; resto[i] = resto[j]; resto[j] = t; }
    var sel = prem.concat(resto).slice(0, 8);
    dest.innerHTML = sel.map(function (a) { return ficha(a).replace(" rv", ""); }).join("");
    dest.closest("section").hidden = !sel.length;
  }

  /* ---------- Portada: pregúntale a un abogado ---------- */
  var pf = $("#pregunta");
  if (pf) {
    var pt = $("#pTexto"), pc = $("#pCuenta");
    pt.addEventListener("input", function () { pc.textContent = pt.value.length + " / 600"; });
    $$("[data-idea]").forEach(function (b) { b.addEventListener("click", function () { pt.value = b.getAttribute("data-idea") + " "; pt.dispatchEvent(new Event("input")); pt.focus(); }); });
  }
  if (pf) pf.addEventListener("submit", function (e) {
    e.preventDefault();
    var t = $("#pTexto").value.trim(); if (!t) return;
    window.open(wa(LICLINK_WA, "Hola, no sé qué abogado necesito (" + CIUDADES[$("#pCiudad").value] + "). Esto es lo que pasó:\n\n" + t), "_blank");
  });

  /* ---------- Registro de abogados ---------- */
  var reg = $("#formRegistro");
  if (reg) {
    $("#rMaterias").innerHTML = Object.keys(MATERIAS).map(function (k) { return '<label><input type="checkbox" value="' + k + '">' + MATERIAS[k][0] + "</label>"; }).join("");
    $$("[data-plan]").forEach(function (b) { b.addEventListener("click", function () { var s = $("#rPlan"); if (s) s.value = b.getAttribute("data-plan"); }); });
    reg.addEventListener("submit", function (e) {
      e.preventDefault();
      var v = function (id) { return ($("#" + id).value || "").trim(); };
      var mats = $$("#rMaterias input:checked").map(function (i) { return MATERIAS[i.value][0]; });
      var txt = ["Hola, quiero aparecer en LicLink.", "• Nombre: " + v("rNombre"), "• Ciudad: " + CIUDADES[v("rCiudad")],
        "• Especialidades: " + (mats.join(", ") || "por definir"), "• WhatsApp: " + v("rWa"), v("rCedula") ? "• Cédula: " + v("rCedula") : "", "• Plan: " + $("#rPlan").selectedOptions[0].text].filter(Boolean).join("\n");
      if (LICLINK_WA) window.open(wa(LICLINK_WA, txt), "_blank");
      else { $("#rAviso").hidden = false; $("#rAviso").textContent = txt; }
    });
  }

  /* ---------- Aparecer al bajar ---------- */
  var objetivos = $$(".rv");
  $$("[data-escalona]").forEach(function (g) { Array.prototype.forEach.call(g.children, function (e, i) { e.classList.add("rv"); e.style.setProperty("--d", Math.min(i, 7) * 70 + "ms"); objetivos.push(e); }); });
  if (!quieto && "IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("si"); io.unobserve(e.target); } }); }, { rootMargin: "0px 0px -8% 0px" });
    objetivos.forEach(function (e) { io.observe(e); });
    setTimeout(function () { $$(".lista .rv").forEach(function (e) { io.observe(e); }); }, 0);
  } else $$(".rv").forEach(function (e) { e.classList.add("si"); });
})();

/* Rotación diaria de abogados Premium en los listados; los Básicos quedan siempre abajo. */
(function () {
  var listas = document.querySelectorAll(".lista");
  if (!listas.length) return;
  var dia = Math.floor((Date.now() - new Date().getTimezoneOffset() * 6e4) / 864e5);
  function rnd(seed) { return function () { seed |= 0; seed = seed + 0x6D2B79F5 | 0; var t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  Array.prototype.forEach.call(listas, function (lista, n) {
    var hijos = Array.prototype.slice.call(lista.children);
    var prem = hijos.filter(function (h) { return h.classList.contains("prem"); });
    var resto = hijos.filter(function (h) { return !h.classList.contains("prem"); });
    if (prem.length < 2) return;
    var r = rnd(dia * 31 + n + location.pathname.length);
    for (var i = prem.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)); var t = prem[i]; prem[i] = prem[j]; prem[j] = t; }
    prem.concat(resto).forEach(function (h) { lista.appendChild(h); });
  });
})();

/* Filas deslizables (página de estado): Premium rotan cada día, flechas y los Destacados avanzan solos. */
(function () {
  var carriles = document.querySelectorAll(".carril");
  if (!carriles.length) return;
  var dia = Math.floor((Date.now() - new Date().getTimezoneOffset() * 6e4) / 864e5);
  function rnd(seed) { return function () { seed |= 0; seed = seed + 0x6D2B79F5 | 0; var t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  /* Sin repetir: cada abogado aparece en una sola fila por día (rota diario). */
  (function () {
    if (carriles.length < 2) return;
    var r = rnd(dia * 7 + 3), sl = function (t) { var b = t.querySelector("[data-slug]"); return b ? b.getAttribute("data-slug") : ""; };
    var baraja = function (a) { for (var i = a.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)); var t = a[i]; a[i] = a[j]; a[j] = t; } return a; };
    var usados = {}, filas = [];
    Array.prototype.forEach.call(carriles, function (c) {
      var tcs = Array.prototype.slice.call(c.querySelectorAll(".tc"));
      if (c.hasAttribute("data-auto")) {
        var k = Math.min(6, Math.max(3, Math.ceil(tcs.length / 3)));
        baraja(tcs).forEach(function (t, i) { if (i < k) usados[sl(t)] = 1; else t.remove(); });
      } else filas.push({ c: c, tcs: tcs, n: 0, cand: tcs.length });
    });
    var porSlug = {};
    filas.forEach(function (f, fi) { f.tcs.forEach(function (t) { var s = sl(t); if (usados[s]) return; (porSlug[s] = porSlug[s] || []).push(fi); }); });
    var asig = {};
    baraja(Object.keys(porSlug)).forEach(function (s) {
      var op = porSlug[s].slice().sort(function (a, b) { return (filas[a].n - filas[b].n) || (filas[a].cand - filas[b].cand) || (r() - .5); });
      asig[s] = op[0]; filas[op[0]].n++;
    });
    filas.forEach(function (f, fi) {
      f.tcs.forEach(function (t) { if (asig[sl(t)] !== fi) t.remove(); });
      if (!f.c.querySelector(".tc")) f.c.closest(".fila").hidden = true;
    });
  })();
  Array.prototype.forEach.call(carriles, function (c, n) {
    var hijos = Array.prototype.slice.call(c.children);
    var prem = hijos.filter(function (h) { return h.classList.contains("prem"); }), resto = hijos.filter(function (h) { return !h.classList.contains("prem"); });
    var r = rnd(dia * 17 + n);
    for (var i = prem.length - 1; i > 0; i--) { var j = Math.floor(r() * (i + 1)); var t = prem[i]; prem[i] = prem[j]; prem[j] = t; }
    prem.concat(resto).forEach(function (h) { c.appendChild(h); });
    var fila = c.closest(".fila"), paso = function () { var t = c.querySelector(".tc"); return t ? t.offsetWidth + 14 : 260; };
    var quieto = 0; function espera(ms) { quieto = Date.now() + (ms || 6000); }
    var ant = fila.querySelector(".fl-ant"), sig = fila.querySelector(".fl-sig");
    function actualiza() { var fin = c.scrollLeft + c.clientWidth >= c.scrollWidth - 4; ant.disabled = c.scrollLeft < 4; sig.disabled = fin && !c.hasAttribute("data-auto"); fila.classList.toggle("sin-fl", c.scrollWidth <= c.clientWidth + 4); }
    ant.onclick = function () { espera(); c.scrollBy({ left: -paso(), behavior: "smooth" }); };
    sig.onclick = function () { espera(); if (c.scrollLeft + c.clientWidth >= c.scrollWidth - 4) c.scrollTo({ left: 0, behavior: "smooth" }); else c.scrollBy({ left: paso(), behavior: "smooth" }); };
    c.addEventListener("scroll", actualiza, { passive: true }); addEventListener("resize", actualiza); actualiza();
    ["touchstart", "pointerdown", "wheel"].forEach(function (ev) { c.addEventListener(ev, function () { espera(); }, { passive: true }); });
    if (c.hasAttribute("data-auto") && !matchMedia("(prefers-reduced-motion: reduce)").matches) {
      setInterval(function () {
        if (Date.now() < quieto || document.hidden || c.scrollWidth <= c.clientWidth + 4) return;
        if (c.scrollLeft + c.clientWidth >= c.scrollWidth - 4) c.scrollTo({ left: 0, behavior: "smooth" }); else c.scrollBy({ left: paso(), behavior: "smooth" });
      }, 3500);
    }
  });
})();
