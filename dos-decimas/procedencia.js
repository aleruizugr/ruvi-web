/* Dos Décimas · de dónde viene cada visita (migración 060, 1-12-2026)
   Para que los avisos de semana gratis y de pago digan siempre dónde nos vio la persona, sin preguntárselo.
   - Mira, por este orden: ?o= (lo pone este mismo archivo al pasar de una página a otra), la letra del anuncio
     (?a= o utm_content), y si no, el navegador o la página anterior (Instagram, TikTok, Facebook, Google…).
   - No guarda nada en el aparato (ni cookies ni almacenamiento; el código de invitación solo lo lee): el dato viaja solo en el enlace, al pulsar uno que
     lleva a otra página de Dos Décimas o a la app. La app lo pasa a Stripe; el formulario, a pedir_prueba.
   - Es solo una etiqueta de canal (instagram, anuncio-s1…): nada de la persona. */
(function(){
  var Q=new URLSearchParams(location.search),bien=function(v){v=(v||"").toLowerCase();return /^[a-z0-9-]{2,40}$/.test(v)?v:null};
  var ua=navigator.userAgent||"",r="";try{r=document.referrer?new URL(document.referrer).hostname:""}catch(e){}
  var ad=(Q.get("a")||Q.get("utm_content")||"").toLowerCase();ad=/^[a-z0-9]{1,6}$/.test(ad)?ad:null;
  var red=/Instagram/i.test(ua)||/instagram\./.test(r)?"instagram":/musical_ly|TikTok|Bytedance/i.test(ua)||/tiktok\./.test(r)?"tiktok":
    /FBAN|FBAV/.test(ua)||/facebook\.|(^|\.)fb\./.test(r)?"facebook":/google\./.test(r)?"google":
    /(^|\.)(ruvilab|dosdecimas)\.es$/.test(r)?"ruvilab":r?"otra-web":"directo";
  var p=bien(Q.get("o"))||(ad?"anuncio-"+ad:null)||red;
  window.ddProcedencia=p;
  // 29-12: código de «Invita a un compañero» (?inv= o el que la portada guarda 30 días en dd_inv). También va en el enlace:
  // si no, a quien paga directamente en Tarifas, sin semana gratis, no se le reconocía quién le invitó.
  var codigo=function(){var ok=function(x){return /^[a-z0-9]{6,12}$/.test(x||"")},q=(Q.get("inv")||"").trim().toLowerCase();if(ok(q))return q;
    try{var g=JSON.parse(localStorage.getItem("dd_inv")||"null");if(g&&ok(g.c)&&Date.now()-g.t<30*864e5)return g.c}catch(e){}return null};
  // Al pulsar un enlace a otra página de Dos Décimas o a la app, el dato va en el enlace (?o=…)
  document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a[href]");if(!a)return;
    try{var u=new URL(a.getAttribute("href"),location.href);
      var app=u.hostname==="dosdecimas.ruvilab.es",web=(/(^|\.)ruvilab\.es$/.test(u.hostname)&&/^\/dos-decimas(\/|$)/.test(u.pathname))||/^(www\.)?dosdecimas\.es$/.test(u.hostname);
      if(!app&&!web)return;
      if(u.origin===location.origin&&u.pathname===location.pathname)return;   // anclas de esta misma página
      if(/\.(html|pdf)$/.test(u.pathname)&&app)return;                       // privacidad y documentos de la app
      var inv=codigo();if(inv&&!u.searchParams.has("inv"))u.searchParams.set("inv",inv);
      if(!u.searchParams.has("o"))u.searchParams.set("o",p);
      a.setAttribute("href",u.toString())}catch(x){}},true);
})();
