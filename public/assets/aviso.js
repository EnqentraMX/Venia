/* Aviso de bienvenida del panel: se ve una vez al día en cada teléfono mientras esté vigente.
   Para cambiarlo o apagarlo, edita AVISO (fechas, textos). */
(function () {
  var AVISO = {
    id: "navidad-2026",
    desde: "2026-12-13",
    hasta: "2026-12-14",
    hola: "Felices fiestas",
    gracias: "Gracias por ser parte de LicLink",
    grande: "Felices fiestas",
    texto: "Le deseamos unas fiestas llenas de paz y un 2027 lleno de éxito. Es un gusto acompañarle.",
    boton: "Ver mi publicidad",
    respuesta: "¡Felices fiestas! Ya vi mi panel 🎄"
  };
  var P = window.PANEL || {};
  var hoy = new Date(), iso = new Date(hoy - hoy.getTimezoneOffset() * 6e4).toISOString().slice(0, 10);
  if (iso < AVISO.desde || iso > AVISO.hasta) return;
  var clave = "liclink-aviso-" + AVISO.id;
  try { if (localStorage.getItem(clave) === iso && !/[?&]aviso/.test(location.search)) return; } catch (e) {}

  var esc = function (s) { return String(s || "").replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var nombre = P.nombre || "";
  var wa = "https://wa.me/" + (P.wa || "529511836468") + "?text=" + encodeURIComponent(AVISO.respuesta + (nombre ? " — " + nombre : ""));

  var f = document.createElement("div");
  f.className = "av-fondo";
  f.setAttribute("role", "dialog");
  f.setAttribute("aria-label", AVISO.gracias);
  f.innerHTML = '<canvas class="av-lienzo"></canvas><div class="av-caja">' +
    '<div class="av-marca">Lic<b>Link</b></div>' +
    '<div class="av-estrella"><svg viewBox="0 0 24 24"><path d="M12 1.5l2.6 7.2 7.6.3-6 4.7 2.1 7.3L12 16.8 5.7 21l2.1-7.3-6-4.7 7.6-.3z"/></svg></div>' +
    (nombre ? '<p class="av-hola">' + esc(nombre) + "</p>" : "") +
    '<p class="av-gracias">' + esc(AVISO.gracias) + "</p>" +
    '<p class="av-fiestas">' + esc(AVISO.grande) + "</p>" +
    '<div class="av-linea"></div>' +
    '<p class="av-txt">' + esc(AVISO.texto) + "</p>" +
    '<button class="av-btn" type="button">' + esc(AVISO.boton) + "</button>" +
    '<a class="av-resp" href="' + wa + '" target="_blank" rel="noopener">Responder a LicLink 🎄</a>' +
    "</div>";
  document.body.appendChild(f);
  document.documentElement.style.overflow = "hidden";
  requestAnimationFrame(function () { requestAnimationFrame(function () { f.classList.add("on"); }); });

  // Destellos dorados que caen
  var cv = f.querySelector("canvas"), cx = cv.getContext("2d"), parts = [], vivo = true;
  var quieto = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  function tam() { var r = window.devicePixelRatio || 1; cv.width = innerWidth * r; cv.height = innerHeight * r; cx.setTransform(r, 0, 0, r, 0, 0); }
  tam(); addEventListener("resize", tam);
  for (var i = 0; i < 70; i++) parts.push({ x: Math.random() * innerWidth, y: Math.random() * innerHeight, r: Math.random() * 2.2 + .6, v: Math.random() * .6 + .25, d: Math.random() * 6.28, a: Math.random() * .6 + .3 });
  function cuadro() {
    if (!vivo) return;
    cx.clearRect(0, 0, innerWidth, innerHeight);
    parts.forEach(function (p) {
      if (!quieto) { p.y += p.v; p.d += .02; p.x += Math.sin(p.d) * .35; if (p.y > innerHeight + 5) { p.y = -5; p.x = Math.random() * innerWidth; } }
      var g = cx.createRadialGradient(p.x, p.y, 0, p.x, p.y, p.r * 4);
      g.addColorStop(0, "rgba(243,222,166," + p.a + ")"); g.addColorStop(1, "rgba(216,184,116,0)");
      cx.fillStyle = g; cx.beginPath(); cx.arc(p.x, p.y, p.r * 4, 0, 6.28); cx.fill();
    });
    if (!quieto) requestAnimationFrame(cuadro);
  }
  cuadro();

  function cerrar() {
    try { localStorage.setItem(clave, iso); } catch (e) {}
    f.classList.add("fuera");
    document.documentElement.style.overflow = "";
    setTimeout(function () { vivo = false; f.remove(); }, 650);
  }
  f.querySelector(".av-btn").addEventListener("click", cerrar);
})();
