/* Selector de la portada: negocio + pantalla. Capturas del panel de Ruvï con datos inventados. */
(function(){
var N={"peluqueria": ["Peluquería", "Clientes", "Ves qué clientes han dejado de venir, quién tiene un pago pendiente y qué huecos ofrecer."], "taller": ["Taller", "Vehículos", "Ves en qué punto está cada vehículo, qué presupuestos siguen sin respuesta y qué falta por cobrar."], "gimnasio": ["Gimnasio", "Socios", "Ves qué socios han dejado de venir, qué cuotas están pendientes y a quién conviene escribir hoy."], "academia": ["Academia", "Alumnos", "Ves qué alumnos necesitan atención, por qué y qué hacer con cada uno."]},V={"peluqueria-hoy": "40899543", "peluqueria-hoy-movil": "3fde6874", "peluqueria-alumnos": "f2bbce89", "peluqueria-alumnos-movil": "e7b72cee", "peluqueria-numeros": "8d43b0ae", "peluqueria-numeros-movil": "dd879608", "taller-hoy": "85d70b48", "taller-hoy-movil": "3270d983", "taller-alumnos": "1716af1c", "taller-alumnos-movil": "0c453225", "taller-numeros": "b88f3872", "taller-numeros-movil": "44fc4126", "gimnasio-hoy": "b3edf28a", "gimnasio-hoy-movil": "7dca9a4b", "gimnasio-alumnos": "15a8ab85", "gimnasio-alumnos-movil": "9b799da3", "gimnasio-numeros": "c609e0e3", "gimnasio-numeros-movil": "a5986996", "academia-hoy": "e288952e", "academia-hoy-movil": "023e7118", "academia-alumnos": "ea99b09f", "academia-alumnos-movil": "103746fa", "academia-numeros": "473e490e", "academia-numeros-movil": "332ed28c"},
$=function(i){return document.getElementById(i)},ns=document.querySelectorAll(".negs button"),ss=document.querySelectorAll(".sect button"),n="peluqueria",s="hoy";
function ruta(a){return"/img/panel-real/"+a+".webp?v="+V[a]}
function marca(l,k,x){[].forEach.call(l,function(b){b.setAttribute("aria-pressed",b.dataset[k]===x)})}
function pinta(){marca(ns,"n",n);marca(ss,"s",s);ss[1].textContent=N[n][1];$("d-txt").textContent=N[n][2];$("d-aca").hidden=n!=="academia";
 $("d-mov").srcset=ruta(n+"-"+s+"-movil");$("d-img").src=ruta(n+"-"+s);
 $("d-img").alt="Panel de Ruvï, "+N[n][0].toLowerCase()+", pantalla "+(s==="hoy"?"Hoy":s==="numeros"?"Cobros":N[n][1])+", con datos de ejemplo"}
[].forEach.call(ns,function(b){b.addEventListener("click",function(){n=b.dataset.n;pinta()})});
[].forEach.call(ss,function(b){b.addEventListener("click",function(){s=b.dataset.s;pinta()})});
})();
