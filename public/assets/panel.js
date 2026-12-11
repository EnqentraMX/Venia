/* Panel privado: muestra la publicidad cuya fecha (domingo) ya llegó. */
(function () {
  var P = window.PANEL, $ = function (s) { return document.querySelector(s); };
  var esc = function (s) { return String(s || "").replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); };
  var meses = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"];
  function fechaTxt(f) { var p = f.split("-"); return +p[2] + " de " + meses[+p[1] - 1]; }
  var hoy = new Date(), hoyIso = new Date(hoy - hoy.getTimezoneOffset() * 6e4).toISOString().slice(0, 10);
  var listas = P.semanas.filter(function (s) { return s.fecha <= hoyIso; });
  function toast(t) { var e = $("#toast"); e.textContent = t; e.classList.add("on"); setTimeout(function () { e.classList.remove("on"); }, 2200); }
  function copiar(t, msg) { (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).then(function () { toast(msg || "Copiado"); }, function () { prompt("Copia el texto:", t); }); }
  function piezas(s) {
    return '<div class="pn-piezas">' + s.piezas.map(function (p, i) {
      var url = s.fecha + "/" + p.img.split("/").pop(), nombre = "LicLink-" + s.fecha + "-" + (i + 1) + "." + p.img.split(".").pop();
      return '<div class="pz"><img src="' + esc(p.img.split("/").slice(-2).join("/")) + '" alt="Publicidad ' + (i + 1) + '" loading="lazy">' +
        '<div class="acc"><a class="btn btn-tinta" href="' + esc(url) + '" download="' + nombre + '">Descargar</a><button class="btn btn-oro" data-comp="' + esc(url) + '" data-n="' + nombre + '" data-t="' + esc(p.texto || s.texto) + '">Compartir</button></div>' +
        (p.texto ? '<div class="pn-texto" style="margin:0 14px 14px"><b>Texto</b><pre>' + esc(p.texto) + '</pre><button class="btn btn-linea" data-copia="' + esc(p.texto) + '">Copiar texto</button></div>' : "") + "</div>";
    }).join("") + "</div>" + (s.texto ? '<div class="pn-texto"><b>Texto para publicar</b><pre>' + esc(s.texto) + '</pre><button class="btn btn-linea" data-copia="' + esc(s.texto) + '">Copiar texto</button></div>' : "");
  }
  if (listas.length) {
    $("#semAct").textContent = "Semana del " + fechaTxt(listas[0].fecha);
    $("#actual").innerHTML = piezas(listas[0]);
    if (listas.length > 1) {
      $("#antSec").hidden = false;
      $("#anteriores").innerHTML = '<div class="ant">' + listas.slice(1).map(function (s) { return "<details><summary>Semana del " + fechaTxt(s.fecha) + "</summary>" + piezas(s) + "</details>"; }).join("") + "</div>";
    }
  } else {
    var d = new Date(hoy); d.setDate(d.getDate() + ((7 - d.getDay()) % 7 || 7));
    var prox = P.semanas.filter(function (s) { return s.fecha > hoyIso; }).map(function (s) { return s.fecha; }).sort()[0];
    $("#actual").innerHTML = '<div class="pn-vacio"><b>Tu primera publicidad llega el domingo ' + (prox ? fechaTxt(prox) : d.getDate() + " de " + meses[d.getMonth()]) + '.</b><p>Cada domingo aparece aquí, lista para descargar y publicar en tu Facebook y tu estado de WhatsApp.</p></div>';
  }
  document.addEventListener("click", function (ev) {
    var b = ev.target.closest("[data-copia]"); if (b) return copiar(b.getAttribute("data-copia"), "Texto copiado");
    var c = ev.target.closest("[data-comp]");
    if (c) {
      var url = c.getAttribute("data-comp"), t = c.getAttribute("data-t") || "";
      fetch(url).then(function (r) { return r.blob(); }).then(function (bl) {
        var f = new File([bl], c.getAttribute("data-n"), { type: bl.type });
        if (navigator.canShare && navigator.canShare({ files: [f] })) return navigator.share({ files: [f], text: t });
        var a = document.createElement("a"); a.href = url; a.download = c.getAttribute("data-n"); a.click(); if (t) copiar(t, "Imagen descargada y texto copiado");
      }).catch(function () {});
    }
  });
  $("#bCopiaPerfil").onclick = function () { copiar(P.perfil, "Enlace copiado"); };
  var tipo = "";
  document.querySelectorAll("#tipos button").forEach(function (b) { b.onclick = function () { tipo = b.classList.contains("on") ? "" : b.getAttribute("data-t"); document.querySelectorAll("#tipos button").forEach(function (x) { x.classList.toggle("on", x === b && !!tipo); }); $("#pedido").focus(); }; });
  $("#bPedido").onclick = function () {
    var t = $("#pedido").value.trim();
    if (!t && !tipo) { $("#pedido").focus(); return toast("Escribe tu pedido o sugerencia"); }
    var msg = "Hola LicLink, soy " + P.nombre + " (panel). " + (tipo ? tipo + ": " : "") + t;
    window.open("https://wa.me/" + P.wa + "?text=" + encodeURIComponent(msg), "_blank", "noopener");
  };
})();
