(function(){
 var P=window.PF,$=function(s){return document.querySelector(s)};
 function toast(t){var e=$("#toast");e.textContent=t;e.classList.add("on");setTimeout(function(){e.classList.remove("on")},2000)}
 // barra superior y barra fija según scroll
 var bar=$(".pf-bar"),fija=$(".pf-fija"),acc=$(".pf-acc");
 function sc(){var y=scrollY;bar.classList.toggle("sc",y>190);var r=acc.getBoundingClientRect();var cr=document.querySelector(".pf-caso").getBoundingClientRect();var ci=document.querySelector(".pf-cierre").getBoundingClientRect();fija.classList.toggle("on",r.bottom<54&&(cr.bottom<60||cr.top>innerHeight)&&ci.top>innerHeight-40)}
 addEventListener("scroll",sc,{passive:true});sc();
 // atrás: si vienen de LicLink, regresa a donde estaban
 var at=$("#bAtras");if(at&&document.referrer.indexOf(location.host)>-1&&history.length>1)at.onclick=function(e){e.preventDefault();history.back()};
 // pestañas: saltan a cada parte y se marcan al bajar
 var tbs=[].slice.call(document.querySelectorAll("#tabs button"));
 tbs.forEach(function(b){b.onclick=function(){var el=$("#p-"+b.dataset.p);scrollTo({top:el.getBoundingClientRect().top+scrollY-104,behavior:"smooth"})}});
 function spy(){var act=tbs[0];tbs.forEach(function(b){if($("#p-"+b.dataset.p).getBoundingClientRect().top<140)act=b});tbs.forEach(function(b){b.classList.toggle("on",b===act)})}
 addEventListener("scroll",spy,{passive:true});
 // tocar la foto para verla grande
 var fo=$("#foto");$(".pf-av").onclick=function(){fo.hidden=false};fo.onclick=function(){fo.hidden=true};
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
document.querySelectorAll(".chip").forEach(function(c){c.onclick=function(){ta.value=c.textContent;ta.focus()}});
 $("#bCaso").onclick=function(){var t=ta.value.trim();if(!t){ta.focus();return toast("Escribe brevemente tu caso")}
  window.open("https://wa.me/"+P.wa+"?text="+encodeURIComponent("Hola, vi su perfil en LicLink. Mi caso: "+t),"_blank","noopener")};
 var ta=$("#caso");
 var reduce=matchMedia("(prefers-reduced-motion: reduce)").matches;
 // portada: la frase se escribe sola y se queda
 var fr=$("#frase");if(fr&&!reduce){var nodos=[];fr.childNodes.forEach(function(n){nodos.push({em:n.nodeName==="EM",t:n.textContent})});fr.innerHTML="";
  var cur=document.createElement("i");cur.className="cur";var ni=0,ci=0,act=null;
  fr.appendChild(cur);
  (function paso(){if(ni>=nodos.length){fr.classList.add("listo");setTimeout(arrancaCaja,500);return}var n=nodos[ni];
   if(!act){act=n.em?document.createElement("em"):document.createTextNode("");fr.insertBefore(act,cur)}
   act.textContent+=n.t[ci++];if(ci>=n.t.length){ni++;ci=0;act=null}setTimeout(paso,ci===1&&ni===0?350:38)})()}
 // caja: ejemplos que se escriben y se borran
 function arrancaCaja(){var ej=P.ejemplos||[];if(ta&&ej.length){if(reduce){ta.placeholder="Ej. "+ej[0]+"…"}else{var ei=0,k2=0,borra=false,pausa=0;
  (function tw(){if(ta.value){ta.placeholder="Escribe tu caso…";return setTimeout(tw,800)}
   var f="Ej. "+ej[ei];if(pausa){pausa--;return setTimeout(tw,100)}
   if(!borra){k2++;ta.placeholder=f.slice(0,k2)+"▍";if(k2>=f.length){borra=true;pausa=18}}
   else{k2-=2;ta.placeholder=f.slice(0,Math.max(k2,0))+"▍";if(k2<=4){borra=false;k2=3;ei=(ei+1)%ej.length;pausa=3}}
   setTimeout(tw,borra?22:55)})()}}}
 if(!fr||reduce)arrancaCaja();
 // abierto ahora (si tiene horario que no es 24/7)
 var ab=$("#abVal");if(ab&&P.horario){var at=$("#abTxt");var d=["domingo","lunes","martes","miercoles","jueves","viernes","sabado"][new Date().getDay()],h=P.horario[d],n=new Date(),hm=("0"+n.getHours()).slice(-2)+":"+("0"+n.getMinutes()).slice(-2);
  if(h&&hm>=h[0]&&hm<=h[1]){ab.innerHTML='<span class="ok">Abierto</span>';at.textContent="Cierra "+h[1]}else{ab.textContent="Cerrado";at.textContent="Escríbele y te responde"}}
})();
