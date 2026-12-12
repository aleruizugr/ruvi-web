# Genera las páginas de la web a partir de las piezas comunes (cabecera y pie).
# Uso: python3 _construir.py   (el guion bajo hace que GitHub Pages no publique este archivo)
import pathlib, html, hashlib
from urllib.parse import quote
R = pathlib.Path(__file__).parent
APP = "https://dosdecimas.ruvilab.es"   # botón «Entrar»: cambiar aquí si la app cambia de dirección
CORREO = "hola@ruvilab.es"
DD_CORREO = "dosdecimas@ruvilab.es"
DD_APP = "https://dosdecimas.ruvilab.es"

ENTRADAS_JS = """<script>
(function(){
  var ents=document.querySelectorAll(".ent"),ver=function(e){e.classList.add("visto")};
  if("IntersectionObserver" in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){ver(e.target);io.unobserve(e.target)}})},{rootMargin:"0px 0px -10% 0px"});ents.forEach(function(e){io.observe(e)})}
  else ents.forEach(ver);
  setTimeout(function(){ents.forEach(ver)},1500);
})();
</script>"""

# Contador de visitas de Dos Décimas, anónimo: suma 1 a un número por día, página, acción y procedencia
# (función apuntar_web() de la migración 026 de plantilla-repaso). No usa cookies, no guarda nada en el aparato
# y no manda ningún dato de la persona: solo «instagram», «tiktok», «google»… según de dónde llega.
# Si llega desde uno de nuestros anuncios (enlace con ?a=letra), la procedencia es «anuncio-a»… «anuncio-h» (migración 028).
# Solo cuenta en ruvilab.es (no en local). La clave es la pública de siempre.
CUENTA_JS = """<script>
(function(){
  var U="__URL__/rest/v1/rpc/apuntar_web",K="__CLAVE__",h=location.hostname;
  var pag=/test-gratis/.test(location.pathname)?"test-gratis":/gracias/.test(location.pathname)?"gracias":"dos-decimas";
  var ua=navigator.userAgent||"",r="";try{r=document.referrer?new URL(document.referrer).hostname:""}catch(e){}
  var o=/Instagram/i.test(ua)||/instagram\\./.test(r)?"instagram":/musical_ly|TikTok|Bytedance/i.test(ua)||/tiktok\\./.test(r)?"tiktok":/FBAN|FBAV/.test(ua)||/facebook\\.|(^|\\.)fb\\./.test(r)?"facebook":/google\\./.test(r)?"google":/(^|\\.)ruvilab\\.es$/.test(r)?"interno":r?"otro":"directo";
  // Anuncios: el enlace de cada anuncio lleva ?a= y una letra (a…h) y se cuenta como «anuncio-a»… (una letra, nada de la persona)
  var an=/[?&]a=([a-h])(?:&|$)/.exec(location.search);if(an)o="anuncio-"+an[1];
  // Enlaces cortos de redes (dosdecimas.es/test?o=nota, ?o=yt): palabra clave NOTA y YouTube (7-12-2026, migración 073)
  var oq=/[?&]o=(nota|yt)(?:&|$)/.exec(location.search);if(oq)o=oq[1];
  window.ddCuenta=function(ev){
    if(!/^(www\.)?(ruvilab|dosdecimas)\.es$/.test(h))return;
    try{fetch(U,{method:"POST",headers:{"apikey":K,"Authorization":"Bearer "+K,"Content-Type":"application/json"},body:JSON.stringify({pagina:pag,evento:ev,origen:o}),keepalive:true}).catch(function(){})}catch(e){}
  };
  ddCuenta("visita");
  document.addEventListener("focusin",function(e){var t=e.target,f=t&&t.closest&&t.closest(".prueba-form");if(!f||f.dataset.empezado||!/^(nombre|email)$/.test(t.name||""))return;f.dataset.empezado="1";ddCuenta("form_empezado")});
  document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a[href]");if(!a)return;var f=a.getAttribute("href");
    if(/buy\\.stripe\\.com/.test(f))ddCuenta("clic_tarifa");else if(/#(prueba|empezar)$/.test(f))ddCuenta("clic_prueba");else if(/#planes$/.test(f)&&a.closest(".alta-cta"))ddCuenta("clic_tarifa");else if(/test-gratis/.test(f)&&pag!=="test-gratis")ddCuenta("clic_test")});
})();
</script>
<script src="/dos-decimas/procedencia.js"></script>"""   # 060 (1-12-2026): de dónde viene, para los avisos de alta y pago

def pie(marca="ruvi", *scripts):
    # el pie es un cierre: el nombre de la marca a todo el ancho
    if marca == "dd":
        nombre, linea = "Dos Décimas", f'Tests de Policía Nacional, Escala Básica · Un proyecto de <a href="/">Ruvï</a> · <a href="mailto:{DD_CORREO}">{DD_CORREO}</a>'
        extra = f'<a href="{DD_APP}">Entrar en la app</a>'
    else:
        nombre, linea = "Ruvï", f'Herramientas para preparar oposiciones · <a href="mailto:{CORREO}">{CORREO}</a>'
        extra = '<a href="/dos-decimas/">Dos Décimas</a>'
    return f'''<footer class="pie"><div class="in">
<p class="grande" translate="no">{nombre}</p>
<div class="fila"><span>{linea}</span>
<nav aria-label="Legal">{extra}<a href="/aviso-legal/">Aviso legal</a><a href="/privacidad/">Privacidad</a></nav></div>
</div></footer>
''' + (CUENTA_JS.replace("__URL__", SUPABASE_URL).replace("__CLAVE__", SUPABASE_CLAVE) if marca == "dd" else "") + "".join(scripts) + ENTRADAS_JS + "\n</body></html>"

TELEFONO = "669 767 570"
WHATSAPP = "34669767570"
ASUNTO = "Contacto desde ruvilab.es"
CUERPO = ("Hola:\n\nOs escribo desde ruvilab.es.\n\n"
          "Nombre: \nAcademia (si tienes): \nTeléfono de contacto: \n\nGracias.")
WA_TEXTO = "Hola, os escribo desde ruvilab.es."

def contacto(titulo, texto):
    mailto = f"mailto:{CORREO}?subject={quote(ASUNTO)}&body={quote(CUERPO)}"
    wa = f"https://wa.me/{WHATSAPP}?text={quote(WA_TEXTO)}"
    return f'''<section class="sec campo-oscuro contacto" id="contacto"><div class="in">
  <div class="ent"><h2>{titulo}</h2><p class="lead">{texto}</p></div>
  <div class="ent">
    <div class="btns"><a class="btn btn-p" href="{mailto}">Escribir un correo</a><a class="btn btn-wa" href="{wa}" target="_blank" rel="noopener">WhatsApp</a></div>
    <p class="datos suave">{CORREO} · <span style="white-space:nowrap">{TELEFONO}</span></p>
  </div>
</div></section>'''

def con_version(html_txt):
    # añade ?v=<huella> a las imágenes de /img/, para que el navegador no muestre una versión vieja
    import re as _re
    def f(m):
        ruta = R / m.group(2).lstrip("/")
        h = hashlib.md5(ruta.read_bytes()).hexdigest()[:8] if ruta.exists() else "0"
        return f'{m.group(1)}="{m.group(2)}?v={h}"'
    return _re.sub(r'(src|poster)="(/(?:img|video)/[^"?]+)"', f, html_txt)

def escribir(ruta, contenido):
    contenido = con_version(contenido)
    p = R / ruta.strip("/") / "index.html" if ruta != "/" else R / "index.html"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(contenido, encoding="utf-8")
    print("escrito", p.relative_to(R))

# ---------------------------------------------------------------- Inicio
# La portada de Ruvï y la de Plantilla de Repaso se escriben al final, con el panel (cabeza_panel).

# ---------------------------------------------------------------- Dos Décimas: Plantilla de Repaso para opositores particulares (lista de espera)
# Fuera del menú a propósito: de momento se llega solo por enlace directo.
# La lista de espera guarda en la tabla «lista_espera» del Supabase de producción (ver _sql/lista_espera.sql).
# Mientras LISTA_ABIERTA sea False, el botón solo dice cuándo abre y la página no envía nada a ningún sitio.
# Para abrirla: aplicar antes el SQL en Supabase, poner True, ejecutar este guion y publicar.
LISTA_ABIERTA = False
SUPABASE_URL = "https://lolqvimwnlikytbsnvsn.supabase.co"
SUPABASE_CLAVE = "sb_publishable_JHbrAd6FUpp-js3O44kCjg_J6qPVFoL"   # clave pública por diseño (la misma de la app); la protección la pone el RLS
FECHAS_EXAMEN = [("2027", "En 2027"), ("mas_adelante", "Más adelante"), ("no_lo_se", "No lo sé")]
OK_LISTA = "Apuntado. Te avisamos por email cuando abra Dos Décimas, con los 45 temas listos."

def lista_js():
    if not LISTA_ABIERTA:
        return '''<script>
(function(){var f=document.getElementById("lista");if(!f)return;
  f.addEventListener("submit",function(e){e.preventDefault()});
})();
</script>'''
    return f'''<script>
(function(){{var f=document.getElementById("lista");if(!f)return;
  var b=f.querySelector("button[type=submit]"),m=document.getElementById("listaMsg"),t=b.textContent;
  var aviso=function(txt,ok){{m.textContent=txt;m.className="aviso "+(ok?"ok":"mal");m.hidden=false}};
  f.addEventListener("submit",function(e){{e.preventDefault();
    if(f.web.value){{aviso({OK_LISTA!r},true);return}}   // campo trampa: solo lo rellenan los robots
    if(!f.reportValidity())return;
    b.disabled=true;b.textContent="Enviando…";
    fetch("{SUPABASE_URL}/rest/v1/lista_espera",{{method:"POST",
      headers:{{"apikey":"{SUPABASE_CLAVE}","Content-Type":"application/json","Prefer":"return=minimal"}},
      body:JSON.stringify({{email:f.email.value.trim().toLowerCase(),fecha_examen:f.fecha.value,consentimiento:f.acepto.checked}})
    }}).then(function(r){{
      // 409 = ese email ya estaba apuntado: se contesta igual, para no desvelar quién está en la lista
      if(r.ok||r.status===409){{f.reset();aviso({OK_LISTA!r},true)}}
      else aviso("No se ha podido guardar. Prueba otra vez o escríbenos a {CORREO}.",false);
    }}).catch(function(){{aviso("No hay conexión. Prueba otra vez en un momento.",false)}})
    .then(function(){{b.disabled=false;b.textContent=t}});
  }});
}})();
</script>'''

def lista_form():
    opciones = "".join(f'<label class="opcion"><input type="radio" name="fecha" value="{v}" required> {t}</label>' for v, t in FECHAS_EXAMEN)
    boton = ('<button class="btn p" type="submit">Apuntarme a la lista</button>' if LISTA_ABIERTA
             else '<button class="btn p" type="submit" disabled aria-describedby="listaCerrada">Abrimos la lista el 2 de noviembre</button>')
    cerrada = '' if LISTA_ABIERTA else '<p class="muted" id="listaCerrada" style="font-size:.95rem">Todavía no guardamos nada: el formulario se activa el 2 de noviembre.</p>'
    return f'''<form class="card stack form" id="lista" novalidate>
    <label class="campo"><b>Tu email</b>
      <input type="email" name="email" required maxlength="254" autocomplete="email" inputmode="email" placeholder="tu@email.com"></label>
    <fieldset class="campo"><legend><b>¿Cuándo te examinas?</b></legend><div class="opciones">{opciones}</div></fieldset>
    <label class="trampa" aria-hidden="true">No rellenar <input type="text" name="web" tabindex="-1" autocomplete="off"></label>
    <label class="casilla"><input type="checkbox" name="acepto" required>
      <span>He leído la <a href="/privacidad/#lista-espera">política de privacidad</a> y acepto que Ruvï guarde mi email para avisarme cuando abra Dos Décimas.</span></label>
    <div class="btns">{boton}</div>
    {cerrada}
    <p id="listaMsg" class="aviso" role="status" hidden></p>
  </form>'''

# Avance del temario: cambiar TEMAS_LISTOS cada vez que se publique un tema nuevo (van en orden, del 1 al 45).
TEMAS_LISTOS = 26
BLOQUES_TEMARIO = [("Ciencias Jurídicas", 1, 26), ("Ciencias Sociales", 27, 37), ("Técnico-Científicas", 38, 45)]

def avance_temas():
    filas = ""
    for nombre, a, b in BLOQUES_TEMARIO:
        total, listos = b - a + 1, max(0, min(TEMAS_LISTOS, b) - a + 1)
        filas += f'''<div class="bloque">
      <div class="bloque-cab"><b>{nombre}</b><span class="muted">temas {a}-{b} · <span class="num-p">{listos}/{total}</span></span></div>
      <div class="barra" role="img" aria-label="{nombre}: {listos} de {total} temas disponibles"><i style="width:{round(listos / total * 100)}%"></i></div>
    </div>'''
    return filas

# ---------- Venta de Dos Décimas ----------
# Tarifas (IVA incluido) y su enlace de pago de Stripe.
# Enlaces de pago REALES de Stripe (modo activo, creados el 29-10-2026): cobran dinero de verdad.
TARIFA_FUNDADOR = dict(nombre="Fundador", precio="7,99 €", periodo="al mes", plazas=30,
  enlace="https://buy.stripe.com/3cIcN7bck9DibmO7Vx04801")
TARIFAS_DD = [
  dict(nombre="Mensual", precio="10,99 €", periodo="al mes", al_mes=None, ahorro=None,
       enlace="https://buy.stripe.com/cNi28tbckbLq9eGfnZ04800", nota="Se renueva cada mes. Sin permanencia."),
  dict(nombre="Trimestre", precio="29,99 €", periodo="cada 3 meses", al_mes="9,99 €", ahorro="−9 %",
       enlace="https://buy.stripe.com/aFafZjfsA4iY9eG0t504802", nota="Se renueva cada 3 meses. Sin permanencia."),
  dict(nombre="Semestre", precio="54,99 €", periodo="cada 6 meses", al_mes="9,17 €", ahorro="−17 %",
       enlace="https://buy.stripe.com/28E14peowdTy2QicbN04804", nota="Se renueva cada 6 meses. Sin permanencia."),
  dict(nombre="Curso completo", precio="89,99 €", periodo="pago único", al_mes="7,50 €", ahorro="−32 %", destacada=True,
       enlace="https://buy.stripe.com/28E9AV2FO16McqS1x904803", nota="Hasta el 31 de octubre de 2027. No se renueva."),
]
if any("/test_" in t["enlace"] for t in TARIFAS_DD + [TARIFA_FUNDADOR]):
    print("AVISO: la página de Dos Décimas lleva enlaces de pago de PRUEBA de Stripe. Cámbialos por los de modo activo antes de publicar.")

# Semana gratis: el formulario llama a pedir_prueba() en el Supabase de producción (migración 016 de plantilla-repaso),
# que da el alta al momento a los emails nuevos. El formulario es dd_form(); sale en la página de Dos Décimas y al acabar
# el test gratis (origen "web" o "test", para saber de dónde llegan). Clave pública por diseño: solo puede llamar a esa función.
# Va en <script> normal (no f-string): se pega tal cual en las dos páginas.
PRUEBA_JS = ("""<script>
(function(){
  var URL="__URL__/rest/v1/rpc/pedir_prueba",CLAVE="__CLAVE__",APPDD="__APP__",CORREO="__CORREO__";
  window.activarPrueba=function(f){if(!f||f.dataset.listo)return;f.dataset.listo=1;
    var b=f.querySelector("button[type=submit]"),m=f.querySelector(".aviso"),t=b.textContent;
    var aviso=function(html,ok){m.innerHTML=html;m.className="aviso "+(ok?"ok":"mal");m.hidden=false;m.focus&&m.setAttribute("tabindex","-1");m.focus()};
    f.addEventListener("submit",function(e){e.preventDefault();
      if(f.web.value)return;   // campo trampa: solo lo rellenan los robots
      if(!f.reportValidity())return;
      var correo=f.email.value.trim().toLowerCase(),nombre=f.nombre?f.nombre.value.trim().replace(/\\s+/g," "):"";
      b.disabled=true;b.textContent="Enviando…";
      fetch(URL,{method:"POST",headers:{"apikey":CLAVE,"Authorization":"Bearer "+CLAVE,"Content-Type":"application/json"},
        body:JSON.stringify({correo:correo,origen:f.dataset.origen,nombre:nombre||null,como:f.como&&f.como.value||null,procedencia:window.ddProcedencia||null})   // como: «¿Dónde nos viste?» (migración 020)
      }).then(function(r){return r.ok?r.json():Promise.reject(r.status)}).then(function(d){
        var esc=correo.replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]});
        // función bienvenida-dos-decimas: manda la bienvenida si de verdad acaba de recibir el alta o, si se ha
        // quedado en espera, avisa al dueño para que la dé a mano (migración 027)
        var avisar=function(){try{fetch(URL.replace("/rest/v1/rpc/pedir_prueba","/functions/v1/bienvenida-dos-decimas"),{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({correo:correo}),keepalive:true}).catch(function(){})}catch(e){}};
        avisar();
        if(d&&d.estado==="en_espera"){aviso("<b>Recibido.</b> Te damos de alta en unas horas y te escribimos a <b>"+esc+"</b>.",true);return}
        window.ddCuenta&&ddCuenta("form_enviado");
        Array.prototype.forEach.call(f.children,function(c){if(c!==m)c.style.display="none"});   // deja solo el aviso (con display: el CSS de .campo y .btns gana a hidden)
        var nomEsc=nombre.split(" ")[0].replace(/[&<>"]/g,function(c){return{"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]});
        aviso("<b>¡Hecho"+(nomEsc?", "+nomEsc:"")+"! Tienes 7 días gratis.</b><br>Te acabamos de mandar un correo a <b>"+esc+"</b>. Ábrelo, pulsa el botón y elige tu contraseña: ya estás dentro.<br><span class=\\"muted\\" style=\\"font-size:.9rem\\">¿No te llega en un par de minutos? Mira en spam o <a href=\\""+APPDD+"/?primera\\">entra por aquí</a> con «Primera vez».</span><br><span class=\\"muted\\" style=\\"font-size:.9rem\\">¿Ya la habías probado antes? Escríbenos a "+CORREO+".</span>",true);
      }).catch(function(s){aviso(s===400?"Ese email no parece válido. Revísalo y prueba otra vez.":"No se ha podido enviar. Prueba otra vez o escríbenos a "+CORREO+".",false)})
      .then(function(){b.disabled=false;b.textContent=t});
    });
  };
  document.querySelectorAll(".prueba-form").forEach(activarPrueba);
})();
</script>""").replace("__URL__", SUPABASE_URL).replace("__CLAVE__", SUPABASE_CLAVE).replace("__APP__", DD_APP).replace("__CORREO__", DD_CORREO)

