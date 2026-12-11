(function(){
 var P=window.PF,$=function(s){return document.querySelector(s)};
 function toast(t){var e=$("#toast");e.textContent=t;e.classList.add("on");setTimeout(function(){e.classList.remove("on")},2000)}
 // barra superior y barra fija según scroll
 var bar=$(".pf-bar"),fija=$(".pf-fija"),acc=$(".pf-acc");
 function sc(){var y=scrollY;bar.classList.toggle("sc",y>190);var r=acc.getBoundingClientRect();var cr=document.querySelector(".pf-caso").getBoundingClientRect();fija.classList.toggle("on",r.bottom<54&&(cr.bottom<60||cr.top>innerHeight))}
 addEventListener("scroll",sc,{passive:true});sc();
 // pestañas
 document.querySelectorAll("#tabs button").forEach(function(b){b.onclick=function(){
  document.querySelectorAll("#tabs button").forEach(function(x){x.classList.toggle("on",x===b)});
  document.querySelectorAll(".pf-panel").forEach(function(p){p.classList.toggle("on",p.id==="p-"+b.dataset.p)});
  var t=$("#tabs").offsetTop-54;if(scrollY>t)scrollTo({top:t,behavior:"smooth"});
 }});
 // bio: toca para ver completa
 var bio=$("#bio");if(bio)bio.onclick=function(){bio.classList.toggle("abierta")};
 // guardar (en el celular)
 var k="liclink-guardados",g=[];try{g=JSON.parse(localStorage.getItem(k)||"[]")}catch(e){}
 var bg=$("#bGuardar");function pinta(){bg.classList.toggle("on",g.indexOf(P.slug)>-1)}pinta();
 bg.onclick=function(){var i=g.indexOf(P.slug);if(i>-1){g.splice(i,1);toast("Quitado de guardados")}else{g.push(P.slug);toast("Guardado en tu celular")}try{localStorage.setItem(k,JSON.stringify(g))}catch(e){}pinta()};
 // compartir
 $("#bComp").onclick=function(){var d={title:P.nombre+" · LicLink",url:location.href.replace("/muestra/","/")};
  if(navigator.share)navigator.share(d).catch(function(){});else{navigator.clipboard&&navigator.clipboard.writeText(d.url);toast("Enlace copiado")}};
 // caso
 var ta=$("#caso");document.querySelectorAll(".chip").forEach(function(c){c.onclick=function(){ta.value=c.textContent;ta.focus()}});
 $("#bCaso").onclick=function(){var t=ta.value.trim();if(!t){ta.focus();return toast("Escribe brevemente tu caso")}
  window.open("https://wa.me/"+P.wa+"?text="+encodeURIComponent("Hola, vi su perfil en LicLink. Mi caso: "+t),"_blank","noopener")};
 // abierto ahora (si tiene horario que no es 24/7)
 var ab=$("#abierto");if(ab&&P.horario){var d=["domingo","lunes","martes","miercoles","jueves","viernes","sabado"][new Date().getDay()],h=P.horario[d],n=new Date(),hm=("0"+n.getHours()).slice(-2)+":"+("0"+n.getMinutes()).slice(-2);
  ab.textContent=h&&hm>=h[0]&&hm<=h[1]?"Abierto ahora · cierra "+h[1]:"Cerrado ahora"}
})();
