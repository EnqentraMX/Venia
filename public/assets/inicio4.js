/* Inicio v4 (estilo app). Datos en AB, CIU, MAT, PAL, EJ, TIPS (vienen en la página). */
(function(){
const $=s=>document.querySelector(s),esc=s=>String(s||"").replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
const reduce=matchMedia("(prefers-reduced-motion: reduce)").matches;
const DIA=Math.floor((Date.now()-new Date().getTimezoneOffset()*6e4)/864e5);
function rnd(seed){return()=>{seed|=0;seed=seed+0x6D2B79F5|0;let t=Math.imul(seed^seed>>>15,1|seed);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function mezcla(arr,seed){const r=rnd(seed),a=[...arr];for(let i=a.length-1;i>0;i--){const j=Math.floor(r()*(i+1));[a[i],a[j]]=[a[j],a[i]]}return a}
const enC=c=>AB.filter(a=>a.c===c||(a.oc||[]).includes(c));
let ciudad=(()=>{try{return localStorage.getItem("ll_c")}catch(e){return null}})();
if(!CIU[ciudad])ciudad=Object.keys(CIU).sort((a,b)=>enC(b).length-enC(a).length)[0];
const fondo=a=>a.f?(a.l?`background:${a.bg} url('${a.f}') center/78% no-repeat`:`background-image:url('${a.f}')`):"";
const wa=(a,m)=>"https://wa.me/"+a.w+"?text="+encodeURIComponent("Hola, lo encontré en LicLink. "+(m||"Necesito asesoría."));
const corto=n=>n.replace(/^(Lic\.|Licda\.|Mtra\.|Mtro\.)\s*/,"");

/* Estado */
function ponCiudad(){$("#tEdo").textContent=CIU[ciudad];$("#verEdo").href="/abogados/"+ciudad+"/";
 document.querySelectorAll("[data-mat]").forEach(a=>a.href="/abogados/"+ciudad+"/"+a.dataset.mat+"/")}
const hoja=$("#hoja"),velo=$("#velo");
function abre(html){$("#hojaC").innerHTML=html;velo.classList.add("on");hoja.classList.add("on")}
function cierra(){velo.classList.remove("on");hoja.classList.remove("on")}
velo.onclick=cierra;
$("#bEdo").onclick=()=>{abre(`<h3>¿Dónde <span>estás?</span></h3>`+Object.entries(CIU).sort((a,b)=>enC(b[0]).length-enC(a[0]).length).map(([k,v])=>`<div class="lci${k===ciudad?" on":""}"><button data-c="${k}">${esc(v)}</button><a href="/abogados/${k}/">Ver abogados →</a></div>`).join(""));
 hoja.querySelectorAll("[data-c]").forEach(b=>b.onclick=()=>{ciudad=b.dataset.c;try{localStorage.setItem("ll_c",ciudad)}catch(e){}ponCiudad();pinta();cierra();if(ultimo!==null)buscar(ultimo,forz)})};

/* Titular que se escribe solo y se queda; después arranca la caja */
const ta=$("#txt");
function cajaAnim(){if(reduce){ta.placeholder="Ej. "+EJ[0][1];return}let ti=0,tc=0,borra=false,pausa=0;
 (function escribe(){if(document.activeElement===ta||ta.value){ta.placeholder="Escribe aquí tu situación…";return setTimeout(escribe,800)}
  const t="Ej. "+EJ[ti][1];if(pausa>0){pausa--;return setTimeout(escribe,100)}
  if(!borra){tc++;if(tc>=t.length){borra=true;pausa=22}}else{tc-=3;if(tc<=4){tc=4;borra=false;ti=(ti+1)%EJ.length;pausa=3}}
  ta.placeholder=t.slice(0,tc)+"▍";setTimeout(escribe,borra?18:42)})()}
const h1=$("#tit");
if(!reduce){const nodos=[...h1.childNodes].map(n=>({em:n.nodeName==="EM",t:n.textContent}));h1.innerHTML="";const cur=document.createElement("i");cur.className="cur";h1.appendChild(cur);
 let ni=0,ci=0,act=null;(function paso(){if(ni>=nodos.length){h1.classList.add("listo");setTimeout(cajaAnim,400);return}const n=nodos[ni];
  if(!act){act=n.em?document.createElement("em"):document.createTextNode("");h1.insertBefore(act,cur)}act.textContent+=n.t[ci++];if(ci>=n.t.length){ni++;ci=0;act=null}setTimeout(paso,40)})()}
else cajaAnim();
$("#ej").innerHTML=EJ.map((e,i)=>`<button data-e="${i}">${esc(e[0])}</button>`).join("");
document.querySelectorAll("[data-e]").forEach(b=>b.onclick=()=>{ta.value=EJ[+b.dataset.e][1];buscar(ta.value)});

/* Clasificar y recomendar */
function clasifica(t){t=t.toLowerCase();const s={};for(const[m,rs]of Object.entries(PAL)){s[m]=0;rs.forEach((r,i)=>{const n=(t.match(r)||[]).length;s[m]+=n*(i?0.5:1)})}
 const o=Object.entries(s).sort((a,b)=>b[1]-a[1]);return o[0][1]>0?o[0][0]:null}
let ultimo=null,forz;
function buscar(texto,forzar){ultimo=texto;forz=forzar;const r=$("#res");const m=forzar||clasifica(texto);
 const otras=Object.keys(MAT).map(k=>`<button data-m="${k}" class="${k===m?"on":""}">${MAT[k][0].toUpperCase()+MAT[k].slice(1)}</button>`).join("");
 if(!m){r.innerHTML=`<div class="diag"><b>Ayúdanos a <em>entenderte.</em></b><p>¿Tu caso es de…?</p><div class="otras">${otras}</div></div>`}
 else{let L=enC(ciudad).filter(a=>a.m.includes(m)),fuera=false;if(!L.length){L=AB.filter(a=>a.m.includes(m));fuera=true}
  const total=L.length;L=mezcla(L,DIA+7).sort((a,b)=>(b.p==="premium")-(a.p==="premium")).slice(0,5);
  const msg=texto?("Mi caso: "+texto.trim()):"Necesito un abogado de "+MAT[m]+".";
  r.innerHTML=`<div class="diag"><b>Tu caso parece un asunto <em>${MAT[m]}.</em></b><p>${fuera?"Aún no hay abogados de esta materia en "+esc(CIU[ciudad])+"; estos atienden en otros estados.":"Abogados en "+esc(CIU[ciudad])+" que pueden ayudarte. Tu mensaje va listo."}</p><div class="otras">${otras}</div></div>`+
  L.map(a=>`<div class="ab"><a class="av" href="${a.u}" style="${fondo(a)}"></a><div><h3><a href="${a.u}">${esc(a.n)}</a></h3><div class="rol">${esc(a.r)}</div>${a.q?`<div class="q">${esc(a.q)}</div>`:""}</div><a class="wa" target="_blank" rel="noopener" href="${wa(a,msg)}">Enviar</a></div>`).join("")+
  (!fuera&&total>L.length?`<a class="vert" href="/abogados/${ciudad}/${m}/">Ver todos los de ${MAT[m]} en ${esc(CIU[ciudad])} →</a>`:"")}
 r.classList.remove("on");void r.offsetWidth;r.classList.add("on");
 r.querySelectorAll("[data-m]").forEach(b=>b.onclick=()=>buscar(ultimo,b.dataset.m));
 setTimeout(()=>{const y=r.getBoundingClientRect().top+scrollY-64;scrollTo({top:y,behavior:"smooth"})},60)}
$("#ir").onclick=()=>{if(!ta.value.trim()){ta.focus();return}buscar(ta.value)};

/* Destacados del día: círculos y tarjetas (primero tu estado, cambian cada día) */
function pinta(){const P=AB.filter(a=>a.p==="premium"),loc=mezcla(enC(ciudad).filter(a=>a.p==="premium"),DIA),resto=mezcla(P.filter(a=>!loc.includes(a)),DIA+1),L=[...loc,...resto];
 $("#hist").innerHTML=L.slice(0,14).map(a=>`<a class="hi" href="${a.u}"><span class="hi-led"><span class="hi-f" style="${a.f?(a.l?`background-color:${a.bg};background-size:80%;`:"")+`background-image:url('${a.f}')`:""}"></span></span><b>${esc(corto(a.n))}</b></a>`).join("");
 const T=L.slice(14,24).length?L.slice(14,24):L.slice(0,10);
 $("#tarj").innerHTML=T.map(a=>`<article class="tc"><a class="tc-img${a.l?" lg":""}" href="${a.u}" style="${a.f?(a.l?`background-color:${a.bg};`:"")+`background-image:url('${a.f}')`:""}"><span class="tc-s">★ Destacado</span></a><a class="tc-n" href="${a.u}">${esc(a.n)}</a><p>${(a.m||[]).slice(0,2).map(m=>esc((MAT[m]||m)[0].toUpperCase()+(MAT[m]||m).slice(1))).join(" · ")}</p>${a.q?`<p class="tc-q">${esc(a.q)}</p>`:""}</article>`).join("")}

/* Consejo del día */
const meses=["enero","febrero","marzo","abril","mayo","junio","julio","agosto","septiembre","octubre","noviembre","diciembre"],hoy=new Date(),T=TIPS[DIA%TIPS.length];
$("#consejo").innerHTML=`<div class="f">Consejo del día · ${MAT[T[0]]}</div><p>${esc(T[1])}</p><small>Información general; tu caso puede ser distinto.</small><button id="bTip">¿Te pasó? Habla con un abogado →</button>`;
$("#bTip").onclick=()=>buscar("",T[0]);

/* Materias: muestran abogados aquí mismo (el enlace queda para Google) */
document.querySelectorAll("[data-mat]").forEach(a=>a.onclick=ev=>{ev.preventDefault();buscar("",a.dataset.mat)});

/* Barra de abajo */
$("#tBus").onclick=()=>{scrollTo({top:0,behavior:"smooth"});setTimeout(()=>ta.focus(),350)};
const gk="liclink-guardados",gu=()=>{try{return JSON.parse(localStorage.getItem(gk)||"[]")}catch(e){return[]}};
function cuentaG(){const n=gu().filter(s=>AB.some(a=>a.s===s)).length,i=$("#nGua");i.hidden=!n;i.textContent=n}cuentaG();
$("#tGua").onclick=()=>{const L=gu().map(s=>AB.find(a=>a.s===s)).filter(Boolean);
 abre(`<h3>Tus <span>guardados</span></h3>`+(L.length?L.map(a=>`<div class="ab"><a class="av" href="${a.u}" style="${fondo(a)}"></a><div><h3><a href="${a.u}">${esc(a.n)}</a></h3><div class="rol">${esc(a.r)}</div></div><a class="wa" target="_blank" rel="noopener" href="${wa(a)}">WhatsApp</a></div>`).join(""):`<p class="vacio">Aún no guardas abogados. En cada perfil toca el ❤️ para tenerlo aquí a la mano.</p>`))};

/* Instalar como app (Android/Chrome) */
let pide;addEventListener("beforeinstallprompt",e=>{e.preventDefault();pide=e;$("#bInst").hidden=false});
$("#bInst").onclick=()=>{if(pide){pide.prompt();pide=null;$("#bInst").hidden=true}};

ponCiudad();pinta();
const q=new URLSearchParams(location.search),c=q.get("caso"),t=q.get("texto")||"";if(c&&PAL[c]||t){ta.value=t;setTimeout(()=>buscar(t,PAL[c]?c:undefined),300)}
})();