FAQ_DD = [
  ("¿Por qué pagar si quien la hace también es opositor?", "Porque no pagas por mi experiencia, sino por una herramienta que hay que mantener y mejorar cada semana: tests por temas con el porqué de cada respuesta, un simulacro cada fin de semana con El Atestado, exámenes oficiales y la Comunidad. Que yo también esté opositando es justo lo que me hace saber qué hace falta. Y puedes probarla 7 días gratis, sin tarjeta, antes de decidir."),
  ("¿Puedo probarla antes de pagar?", "Sí: 7 días gratis, sin tarjeta. Deja tu email en «Pruébala 7 días gratis» y normalmente entras al momento."),
  ("¿Cómo entro después de pagar?", f"Entra en {DD_APP.replace('https://', '')}, pulsa «Primera vez» y escribe el mismo email con el que has pagado. Te llega un correo para crear tu contraseña y ya está."),
  ("¿Están actualizadas a la ley vigente?", "Sí: cada pregunta se comprueba con la ley vigente del BOE antes de publicarse. Si una ley cambia o ves un error, avisas desde la propia pregunta y la corregimos para todos."),
  ("¿Qué cubre y qué no?", "Cubre la prueba de conocimientos: tests de los 45 temas de la Escala Básica, 12 exámenes oficiales desde 2015 y un simulacro cada fin de semana. También te ayuda con las físicas, con el baremo oficial. No es un temario para estudiar desde cero: es para practicar lo que estudias. Tampoco incluye psicotécnicos ni la entrevista."),
  ("¿Funciona en el móvil?", "Sí. Se abre en el navegador del móvil o del ordenador y puedes añadirla a la pantalla de inicio como una app, sin pasar por ninguna tienda."),
  ("¿Puedo darme de baja cuando quiera?", "Sí, sin permanencia. Mantienes el acceso hasta el final de lo que ya pagaste. El curso completo es un pago único y no se renueva."),
]

QUIZ_JS = r'''<script>
(function(){var q=document.getElementById("prueba");if(!q||!q.classList.contains("v-quiz"))return;
var c=function(e){window.ddCuenta&&ddCuenta(e)},R={},emp=0,dir=0,rayas=q.querySelectorAll(".q-rayas i"),atras=q.querySelector(".q-atras"),res=q.querySelector(".q-res");
var T3={porque:["entender cada fallo.","Cada fallo trae su explicación con el artículo de la ley, y ves en qué temas caes."],
repasar:["que tus fallos vuelvan a ti.","Se guardan solos en tu cuaderno de fallos y el repaso te los vuelve a poner."],
medirme:["medirte cada semana.","Simulacro general cada fin de semana y, el domingo, tu nota con El Atestado."],
solo:["no estudiar solo.","En la Comunidad compartes tus fallos y resuelves dudas con otros opositores."]};
var T2={leyes:"Y para leyes, plazos y excepciones: cada pregunta está comprobada con la ley vigente del BOE.",trampa:"Y para las preguntas trampa: la explicación de cada respuesta te enseña dónde estaba.",dudo:"Y para las que dudas: las marcas con «Dudo» y luego ves si te compensó arriesgar.",nose:"Y si no sabes dónde fallas: la app te lo enseña por temas desde tu primer test."};
function ir(n,mover){q.dataset.paso=n;if(mover){var y=q.getBoundingClientRect().top;if(y<70||y>innerHeight*.5)scrollTo({top:scrollY+y-90,behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth"})}for(var i=0;i<rayas.length;i++)rayas[i].classList.toggle("on",i<n||n>3);atras.hidden=dir||n<2}
function pintar(){var t=T3[R.p3];q.querySelector(".q-res-t").textContent="Tu punto de partida: "+t[0];q.querySelector(".q-res-x").textContent=t[1];
res.hidden=false;q.classList.add("con-res")}
function directo(){dir=1;res.hidden=true;q.classList.remove("con-res");ir(4);c("quiz_directo")}
q.addEventListener("click",function(e){var b=e.target.closest&&e.target.closest("button[data-v]");if(!b)return;var p=+b.closest(".q-pant").dataset.p;
R["p"+p]=b.dataset.v;b.parentNode.querySelectorAll("button").forEach(function(x){x.classList.toggle("elegida",x===b)});
if(!emp){emp=1;c("quiz_empezado")}c("q"+p+"_"+b.dataset.v);
setTimeout(function(){if(p<3)ir(p+1,1);else{pintar();ir(4,1);c("quiz_terminado")}},220)});
atras.addEventListener("click",function(){var n=+q.dataset.paso;if(n>1)ir(n-1,1)});
document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest('a[href="#prueba"]');if(a&&+q.dataset.paso<4)directo()});
if(location.hash==="#prueba")directo();else ir(1);
})();
</script>'''

# ---------- Dos Décimas: página de venta (ruvilab.es/dos-decimas/) ----------
# Cabecera y pie de Dos Décimas (marca="dd"), campos oscuros para los momentos fuertes
# y, como pieza viva, la calculadora de décimas (tu nota → cuántas preguntas te faltaron para el 7,05).
DD_CORTE = "7,05"

def dd_form(origen, boton="Pruébala 7 días gratis", corto=False):
    # corto: el de la primera pantalla, solo nombre y email (sin «¿Dónde nos viste?»), para que se rellene de un tirón
    como = "" if corto else '''
    <label class="campo campo-como"><b>¿Dónde nos viste? <span class="opcional">(opcional)</span></b>
      <select name="como"><option value="">Elige una opción</option><option value="instagram">Instagram</option><option value="tiktok">TikTok</option><option value="companero">Me lo pasó un compañero</option><option value="grupo">En un grupo de opositores</option><option value="creador">Un creador de contenido</option><option value="google">Google</option><option value="otro">Otro</option></select></label>'''
    return f'''<form class="alta-form prueba-form" data-origen="{origen}" novalidate>
    <label class="campo campo-nombre"><b>Tu nombre</b>
      <input type="text" name="nombre" required maxlength="40" autocomplete="given-name" autocapitalize="words" placeholder="Cómo te llamas"></label>
    <label class="campo"><b>Tu email</b>
      <input type="email" name="email" required maxlength="254" autocomplete="email" inputmode="email" spellcheck="false" placeholder="tu@email.com"></label>{como}
    <label class="trampa" aria-hidden="true">No rellenar <input type="text" name="web" tabindex="-1" autocomplete="off"></label>
    <div class="btns"><button class="btn btn-p" type="submit">{boton}</button></div>
    <p class="nota">7 días con todo, sin tarjeta. Usamos tu nombre y tu email solo para darte acceso y mandarte cómo entrar, como dice la <a href="{DD_APP}/privacidad.html">política de privacidad</a>.</p>
    <div class="aviso" role="status" hidden></div>
  </form>'''




def dd_tarifas():
    tarjetas = ""
    for t in TARIFAS_DD:
        dest = t.get("destacada")
        sale = f"Sale a {t['al_mes']} al mes" if t["al_mes"] else ""
        if sale and t["ahorro"]: sale += f' (<span class="ahorro">{t["ahorro"]}</span>)'
        if sale: sale += ". "
        tarjetas += f"""<div class="tarifa{' dest' if dest else ''}">
      <h3>{t['nombre']}</h3>
      <p class="precio">{t['precio']} <small>{t['periodo']}</small></p>
      <p class="peq{'' if dest else ' suave'}">{sale}{t['nota']}</p>
      <a class="btn {'btn-p' if dest else 'btn-s'}" href="{t['enlace']}" rel="noopener">Elegir {t['nombre'].lower()}</a>
    </div>"""
    f = TARIFA_FUNDADOR
    return f"""<div class="fundador">
    <div><p class="precio">{f['precio']} <small>{f['periodo']}</small></p>
      <p>Precio fundador, solo para las {f['plazas']} primeras personas, para siempre mientras sigas suscrito.</p>
      <p class="suave peq">Después, 10,99 € al mes. Si te das de baja y vuelves, pagas el precio de entonces.</p></div>
    <a class="btn btn-p" href="{f['enlace']}" rel="noopener">Quiero el precio fundador</a>
  </div>
  <div class="tarifas">{tarjetas}</div>"""

_MAS = '<svg class="mas" viewBox="0 0 18 18" aria-hidden="true"><path d="M9 2v14M2 9h14" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="square"/></svg>'
FAQ_DD_HTML = "".join(f'<details><summary>{q}{_MAS}</summary><p>{r}</p></details>' for q, r in FAQ_DD)

# Opinión real de un cliente, con su permiso por escrito (hilo «Re: ¿Me ayudas con una cosa, Raúl?», 15-11).
# Trozo literal de su texto, solo con tildes. No retocar ni inventar.
DD_CITA = "Lo mejor es cómo la app analiza tus tests para decirte por dónde vas más flojo y el porqué."
DD_CITA_FIRMA = "Raúl I. · Cliente fundador · Opositor a Policía Nacional"
# Segunda frase corta arriba: Alejandro L. (permiso escrito 16-11), trozo literal, solo tildes y mayúscula inicial.
DD_CITA_2 = "El tema de que te salga las estadísticas de lo que fallas o más bien en lo que cojeas me viene perfecto."
DD_CITA_2_FIRMA = "Alejandro L. · Cliente fundador · Opositor a Policía Nacional"
DD_CITA_3 = "Te da a elegir el formato de preguntas, ya sean 10, 20, y me ayuda mucho cuando tengo ratos libres trabajando o en el bus…"
DD_CITA_3_FIRMA = "Cris L. · Clienta fundadora, opositora a Policía Nacional"
# Apartado de opiniones: cada una es (párrafos, nombre, descripción). Solo reales y con permiso escrito.
OPINIONES_DD = [
    (["En general todo muy bien, preguntas en su mayoría con nivel parecido a examen, plataforma muy intuitiva y <em>lo mejor es cómo la app analiza tus tests para decirte por dónde vas más flojo y el porqué.</em>",
      "Veo muy bien lo de hacer un simulacro semanal general para todos los integrantes, sacar una nota de corte… Eso nos dará una experiencia que se plasmará en el día del examen de forma positiva para todos."],
     "Raúl I.", "Cliente fundador · Opositor a Policía Nacional"),
    # Alejandro L., permiso escrito el 16-11 (respuesta a «¿Me ayudas con una cosa, Alejandro?»). Solo tildes.
    # Se quita, con «[…]», la frase que compara con otra app (regla: ninguna comparación con otras apps).
    (["La app la veo bastante bien […] <em>el tema de que te salga las estadísticas de lo que fallas o más bien en lo que cojeas me viene perfecto.</em>",
      "De momento no creo que necesite mucho más la app porque en sí como te he dicho antes está muy bien."],
     "Alejandro L.", "Cliente fundador · Opositor a Policía Nacional"),
    # Cris L., por Instagram el 16-11 (se suscribió como Fundadora ese día). Solo «Dos Décimas» con tilde.
    # La segunda parte de su mensaje es una mejora que pide (repaso diario): no va en la web.
    (["Lo que más me gusta de Dos Décimas es que <em>te da a elegir el formato de preguntas, ya sean 10, 20, y me ayuda mucho cuando tengo ratos libres trabajando o en el bus…</em>"],
     "Cris L.", "Clienta fundadora, opositora a Policía Nacional"),
]
OPINIONES_DD_HTML = "".join('<li><figure><blockquote>' + "".join(f'<p>{"«" if i == 0 else ""}{t}{"»" if i == len(ps) - 1 else ""}</p>' for i, t in enumerate(ps)) + f'</blockquote><figcaption><b>{n}</b><span>{d}</span></figcaption></figure></li>' for ps, n, d in OPINIONES_DD)



# La página de venta de Dos Décimas (el panel de tablillas) se escribe más abajo.


# ---------- Dos Décimas: test gratis «¿Llegarías al 7,05?» ----------
# 10 preguntas reales de la promoción 43 (desde el 15-11-2026, una de cada dos del JSON: 5, 15, 25… 95 del modelo A, sin elegir a mano; antes eran 20 y de 10 que empezaban solo 3 terminaban). Sin registro:
# todo ocurre en el navegador y no se guarda ni se envía nada.
import json as _json
_TG = _json.dumps(_json.loads((R / "_fuentes" / "test-gratis.json").read_text(encoding="utf-8"))[::2], ensure_ascii=False).replace("</", "<\\/")

# Cabecera de las páginas con el mundo del panel (panel.css): Ruvï, Plantilla de Repaso y Dos Décimas.
# Cada página es de una marca: «ruvi» (inicio, Plantilla de Repaso, legales) o «dd» (Dos Décimas).
def _huella(ruta):
    return hashlib.md5((R / ruta.lstrip("/")).read_bytes()).hexdigest()[:8]

def cabeza_panel(titulo, desc, ruta, marca="dd", og=None, noindex=False, actual=""):
    dd = marca == "dd"
    og = og or ("dosdecimas-og-2026-12.jpg" if dd else "ruvi-og.jpg")
    icono = "dosdecimas-" if dd else ""
    if dd:
        cab = f'''<a class="marca" href="/dos-decimas/" aria-label="Dos Décimas, inicio"><img src="/img/dosdecimas-logo.png" alt="" width="34" height="34"><span class="nombre">Dos Décimas</span></a>
<nav aria-label="Menú"><a class="opc" href="/dos-decimas/#como">Cómo funciona</a><a href="/dos-decimas/#planes">Tarifas</a><a class="opc" href="/dos-decimas/test-gratis/">Test gratis</a><a class="btn-ruvi" href="/" title="Ir a la web de Ruvï"><img src="/img/ruvi-monograma.png" alt="" width="22" height="22">Ruvï</a><a class="btn btn-s" href="{DD_APP}">Entrar</a></nav>'''
    else:
        # en el móvil «Plantilla de Repaso» se acorta a «Plantilla» para que quepa con el logo
        enlaces = [("/dos-decimas/", "Dos Décimas", ""), ("/#contacto", "Contacto", "opc")]
        marcado = ' aria-current="page"'
        clase = lambda c: f' class="{c}"' if c else ""
        links = "".join(f'<a{clase(c)} href="{h}"{marcado if h == actual else ""}>{t}</a>' for h, t, c in enlaces)
        cab = f'''<a class="marca" href="/" aria-label="Ruvï, inicio"><img src="/img/ruvi-monograma.png" alt="" width="34" height="34"><span class="nombre">Ruvï</span></a>
<nav aria-label="Menú">{links}<a class="btn btn-s" href="{APP}">Entrar</a></nav>'''
    return f'''<!doctype html>
<html lang="es"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{titulo}</title>
<meta name="description" content="{html.escape(desc)}">
{'<meta name="robots" content="noindex">' if noindex else ''}
<meta name="theme-color" content="#0A0A0A">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://ruvilab.es{ruta}">
<meta property="og:image" content="https://ruvilab.es/img/{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="es_ES">
<link rel="icon" type="image/png" href="/img/{icono}favicon.png">
<link rel="apple-touch-icon" href="/img/{icono}apple-touch-icon.png">
<link rel="preload" href="/fuentes/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/panel.css?v={_huella("panel.css")}">
<script>document.documentElement.classList.add("js")</script>
</head><body>
<header class="cab"><div class="in">
{cab}
</div></header>'''

_TG_JS = """<script>
(function(){
  var P=__PREGUNTAS__,CORTE=7.05,SEG=300,i=0,res=P.map(function(){return null}),fin=0,reloj=null;
  var $=function(id){return document.getElementById(id)},caja=$("tg");
  var coma=function(x){return x.toFixed(2).replace(".",",")};
  var el=function(tag,cls,txt){var e=document.createElement(tag);if(cls)e.className=cls;if(txt!=null)e.textContent=txt;return e};
  function tiempo(){var s=Math.max(0,Math.round((fin-Date.now())/1000));var t=$("tg-t");if(t)t.textContent=Math.floor(s/60)+":"+String(s%60).padStart(2,"0");if(s<=0)resultado()}
  function pregunta(){
    caja.textContent="";var q=P[i];
    var cab=el("div","tg-cab");cab.appendChild(el("span","tg-n",(i+1)+" / "+P.length));var t=el("span","tg-n");t.id="tg-t";cab.appendChild(t);caja.appendChild(cab);
    var b=el("div","tg-barra");var bi=el("i");bi.style.width=(i/P.length*100)+"%";b.appendChild(bi);caja.appendChild(b);
    caja.appendChild(el("p","tg-q",q.q));
    q.o.forEach(function(o,k){var x=el("button","tg-op");x.type="button";x.appendChild(el("b",null,"abc"[k]));x.appendChild(el("span",null,o));x.onclick=function(){res[i]=k;sigue()};caja.appendChild(x)});
    var bl=el("button","btn s tg-bl","Dejar en blanco");bl.type="button";bl.onclick=function(){res[i]=null;sigue()};caja.appendChild(bl);
    tiempo();caja.scrollIntoView({block:"start"});
  }
  function sigue(){i++;i<P.length?pregunta():resultado()}
  function resultado(){
    clearInterval(reloj);if(!resultado.hecho){resultado.hecho=1;window.ddCuenta&&ddCuenta("test_terminado")}var A=0,E=0,B=0;res.forEach(function(r,k){if(r===null)B++;else if(r===P[k].a)A++;else E++});
    var nota=(A-E/2)*10/P.length,dif=CORTE-nota;
    var tit=nota>=CORTE?"Con esta nota superarías el corte de 2026":dif<=1?"Te quedarías a "+coma(dif)+" del corte":"Te faltarían "+coma(dif)+" puntos para el corte";
    var txt=nota>=CORTE?"Buena señal, pero 10 preguntas son solo una muestra. Compruébalo con un examen entero.":dif<=1?"Así se pierden las plazas: por décimas. Mira en qué fallas para que no te pase.":"Aún hay margen, y saber dónde fallas es lo primero para recortarlo.";
    caja.textContent="";
    var np=el("p","tg-nota");np.setAttribute("aria-label","Tu nota: "+coma(nota));coma(nota).split("").forEach(function(ch){var c=el("span",ch===","?"coma":null,ch);c.setAttribute("aria-hidden","true");np.appendChild(c)});caja.appendChild(np);caja.appendChild(el("p","muted","Corte de la promoción 43: 7,05 · "+A+" aciertos, "+E+" fallos y "+B+" en blanco"));
    caja.appendChild(el("h2",null,tit));caja.appendChild(el("p","lead",txt));
    // la semana gratis, aquí mismo: el formulario viene en un <template> de la página y se copia al resultado
    var tpl=$("tg-plantilla");if(tpl&&window.activarPrueba){var pf=tpl.content.firstElementChild.cloneNode(true);caja.appendChild(el("h3",null,"Pruébala 7 días gratis"));caja.appendChild(el("p","muted","Deja tu email y normalmente entras al momento en Dos Décimas, con todos los tests, los exámenes oficiales y el simulacro."));caja.appendChild(pf);activarPrueba(pf)}
    var bt=el("div","btns");
    var w=el("a","btn s","Reta a un compañero");w.href="https://wa.me/?text="+encodeURIComponent("He sacado un "+coma(nota)+" en este test con preguntas reales del examen de Policía Nacional de 2026. ¿Tú llegarías al 7,05? https://ruvilab.es/dos-decimas/test-gratis/");w.target="_blank";w.rel="noopener";bt.appendChild(w);caja.appendChild(bt);
    var mal=P.map(function(q,k){return{q:q,r:res[k]}}).filter(function(x){return x.r!==x.q.a});
    if(mal.length){caja.appendChild(el("h3","tg-rev","Lo que has fallado o dejado en blanco"));mal.forEach(function(x){var c=el("div","tg-mal");c.appendChild(el("p","tg-mq",x.q.q));if(x.r!==null)c.appendChild(el("p","tg-no","Tu respuesta: "+"abc"[x.r]+") "+x.q.o[x.r]));c.appendChild(el("p","tg-si","Correcta: "+"abc"[x.q.a]+") "+x.q.o[x.q.a]));caja.appendChild(c)});
      caja.appendChild(el("p","muted","En la app, cada corrección trae además el porqué y lo que dice la ley."))}
    caja.scrollIntoView({block:"start"});
  }
  var go=function(){window.ddCuenta&&ddCuenta("test_empezado");fin=Date.now()+SEG*1000;reloj=setInterval(tiempo,1000);pregunta()};$("tg-go").onclick=go;
  // viene de la pregunta de portada (?p1=0|1|2): la 1 ya está respondida, empieza directamente en la 2
  var m=/[?&]p1=([0-2])(&|$)/.exec(location.search);if(m){res[0]=+m[1];i=1;go()}
})();
</script>""".replace("__PREGUNTAS__", _TG)
escribir("/dos-decimas/test-gratis/", cabeza_panel("¿Llegarías al 7,05? · Test gratis de Policía Nacional",
  "10 preguntas reales del examen de Policía Nacional de 2026, en 5 minutos y sin registro. Compara tu nota con el corte de 7,05.", "/dos-decimas/test-gratis/", og="dosdecimas-test-og.jpg")
+ """
<main>
<section class="tg"><div class="in"><div class="tg-in" id="tg">
  <h1>¿Llegarías al 7,05?</h1>
  <p class="sub">Ese fue el corte del examen de 2026. Comprueba cómo vas con 10 preguntas reales de ese examen, puntuadas igual: −0,5 por fallo y sin penalizar el blanco.</p>
  <ul class="lista"><li><b>5 minutos</b>, al ritmo del examen</li><li><b>Sin registro:</b> no pedimos datos ni guardamos tus respuestas</li><li>Al acabar, tu nota y las respuestas correctas de lo que falles</li></ul>
  <div class="btns"><button class="btn btn-p" type="button" id="tg-go">Empezar el test</button></div>
  <p class="peq suave">Preguntas 5, 15, 25… hasta la 95 del modelo A del examen del 26-09-2026, con las respuestas de la plantilla publicada. El resultado es orientativo: 10 preguntas son solo una muestra.</p>
</div></div></section>
</main>
""" + pie("dd", _TG_JS, PRUEBA_JS.replace("<script>", '<template id="tg-plantilla">' + dd_form("test") + "</template><script>", 1)))

