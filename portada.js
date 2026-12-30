/* Selector de la portada: negocio + pantalla. Capturas del panel de Ruvï con datos inventados. */
(function(){
var N={"peluqueria": ["Peluquería", "Clientes", "Ves qué clientes han dejado de venir, quién tiene un pago pendiente y qué huecos ofrecer."], "taller": ["Taller", "Vehículos", "Ves en qué punto está cada vehículo, qué presupuestos siguen sin respuesta y qué falta por cobrar."], "gimnasio": ["Gimnasio", "Socios", "Ves qué socios han dejado de venir, qué cuotas están pendientes y a quién conviene escribir hoy."], "academia": ["Academia", "Alumnos", "Ves qué alumnos necesitan atención, por qué y qué hacer con cada uno."]},V={"peluqueria-hoy": "d0a76ee9", "peluqueria-hoy-movil": "a733c72a", "peluqueria-alumnos": "bc824be9", "peluqueria-alumnos-movil": "11667ef7", "peluqueria-numeros": "dac54763", "peluqueria-numeros-movil": "df8ae4be", "taller-hoy": "ab0a393a", "taller-hoy-movil": "39580068", "taller-alumnos": "c6804f96", "taller-alumnos-movil": "16fbc16d", "taller-numeros": "e79c216d", "taller-numeros-movil": "31bf3eae", "gimnasio-hoy": "082726af", "gimnasio-hoy-movil": "f41e1f0b", "gimnasio-alumnos": "8210c7a9", "gimnasio-alumnos-movil": "9bbc24b7", "gimnasio-numeros": "00a98376", "gimnasio-numeros-movil": "e42bdd43", "academia-hoy": "6a018216", "academia-hoy-movil": "600c9a9d", "academia-alumnos": "54860f98", "academia-alumnos-movil": "b999a7bd", "academia-numeros": "ff60d8fa", "academia-numeros-movil": "42d5dc01"},
$=function(i){return document.getElementById(i)},ns=document.querySelectorAll(".negs button"),ss=document.querySelectorAll(".sect button"),n="peluqueria",s="hoy";
function ruta(a){return"/img/panel-real/"+a+".webp?v="+V[a]}
function marca(l,k,x){[].forEach.call(l,function(b){b.setAttribute("aria-pressed",b.dataset[k]===x)})}
function pinta(){marca(ns,"n",n);marca(ss,"s",s);ss[1].textContent=N[n][1];$("d-txt").textContent=N[n][2];$("d-aca").hidden=n!=="academia";
 $("d-mov").srcset=ruta(n+"-"+s+"-movil");$("d-img").src=ruta(n+"-"+s);
 $("d-img").alt="Panel de Ruvï, "+N[n][0].toLowerCase()+", pantalla "+(s==="hoy"?"Hoy":s==="numeros"?"Cobros":N[n][1])+", con datos de ejemplo"}
[].forEach.call(ns,function(b){b.addEventListener("click",function(){n=b.dataset.n;pinta()})});
[].forEach.call(ss,function(b){b.addEventListener("click",function(){s=b.dataset.s;pinta()})});
})();
