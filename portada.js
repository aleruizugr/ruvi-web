/* Selector de la portada: negocio + pantalla. Capturas del panel de Ruvï con datos inventados. */
(function(){
var N={"peluqueria": ["Peluquería", "Clientes", "Ves qué clientes han dejado de venir, quién tiene un pago pendiente y qué huecos ofrecer."], "taller": ["Taller", "Vehículos", "Ves en qué punto está cada vehículo, qué presupuestos siguen sin respuesta y qué falta por cobrar."], "gimnasio": ["Gimnasio", "Socios", "Ves qué socios han dejado de venir, qué cuotas están pendientes y a quién conviene escribir hoy."], "academia": ["Academia", "Alumnos", "Ves qué alumnos necesitan atención, por qué y qué hacer con cada uno."]},V={"peluqueria-hoy": "d0a76ee9", "peluqueria-hoy-movil": "6587450c", "peluqueria-alumnos": "bc824be9", "peluqueria-alumnos-movil": "d1018507", "peluqueria-numeros": "dac54763", "peluqueria-numeros-movil": "c308e78a", "taller-hoy": "ab0a393a", "taller-hoy-movil": "a430806a", "taller-alumnos": "c6804f96", "taller-alumnos-movil": "c5c3ff24", "taller-numeros": "e79c216d", "taller-numeros-movil": "c4484336", "gimnasio-hoy": "082726af", "gimnasio-hoy-movil": "98e180c3", "gimnasio-alumnos": "8210c7a9", "gimnasio-alumnos-movil": "021a4a5f", "gimnasio-numeros": "00a98376", "gimnasio-numeros-movil": "4c3af559", "academia-hoy": "6a018216", "academia-hoy-movil": "6ada0e80", "academia-alumnos": "54860f98", "academia-alumnos-movil": "dd4eeaff", "academia-numeros": "ff60d8fa", "academia-numeros-movil": "ce7fe7df"},
$=function(i){return document.getElementById(i)},ns=document.querySelectorAll(".negs button"),ss=document.querySelectorAll(".sect button"),n="peluqueria",s="hoy";
function ruta(a){return"/img/panel-real/"+a+".webp?v="+V[a]}
function marca(l,k,x){[].forEach.call(l,function(b){b.setAttribute("aria-pressed",b.dataset[k]===x)})}
function pinta(){marca(ns,"n",n);marca(ss,"s",s);ss[1].textContent=N[n][1];$("d-txt").textContent=N[n][2];$("d-aca").hidden=n!=="academia";
 $("d-mov").srcset=ruta(n+"-"+s+"-movil");$("d-img").src=ruta(n+"-"+s);
 $("d-img").alt="Panel de Ruvï, "+N[n][0].toLowerCase()+", pantalla "+(s==="hoy"?"Hoy":s==="numeros"?"Cobros":N[n][1])+", con datos de ejemplo"}
[].forEach.call(ns,function(b){b.addEventListener("click",function(){n=b.dataset.n;pinta()})});
[].forEach.call(ss,function(b){b.addEventListener("click",function(){s=b.dataset.s;pinta()})});
/* Móvil: menú, «Qué incluye» plegado y deslizar el panel para cambiar de pantalla */
var ab=document.querySelector(".abre"),me=$("menu"),pa=document.querySelector(".pantalla"),S=["hoy","alumnos","numeros"],x0=null,y0;
function menu(o){me.classList.toggle("on",o);ab.setAttribute("aria-expanded",o);ab.setAttribute("aria-label",o?"Cerrar el menú":"Menú")}
ab.addEventListener("click",function(){menu(!me.classList.contains("on"))});
me.addEventListener("click",function(e){if(e.target.closest("a"))menu(false)});
document.addEventListener("keydown",function(e){if(e.key==="Escape"&&me.classList.contains("on")){menu(false);ab.focus()}});
var mq=matchMedia("(max-width:720px)");function pliega(){[].forEach.call(document.querySelectorAll(".inc"),function(d){d.open=!mq.matches});menu(false)}
pliega();mq.addEventListener("change",pliega);
pa.addEventListener("touchstart",function(e){x0=e.touches.length===1?e.touches[0].clientX:null;y0=e.touches[0].clientY},{passive:true});
pa.addEventListener("touchend",function(e){if(x0===null)return;var t=e.changedTouches[0],d=t.clientX-x0,k=S.indexOf(s)+(d<0?1:-1);if(Math.abs(d)>45&&Math.abs(d)>1.5*Math.abs(t.clientY-y0)&&S[k]){s=S[k];pinta()}x0=null},{passive:true});
/* Formulario por pasos: tocar una respuesta pasa a la siguiente. No guarda nada; al final abre WhatsApp */
var TEL="34669767570",fo=$("f"),ps=fo.querySelectorAll(".paso"),R=[],n0=0;
function ve(i){n0=i;[].forEach.call(ps,function(p,k){p.hidden=k!==i});$("f-v").hidden=i===0;$("f-p").textContent=i<3?"Pregunta "+(i+1)+" de 3":"";
 if(i===3){var l=$("f-r"),t="Hola, me gustaría recibir información sobre Ruvï.\n";l.textContent="";R.forEach(function(r,k){var d=document.createElement("div"),a=document.createElement("dt"),b=document.createElement("dd");a.textContent=ps[k].dataset.k;b.textContent=r;d.appendChild(a);d.appendChild(b);l.appendChild(d);
  t+="\n"+ps[k].dataset.k+": "+(r==="Todo lo anterior"?"clientes, cobros, equipo y redes sociales":r.toLowerCase()+(k===2&&r!=="Solo yo"?" personas":""))});$("f-w").href="https://wa.me/"+TEL+"?text="+encodeURIComponent(t)}
 ps[i].querySelector("h3").focus({preventScroll:true})}
[].forEach.call(ps,function(p,i){[].forEach.call(p.querySelectorAll(".ops button"),function(b){b.addEventListener("click",function(){if(n0!==i)return;R[i]=b.textContent;[].forEach.call(p.querySelectorAll(".ops button"),function(o){o.setAttribute("aria-pressed",o===b)});n0=-1;setTimeout(function(){ve(i+1)},180)})})});
$("f-v").addEventListener("click",function(){if(n0>0)ve(n0-1)});
})();