# /opositores/ fue la primera dirección de Dos Décimas: se mantiene para que no se rompan los enlaces ya compartidos.
# GitHub Pages no hace redirecciones de servidor, así que se hace desde la propia página.
# ---------- Dos Décimas: página a la que vuelve Stripe después de pagar ----------
escribir("/dos-decimas/gracias/", cabeza_panel("Pago completado · Dos Décimas",
  "Tu pago de Dos Décimas se ha completado. Entra en la app con el mismo email con el que has pagado.", "/dos-decimas/gracias/", noindex=True)
+ f"""
<main>
<section class="texto-pag"><div class="in"><div>
  <h1>¡Ya estás dentro!</h1>
  <p class="lead">Tu pago se ha completado y Stripe te enviará el recibo a tu email. Para entrar por primera vez:</p>
  <ol class="lista-pasos">
    <li><h2>Pulsa «Entrar en Dos Décimas»</h2><p>Se abre la app en <b>{DD_APP.replace('https://', '')}</b>. Guárdala en favoritos o añádela a la pantalla de inicio del móvil.</p></li>
    <li><h2>Elige «Primera vez»</h2><p>Escribe <b>el mismo email con el que has pagado</b>.</p></li>
    <li><h2>Crea tu contraseña</h2><p>Te llega un correo con un enlace o un código. Ábrelo, elige tu contraseña y a por las décimas.</p></li>
  </ol>
  <a class="btn btn-p" href="{DD_APP}">Entrar en Dos Décimas</a>
  <p class="peq suave" style="margin-top:24px">¿No te llega el correo? Mira en spam o escríbenos a <a href="mailto:{DD_CORREO}">{DD_CORREO}</a>.</p>
</div></div></section>
</main>
""" + pie("dd"))

escribir("/opositores/", '''<!doctype html>
<html lang="es"><head>
<meta charset="utf-8">
<title>Dos Décimas · Ruvï</title>
<meta name="robots" content="noindex">
<link rel="canonical" href="https://ruvilab.es/dos-decimas/">
<meta http-equiv="refresh" content="0; url=/dos-decimas/">
<script>location.replace("/dos-decimas/"+location.hash)</script>
</head><body>
<p>Esta página se ha movido a <a href="/dos-decimas/">ruvilab.es/dos-decimas</a>.</p>
</body></html>''')


# ---------------------------------------------------------------- Ruvï con el diseño de Dos Décimas (25-11-2026)
# Inicio, Plantilla de Repaso, legales y 404 usan ruvi.css (mismo sistema que la portada de Dos Décimas, DESIGN.md v2).
# Las páginas de Dos Décimas que siguen con panel.css (test gratis, gracias) no cambian.
def cabeza_ruvi(titulo, desc, ruta, og="ruvi-og.jpg", noindex=False, actual=""):
    enlaces = [("/dos-decimas/", "Dos Décimas", ""), ("/academias/", "Academias", "opc"), ("/#contacto", "Contacto", "opc")]   # Academias: el panel para academias (12-12-2026); en el móvil se oculta como Contacto, porque no cabe (está en la portada y el pie)
    links = "".join(f'<a{f" class={chr(34)}{c}{chr(34)}" if c else ""} href="{h}"{" aria-current=" + chr(34) + "page" + chr(34) if h == actual else ""}>{t}</a>' for h, t, c in enlaces)
    return f'''<!doctype html>
<html lang="es"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{titulo}</title>
<meta name="description" content="{html.escape(desc)}">
{'<meta name="robots" content="noindex">' if noindex else ''}
<meta name="theme-color" content="#0D0B0A">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://ruvilab.es{ruta}">
<meta property="og:image" content="https://ruvilab.es/img/{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="es_ES">
<link rel="icon" type="image/png" href="/img/favicon.png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="preload" href="/fuentes/bricolage-grotesque.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/fuentes/fuentes.css?v={_huella("fuentes/fuentes.css")}">
<link rel="stylesheet" href="/ruvi.css?v={_huella("ruvi.css")}">
<script>document.documentElement.classList.add("js")</script>
</head><body>
<header class="cab"><div class="in">
<a class="marca" href="/" aria-label="Ruvï, inicio"><img src="/img/ruvi-monograma.png" alt="" width="32" height="32"><span>Ruvï</span></a>
<nav aria-label="Menú">{links}<a class="entrar" href="{APP}">Entrar</a></nav>
</div></header>'''

def pie_ruvi(*scripts):
    return f'''<footer class="pie"><div class="in">
<p class="grande" translate="no" aria-hidden="true">Ruvï</p>
<div class="fila-pie"><span>Herramientas para preparar oposiciones. <a href="mailto:{CORREO}">{CORREO}</a></span>
<nav aria-label="Legal"><a href="/dos-decimas/">Dos Décimas</a><a href="/academias/">Academias</a><a href="/aviso-legal/">Aviso legal</a><a href="/privacidad/">Privacidad</a></nav></div>
</div></footer>
''' + "".join(scripts) + ENTRADAS_JS + "\n</body></html>"

def contacto_ruvi(titulo, texto, cuerpo=None):
    mailto = f"mailto:{CORREO}?subject={quote(ASUNTO)}&body={quote(cuerpo or CUERPO)}"
    wa = f"https://wa.me/{WHATSAPP}?text={quote(WA_TEXTO)}"
    return f'''<section class="sec noche contacto" id="contacto"><div class="in">
  <div class="ent"><h2 class="tit">{titulo}</h2><p class="sub">{texto}</p></div>
  <div class="ent">
    <div class="btns"><a class="btn btn-p" href="{mailto}">Escribir un correo</a><a class="btn btn-s" href="{wa}" target="_blank" rel="noopener">WhatsApp</a></div>
    <p class="datos"><a href="mailto:{CORREO}">{CORREO}</a>. <span style="white-space:nowrap">{TELEFONO}</span></p>
  </div>
</div></section>'''

# ---------------------------------------------------------------- Aviso legal
escribir("/aviso-legal/", cabeza_ruvi("Aviso legal · Ruvï", "Titular, contacto y condiciones de uso de la web de Ruvï.", "/aviso-legal/")
+ f'''
<main><section class="texto-pag legal"><div class="in"><div>
<h1>Aviso legal</h1>
<p class="suave">Última actualización: 4 de diciembre de 2026</p>
<h2>Titular</h2>
<p>En cumplimiento del artículo 10 de la Ley 34/2002, de servicios de la sociedad de la información y de comercio electrónico, se informa de que esta web y la marca Ruvï, con sus productos Plantilla de Repaso y Dos Décimas, son de:</p>
<ul>
<li><b>Nombre comercial:</b> Dos Décimas</li>
<li><b>Titular:</b> Alejandro Ruiz Barreda</li>
<li><b>Email de contacto:</b> <a href="mailto:{CORREO}">{CORREO}</a></li>
</ul>
<h2>Uso de la web</h2>
<p>Esta web informa sobre los productos de Ruvï. Quien la visita se compromete a usarla de forma lícita y a no dañar su funcionamiento.</p>
<h2>Propiedad intelectual</h2>
<p>Los textos, el diseño, el logotipo y las imágenes de esta web pertenecen a su titular o se usan con permiso. No se pueden copiar ni reutilizar sin autorización. Las tipografías se usan bajo licencia SIL Open Font License.</p>
<h2>Enlaces</h2>
<p>Esta web enlaza a las aplicaciones Plantilla de Repaso, con su propio <a href="{APP}/aviso-legal.html">aviso legal</a> y su propia <a href="{APP}/privacidad.html">política de privacidad</a>, y Dos Décimas, también con su propio <a href="{DD_APP}/aviso-legal.html">aviso legal</a> y su propia <a href="{DD_APP}/privacidad.html">política de privacidad</a>.</p>
<h2>Responsabilidad</h2>
<p>Procuramos que la información sea correcta y esté al día, pero puede contener errores o cambiar sin aviso. En Plantilla de Repaso, los precios y condiciones que valen son los que se acuerdan por escrito con cada academia. En Dos Décimas, los que aparecen al contratar.</p>
<h2>Ley aplicable</h2>
<p>Se aplica la ley española.</p>
</div></div></section></main>''' + pie_ruvi())

# ---------------------------------------------------------------- Privacidad y cookies
escribir("/privacidad/", cabeza_ruvi("Privacidad y cookies · Ruvï", "Cómo trata Ruvï los datos de quien visita ruvilab.es, le escribe o se apunta a la lista de espera. Sin cookies ni seguimiento.", "/privacidad/")
+ f'''
<main><section class="texto-pag legal"><div class="in"><div>
<h1>Privacidad y cookies</h1>
<p class="suave">Última actualización: 10 de noviembre de 2026</p>
<p class="resumen"><b>En pocas palabras:</b> esta web no usa cookies ni publicidad, y no te sigue: solo cuenta cuántas visitas hay, sin saber de quién son. Solo tratamos tus datos si nos escribes, nos llamas o pides la semana gratis de Dos Décimas, y solo para eso.</p>
<h2>Responsable</h2>
<p>Alejandro Ruiz Barreda, titular de la marca Ruvï (más datos en el <a href="/aviso-legal/">aviso legal</a>). Contacto para privacidad: <a href="mailto:privacidad@ruvilab.es">privacidad@ruvilab.es</a>.</p>
<h2>Qué datos tratamos y para qué</h2>
<ul>
<li><b>Si nos escribes</b> a {CORREO}, por WhatsApp o nos llamas: tu nombre, tu email, el nombre de tu academia y lo que nos cuentes. Los usamos para contestarte y, si lo pides, para enseñarte la app y prepararte un presupuesto. Base legal: tu petición y las medidas previas a un contrato (artículo 6.1.b del RGPD).</li>
<li><b>Si pides la semana gratis de Dos Décimas</b>: tu nombre y tu email, para darte acceso a la app durante 7 días, y de qué página lo pediste. Base legal: tu petición (artículo 6.1.b del RGPD). Para evitar abusos del formulario guardamos durante dos días una huella irreversible de la conexión desde la que se pide (no la dirección IP) y, si tu solicitud se queda en espera, tu nombre y tu email hasta darte el alta o, como máximo, 30 días. Base legal: nuestro interés legítimo en proteger el servicio (artículo 6.1.f). Además, para saber qué canales funcionan, guardamos tu respuesta a «¿Dónde nos viste?», si la contestas. Base legal: nuestro interés legítimo (artículo 6.1.f); no se usa para publicidad ni se cede a nadie. Desde ese momento tus datos se rigen por la <a href="{DD_APP}/privacidad.html">política de privacidad de Dos Décimas</a>.</li>
<li><b>Contador de visitas de Dos Décimas</b>: en las páginas de Dos Décimas sumamos 1 a un contador por día, página y acción (visita, test gratis empezado o terminado, formulario enviado, botón pulsado) y por procedencia general (Instagram, TikTok, Google, directo… o cuál de nuestros anuncios te ha traído). Es solo un número: no guarda tu dirección IP, no te identifica, no usa cookies ni deja nada en tu aparato. Lo usamos para saber qué páginas funcionan.</li>
<li><b>Al visitar la web</b>: el proveedor que la aloja registra datos técnicos, como tu dirección IP y la hora, para servirla y por seguridad. No los usamos para nada más.</li>
</ul>
<h2 id="lista-espera">Lista de espera de Dos Décimas</h2>
<p>Dos Décimas es la versión de Plantilla de Repaso para opositores que preparan Policía Nacional por su cuenta. Si te apuntas a su lista de espera en <a href="/dos-decimas/">ruvilab.es/dos-decimas</a>:</p>
<ul>
<li><b>Qué guardamos:</b> tu email, cuándo te examinas (2027, más adelante o no lo sabes), la fecha en que te apuntas y que has aceptado esta política. Nada más: ni nombre, ni teléfono, ni cookies.</li>
<li><b>Para qué:</b> avisarte por email cuando abra Dos Décimas. Cuándo te examinas nos ayuda a preparar el lanzamiento. No te mandamos publicidad ni compartimos tu email con nadie.</li>
<li><b>Base legal:</b> tu consentimiento, al marcar la casilla (artículo 6.1.a del RGPD). Puedes retirarlo cuando quieras.</li>
<li><b>Dónde:</b> en una base de datos de Supabase, en la Unión Europea. Desde la web solo se puede añadir un email a la lista, no leerla.</li>
<li><b>Cuánto tiempo:</b> hasta que te des de baja o, como máximo, 12 meses después de apuntarte. Si al abrir el pago decides suscribirte, tus datos pasan a regirse por la <a href="{APP}/privacidad.html">política de privacidad de la app</a>.</li>
<li><b>Cómo darte de baja:</b> escribe a <a href="mailto:privacidad@ruvilab.es?subject=Baja%20de%20la%20lista%20de%20espera">privacidad@ruvilab.es</a> con el asunto «Baja» desde el email con el que te apuntaste, o contesta «Baja» a cualquiera de nuestros correos. Borramos tu email en un plazo máximo de un mes.</li>
</ul>
<h2>Cuánto tiempo</h2>
<p>Los correos se guardan mientras dure la conversación y, si llegas a ser cliente, mientras dure la relación y los plazos que exige la ley. Si no, los borramos como máximo un año después del último contacto.</p>
<h2>Quién más interviene</h2>
<div class="tw"><table>
<tr><th>Proveedor</th><th>Para qué</th><th>Dónde</th></tr>
<tr><td>GitHub (Microsoft)</td><td>Alojamiento de la web</td><td>Estados Unidos</td></tr>
<tr><td>Supabase</td><td>Base de datos de Dos Décimas (semana gratis, lista de espera y contador anónimo de visitas)</td><td>Unión Europea</td></tr>
<tr><td>ImprovMX</td><td>Reenvío de los correos que nos mandas</td><td>Estados Unidos</td></tr>
<tr><td>Google (Gmail)</td><td>Buzón donde leemos y contestamos los correos</td><td>Unión Europea y Estados Unidos</td></tr>
<tr><td>WhatsApp (Meta)</td><td>Mensajes si nos escribes por WhatsApp</td><td>Unión Europea y Estados Unidos</td></tr>
</table></div>
<p>Las transferencias fuera de la Unión Europea se amparan en el Marco de Privacidad de Datos UE-EE. UU. o en las cláusulas contractuales tipo de la Comisión Europea. No vendemos ni cedemos tus datos a nadie.</p>
<h2>Tus derechos</h2>
<p>Puedes pedir acceder a tus datos, corregirlos, borrarlos, limitar su uso, oponerte o llevártelos escribiendo a <a href="mailto:privacidad@ruvilab.es">privacidad@ruvilab.es</a>. Si crees que no los respetamos, puedes reclamar ante la Agencia Española de Protección de Datos (<a href="https://www.aepd.es" rel="noopener">www.aepd.es</a>).</p>
<h2>Cookies</h2>
<p>Esta web no instala cookies ni usa herramientas de analítica o publicidad de terceros. El contador de visitas de Dos Décimas es nuestro, anónimo y no guarda nada en tu aparato. Las letras y las imágenes se cargan desde la propia web, sin pedir nada a otros servicios. El formulario de la semana gratis solo se conecta con nuestra base de datos cuando lo envías, y tampoco usa cookies. Por eso no verás ningún aviso de cookies.</p>
<h2>La app Plantilla de Repaso</h2>
<p>Los datos de los alumnos dentro de la app se rigen por su propia <a href="{APP}/privacidad.html">política de privacidad</a>.</p>
</div></div></section></main>''' + pie_ruvi())

# ---------------------------------------------------------------- 404
(R / "404.html").write_text(cabeza_ruvi("Página no encontrada · Ruvï", "Esta página no existe.", "/404", noindex=True) + '''
<main><section class="texto-pag"><div class="in"><div>
<h1>Esta página no existe</h1>
<p class="lead">Puede que el enlace esté mal escrito o que la página se haya movido.</p>
<div class="btns"><a class="btn btn-p" href="/">Ir al inicio</a><a class="btn btn-s" href="/dos-decimas/">Ver Dos Décimas</a></div>
</div></div></section></main>''' + pie_ruvi(), encoding="utf-8")
print("escrito 404.html")

# ---------------------------------------------------------------- Tarifas (página aparte, solo para quien tenga el enlace)
t = (R / "_fuentes" / "tarifas.html").read_text(encoding="utf-8")
import re
t = re.sub(r'<link rel="preconnect"[^>]*>\s*', '', t)
t = re.sub(r'<link rel="stylesheet" href="https://fonts.googleapis.com[^>]*>', '<link rel="stylesheet" href="/fuentes/fuentes.css">', t)
t = t.replace('<meta name="claude:viewport-fit-sides" content="cover">', '')
t = re.sub(r'<img src="data:image/jpeg;base64,[^"]*" alt="Logo de Ruvï">', '<img src="/img/ruvi-monograma.png" alt="Logo de Ruvï" width="44" height="44">', t)
t = t.replace('.brand img{width:48px;height:48px;border-radius:50%;object-fit:cover;border:1px solid var(--line);box-shadow:0 4px 14px -8px var(--cobre-2);flex:none}', '.brand img{width:44px;height:44px;object-fit:contain;flex:none}')
t = t.replace('<div class="brand">', '<a class="brand" href="/" style="text-decoration:none;color:inherit">', 1)
t = t.replace('· Plantilla de Repaso</span></span></div>', '· Plantilla de Repaso</span></span></a>', 1)
t = t.replace('<span>Escríbenos: <b>hola@ruvilab.es</b></span>', '<span>Escríbenos: <b>hola@ruvilab.es</b> · <a href="/aviso-legal/" style="color:inherit">Aviso legal</a> · <a href="/privacidad/" style="color:inherit">Privacidad</a></span>')
assert 'base64' not in t and 'googleapis' not in t
t = ('<!doctype html>\n<html lang="es"><head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">\n'
     '<meta name="robots" content="noindex">\n<meta name="description" content="Tarifas de Plantilla de Repaso para academias, con calculadora de cuota.">\n'
     '<link rel="icon" type="image/png" href="/img/favicon.png">\n' + t.replace('</style>', 'body{margin:0}\n</style>\n</head><body>', 1) + '\n</body></html>')
escribir("/tarifas/", t)

# ---------------------------------------------------------------- Dos Décimas (la portada con el móvil)
# Estilos en panel.css y móviles 3D en dd-movil.js (cabecera en cabeza_panel).
# _movil: uno o dos móviles; en pantallas, «dd» es la pantalla de resultado que dibuja dd-movil.js
# (la que se mueve con la barra de la nota) y lo demás son capturas de /img/.
def _movil(pantallas, alt, sin_js):
    doble = " doble" if len(pantallas) > 1 else ""
    datos = ",".join(p if p == "dd" else f"/img/{p}?v={_huella('/img/' + p)}" for p in pantallas)
    return f'<div class="movil{doble}" data-pantallas="{datos}" data-alt="{alt}"><div class="movil-dom">{sin_js}</div><div class="movil-3d"></div></div>'
_MOVIL_JS = f'<script src="/dd-movil.js?v={_huella("dd-movil.js")}" defer></script>'

VIAS = [
  ("pregunta", "Pregunta", "app-pregunta-dd.png", "La lupa te marca los «NO» y los «salvo». Si no lo tienes claro, pulsas «Dudo».",
   "Una pregunta tipo test en la app con la lupa activada: en el enunciado resalta «no», «ni» y «salvo»; debajo, tres opciones, el cronómetro y los botones Dudo y Dejar en blanco"),
  ("resultado", "Resultado", "app-resultado.png", "Tu nota con −0,5 por fallo y si arriesgar te ha sumado o restado.",
   "Resultado de un test: un 7 sobre 10, aciertos, errores y preguntas en blanco, y cuántos puntos le ha sumado arriesgar en las que dudaba"),
  ("cuaderno", "Mi cuaderno", "app-cuaderno.png", "Cada fallo con la respuesta buena, el porqué y el artículo, y un botón para repetir solo esas.",
   "Mi cuaderno: un test con su nota, 7 aciertos y 3 errores, y una pregunta fallada con la respuesta dada, la correcta y el porqué"),
  ("temas", "Temas", "app-temas.png", "Del tema más flojo al más fuerte. Tocas uno y lo practicas.",
   "Pantalla «Cómo vas en cada tema»: cada tema con su porcentaje de acierto y su barra, del más flojo al más fuerte"),
  ("fisicas", "Físicas", "app-fisicas.png", "Metes tus marcas de circuito, dominadas (o barra, si eres mujer) y 1.000 m. Te da los puntos de cada prueba con el baremo de la convocatoria, tu media y lo que te falta, y te dibuja cómo mejoras.",
   "Pantalla Físicas de la app: tu evolución de 5,00 a 8,00 de media en 63 días, un gráfico de barras con los puntos de antes y de ahora en circuito, dominadas y carrera, y cada prueba con lo que ha mejorado"),
]
def _vias(vias=None):
    vias = vias or VIAS
    botones = "".join(f'<li><button type="button" class="via" data-via="{k}" aria-pressed="{"true" if i == 0 else "false"}"><span class="n">{i + 1:02d}</span><span class="que">{n}</span><span class="para">{p}</span></button></li>' for i, (k, n, _, p, _a) in enumerate(vias))
    oculto = ' aria-hidden="true"'
    imgs = "".join(f'<img src="/img/{img}" data-via="{k}" data-alt="{a}" alt="{a if i == 0 else ""}"{"" if i == 0 else oculto} class="{"activa" if i == 0 else ""}" width="780" height="1496" loading="lazy">' for i, (k, _, img, _p, a) in enumerate(vias))
    return botones, imgs
_VIAS_BOTONES, _VIAS_IMGS = _vias(VIAS[:3])   # Pregunta, Resultado y Mi cuaderno; Temas y Físicas quedan en el vídeo y en «Y además»

def _tarifas_nueva():
    f = TARIFA_FUNDADOR
    filas = [f'''<li class="tarifa fundador"><span class="plan">Fundador</span><span class="precio">{f["precio"]}<small>{f["periodo"]}</small></span>
      <span class="det">Solo para las {f["plazas"]} primeras personas, para siempre mientras sigas suscrito. Después, 10,99 € al mes.</span>
      <a class="btn" href="{f["enlace"]}" rel="noopener">Quiero este precio</a></li>''']
    for t in TARIFAS_DD:
        sale = f'Sale a {t["al_mes"]} al mes (<b>{t["ahorro"]}</b>). ' if t["al_mes"] else ""
        clase = "tarifa dest" if t.get("destacada") else "tarifa"
        boton = "btn btn-p" if t.get("destacada") else "btn btn-s"
        filas.append(f'''<li class="{clase}"><span class="plan">{t["nombre"]}</span><span class="precio">{t["precio"]}<small>{t["periodo"]}</small></span>
      <span class="det">{sale}{t["nota"]}</span><a class="{boton}" href="{t["enlace"]}" rel="noopener">Elegir</a></li>''')
    return "".join(filas)

VIAS_JS = """<script>
(function(){
  // Vías: cada fila elige qué pantalla de la app se ve
  var bs=document.querySelectorAll(".via"),pant=document.querySelector(".pantalla");if(!bs.length||!pant)return;
  bs.forEach(function(b){b.addEventListener("click",function(){
    bs.forEach(function(o){o.setAttribute("aria-pressed",o===b)});
    pant.classList.add("cambia");setTimeout(function(){pant.classList.remove("cambia")},260);
    pant.querySelectorAll("img").forEach(function(i){var si=i.dataset.via===b.dataset.via;i.classList.toggle("activa",si);i.alt=si?i.dataset.alt:"";if(si){i.removeAttribute("aria-hidden");i.loading="eager"}else i.setAttribute("aria-hidden","true")});
    // en el móvil la pantalla queda encima de la lista: si no se ve, se sube hasta ella
    var r=pant.getBoundingClientRect();if(matchMedia("(max-width:900px)").matches&&(r.top<70||r.bottom>innerHeight))pant.scrollIntoView({block:"center",behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth"});
  })});
})();
</script>"""

# Tarifas plegadas: se abren con el botón grande «Ver tarifas» (sin JavaScript se ven abiertas)
TARIFAS_JS = """<script>
(function(){
  var b=document.getElementById("ver-tarifas"),l=document.getElementById("lista-tarifas");if(!b||!l)return;
  l.classList.add("plegada");
  b.addEventListener("click",function(){
    var abrir=b.getAttribute("aria-expanded")!=="true";
    b.setAttribute("aria-expanded",abrir);b.querySelector(".vt-txt").textContent=abrir?"Ocultar tarifas":"Ver tarifas";
    l.classList.toggle("plegada",!abrir);
    if(abrir)setTimeout(function(){var r=l.getBoundingClientRect();if(r.bottom>innerHeight)scrollBy({top:Math.min(r.top-90,r.bottom-innerHeight+24),behavior:matchMedia("(prefers-reduced-motion: reduce)").matches?"auto":"smooth"})},380);
  });
})();
</script>"""

# vídeo de la portada: sin sonido hasta que se pide; si el sistema pide menos movimiento, no arranca solo
PV_JS = """<script>
(function(){var v=document.getElementById("pv"),b=document.getElementById("pv-sonido");if(!v)return;
if(window.matchMedia&&matchMedia("(max-width: 700px)").matches)v.poster="/img/dosdecimas-presentacion-movil.jpg";
if(window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches){v.removeAttribute("autoplay");v.pause();v.controls=true;}
if(b)b.addEventListener("click",function(){v.muted=!v.muted;if(!v.muted){v.currentTime=0;v.play();}b.setAttribute("aria-pressed",String(!v.muted));b.textContent=v.muted?"Activar sonido":"Quitar sonido";});
})();
</script>"""

# botón fijo del móvil: aparece al bajar y se esconde mientras se ve un formulario de la prueba; al pulsarlo sube al de arriba
BARRA_JS = """<script>
(function(){var b=document.getElementById("barra-fija"),fs=document.querySelectorAll(".prueba-form");if(!b||!fs.length||!("IntersectionObserver" in window))return;
var vis=new Set(),pinta=function(){b.classList.toggle("ver",!vis.size&&scrollY>200)};b.hidden=false;
var io=new IntersectionObserver(function(es){es.forEach(function(e){e.isIntersecting?vis.add(e.target):vis.delete(e.target)});pinta()},{rootMargin:"-60px 0px 0px 0px"});
fs.forEach(function(f){io.observe(f)});addEventListener("scroll",pinta,{passive:true});
b.addEventListener("click",function(){setTimeout(function(){var i=document.querySelector("#prueba input[name=nombre]");if(i)i.focus({preventScroll:true})},500)});
})();
</script>"""

# Pregunta de portada: la 1.ª del test gratis, para responder de un toque nada más llegar (quien viene de una historia
# no rellena un formulario en frío, pero sí contesta una pregunta). Al responder se apunta «test_empezado» en la página
# dos-decimas y se ofrece seguir con las 19 restantes: el test gratis las retoma desde la 2 con ?p1=<respuesta>.
_P1 = _json.loads((R / "_fuentes" / "test-gratis.json").read_text(encoding="utf-8"))[0]
_P1_PORQUE = "Art. 81.2 de la Constitución: las leyes orgánicas exigen mayoría absoluta del Congreso, en una votación final sobre el conjunto del proyecto. La «simple» es la trampa."
def _pregunta_portada():
    ops = "".join(f'<button class="tg-op" type="button" data-k="{k}"><b>{"abc"[k]}</b><span>{html.escape(o)}</span></button>' for k, o in enumerate(_P1["o"]))
    return f'''<div class="p1" id="p1" data-a="{_P1["a"]}" data-porque="{html.escape(_P1_PORQUE)}">
        <p class="p1-tit">¿Te la sabes? <span>Pregunta real del examen de 2026</span></p>
        <p class="p1-q">{html.escape(_P1["q"])}</p>
        <div class="p1-ops">{ops}</div>
        <div class="p1-res" role="status" hidden></div>
      </div>'''

P1_JS = """<script>
(function(){
  var c=document.getElementById("p1");if(!c)return;var a=+c.dataset.a,hecho=0,bs=c.querySelectorAll(".p1-ops .tg-op");
  Array.prototype.forEach.call(bs,function(b){b.addEventListener("click",function(){
    if(hecho)return;hecho=1;var k=+b.dataset.k;window.ddCuenta&&ddCuenta("test_empezado");
    Array.prototype.forEach.call(bs,function(x){var n=+x.dataset.k;x.disabled=true;if(n===a)x.classList.add("bien");else if(n===k)x.classList.add("mal")});
    var r=c.querySelector(".p1-res"),p=document.createElement("p"),w=document.createElement("p"),ir=document.createElement("a");
    p.innerHTML=k===a?"<b>¡Bien!</b> Esa era.":"<b>Era la "+"abc"[a]+".</b> Así se van las décimas.";
    w.className="porque";w.textContent=c.dataset.porque;
    ir.className="btn btn-p";ir.href="/dos-decimas/test-gratis/?p1="+k;ir.textContent="Sigue: quedan 9 del examen";
    r.appendChild(p);r.appendChild(w);r.appendChild(ir);r.hidden=false;
  })});
})();
</script>"""

# Cuenta atrás del simulacro: abre cada viernes a las 14:00 y cierra el domingo a las 21:00, hora de Madrid, todas las
# semanas. Es un reloj fijo (no lee la base de datos): antes de abrir dice cuánto falta; abierto, cuánto queda para cerrar.
# Se calcula con la hora de Madrid aunque el visitante esté en otro huso. (El fin de semana del cambio de hora puede
# desviarse una hora.) Sin JavaScript no se ve: la sección del simulacro ya dice los horarios.
CUENTA_SIM_JS = """<script>
(function(){
  var es=document.querySelectorAll(".cuenta-sim");if(!es.length||!window.Intl)return;
  function madrid(){var o={};new Intl.DateTimeFormat("en-GB",{timeZone:"Europe/Madrid",hourCycle:"h23",year:"numeric",month:"numeric",day:"numeric",hour:"numeric",minute:"numeric",second:"numeric"}).formatToParts(new Date()).forEach(function(p){o[p.type]=+p.value});
    return new Date(Date.UTC(o.year,o.month-1,o.day,o.hour,o.minute,o.second))}
  window.ddSimulacro=function(a){   // a: la hora de Madrid puesta como si fuera UTC
    var d=a.getUTCDay(),lunes=new Date(Date.UTC(a.getUTCFullYear(),a.getUTCMonth(),a.getUTCDate()-((d+6)%7)));
    var abre=new Date(lunes.getTime()+4*864e5+14*36e5),cierra=new Date(lunes.getTime()+6*864e5+21*36e5);
    if(a>=cierra)abre=new Date(abre.getTime()+7*864e5);
    var abierto=a>=abre&&a<cierra,ms=(abierto?cierra:abre)-a,m=Math.max(1,Math.ceil(ms/6e4)),dd=Math.floor(m/1440),h=Math.floor(m%1440/60),mi=m%60;
    var t=dd>0?dd+(dd===1?" día":" días")+(h?" y "+h+" h":""):h>0?h+" h"+(mi?" "+mi+" min":""):mi+" min";
    return{abierto:abierto,texto:abierto?"El simulacro está abierto: cierra en ":"El próximo simulacro abre en ",tiempo:t}};
  function pinta(){var r=ddSimulacro(madrid());es.forEach(function(e){e.innerHTML=r.texto+"<b>"+r.tiempo+"</b>";e.classList.toggle("abierto",r.abierto);e.hidden=false})}
  pinta();setInterval(pinta,30000);
})();
</script>"""

# anclas de la página antigua (anuncios, mensajes, el test gratis) que ahora tienen otro nombre
ANCLAS_JS = """<script>
(function(){var m={"#precio":"#planes","#entrar":"#prueba","#decimas":"#prueba","#empezar":"#prueba"};if(m[location.hash])location.replace(m[location.hash])})();
</script>"""

_cab_nueva = cabeza_panel("Dos Décimas · Tests de Policía Nacional",
  "Dos Décimas: tests de Policía Nacional (Escala Básica) a nivel de examen, comprobados con la ley vigente del BOE. Hechos por un opositor que se quedó a dos décimas del corte.", "/dos-decimas/anterior/", noindex=True)

# Portada anterior (panel de tablillas), sustituida el 12-11-2026 por la editorial; se guarda sin indexar por si hay que volver
escribir("/dos-decimas/anterior/", _cab_nueva + f"""
<main>
<section class="portada venta"><div class="in">
  <div class="cabeza con-video">
    <div class="cabeza-txt">
      <h1>Me quedé fuera por dos décimas.</h1>
    </div>
    <div class="portada-video">
      <video id="pv" autoplay muted loop playsinline preload="metadata" poster="/img/dosdecimas-presentacion.jpg" width="1920" height="1080" aria-label="Vídeo de Dos Décimas con todas las funciones de la app: tests por tema, lupa de negaciones, el porqué de cada fallo, repaso de 5 minutos, Mis trampas, el simulacro de fin de semana, El Atestado, los exámenes oficiales y las físicas"><source src="/video/dosdecimas-presentacion-movil.mp4" type="video/mp4" media="(max-width: 700px)"><source src="/video/dosdecimas-presentacion.mp4" type="video/mp4"></video>
      <button class="pv-sonido" id="pv-sonido" type="button" aria-pressed="false">Activar sonido</button>
    </div>
  </div>
  <div class="entrada">
    <div>
      <p class="sub">Saqué un 6,85 y el corte fue un {DD_CORTE}. Dos Décimas te enseña <b>dónde pierdes las tuyas</b>, para que a ti no te pase.</p>
      {_pregunta_portada()}
    </div>
    <div class="alta alta-cta" id="prueba">
      <h2 class="ac-tit">Pruébala <em>7 días gratis</em></h2>
      <p class="cuenta-sim" hidden></p>
      {dd_form("web", "Quiero mi semana gratis")}
      <ol class="pasos">
        <li><span>Deja tu nombre y tu email aquí.</span></li>
        <li><span>Te llega un correo: pulsa el botón.</span></li>
        <li><span>Elige tu contraseña. Ya estás dentro.</span></li>
      </ol>
      <p class="ac-compra">¿Lo tienes claro? <a href="#planes">Suscríbete desde {TARIFA_FUNDADOR["precio"]} al mes</a>, sin permanencia.</p>
    </div>
  </div>
</div></section>

<section class="sec vias" id="como"><div class="in">
  <div class="cabeza-sec ent"><h2 class="titulo gira">Dónde se van <em>tus décimas</em></h2><p class="gira">Un banco de preguntas te dice que has fallado. Dos Décimas te dice por qué y no te deja fallar lo mismo otra vez.</p></div>
  <div class="cuerpo">
    <div>
      <ul class="lista-vias">{_VIAS_BOTONES}</ul>
      <p class="ademas">Y además: <b>Mis trampas</b> (en qué tipo de pregunta caes), <b>repaso de 5 minutos</b> al día con tus fallos, <b>cómo vas en cada tema</b>, <b>12 exámenes oficiales</b> desde 2015 con su corte y <b>las físicas</b> con el baremo de la convocatoria.</p>
    </div>
    <div class="pantalla" aria-live="polite"><div class="vidrio">{_VIAS_IMGS}</div></div>
  </div>
</div></section>

<section class="sec" id="planes"><div class="in">
  <div class="cabeza-sec ent"><h2 class="titulo gira">Tarifas</h2><p class="gira">Todas incluyen lo mismo. Sin permanencia y con el IVA incluido.</p></div>
  <div class="lista-tarifas" id="lista-tarifas"><div class="lt-in">
  <ul class="tarifas">{_tarifas_nueva()}</ul>
  <p class="pie-tarifas">Pago seguro con Stripe: tus datos de tarjeta no llegan a nosotros. Paga con el mismo email con el que pruebas la app.</p>
  </div></div>
</div></section>

<section class="sec simu"><div class="in">
  <div class="cabeza-sec ent"><h2 class="titulo gira">Un simulacro <em>cada fin de semana</em></h2><p class="gira">Como el día del examen: un intento y sin repetir.</p></div>
  <p class="cuenta-sim grande ent" hidden></p>
  <ul class="salidas ent">
    <li class="gira"><span class="hora"><span class="rotulo">VIE</span><span class="rotulo">14:00</span></span><span class="destino">Simulacro<small>100 preguntas y 50 minutos</small></span><span class="estado"><span class="rotulo cobre">Abre</span></span></li>
    <li class="gira"><span class="hora"><span class="rotulo">DOM</span><span class="rotulo">21:00</span></span><span class="destino">Tu nota y el corte<small>Al cerrar ves si habrías pasado</small></span><span class="estado"><span class="rotulo">Cierra</span></span></li>
  </ul>
  <p class="nota-sim ent"><span class="gira">Cuando cierre, tienes en la app la corrección de tus fallos y de las que dejaste en blanco, con el porqué de cada una.</span></p>
</div></section>

<section class="sec faq" id="faq"><div class="in">
  <div class="cuerpo">
    <div class="ent"><h2 class="titulo gira">Preguntas</h2><p class="suave" style="margin-top:20px">¿Otra duda? Escribe a <a href="mailto:{DD_CORREO}">{DD_CORREO}</a>.</p></div>
    <div>{FAQ_DD_HTML}</div>
  </div>
</div></section>
</main>
<a class="barra-fija" id="barra-fija" href="#prueba" hidden>7 días gratis<span>Empezar</span></a>
""" + pie("dd", PRUEBA_JS, P1_JS, VIAS_JS, PV_JS, BARRA_JS, CUENTA_SIM_JS, ANCLAS_JS))

# /dos-decimas/nueva/ fue la ruta de prueba: lleva a la de verdad
escribir("/dos-decimas/nueva/", '''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="robots" content="noindex"><link rel="canonical" href="https://ruvilab.es/dos-decimas/">
<title>Dos Décimas</title><script>location.replace("/dos-decimas/"+location.hash)</script></head>
<body><p><a href="/dos-decimas/">Ir a Dos Décimas</a></p></body></html>''')


# ---------------------------------------------------------------- Ruvï y Plantilla de Repaso, con el mismo móvil
_INICIO_PR = f'<img src="/img/app-inicio.png" alt="Pantalla de inicio de Plantilla de Repaso" width="780" height="1496">'

_PANT = lambda img, alt: f'<div class="movil"><img src="/img/{img}" alt="{alt}" width="780" height="1496"></div>'
escribir("/", cabeza_ruvi("Ruvï · Herramientas para preparar oposiciones",
  "Ruvï crea herramientas para preparar oposiciones. Su app Dos Décimas tiene tests de Policía Nacional para quien se prepara por su cuenta.", "/", actual="/")
+ f'''
<main>
<section class="portada"><div class="in">
  <div>
    <h1 class="gancho">Herramientas para preparar <em>oposiciones</em>.</h1>
    <p class="sub">Ruvï hace <b>Dos Décimas</b>, la app de test de Policía Nacional para quien se prepara por su cuenta. Con preguntas como las del examen y corregidas con la ley.</p>
    <div class="btns"><a class="btn btn-p" href="/dos-decimas/">Ver Dos Décimas</a><a class="btn btn-s" href="#contacto">Contacto</a></div>
  </div>
  <div class="moviles">{_PANT("app-pregunta-dd.png", "Una pregunta en Dos Décimas, con la lupa que resalta las negaciones")}</div>
</div></section>

<section class="sec claro"><div class="in">
  <div class="cabeza ent"><h2 class="tit">Lo que hacemos</h2></div>
  <ol class="filas">
    <li class="fila ent"><span class="n">01</span><div><span class="para">Para opositores</span><h3>Dos Décimas</h3><p>Para quien prepara Policía Nacional por su cuenta. Las preguntas siguen los 45 temas del temario oficial, con exámenes oficiales y un simulacro cada fin de semana. Pruébala 7 días gratis.</p></div>
      <div class="btns"><a class="btn btn-p" href="/dos-decimas/">Ver Dos Décimas</a></div></li>
    <li class="fila ent"><span class="n">02</span><div><span class="para">Para academias</span><h3>Panel para academias</h3><p>Para la dirección y los profesores de una academia de oposiciones. Avisa de qué alumnos están dejando de venir y por qué, reúne la historia de cada uno y nada sale hacia un alumno sin el visto bueno de la dirección.</p></div>
      <div class="btns"><a class="btn btn-p" href="/academias/">Ver el panel</a></div></li>
  </ol>
</div></section>

<section class="sec banda" id="nosotros"><div class="in partida ent">
  <h2 class="tit">Quiénes somos</h2>
  <p>Soy Alejandro, opositor a Policía Nacional. Creé Dos Décimas al echar en falta tests que se parecieran de verdad al examen, para quien se prepara por su cuenta. Junto a mi socio, miembro de las Fuerzas y Cuerpos de Seguridad del Estado que también pasó por la oposición, fundamos Ruvï.</p>
</div></section>

{contacto_ruvi("Contacto", "¿Tienes una academia o quieres hablar con nosotros? Escríbenos.")}
</main>
''' + pie_ruvi())

# ---------------------------------------------------------------- Panel para academias (/academias/), 12-12-2026 (Manu)
# La página de producto del panel, con el mismo esquema que tenía Plantilla de Repaso (portada, pantallas con pestañas,
# cómo funciona, preguntas y contacto). Capturas de la maqueta con datos de ejemplo inventados (img/panel-*.jpg).
# Sin precios. Reglas del producto: el director aprueba todo mensaje, avisos por reglas a la vista y sin datos de salud.
VIAS_AC = [
  ("hoy", "Hoy", "panel-hoy.jpg", "Al entrar ves quién necesita atención, cuántos alumnos están activos esta semana y lo que espera tu decisión.",
   "Pantalla Hoy del panel con datos de ejemplo: 71 % de alumnos activos esta semana, el estado de la academia (4 en atención urgente, 3 en seguimiento, 5 al día) y la motivación media"),
  ("alerta", "Avisos", "panel-alerta.jpg", "Cada aviso dice por qué salta: días sin entrar, faltas seguidas, el plan sin cumplir. Y propone qué hacer. Sugiere, no decide.",
   "Aviso de un alumno de ejemplo: 9 días sin actividad, 3 faltas seguidas, el cumplimiento del plan del 80 % al 20 % y la recomendación de una llamada breve del tutor"),
  ("ficha", "Ficha del alumno", "panel-ficha.jpg", "Toda la historia de cada alumno en una página: su objetivo, sus simulacros, cada contacto y en qué punto está su aviso.",
   "Ficha de un alumno de ejemplo con su grupo, su tutor, el aviso de atención urgente y los botones para registrar un contacto, proponer un mensaje o crear una tarea"),
  ("com", "Comunicación", "panel-com.jpg", "Los profesores proponen mensajes y la dirección los aprueba. Nada le llega a un alumno sin ese visto bueno, y queda apuntado quién lo dio.",
   "Pantalla Comunicación con dos mensajes de ejemplo pendientes de aprobar, cada uno con los botones Aprobar y enviar, Editar y Rechazar"),
  ("dinero", "Dinero", "panel-dinero.jpg", "Solo para la dirección: lo cobrado, quién va con retraso y cómo cierra el mes. Los profesores no ven cuotas ni deudas.",
   "Pantalla Dinero con datos de ejemplo: lo cobrado y lo pendiente del mes, los gastos y el margen si se cobra todo"),
]
_AC_BOTONES, _AC_IMGS = _vias(VIAS_AC)
FAQ_AC = [
  ("¿Para qué academias sirve?", "Para academias de oposiciones, de cualquier cuerpo. En la demo verás grupos de Policía Nacional y Guardia Civil, y lo adaptamos a vuestros grupos y profesores."),
  ("¿Quién decide cuándo salta un aviso?", "Vosotros. Los avisos salen de reglas a la vista, como cuántos días sin entrar o cuántas faltas seguidas, y las podéis cambiar. No ponen etiquetas a nadie: señalan lo que se ve y una persona decide qué hacer."),
  ("¿Puede salir un mensaje sin que lo vea la dirección?", "No. Los profesores los proponen y la dirección los aprueba, los edita o los rechaza. Queda apuntado quién aprobó cada uno."),
  ("¿Quién ve qué?", "La dirección lo ve todo. Los profesores ven su trabajo con los alumnos, pero no las cuotas ni las deudas."),
  ("¿Qué datos se guardan de los alumnos?", "Los del seguimiento de la academia: asistencia, actividad, simulacros, contactos y cuotas. Ningún dato de salud."),
]
CUERPO_AC = ("Hola:\n\nOs escribo desde ruvilab.es: me interesa el panel para academias.\n\n"
             "Academia: \nCiudad: \nNúmero de alumnos: \nTeléfono de contacto: \nMejor día y hora para la videollamada: \n\nGracias.")
_FAQ_AC = "".join(f'<details><summary>{q}{_MAS}</summary><p>{r}</p></details>' for q, r in FAQ_AC)

escribir("/academias/", cabeza_ruvi("Panel para academias · Ruvï",
  "Un panel para academias de oposiciones: avisa de qué alumnos están dejando de venir y por qué, reúne la historia de cada uno y nada sale hacia un alumno sin el visto bueno de la dirección.", "/academias/", actual="/academias/")
+ f'''
<style>.ordenador{{margin:clamp(32px,4vw,56px) 0 0}}.ordenador img{{display:block;width:100%;height:auto;border-radius:18px;border:1px solid var(--raya-noche);box-shadow:0 40px 90px rgba(0,0,0,.55)}}.ordenador figcaption{{margin-top:14px;font-size:.95rem;color:var(--crema-2)}}</style>
<main>
<section class="portada"><div class="in">
  <div>
    <h1 class="gancho">Que ningún alumno se vaya <em>sin avisar</em>.</h1>
    <p class="sub">Un panel para la dirección y los profesores de tu academia de oposiciones. Ves <b>quién está dejando de venir y por qué</b>, qué hacer con cada uno y nada sale hacia un alumno sin tu visto bueno.</p>
    <div class="btns"><a class="btn btn-p" href="#contacto">Pide una demo</a><a class="btn btn-s" href="#panel">Ver el panel</a></div>
    <p class="nota">Todas las capturas llevan datos de ejemplo.</p>
  </div>
  <div class="moviles">{_PANT("panel-hoy.jpg", "Pantalla Hoy del panel con datos de ejemplo: alumnos activos, estado de la academia y motivación media")}{_PANT("panel-alerta.jpg", "Aviso de un alumno de ejemplo con los motivos y la acción recomendada")}</div>
</div></section>

<section class="sec claro" id="panel"><div class="in">
  <div class="cabeza ent"><h2 class="tit">Lo que ves cada día</h2><p class="sub">En el móvil o el ordenador, sin instalar nada.</p></div>
  <div class="vias-cuerpo">
    <div>
      <ul class="lista-vias">{_AC_BOTONES}</ul>
      <p class="ademas">Y además: <b>pasar lista</b> en un toque, <b>tareas</b> para cada profesor, el <b>calendario</b> de simulacros, los <b>resultados de cada convocatoria</b> y <b>noticias de fuentes oficiales</b> para compartir con un grupo. Y si vas con prisa, <b>dictas un audio</b> y el panel lo convierte en tareas y mensajes que tú revisas.</p>
    </div>
    <div class="pantalla" aria-live="polite"><div class="vidrio">{_AC_IMGS}</div></div>
  </div>
</div></section>

<section class="sec noche"><div class="in">
  <div class="cabeza ent"><h2 class="tit">También en el ordenador</h2><p class="sub">El mapa de la academia de un vistazo: cada alumno con su color, grupo por grupo.</p></div>
  <figure class="ordenador ent"><img src="/img/panel-ordenador.jpg" alt="El panel en el ordenador con datos de ejemplo: la pantalla Hoy con los alumnos activos, el estado de la academia, los avisos del día y el mapa de alumnos por grupo" width="1600" height="1000" loading="lazy"><figcaption>Datos de ejemplo: los nombres y las cifras son inventados.</figcaption></figure>
</div></section>

<section class="sec claro" id="como"><div class="in">
  <div class="cabeza ent"><h2 class="tit">Cómo empezamos</h2></div>
  <ol class="filas sin-btn">
    <li class="fila ent"><span class="n">01</span><div><h3>Nos contáis cómo trabajáis</h3><p>Vuestros grupos, vuestros profesores y las oposiciones que preparáis.</p></div></li>
    <li class="fila ent"><span class="n">02</span><div><h3>Cargamos vuestros alumnos</h3><p>Desde la hoja de cálculo que ya tenéis, sin teclearlos uno a uno.</p></div></li>
    <li class="fila ent"><span class="n">03</span><div><h3>Ajustáis los avisos</h3><p>Decidís cuándo salta cada aviso y quién se encarga de cada alumno.</p></div></li>
  </ol>
</div></section>

<section class="sec banda"><div class="in partida ent">
  <h2 class="tit">Lo que no hace</h2>
  <p>No pone etiquetas a los alumnos: señala lo que se ve, como las faltas o los días sin entrar, y una persona decide. No envía nada por su cuenta. Y no guarda datos de salud.</p>
</div></section>

<section class="sec claro"><div class="in preguntas">
  <h2 class="tit ent">Preguntas</h2>
  <div>{_FAQ_AC}</div>
</div></section>

{contacto_ruvi("Te lo enseñamos", "En una videollamada de 15 minutos, con datos de ejemplo. Cuéntanos cuántos alumnos y grupos tenéis.", CUERPO_AC)}
</main>
''' + pie_ruvi(VIAS_JS))

VIAS_PR = [
  ("inicio", "Inicio", "app-inicio.png", "El alumno ve sus fallos por repasar, su última nota y elige tema, número de preguntas y corrección.",
   "Pantalla de inicio del alumno: aviso de fallos por repasar, su última nota, preguntas hechas, y la elección de tema, número de preguntas y corrección"),
  ("pregunta", "Pregunta", "app-pregunta.png", "Tres opciones, −0,5 por fallo y cronómetro: las mismas reglas con las que se van a examinar.",
   "Una pregunta tipo test en la app, con tres opciones, el cronómetro y los botones Dudo y Dejar en blanco"),
  ("resultado", "Resultado", "app-resultado.png", "Su nota y si arriesgar en las que dudaba le ha sumado o restado.",
   "Resultado de un test: un 7 sobre 10, aciertos, errores y preguntas en blanco, y cuántos puntos le ha sumado arriesgar en las que dudaba"),
]
_PR_BOTONES, _PR_IMGS = _vias(VIAS_PR)
PACKS = [("Tests", "Tests tipo examen, corrección con la ley y cuaderno de fallos.", False),
         ("Plus", "Todo lo de Tests, más el plan semanal y las preguntas más falladas.", False),
         ("Completo", "Todo lo anterior, más el ranking de alumnos y las pruebas físicas.", True)]
_PACKS = "".join(f'<li class="pack{" dest" if d else ""}"><span class="plan">{n}</span><span class="det">{t}</span></li>' for n, t, d in PACKS)
FAQ_PR = [
  ("¿Sirve para otras oposiciones?", "Sí. Adaptamos el temario, el número de opciones, la penalización y el tiempo al examen de cada oposición tipo test."),
  ("¿Podemos probarla con nuestro temario?", "Durante el mes gratis practicáis con preguntas de vuestros temas sacadas del BOE, revisadas por vuestros profesores. Si os quedáis, preparamos las de vuestro propio temario."),
  ("¿Qué datos se guardan de los alumnos?", "Nombre, email y progreso, en la Unión Europea. Cada academia solo ve los suyos y firmamos un contrato de protección de datos."),
  ("¿Y si una pregunta tiene un error?", "Los alumnos avisan desde la propia pregunta y la corregimos para todos."),
  ("¿Nuestro temario se usa para otras academias?", "No. El temario y sus preguntas son solo vuestros."),
]
_FAQ_PR = "".join(f'<details><summary>{q}{_MAS}</summary><p>{r}</p></details>' for q, r in FAQ_PR)

escribir("/plantilla-repaso/", cabeza_ruvi("Plantilla de Repaso · Tu temario, convertido en examen",
  "Tests tipo examen para tu academia, de Policía Nacional o cualquier oposición tipo test: preguntas de tus temas, revisadas por tus profesores, con corrección con la ley.", "/plantilla-repaso/", og="plantilla-og.jpg", actual="/plantilla-repaso/")
+ f'''
<main>
<section class="portada"><div class="in">
  <div>
    <h1 class="gancho">Tu temario, convertido en <em>examen</em>.</h1>
    <p class="sub">Hacemos las preguntas de vuestros temas y vuestros alumnos practican en una app, como el día del examen. Nació para Policía Nacional y se adapta a <b>cualquier oposición tipo test</b>.</p>
    <div class="btns"><a class="btn btn-p" href="#contacto">Pruébala con tus temas</a><a class="btn btn-s" href="#demo">Ver la demo</a></div>
    <p class="nota">Primer mes gratis y sin permanencia.</p>
  </div>
  <div class="moviles">{_PANT("app-inicio.png", "Pantalla de inicio de Plantilla de Repaso: los fallos por repasar, la última nota y el tema para practicar")}</div>
</div></section>

<section class="sec claro" id="app"><div class="in">
  <div class="cabeza ent"><h2 class="tit">Como el examen real</h2><p class="sub">Practican con las mismas reglas con las que se van a examinar, en el móvil o el ordenador y sin instalar nada.</p></div>
  <div class="vias-cuerpo">
    <div>
      <ul class="lista-vias">{_PR_BOTONES}</ul>
      <p class="ademas">Y además: <b>cada fallo corregido con la ley</b> (la buena, el porqué y el artículo), <b>«Dudo»</b> para saber si arriesgar les suma, un <b>cuaderno de fallos</b> que les devuelve lo que fallaron hasta que lo aciertan y, nuevo, <b>sus trampas</b> (plazos, órganos, «podrá» o «deberá»…), un <b>repaso de 5 minutos</b> para cada día y un <b>diagnóstico</b> tras cada test largo.</p>
    </div>
    <div class="pantalla" aria-live="polite"><div class="vidrio">{_PR_IMGS}</div></div>
  </div>
</div></section>

<section class="sec noche demo" id="demo"><div class="in">
  <div class="cabeza ent"><h2 class="tit">La demo, en un minuto</h2></div>
  <video class="v-ancho" controls playsinline preload="none" poster="/img/demo-horizontal.jpg" width="1280" height="720" aria-label="Demo de Plantilla de Repaso en vídeo horizontal"><source src="/video/demo-horizontal.mp4" type="video/mp4"></video>
  <video class="v-movil" controls playsinline preload="none" poster="/img/demo-vertical.jpg" width="720" height="1280" aria-label="Demo de Plantilla de Repaso en vídeo vertical"><source src="/video/demo-vertical.mp4" type="video/mp4"></video>
</div></section>

<section class="sec claro" id="como"><div class="in">
  <div class="cabeza ent"><h2 class="tit">Cómo funciona</h2></div>
  <ol class="filas sin-btn">
    <li class="fila ent"><span class="n">01</span><div><h3>Elegís los temas</h3><p>Preguntas del BOE o de vuestro temario, que es solo vuestro.</p></div></li>
    <li class="fila ent"><span class="n">02</span><div><h3>Vuestros profesores las revisan</h3><p>Ninguna llega a los alumnos sin su visto bueno.</p></div></li>
    <li class="fila ent"><span class="n">03</span><div><h3>Los alumnos practican</h3><p>Les damos de alta con su email y empiezan.</p></div></li>
  </ol>
</div></section>

<section class="sec noche"><div class="in">
  <div class="cabeza ent"><h2 class="tit">Tres packs</h2><p class="sub">El precio depende del número de alumnos.</p></div>
  <ul class="packs ent">{_PACKS}</ul>
  <div class="btns tras"><a class="btn btn-p" href="#contacto">Pide las tarifas</a></div>
</div></section>

<section class="sec claro"><div class="in preguntas">
  <h2 class="tit ent">Preguntas</h2>
  <div>{_FAQ_PR}</div>
</div></section>

{contacto_ruvi("Pruébala un mes gratis", "Te la enseñamos con tus temas en una videollamada de 15 minutos.")}
</main>
''' + pie_ruvi(VIAS_JS))


# ---------------------------------------------------------------- Mapa del sitio y robots (para Google)
# Solo las páginas públicas que queremos que salgan en buscadores.
# La portada lleva el formulario arriba (13-11-2026): su «¿Dónde nos viste?» cambia de color al elegir
PRUEBA_JS_PORTADA = PRUEBA_JS.replace('  document.querySelectorAll(".prueba-form").forEach(activarPrueba);\n',
  '  document.querySelectorAll(".prueba-form").forEach(activarPrueba);\n  document.querySelectorAll(".portada-form select").forEach(function(x){x.addEventListener("change",function(){x.classList.toggle("elegido",!!x.value)})});\n', 1)

# ---------------------------------------------------------------- Dos Décimas: portada editorial (/dos-decimas/), desde el 12-11-2026
# Inspirada en el antes y después «Velde» que guardó Alejandro en TikTok (11-11-2026): fondo claro, palabra gigante,
# cifras grandes, tarjetas con pie y un cierre oscuro con una frase enorme. Lleva el contador anónimo (CUENTA_JS), el
# formulario de verdad (pedir_prueba), la pregunta de portada y las anclas antiguas (#precio, #entrar…).
FUNCIONES_V = [
  ("estilo/tests.jpg", "Tests de cada tema", "10, 20, 50 o 100 preguntas, con corrección al momento o al final.", "La app con un tema elegido, 20 preguntas y corrección al momento"),
  ("app-cuaderno.png", "Cada fallo, con su porqué", "La respuesta buena, el porqué y lo que dice la ley. Y un botón para repetir solo esas.", "Mi cuaderno con una pregunta fallada, la correcta y el porqué"),
  ("estilo/dudo.jpg", "«Dudo» y «Dejar en blanco»", "Como en el examen: −0,5 por fallo. Marcas las que dudas y luego ves si te compensó.", "Una pregunta con los botones Dudo y Dejar en blanco"),
  ("app-pregunta-dd.png", "Lupa de negaciones", "Te resalta los «NO», los «salvo» y los «excepto» para que no se te escapen.", "Una pregunta con la lupa activada: resalta «no», «ni» y «salvo»"),
  ("estilo/repaso.jpg", "Repaso de 5 minutos", "Tus fallos pendientes cada día, sin pensar qué toca, y tu racha.", "Pantalla Repasar con el repaso de 5 minutos y los fallos pendientes"),
]
_TARJETAS_V = "".join(f'''<li class="v-tarjeta rev">
        <figure{' class="marco"' if img.endswith('.png') else ''}><img src="/img/{img}" alt="{a}" loading="lazy"></figure>
        <p class="v-pie"><span class="v-num">{i + 1:02d}</span><b>{n}</b>{p}</p>
      </li>''' for i, (img, n, p, a) in enumerate(FUNCIONES_V))

_F = TARIFA_FUNDADOR
_TARIFA_FUND_V = f'''<div class="v-fund rev">
    <div><span class="v-f-eti">Solo para las {_F["plazas"]} primeras personas</span><span class="v-t-nom">{_F["nombre"]}</span><p class="v-t-nota">Te quedas con este precio para siempre, mientras sigas suscrito. Cuando se acaben las plazas, la mensual cuesta 10,99 €.</p></div>
    <div class="v-f-der"><span class="v-t-precio">{_F["precio"]}<small>{_F["periodo"]}</small></span><a class="v-f-ir" href="{_F["enlace"]}" rel="noopener">Quiero ser Fundador</a></div>
  </div>'''
_TARIFAS_V = "".join(f'''<li class="v-tarifa rev">
        <span class="v-t-nom">{t["nombre"]}</span>
        <span class="v-t-precio">{t["precio"]}<small>{t["periodo"]}</small></span>
        <span class="v-t-nota">{(t["al_mes"] + " al mes · ") if t.get("al_mes") else ""}{t["nota"]}</span>
        <a class="v-t-ir" href="{t["enlace"]}" rel="noopener">Elegir<span aria-hidden="true">→</span></a>
      </li>''' for t in TARIFAS_DD)

VELDE_CSS = """<style>
:root{--papel:#F5F3F0;--papel-2:#ECE7E1;--tinta:#1A1614;--gris:#6E655E;--raya:#D9D2CA;--cobre:#D9A276;--cobre-t:#9A5B38;--noche:#0D0B0A;--crema:#F2EADF;--crema-2:#A89C93;--bien:#1F9D55;--mal:#E5484D;
  --fd:"Bricolage Grotesque",system-ui,sans-serif;--ft:"Source Sans 3",system-ui,sans-serif;--g:clamp(16px,4vw,48px)}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:var(--papel);color:var(--tinta);font:400 1.1rem/1.5 var(--ft);overflow-x:clip}
img{display:block;max-width:100%;height:auto}a{color:inherit}
:focus-visible{outline:3px solid var(--cobre);outline-offset:3px;border-radius:4px}
.in{max-width:1320px;margin:0 auto;padding:0 var(--g)}
.eti{font:600 .8rem/1.2 var(--ft);letter-spacing:.14em;text-transform:uppercase;color:var(--gris)}
/* cabecera */
.v-cab{position:fixed;inset:0 0 auto;z-index:20;transition:background-color .3s,color .3s,box-shadow .3s;color:var(--crema)}
.v-cab .in{display:flex;align-items:center;gap:20px;min-height:68px}
.v-cab.oscuro{background:rgba(13,11,10,.88);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);box-shadow:0 1px 0 rgba(242,234,223,.08)}
.v-cab.claro{background:rgba(245,243,240,.9);backdrop-filter:blur(12px);-webkit-backdrop-filter:blur(12px);color:var(--tinta);box-shadow:0 1px 0 var(--raya)}
.v-marca{display:flex;align-items:center;gap:10px;text-decoration:none;font:800 1.1rem var(--fd);letter-spacing:-.02em;white-space:nowrap}
.v-marca img{width:30px;height:30px;border-radius:7px}
.v-cab nav{margin-left:auto;display:flex;align-items:center;gap:26px;font-size:.98rem}
.v-cab nav a{text-decoration:none;opacity:.85}.v-cab nav a:hover{opacity:1}
.v-btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;min-height:48px;padding:0 22px;border-radius:999px;border:0;cursor:pointer;text-decoration:none;font:700 1rem var(--ft);background:var(--cobre);color:var(--tinta);transition:transform .15s,background-color .15s;touch-action:manipulation}
.v-btn:hover{background:var(--crema)}.v-btn:active{transform:translateY(1px)}
.v-btn.oscuro{background:var(--tinta);color:var(--papel)}.v-btn.oscuro:hover{background:var(--cobre-t)}
.v-cab .v-btn{min-height:42px;padding:0 18px;opacity:1;white-space:nowrap}
.v-cab nav a.v-entrar{display:inline-flex;align-items:center;min-height:42px;padding:0 18px;border:1.5px solid var(--crema);border-radius:999px;background:var(--tinta);color:var(--crema);font-weight:700;opacity:1;white-space:nowrap;box-shadow:0 4px 14px rgba(0,0,0,.35);transition:background-color .15s,color .15s}
.v-cab nav a.v-entrar:hover{background:var(--crema);color:var(--tinta)}
.v-cab.claro nav a.v-entrar{box-shadow:none;border-color:var(--tinta)}
@media (max-width:420px){.v-cab .in{gap:10px}.v-cab nav{gap:8px}.v-cab nav a.v-entrar,.v-cab .v-btn{padding:0 13px;min-height:40px;font-size:.92rem}.v-marca{font-size:1rem;gap:8px}.v-marca img{width:28px;height:28px}}
@media (max-width:760px){.v-cab nav a.opc{display:none}.v-cab nav{gap:16px}}
/* portada */
.v-portada{position:relative;min-height:100svh;background:radial-gradient(80% 60% at 75% 35%,#3a2618 0%,transparent 60%),radial-gradient(60% 50% at 10% 90%,#2a1c13 0%,transparent 60%),var(--noche);color:var(--crema);overflow:hidden;display:flex;flex-direction:column}
.v-portada .in{width:100%;flex:1;display:grid;grid-template-columns:1fr auto;grid-template-rows:1fr auto;padding-top:110px;gap:24px}
.v-intro{align-self:start;max-width:30ch;font:400 clamp(1.15rem,1.8vw,1.45rem)/1.4 var(--ft);color:var(--crema-2)}
.v-intro b{color:var(--crema);font-weight:600}
.v-intro .v-btn{margin-top:22px}
.v-movil-caja{grid-row:1/3;grid-column:2;align-self:center;width:min(clamp(220px,22vw,310px),calc((100svh - 190px) * .45));margin:0 3vw -4% 0;position:relative;transform:rotate(4deg)}
.v-movil{border-radius:34px;border:9px solid #050403;box-shadow:0 40px 90px rgba(0,0,0,.6),0 0 0 1px #2b241f;overflow:hidden;background:#F5F3F0;aspect-ratio:9/16}
.v-movil video,.v-movil img{display:block;width:100%;height:100%;object-fit:cover;object-position:top}
.v-movil-eti{position:absolute;left:-46%;top:18%;z-index:3;max-width:220px;margin:0;padding:12px 16px;border-radius:14px;background:rgba(242,234,223,.96);color:var(--tinta);font:400 .92rem/1.35 var(--ft);box-shadow:0 18px 40px rgba(0,0,0,.45);transform:rotate(-4deg)}
.v-movil-eti b{display:block;font:700 1rem var(--fd);color:var(--cobre-t)}
.v-gigante{grid-column:1/-1;position:relative;z-index:2;margin:0 0 -.12em;font:800 clamp(4.2rem,17.5vw,17rem)/.82 var(--fd);letter-spacing:-.055em;white-space:nowrap;color:var(--crema)}
.v-gigante em{font-style:normal;color:var(--cobre)}
@media (max-width:760px){
  .v-portada .in{grid-template-columns:1fr;grid-template-rows:1fr auto;padding-top:96px;padding-bottom:4px}
  .v-movil-caja{position:absolute;right:-6vw;bottom:min(26vw,170px);width:min(60vw,calc((100svh - 280px) * .56));margin:0;z-index:1}
  .v-movil{border-width:7px;border-radius:26px}
  .v-movil-eti{left:-62%;top:auto;bottom:22%;max-width:180px;font-size:.85rem;padding:10px 12px}
  .v-intro{position:relative;z-index:2}
  .v-gigante{grid-row:2;font-size:21vw;white-space:normal;line-height:.86;margin-bottom:0}
}
/* formulario en la portada: quien llega de un anuncio se apunta sin bajar */
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
.v-arriba{align-self:start;max-width:30rem;position:relative;z-index:2}
.v-gancho{margin:0 0 14px;font:800 clamp(2.4rem,4.6vw,3.8rem)/.98 var(--fd);letter-spacing:-.045em;color:var(--crema)}
.v-gancho em{font-style:normal;color:var(--cobre)}
/* cuestionario de la portada */
.v-quiz{margin-top:6px;padding:clamp(18px,3vw,26px);border:1px solid rgba(242,234,223,.16);border-radius:22px;background:rgba(13,11,10,.55);max-width:520px}
.q-cab{display:flex;flex-direction:column;gap:12px;margin-bottom:18px}
.q-tit{margin:0;font:600 .8rem/1.3 var(--ft);letter-spacing:.12em;text-transform:uppercase;color:var(--cobre)}
.q-rayas{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}
.q-rayas i{height:3px;border-radius:3px;background:rgba(242,234,223,.18);transition:background-color .25s}
.q-rayas i.on{background:var(--cobre)}
.q-pant{display:none}
.v-quiz[data-paso="1"] [data-p="1"],.v-quiz[data-paso="2"] [data-p="2"],.v-quiz[data-paso="3"] [data-p="3"],.v-quiz[data-paso="4"] [data-p="4"]{display:block;animation:qEntra .28s ease}
@keyframes qEntra{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){.v-quiz .q-pant{animation:none!important}}
.q-n{margin:0 0 6px;font-size:.85rem;color:var(--crema-2)}
.q-preg{margin:0 0 16px;font:700 clamp(1.35rem,2.4vw,1.6rem)/1.15 var(--fd);letter-spacing:-.02em;color:var(--crema)}
.q-ops{display:flex;flex-direction:column;gap:10px}
.q-ops button{display:block;width:100%;min-height:54px;padding:12px 18px;text-align:left;border-radius:14px;border:1px solid rgba(242,234,223,.2);background:rgba(242,234,223,.05);color:var(--crema);font:500 1.05rem/1.25 var(--ft);cursor:pointer;touch-action:manipulation;transition:background-color .15s,border-color .15s,color .15s}
.q-ops button:hover{border-color:var(--cobre)}
.q-ops button.elegida{background:var(--cobre);border-color:var(--cobre);color:var(--tinta);font-weight:700}
.q-atras{margin-top:14px;padding:6px 0;background:none;border:0;color:var(--crema-2);font:500 .95rem var(--ft);cursor:pointer}
.q-res{margin:0 0 16px}
.q-res-1{margin:0 0 8px;color:var(--cobre);font-weight:600}
.q-res-t{margin:0 0 8px;font:700 clamp(1.35rem,2.4vw,1.6rem)/1.15 var(--fd);letter-spacing:-.02em;color:var(--crema)}
.q-res-x{margin:0;color:var(--crema-2);line-height:1.45}
.q-directo-t{margin:0 0 16px;font:700 clamp(1.35rem,2.4vw,1.6rem)/1.15 var(--fd);color:var(--crema)}
.v-quiz.con-res .q-directo-t{display:none}
.v-quiz:not(.con-res) .q-ultimo-n{display:none}
.v-quiz .campo .sr{position:static;width:auto;height:auto;overflow:visible;clip:auto;font:600 .85rem var(--ft);color:var(--crema)}
.v-quiz .v-como .sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}
.v-quiz .portada-form{padding:0;border:0;background:none;box-shadow:none}
.q-saltar{margin:12px 0 0;font-size:.95rem}
.q-saltar a{color:var(--crema);text-underline-offset:3px}
.v-quiz[data-paso="4"]+.q-saltar{display:none}
.v-para{margin:0 0 14px;font:600 .8rem/1.3 var(--ft);letter-spacing:.14em;text-transform:uppercase;color:var(--cobre)}
.v-cita{margin:18px 0 0;padding-left:14px;border-left:2px solid var(--cobre);max-width:46ch}
.v-cita blockquote{margin:0}
.v-cita+.v-cita{margin-top:10px}
.v-cita p{margin:0;font:400 .94rem/1.4 var(--ft);color:var(--crema)}
.v-cita figcaption{margin-top:4px;font-size:.8rem;color:var(--crema-2)}
.v-arriba .v-intro{margin:0 0 22px;font-size:clamp(1.02rem,1.5vw,1.2rem)}
.v-intro .v-da{display:block;margin-top:10px;color:var(--crema)}
.alta-form.portada-form .nota b{color:var(--crema);font-weight:600}
.portada-form{gap:10px;padding:16px;border-radius:20px;background:rgba(242,234,223,.06);border:1px solid #3A322D;backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px)}
.alta-form.portada-form input,.alta-form.portada-form select{min-height:52px;border:0}
.alta-form.portada-form select{color:var(--gris);background:#fff url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='8'%3E%3Cpath d='M1 1l5 5 5-5' fill='none' stroke='%236E655E' stroke-width='1.6'/%3E%3C/svg%3E") no-repeat right 16px center;padding-right:40px}
.alta-form.portada-form select.elegido{color:var(--tinta)}
.portada-form{scroll-margin-top:84px}
.alta-form.portada-form .btns .btn{background:var(--cobre);color:var(--tinta)}
.alta-form.portada-form .btns .btn:hover{background:var(--crema)}
.alta-form.portada-form .nota{color:var(--crema-2);font-size:.85rem;line-height:1.4}
.portada-form .aviso{color:var(--tinta)}
@media (max-width:760px){
  .v-portada{min-height:0}
  .v-portada .in{padding-top:92px}
  .v-movil-caja{grid-column:1;grid-row:2;position:relative;right:auto;bottom:auto;width:46vw;max-width:220px;margin:26px 6vw 22px auto;transform:rotate(4deg)}
  .v-gigante{grid-row:3}
  .v-cita{margin-top:16px;padding-left:12px}
  .v-cita+.v-cita{margin-top:10px}
  .v-cita p{font-size:.9rem;line-height:1.38}
  .v-cita figcaption{margin-top:3px;font-size:.76rem}
}
/* frase */
.v-frase{padding:clamp(80px,12vw,170px) 0 clamp(50px,7vw,90px)}
.v-frase p{margin:0;max-width:22ch;font:500 clamp(2rem,4.6vw,4.2rem)/1.08 var(--fd);letter-spacing:-.035em}
.v-frase p span{color:var(--gris)}
.v-frase .v-enl{display:inline-flex;gap:10px;margin-top:34px;font-weight:600;text-decoration:none;border-bottom:1.5px solid var(--tinta);padding-bottom:3px}
/* cifras */
.v-cifras{display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid var(--raya);margin:0;padding:0;list-style:none}
.v-cifras li{padding:28px 20px 40px 0;border-right:1px solid var(--raya)}
.v-cifras li:last-child{border-right:0}
.v-cifras li+li{padding-left:20px}
.v-cifras b{display:block;font:300 clamp(3rem,6.5vw,6rem)/1 var(--fd);letter-spacing:-.05em;font-variant-numeric:tabular-nums}
.v-cifras b.cobre{color:var(--cobre-t);font-weight:500}
.v-cifras span{display:block;margin-top:14px;color:var(--gris);font-size:.98rem;max-width:18ch}
@media (max-width:760px){.v-cifras{grid-template-columns:1fr 1fr}.v-cifras li:nth-child(2){border-right:0}.v-cifras li:nth-child(3){padding-left:0;border-top:1px solid var(--raya)}.v-cifras li:nth-child(4){border-top:1px solid var(--raya)}}
/* pregunta */
.v-preg{padding:clamp(70px,10vw,140px) 0}
.v-preg .in{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:clamp(30px,6vw,100px);align-items:start}
.v-tit{margin:14px 0 0;font:700 clamp(2.2rem,4.4vw,3.8rem)/1 var(--fd);letter-spacing:-.04em}
.v-tit em{font-style:normal;color:var(--cobre-t)}
.v-sub{margin:18px 0 0;color:var(--gris);max-width:36ch}
@media (max-width:860px){.v-preg .in{grid-template-columns:1fr}}
.p1{display:flex;flex-direction:column;gap:12px}
.p1-tit{display:none}
.p1-q{margin:0;font:600 1.25rem/1.4 var(--ft)}
.p1-ops{display:flex;flex-direction:column;gap:10px}
.p1 .tg-op{display:flex;gap:16px;align-items:center;width:100%;text-align:left;font:400 1.05rem/1.4 var(--ft);color:var(--tinta);background:#fff;border:1.5px solid var(--raya);border-radius:14px;padding:14px 18px;cursor:pointer;transition:border-color .15s,background-color .15s;touch-action:manipulation}
.p1 .tg-op:hover:not(:disabled){border-color:var(--tinta)}
.p1 .tg-op b{flex:none;display:grid;place-items:center;width:34px;height:34px;border-radius:50%;background:var(--papel-2);font:700 1rem var(--fd);text-transform:uppercase}
.p1 .tg-op:disabled{cursor:default}
.p1 .tg-op:disabled:not(.bien):not(.mal){opacity:.45}
.p1 .tg-op.bien{border-color:var(--bien)}.p1 .tg-op.bien b{background:var(--bien);color:#fff}
.p1 .tg-op.mal{border-color:var(--mal)}.p1 .tg-op.mal b{background:var(--mal);color:#fff}
.p1-res p{margin:4px 0 8px}.p1-res .porque{color:var(--gris);font-size:1rem}
.p1-res .btn{display:flex;align-items:center;justify-content:center;min-height:52px;margin-top:10px;border-radius:999px;background:var(--tinta);color:var(--papel);text-decoration:none;font:700 1rem var(--ft)}
.p1-res .btn:hover{background:var(--cobre-t)}
/* tarjetas */
.v-app{padding:clamp(70px,10vw,140px) 0;border-top:1px solid var(--raya)}
.v-app .cab-sec{display:flex;justify-content:space-between;align-items:end;gap:24px;flex-wrap:wrap}
.v-tarjetas{list-style:none;margin:48px 0 0;padding:0 var(--g);display:grid;grid-auto-flow:column;grid-auto-columns:clamp(240px,22vw,320px);gap:clamp(16px,2vw,28px);overflow-x:auto;scroll-snap-type:x mandatory;scroll-padding-inline:var(--g);scrollbar-width:none;max-width:1320px;margin-inline:auto}
.v-tarjetas::-webkit-scrollbar{display:none}
.v-tarjeta{scroll-snap-align:start}
.v-tarjeta figure{margin:0;border-radius:18px;overflow:hidden;aspect-ratio:3/5;background:radial-gradient(90% 60% at 50% 30%,#3a2618 0%,transparent 70%),var(--noche);display:flex;align-items:center;justify-content:center}
.v-tarjeta figure img{width:100%;height:100%;object-fit:cover;transition:transform .6s cubic-bezier(.2,.7,.2,1)}
.v-tarjeta figure.marco img{width:72%;height:auto;object-fit:contain;border:7px solid #050403;border-radius:26px;box-shadow:0 30px 60px rgba(0,0,0,.55),0 0 0 1px #2b241f}
.v-tarjeta:hover figure img{transform:scale(1.03)}
.v-ademas{margin:40px 0 0;max-width:70ch;color:var(--gris)}.v-ademas b{color:var(--tinta);font-weight:600}
/* vídeo */
.v-video{padding:clamp(40px,6vw,80px) 0 0}
.v-video-cab{margin-bottom:32px}
.v-video-caja{position:relative;border-radius:22px;overflow:hidden;background:var(--noche);aspect-ratio:16/9}
.v-video-caja video{display:block;width:100%;height:100%;object-fit:cover}
.v-sonido{position:absolute;right:16px;bottom:16px;min-height:44px;padding:0 18px;border:0;border-radius:999px;background:rgba(13,11,10,.75);color:var(--crema);font:600 .95rem var(--ft);cursor:pointer;backdrop-filter:blur(8px);-webkit-backdrop-filter:blur(8px)}
.v-sonido[aria-pressed="true"]{background:var(--cobre);color:var(--tinta)}
@media (max-width:700px){.v-video-caja{aspect-ratio:4/5}}
.v-pie{margin:16px 0 0;font-size:1rem;color:var(--gris)}
.v-pie b{display:block;color:var(--tinta);font:700 1.15rem var(--fd);letter-spacing:-.02em;margin-bottom:4px}
.v-num{float:right;font:500 .85rem var(--ft);color:var(--gris)}
.v-desliza{color:var(--gris);font-size:.95rem}
/* simulacro */
.v-sim{background:var(--noche);color:var(--crema);padding:clamp(70px,10vw,140px) 0}
.v-sim .eti{color:var(--crema-2)}
.v-sim .v-tit em{color:var(--cobre)}
.v-sim .v-sub{color:var(--crema-2)}
.v-horas{display:grid;grid-template-columns:1fr 1fr;margin-top:56px;border-top:1px solid #3A322D}
.v-horas div{padding:28px 0 0}.v-horas div+div{padding-left:24px;border-left:1px solid #3A322D}
.v-horas b{display:block;font:300 clamp(3rem,8vw,7rem)/1 var(--fd);letter-spacing:-.05em}
.v-horas span{color:var(--crema-2)}
.cuenta-sim{margin:40px 0 0;font-size:1.15rem;color:var(--crema-2)}.cuenta-sim b{color:var(--cobre);font-weight:600}
.v-sim .v-sub b{color:var(--crema);font-weight:600}
.v-sim .in{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,.7fr);gap:clamp(30px,6vw,100px);align-items:center}
.v-sim-movil,.v-comu-movil{margin:0;width:min(100%,340px);justify-self:center;border-radius:18px;overflow:hidden;aspect-ratio:3/5;background:radial-gradient(90% 60% at 50% 30%,#3a2618 0%,transparent 70%),var(--noche)}
.v-sim-movil img,.v-comu-movil img{display:block;width:100%;height:100%;object-fit:cover}
/* comunidad */
.v-comu{padding:clamp(70px,10vw,140px) 0;background:var(--papel-2)}
.v-comu .in{display:grid;grid-template-columns:minmax(0,.7fr) minmax(0,1.3fr);gap:clamp(30px,6vw,100px);align-items:center}
@media (max-width:860px){.v-sim .in,.v-comu .in{grid-template-columns:1fr}.v-sim-movil,.v-comu-movil{width:min(70vw,300px)}.v-comu-movil{order:2}}
/* primera pantalla: tres líneas y «¿Dónde nos viste?» plegado */
.v-tres{list-style:none;margin:0 0 20px;padding:0;display:flex;flex-direction:column;gap:7px;color:var(--crema);font-size:1rem;line-height:1.35}
.v-tres li{display:flex;gap:10px}.v-tres li::before{content:"";flex:none;width:7px;height:7px;margin-top:.5em;border-radius:50%;background:var(--cobre)}
.v-como summary{list-style:none;cursor:pointer;color:var(--crema-2);font-size:.88rem;padding:2px 4px;width:max-content}
.v-como summary::-webkit-details-marker{display:none}.v-como summary span{opacity:.7}
.v-como summary::after{content:" ▾"}.v-como[open] summary::after{content:" ▴"}.v-como[open] summary{margin-bottom:8px}
/* beneficios */
.v-app{padding:clamp(70px,10vw,140px) 0}
.v-benef{list-style:none;margin:48px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(20px,3vw,40px)}
.v-benef li{padding:28px 0 0;border-top:1.5px solid var(--tinta)}
.v-benef .n{display:block;font:300 clamp(2.4rem,4.5vw,3.6rem)/1 var(--fd);letter-spacing:-.04em;color:var(--cobre-t)}
.v-benef b{display:block;margin:16px 0 10px;font:700 clamp(1.3rem,1.8vw,1.55rem)/1.15 var(--fd);letter-spacing:-.02em}
.v-benef p{margin:0;color:var(--gris)}
.v-benef li.dest{background:var(--noche);color:var(--crema);border:0;border-radius:18px;padding:28px}
.v-benef li.dest .n{color:var(--cobre)}.v-benef li.dest p{color:var(--crema-2)}
.v-benef .v-enl{display:inline-flex;gap:8px;margin-top:18px;font-weight:600;color:var(--cobre);text-decoration:none;border-bottom:1.5px solid currentColor;padding-bottom:2px}
.v-func-cab{margin-top:clamp(56px,7vw,90px);display:flex;justify-content:space-between;align-items:baseline}
@media (max-width:860px){.v-benef{grid-template-columns:1fr}}
.v-comu-movil.pantalla{aspect-ratio:5/7;border:8px solid #050403;border-radius:30px;background:#F5F3F0;box-shadow:0 30px 60px rgba(26,22,20,.25);transform:rotate(-3deg)}
.v-comu-movil.pantalla img{object-fit:cover;object-position:top}
.v-comu-puntos{list-style:none;margin:24px 0 0;padding:0;display:flex;flex-direction:column;gap:10px}
.v-comu-puntos li{display:flex;gap:12px;font-weight:600}.v-comu-puntos li::before{content:"";flex:none;width:8px;height:8px;margin-top:.5em;border-radius:50%;background:var(--cobre-t)}
.v-comu-nota{margin:22px 0 0;color:var(--gris);font-size:.92rem}
/* tarifas: Fundador */
.v-fund{margin-top:48px;display:grid;grid-template-columns:1.4fr 1fr;gap:24px;align-items:center;padding:clamp(24px,3.4vw,44px);border-radius:20px;background:var(--noche);color:var(--crema)}
.v-fund .v-t-nom{display:block;font-size:clamp(1.8rem,3vw,2.4rem)}
.v-f-eti{display:block;margin-bottom:8px;font:600 .78rem var(--ft);letter-spacing:.12em;text-transform:uppercase;color:var(--cobre)}
.v-fund .v-t-nota{margin:10px 0 0;color:var(--crema-2);max-width:40ch}
.v-f-der{display:flex;flex-direction:column;align-items:flex-end;gap:18px}
.v-fund .v-t-precio{font-size:clamp(2.8rem,5vw,4rem);text-align:right}.v-fund .v-t-precio small{color:var(--crema-2)}
.v-f-ir{display:inline-flex;align-items:center;min-height:52px;padding:0 26px;border-radius:999px;background:var(--cobre);color:var(--tinta);font-weight:700;text-decoration:none}
.v-f-ir:hover{background:var(--crema)}
.v-otras{margin:40px 0 0;font:600 .8rem var(--ft);letter-spacing:.12em;text-transform:uppercase;color:var(--gris)}
.v-planes .v-lista-t{margin-top:14px;gap:10px}
.v-planes .v-tarifa{border:1px solid var(--raya);padding:16px clamp(16px,2vw,26px)}
.v-planes .v-tarifa .v-t-nom{font-size:1.1rem}.v-planes .v-tarifa .v-t-precio{font-size:1.45rem}
@media (max-width:760px){.v-fund{grid-template-columns:1fr}.v-f-der{align-items:flex-start}.v-fund .v-t-precio{text-align:left}.v-f-ir{width:100%;justify-content:center}}
/* tarifas */
.v-planes{padding:clamp(70px,10vw,140px) 0}
.v-lista-t{list-style:none;margin:48px 0 0;padding:0;display:flex;flex-direction:column;gap:14px}
.v-tarifa{display:grid;grid-template-columns:1.1fr 1fr 2fr auto;gap:20px;align-items:center;padding:24px clamp(18px,2.4vw,32px);border:2px solid var(--tinta);border-radius:16px;background:#fff;transition:transform .2s,box-shadow .2s}
.v-tarifa:hover{transform:translateY(-2px);box-shadow:0 14px 30px rgba(26,22,20,.1)}
.v-t-nom{font:700 1.3rem var(--fd);letter-spacing:-.02em}
.v-t-precio{font:400 2rem/1 var(--fd);letter-spacing:-.04em}.v-t-precio small{display:block;margin-top:6px;font:400 .9rem var(--ft);letter-spacing:0;color:var(--gris)}
.v-t-nota{color:var(--gris);font-size:.98rem}
.v-t-ir{display:inline-flex;gap:8px;font-weight:700;text-decoration:none;border-bottom:1.5px solid currentColor;padding-bottom:2px;justify-self:end}
.v-tarifa.destacada .v-t-nom::after{content:"La que más ahorra";display:block;margin-top:6px;font:600 .75rem var(--ft);letter-spacing:.12em;text-transform:uppercase;color:var(--cobre-t)}
.v-pie-t{margin-top:22px;color:var(--gris);font-size:.95rem;max-width:70ch}
@media (max-width:760px){.v-tarifa{grid-template-columns:1fr auto;gap:8px 16px}.v-t-precio{grid-row:1/3;grid-column:2;text-align:right}.v-t-nota{grid-column:1}.v-t-ir{grid-column:1/-1;justify-self:start;margin-top:6px}}
/* alta */
.alta-form{display:flex;flex-direction:column;gap:16px}
.alta-form .campo{display:flex;flex-direction:column;gap:8px}
.alta-form .campo b{font:600 .8rem var(--ft);letter-spacing:.12em;text-transform:uppercase;color:var(--gris)}
.alta-form input,.alta-form select{font:inherit;color:var(--tinta);background:#fff;border:1.5px solid var(--raya);border-radius:12px;min-height:54px;padding:0 16px;width:100%;appearance:none;-webkit-appearance:none}
.alta-form input:focus,.alta-form select:focus{border-color:var(--tinta);outline:none}
.alta-form .opcional{text-transform:none;letter-spacing:0;font-weight:400}
.alta-form .trampa{position:absolute;left:-9999px}
.alta-form .btns .btn{width:100%;min-height:56px;border-radius:999px;border:0;cursor:pointer;background:var(--tinta);color:var(--papel);font:700 1.05rem var(--ft)}
.alta-form .btns .btn:hover{background:var(--cobre-t)}
.alta-form .nota{margin:0;color:var(--gris);font-size:.9rem}
.aviso{padding:16px;border-radius:12px;background:#fff}.aviso.mal{border:1.5px solid var(--mal)}.aviso .muted{color:var(--gris)}
/* preguntas */
/* portada en el móvil: cuestionario arriba y frases de opiniones debajo */
@media (max-width:760px){
  .v-portada .in{padding-top:80px}
  .v-arriba{display:flex;flex-direction:column;min-width:0;max-width:100%}
  .v-para{order:1;margin-bottom:6px;font-size:.62rem;letter-spacing:.08em}
  .v-gancho{order:2;margin-bottom:0;font-size:2rem}
  .v-quiz{order:3;margin-top:14px;padding:14px 16px}
  .q-cab{gap:8px;margin-bottom:10px}.q-tit{font-size:.7rem}
  .q-n{font-size:.78rem;margin-bottom:2px}
  .q-preg{font-size:1.2rem;margin-bottom:10px}
  .q-ops{gap:7px}.q-ops button{min-height:44px;padding:9px 14px;font-size:.98rem}
  .q-saltar{order:4;margin-top:8px;font-size:.88rem}
  .v-citas{order:5;min-width:0;align-items:flex-start;display:flex;gap:10px;overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;margin:14px -16px 0;padding:0 16px;scroll-padding:0 16px}
  .v-citas::-webkit-scrollbar{display:none}
  .v-citas .v-cita{flex:0 0 86%;scroll-snap-align:start;margin:0;max-width:none;padding:10px 12px;border:0;border-left:2px solid var(--cobre);border-radius:0 12px 12px 0;background:rgba(242,234,223,.07)}
  .v-citas .v-cita+.v-cita{margin-top:0}
  .v-arriba .v-intro{order:6;margin-top:34px}
  .v-tres{order:7}
}
/* opiniones: tarjetas que se deslizan (móvil y ordenador) */
.v-opi{padding:clamp(56px,8vw,110px) 0;background:var(--papel-2)}
.v-opi .in{display:grid;grid-template-columns:1fr;gap:clamp(22px,3vw,36px)}
.v-opis{list-style:none;margin:0 -16px;padding:0 16px 4px;display:flex;gap:clamp(12px,1.5vw,18px);overflow-x:auto;scroll-snap-type:x mandatory;-webkit-overflow-scrolling:touch;scrollbar-width:none;scroll-padding:0 16px}
.v-opis::-webkit-scrollbar{display:none}
.v-opis li{flex:0 0 min(84%,440px);scroll-snap-align:start;padding:clamp(18px,2vw,28px) clamp(18px,2vw,28px) clamp(16px,1.8vw,22px);background:var(--papel);border-radius:14px;display:flex}
.v-opis figure,.v-opis blockquote{margin:0}
.v-opis li figure{display:flex;flex-direction:column;justify-content:space-between;width:100%}
.v-opis blockquote p{margin:0 0 .55em;font:500 clamp(1.08rem,1.4vw,1.25rem)/1.3 var(--fd);letter-spacing:-.01em}
.v-opis blockquote p+p{font-size:clamp(.95rem,1.1vw,1.02rem);line-height:1.4;color:var(--gris)}
.v-opis blockquote p:last-child{margin-bottom:0}
.v-opis blockquote em{font-style:normal;color:var(--cobre-t)}
.v-opis figcaption{margin-top:12px;padding-top:10px;border-top:1px solid var(--raya);display:flex;flex-wrap:wrap;gap:0 6px;align-items:baseline}
.v-opis figcaption b{font:700 .95rem var(--ft)}
.v-opis figcaption span{color:var(--gris);font-size:.85rem}
.v-opi-nav{display:flex;align-items:center;gap:10px;margin-top:-6px}
.v-opi-desliza{color:var(--gris);font-size:.85rem}
.v-opi-nav button{display:none;width:44px;height:44px;border-radius:999px;border:1px solid var(--raya);background:var(--papel);color:var(--tinta);font:600 1.1rem var(--ft);cursor:pointer}
.v-opi-nav button:hover{border-color:var(--tinta)}
@media (hover:hover) and (pointer:fine) and (min-width:761px){.v-opi-desliza{display:none}.v-opi-nav button{display:inline-grid;place-items:center}}
.v-planes+.v-faq{border-top:1px solid var(--raya)}
.v-cita figcaption a{color:var(--crema);text-underline-offset:3px;white-space:nowrap}
.v-faq{padding:clamp(70px,10vw,140px) 0}
.v-faq .in{display:grid;grid-template-columns:.8fr 1.2fr;gap:clamp(30px,6vw,100px)}
@media (max-width:860px){.v-faq .in{grid-template-columns:1fr}}
.v-faq details{border-top:1px solid var(--raya)}.v-faq details:last-child{border-bottom:1px solid var(--raya)}
.v-faq summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:20px;padding:22px 0;font:600 1.15rem var(--ft)}
.v-faq summary::-webkit-details-marker{display:none}
.v-faq summary .mas{flex:none;width:18px;height:18px;margin-top:4px;transition:transform .25s}
.v-faq details[open] summary .mas{transform:rotate(45deg)}
.v-faq details p{margin:0 0 22px;color:var(--gris);max-width:62ch}
/* cierre */
.v-cierre{background:var(--noche);color:var(--crema);padding:clamp(80px,12vw,160px) 0 32px}
.v-cierre h2{margin:0;font:700 clamp(2.8rem,8.5vw,8.5rem)/.92 var(--fd);letter-spacing:-.05em;max-width:12ch}
.v-cierre h2 em{font-style:normal;color:var(--cobre)}
.v-cierre .v-btn{margin-top:44px}
.v-pie-web{display:flex;flex-wrap:wrap;justify-content:space-between;gap:20px;margin-top:clamp(80px,10vw,140px);padding-top:24px;border-top:1px solid #3A322D;color:var(--crema-2);font-size:.92rem}
.v-pie-web nav{display:flex;gap:22px;flex-wrap:wrap}.v-pie-web a{text-decoration:none}.v-pie-web a:hover{color:var(--crema)}
/* entrada al bajar */
.js .rev{opacity:0;transform:translateY(28px);transition:opacity .9s cubic-bezier(.2,.7,.2,1),transform .9s cubic-bezier(.2,.7,.2,1)}
.js .rev.ver{opacity:1;transform:none}
.js .v-gigante .l{display:inline-block;opacity:0;transform:translateY(35%);transition:opacity 1s,transform 1.1s cubic-bezier(.2,.8,.2,1)}.js .v-gigante em.l{transition-delay:.12s}
.js .v-gigante.ver .l{opacity:1;transform:none}
@media (prefers-reduced-motion:reduce){.js .rev,.js .v-gigante .l{opacity:1;transform:none;transition:none}html{scroll-behavior:auto}}
</style>"""

VELDE_JS = """<script>
(function(){
  var cab=document.querySelector(".v-cab"),por=document.querySelector(".v-portada");
  function pinta(){var c=por.getBoundingClientRect().bottom<70;cab.classList.toggle("claro",c);cab.classList.toggle("oscuro",!c&&scrollY>30)}
  addEventListener("scroll",pinta,{passive:true});pinta();
  var g=document.querySelector(".v-gigante");setTimeout(function(){g.classList.add("ver")},80);
  var io="IntersectionObserver" in window?new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add("ver");io.unobserve(e.target)}})},{rootMargin:"0px 0px -8% 0px"}):null;
  document.querySelectorAll(".rev").forEach(function(el){io?io.observe(el):el.classList.add("ver")});
  var vv=document.getElementById("vv"),vs=document.getElementById("vv-sonido");
  if(vv&&"IntersectionObserver" in window){new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){var p=vv.play();p&&p.catch&&p.catch(function(){})}else vv.pause()})},{threshold:.35}).observe(vv)}
  if(vs)vs.addEventListener("click",function(){vv.muted=!vv.muted;if(!vv.muted){vv.currentTime=0;vv.play()}vs.setAttribute("aria-pressed",String(!vv.muted));vs.textContent=vv.muted?"Activar sonido":"Quitar sonido"});
  // cifras que cuentan al aparecer
  var red=matchMedia("(prefers-reduced-motion: reduce)").matches;
  document.querySelectorAll("[data-cuenta]").forEach(function(b){
    var fin=parseFloat(b.dataset.cuenta),dec=(b.dataset.cuenta.split(".")[1]||"").length,pon=function(v){b.textContent=v.toFixed(dec).replace(".",",")};
    if(red||!window.IntersectionObserver){pon(fin);return}pon(0);
    var o=new IntersectionObserver(function(es){if(!es[0].isIntersecting)return;o.disconnect();var t0=performance.now();
      (function paso(t){var k=Math.min(1,(t-t0)/1400),e=1-Math.pow(1-k,3);pon(fin*e);if(k<1)requestAnimationFrame(paso)})(t0)},{threshold:.6});o.observe(b)});
})();
</script>"""


_DD_DESC = "Dos Décimas: la app para preparar Policía Nacional (Escala Básica). Tests a nivel de examen, comprobados con la ley vigente del BOE. Hecha por un opositor que se quedó a dos décimas del corte."
escribir("/dos-decimas/", f'''<!doctype html>
<html lang="es"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>Dos Décimas · La app para preparar Policía Nacional</title>
<meta name="description" content="{html.escape(_DD_DESC)}">
<meta name="theme-color" content="#0D0B0A">
<meta property="og:title" content="Dos Décimas · La app para preparar Policía Nacional">
<meta property="og:description" content="{html.escape(_DD_DESC)}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://ruvilab.es/dos-decimas/">
<meta property="og:image" content="https://ruvilab.es/img/dosdecimas-og-2026-12.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="es_ES">
<link rel="canonical" href="https://ruvilab.es/dos-decimas/">
<link rel="apple-touch-icon" href="/img/dosdecimas-apple-touch-icon.png">
<link rel="icon" type="image/png" href="/img/dosdecimas-favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Bricolage+Grotesque:opsz,wght@12..96,300;12..96,500;12..96,700;12..96,800&family=Source+Sans+3:wght@400;600;700&display=swap">
<script>document.documentElement.classList.add("js")</script>
{VELDE_CSS}
</head><body>
<header class="v-cab"><div class="in">
  <a class="v-marca" href="/dos-decimas/"><img src="/img/dosdecimas-logo.png" alt="" width="30" height="30">Dos Décimas</a>
  <nav aria-label="Menú"><a class="opc" href="#app">La app</a><a class="opc" href="#simulacro">Simulacro</a><a class="opc" href="#comunidad">Comunidad</a><a class="opc" href="#opiniones">Opiniones</a><a class="opc" href="#planes">Tarifas</a><a class="v-entrar" href="{DD_APP}">Entrar</a><a class="v-btn" href="#prueba">7 días gratis</a></nav>
</div></header>

<main>
<section class="v-portada"><div class="in">
  <div class="v-arriba">
    <p class="v-para">Para opositores a Policía Nacional · Escala Básica</p>
    <p class="v-gancho">Que no te dejen fuera por <em>dos décimas.</em></p>
    <p class="v-intro"><b>Cada fallo tiene un porqué.</b> Descúbrelo, aprende en qué preguntas sueles caer y entrena con cabeza para ir a por tu plaza.</p>
    <div class="v-quiz" id="prueba" data-paso="4">
      <div class="q-cab"><p class="q-tit">3 toques y te decimos por dónde empezar</p><div class="q-rayas" aria-hidden="true"><i></i><i></i><i></i></div></div>
      <div class="q-pant" data-p="1"><p class="q-n">Pregunta 1 de 3</p><p class="q-preg">¿Cuántas veces te has presentado?</p><div class="q-ops"><button type="button" data-v="primera">Es mi primera vez</button><button type="button" data-v="una">Una</button><button type="button" data-v="varias">Dos o más</button><button type="button" data-v="corte">Me quedé a poco de conseguir plaza</button></div></div>
      <div class="q-pant" data-p="2"><p class="q-n">Pregunta 2 de 3</p><p class="q-preg">¿Dónde se te van los puntos?</p><div class="q-ops"><button type="button" data-v="leyes">Leyes, plazos y excepciones</button><button type="button" data-v="trampa">Preguntas trampa</button><button type="button" data-v="dudo">Las que dudo y arriesgo</button><button type="button" data-v="nose">No sé dónde fallo</button></div></div>
      <div class="q-pant" data-p="3"><p class="q-n">Pregunta 3 de 3</p><p class="q-preg">¿Qué te falta para estudiar mejor?</p><div class="q-ops"><button type="button" data-v="porque">Saber por qué fallo</button><button type="button" data-v="repasar">Repasar mis fallos sin buscarlos</button><button type="button" data-v="medirme">Medirme cada semana con otros</button><button type="button" data-v="solo">No estudiar solo</button></div></div>
      <div class="q-pant q-ultimo" data-p="4">
        <p class="q-n q-ultimo-n">Último paso · Tu punto de partida</p>
        <div class="q-res" hidden><p class="q-res-1" hidden></p><p class="q-res-t"></p><p class="q-res-x"></p></div>
        <p class="q-directo-t">Empieza tus 7 días gratis</p>
    <form class="alta-form prueba-form portada-form" data-origen="web" novalidate>
      <label class="campo"><span class="sr">Tu nombre</span><input type="text" name="nombre" required maxlength="40" autocomplete="given-name" autocapitalize="words" placeholder="El de la lista de aprobados"></label>
      <label class="campo"><span class="sr">Tu email</span><input type="email" name="email" required maxlength="254" autocomplete="email" inputmode="email" spellcheck="false" placeholder="Donde te llegará El Atestado"></label>
      <details class="v-como"><summary>¿Dónde nos viste? <span>(opcional)</span></summary><label class="campo"><span class="sr">¿Dónde nos viste? (opcional)</span>
        <select name="como"><option value="">¿Dónde nos viste? (opcional)</option><option value="instagram">Instagram</option><option value="tiktok">TikTok</option><option value="companero">Me lo pasó un compañero</option><option value="grupo">En un grupo de opositores</option><option value="creador">Un creador de contenido</option><option value="google">Google</option><option value="otro">Otro</option></select></label></details>
      <label class="trampa" aria-hidden="true">No rellenar <input type="text" name="web" tabindex="-1" autocomplete="off"></label>
      <div class="btns"><button class="btn btn-p" type="submit">Empezar mis 7 días gratis</button></div>
      <p class="nota"><b>7 días gratis · Sin tarjeta · Sin compromiso</b> · En el móvil o el ordenador. <a href="https://dosdecimas.ruvilab.es/privacidad.html">Privacidad</a></p>
      <div class="aviso" role="status" hidden></div>
    </form>
      </div>
      <button type="button" class="q-atras" hidden>← Atrás</button>
    </div>
    <p class="q-saltar"><a href="#planes">¿Lo tienes claro? Apúntate directamente</a></p>
    <ul class="v-tres"><li>Tests de los 45 temas, comprobados con la ley vigente del BOE</li><li>Un simulacro cada fin de semana y El Atestado</li><li>Repasas justo lo que necesitas mejorar</li></ul>
    <div class="v-citas">
    <figure class="v-cita"><blockquote><p>«{DD_CITA}»</p></blockquote><figcaption>{DD_CITA_FIRMA}</figcaption></figure>
    <figure class="v-cita"><blockquote><p>«{DD_CITA_2}»</p></blockquote><figcaption>{DD_CITA_2_FIRMA}</figcaption></figure>
    <figure class="v-cita"><blockquote><p>«{DD_CITA_3}»</p></blockquote><figcaption>{DD_CITA_3_FIRMA} · <a href="#opiniones">Leer las opiniones completas ↓</a></figcaption></figure>
    </div>
  </div>
  <div class="v-movil-caja">
    <div class="v-movil"><img src="/img/estilo/inicio.jpg" alt="La pantalla de inicio de Dos Décimas: «¿Qué practicamos hoy?», con la última nota, los fallos por repasar y el botón para empezar un test" width="780" height="1800"></div>
  </div>
  <h1 class="v-gigante" aria-label="Dos Décimas"><span class="l">Dos</span> <em class="l">Décimas</em></h1>
</div></section>

<section class="v-app" id="app">
  <div class="in">
    <div class="rev"><span class="eti">Qué te da</span><h2 class="v-tit">Tres cosas, <em>hechas en serio.</em></h2></div>
    <ol class="v-benef">
      <li class="rev"><span class="n">01</span><b>Practicas los 45 temas a nivel de examen</b><p>Tests de cada tema comprobados con la ley vigente del BOE, y los exámenes oficiales de las últimas convocatorias.</p></li>
      <li class="rev"><span class="n">02</span><b>Sabes por qué fallas y qué repasar</b><p>Cada fallo trae la respuesta buena, el porqué y lo que dice la ley. La app guarda tus pendientes y te dice qué tema flojea.</p></li>
      <li class="rev dest"><span class="n">03</span><b>Un simulacro cada semana, con El Atestado</b><p>100 preguntas como el día del examen y, al cerrar, El Atestado: dónde se te han ido los puntos y tu siguiente objetivo.</p><a class="v-enl" href="#simulacro">Ver El Atestado <span aria-hidden="true">↓</span></a></li>
    </ol>
    <div class="cab-sec v-func-cab rev"><span class="eti">Cinco funciones que lo hacen posible</span><span class="v-desliza">Desliza →</span></div>
  </div>
  <ul class="v-tarjetas">{_TARJETAS_V}</ul>
</section>

<section class="v-video"><div class="in">
  <div class="v-video-cab rev"><span class="eti">La app en 50 segundos</span><h2 class="v-tit">Míralo antes de <em>probarla.</em></h2></div>
  <div class="v-video-caja rev">
    <video id="vv" muted loop playsinline preload="none" poster="/img/dosdecimas-presentacion.jpg" aria-label="Vídeo de Dos Décimas con todas las funciones de la app"><source src="/video/dosdecimas-presentacion-movil.mp4" type="video/mp4" media="(max-width: 700px)"><source src="/video/dosdecimas-presentacion.mp4" type="video/mp4"></video>
    <button class="v-sonido" id="vv-sonido" type="button" aria-pressed="false">Activar sonido</button>
  </div>
</div></section>

<section class="v-preg" id="pregunta"><div class="in">
  <div class="rev"><span class="eti">Pregunta real del examen de 2026</span><h2 class="v-tit">¿Te la <em>sabes</em>?</h2><p class="v-sub">Un toque y lo ves. Si fallas, te decimos por qué, como en la app.</p></div>
  <div class="rev">{_pregunta_portada()}</div>
</div></section>

<section class="v-sim" id="simulacro"><div class="in">
  <div class="v-sim-txt">
    <div class="rev"><span class="eti">Simulacro de fin de semana</span><h2 class="v-tit">El Atestado: <em>dónde se te van los puntos.</em></h2><p class="v-sub">Cada fin de semana, 100 preguntas en 50 minutos, un intento y sin repetir, como el día del examen. Al cerrar te llega <b>El Atestado</b>: tu nota, si habrías pasado el corte, los temas que más te han quitado y tu siguiente objetivo.</p></div>
    <div class="v-horas rev"><div><b>Vie 14:00</b><span>Abre</span></div><div><b>Dom 21:00</b><span>Cierra y llega El Atestado</span></div></div>
    <p class="cuenta-sim rev" hidden></p>
  </div>
  <figure class="v-sim-movil rev"><img src="/img/estilo/atestado.jpg" alt="El Atestado de un simulacro: tu nota, lo que restan los fallos y los blancos, los temas que más te han quitado y tu siguiente objetivo" loading="lazy"></figure>
</div></section>

<section class="v-comu" id="comunidad"><div class="in">
  <figure class="v-comu-movil pantalla rev"><img src="/img/estilo/comunidad-chat.jpg" alt="El chat de la Comunidad: Dani_oposita cuenta que ha fallado medio test del tema 3 y Marta_CNP le anima" width="600" height="840" loading="lazy"></figure>
  <div class="rev"><span class="eti">La Comunidad</span><h2 class="v-tit">Aquí nadie <em>oposita solo.</em></h2><p class="v-sub">Un refugio para los días buenos y los malos: comparte tus fallos desde el test, resuelve tus dudas y encuentra apoyo en quienes están pasando por lo mismo.</p>
    <ul class="v-comu-puntos"><li>Preguntas directamente desde el test</li><li>Te avisa en el móvil cuando te responden</li><li>Participas con un alias, sin mostrar tu correo</li></ul>
    <p class="v-comu-nota">Un chat semanal dentro de la app: empieza de cero cada domingo a las 23:00.</p></div>
</div></section>

<section class="v-frase"><div class="in">
  <p class="rev">Saqué un 6,85 y el corte fue un {DD_CORTE}. <span>Me faltaron dos décimas. Por eso hice esta app: para que tú sepas dónde pierdes las tuyas.</span></p>
  <a class="v-enl rev" href="#prueba">Pruébala 7 días gratis <span aria-hidden="true">↑</span></a>
</div></section>

<div class="in"><ul class="v-cifras rev">
  <li><b data-cuenta="6.85">6,85</b><span>mi nota en el examen</span></li>
  <li><b class="cobre" data-cuenta="7.05">7,05</b><span>la nota de corte</span></li>
  <li><b data-cuenta="0.20">0,20</b><span>lo que me faltó</span></li>
  <li><b data-cuenta="2">2</b><span>aciertos más y habría llegado al corte</span></li>
</ul></div>

<section class="v-opi" id="opiniones"><div class="in">
  <div class="v-opi-cab rev"><span class="eti">Opiniones reales</span><h2 class="v-tit">Lo que dice quien <em>ya la usa.</em></h2><p class="v-sub">Opiniones de opositores que usan la app.</p></div>
  <ul class="v-opis rev">{OPINIONES_DD_HTML}</ul>
  <div class="v-opi-nav"><span class="v-opi-desliza">Desliza para ver más →</span><button type="button" aria-label="Opinión anterior" onclick="this.closest('.in').querySelector('.v-opis').scrollBy({{left:-460,behavior:'smooth'}})">←</button><button type="button" aria-label="Opinión siguiente" onclick="this.closest('.in').querySelector('.v-opis').scrollBy({{left:460,behavior:'smooth'}})">→</button></div>
</div></section>
<section class="v-planes" id="planes"><div class="in">
  <div class="rev"><span class="eti">Tarifas</span><h2 class="v-tit">Pruébala gratis. <em>Sigue como Fundador.</em></h2><p class="v-sub">Sin permanencia y con el IVA incluido. Todas dan acceso a la app completa.</p></div>
  {_TARIFA_FUND_V}
  <p class="v-otras rev">Otras opciones</p>
  <ul class="v-lista-t">{_TARIFAS_V}</ul>
  <p class="v-pie-t">Pago seguro con Stripe: tus datos de tarjeta no llegan a nosotros. Paga con el mismo email con el que pruebas la app.</p>
</div></section>
<section class="v-faq"><div class="in">
  <div class="rev"><span class="eti">Preguntas</span><h2 class="v-tit">Antes de <em>empezar.</em></h2><p class="v-sub">¿Otra duda? Escribe a <a href="mailto:{DD_CORREO}">{DD_CORREO}</a>.</p></div>
  <div class="rev">{FAQ_DD_HTML}</div>
</div></section>
</main>

<footer class="v-cierre"><div class="in">
  <h2 class="rev">La plaza se decide por <em>dos décimas.</em></h2>
  <a class="v-btn rev" href="#prueba">Empieza tus 7 días gratis</a>
  <div class="v-pie-web"><span>Dos Décimas · un proyecto de <a href="/">Ruvï</a></span><nav><a href="{DD_APP}">Entrar en la app</a><a href="/aviso-legal/">Aviso legal</a><a href="/privacidad/">Privacidad</a><a href="mailto:{DD_CORREO}">{DD_CORREO}</a></nav></div>
</div></footer>
{CUENTA_JS.replace("__URL__", SUPABASE_URL).replace("__CLAVE__", SUPABASE_CLAVE)}{PRUEBA_JS_PORTADA}{QUIZ_JS}{P1_JS}{CUENTA_SIM_JS}{ANCLAS_JS}{VELDE_JS}
</body></html>''')


# 12-12-2026: Plantilla de Repaso sale de la web. Sus direcciones antiguas llevan al inicio.
_FUERA = '<!doctype html>\n<html lang="es"><head><meta charset="utf-8"><meta name="robots" content="noindex"><title>Ruvï</title><meta http-equiv="refresh" content="0; url=/"><link rel="canonical" href="https://ruvilab.es/"></head><body><p><a href="/">Ir a ruvilab.es</a></p></body></html>\n'
escribir("/plantilla-repaso/", _FUERA)
escribir("/tarifas/", _FUERA)
_MAPA = ["/", "/dos-decimas/", "/academias/", "/dos-decimas/test-gratis/", "/aviso-legal/", "/privacidad/"]
(R / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
  + "".join(f"  <url><loc>https://ruvilab.es{u}</loc></url>\n" for u in _MAPA) + "</urlset>\n", encoding="utf-8")
(R / "robots.txt").write_text("User-agent: *\nAllow: /\nDisallow: /tarifas/\nDisallow: /dos-decimas/gracias/\n\nSitemap: https://ruvilab.es/sitemap.xml\n", encoding="utf-8")
print("escrito sitemap.xml y robots.txt")
