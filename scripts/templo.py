#!/usr/bin/env python3
"""Genera /en/temple/: la guía para la IA que se abre al apuntarse a Esferas.

Solo en inglés (Antonio, 31-12-2026): se llega desde un vídeo en inglés y el vídeo de bienvenida está en inglés.
/templo/ redirige allí. El texto español se conserva; para recuperarlo, añade 'es' a PUBLICADOS.

El texto de la guía vive en datos/guia/ (es.md, en.md y las versiones breves). Tras cambiarlo:
    python3 scripts/templo.py
El vídeo de bienvenida: pon el id de YouTube en VIDEO y vuelve a ejecutar.
Con --previa RUTA escribe una página suelta para revisar (sin envío real del formulario).
"""
import html, pathlib, re, sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SITIO = 'https://antoniodearcas.com'
PUBLICADOS = ['en']
VIDEO = {'es': '', 'en': 'FGAASdEJPw4'}

T = {
 'es': dict(
  url='/templo/', otra='/en/temple/', modelo='sobre/index.html', locale='es_ES', idioma='Español',
  titulo='Enseña a tu IA a ayudarte a construir tu templo', sub='Una guía para tu IA', foto='Siete flores distintas que crecen por encima de una espaldera baja',
  desc='Una guía gratuita para dársela a tu IA: que te muestre el bien que crece en ti y te traiga de vuelta a las personas que quieres.',
  intro=['Un templo es una estructura de este mundo orientada por entero hacia Dios, y tu vida también puede ser un templo. La IA puede liberar tu atención y tu tiempo para que los dediques a lo bueno, lo bello y lo sagrado, pero eso no ocurre por sí solo. Aún tenemos que escogerlo conscientemente.',
         'Esta guía es para que tu IA te ayude a hacer justo eso. Te mostrará el bien que ya está creciendo en ti y te traerá de vuelta a las personas y a las cosas que quieres.'],
  alta_t='Abre la guía', alta_p='Déjame tu email y la guía se abre aquí mismo. Te unes también a Esferas, la carta que escribo cada domingo. Puedes irte cuando quieras.',
  boton='Abrir la guía', acepto='Acepto la <a href="/privacidad/">política de privacidad</a> y recibir Esferas',
  m=('Escribe un email válido.', 'Para abrirla, acepta la política de privacidad.', 'Enviando...', 'No se ha podido enviar. Inténtalo de nuevo en un momento.'),
  gracias='Gracias por llegar hasta aquí', correo='Mira ahora tu correo, para ver si te ha llegado bien mi carta de bienvenida. Si no la ves, busca en spam o en promociones.',
  leer='Leer la guía', comunidad='/comunidad/', unir='Unirme a la comunidad', precio='La primera semana en la comunidad es gratis. Después son 30 $ al mes más IVA, que se cobran automáticamente, y puedes irte cuando quieras.',
  instruccion='Copia esta guía y pégala en tu IA para que ajuste sus instrucciones generales.', copiar='Copiar la guía', completa='Copiar la guía completa', breve='Copiar la versión breve', copiada='Copiada', cual='La completa es la mejor opción. La breve es para las instrucciones de ChatGPT y de otras IAs donde la completa no cabe: lleva lo esencial en menos de 1.500 caracteres, con menos ejemplos y sin las preguntas de «La primera vez».', donde_t='Cómo dársela a tu IA',
  donde=['Copia la guía y pégala como primer mensaje de una conversación. Tu IA te hará cinco preguntas, y con tus respuestas escribirá «Mi templo».',
         'Para que la tenga siempre presente, pega la guía y «Mi templo» en sus instrucciones personales, dentro de los ajustes. En Claude están en Ajustes, en las instrucciones de tu perfil.',
         'En ChatGPT la guía completa no cabe ahí. Pega la versión breve y, si queda sitio, «Mi templo». Si no caben, crea un proyecto y sube la guía y «Mi templo» como archivos: los tendrá presentes en las conversaciones de ese proyecto.'],
  cierre_t='Lo que una espaldera no puede darte', cierre=['La espaldera sostiene, pero la planta crece porque hay luz, y la luz no es algo que una inteligencia artificial o una espaldera puedan darte. Viene de otro lugar: es la presencia de Dios en ti y en los demás.', 'Esa presencia es lo que cultivamos juntos en Entre el Cielo y la Tierra, mi comunidad.', 'Si quieres probarlo, entra aquí:'],
  video_alt='Vídeo de bienvenida de Antonio', hueco='Aquí irá tu vídeo de bienvenida', nota='Prueba: vale cualquier email y no se envía nada.'),
 'en': dict(
  url='/en/temple/', otra='/templo/', modelo='en/about/index.html', locale='en_US', idioma='English',
  titulo='Teach your AI to help you build your temple', sub='A guide for your AI', foto='Seven different flowers growing up past a low trellis',
  desc='A free guide to give to your AI, so that it shows you the good growing in you and brings you back to the people you love.',
  intro=['A temple is a structure in this world that is totally oriented towards God, and your life can be a temple too. AI can free your attention and your time so that you can devote them to the good, the beautiful, and the holy, but that doesn’t happen on its own. We still have to choose that consciously.',
         'This guide is for your AI to help you do exactly that. It will show you the good that is already growing in you and bring you back to the people and the things that you love.'],
  alta_t='Open the guide', alta_p='Leave me your email and the guide opens right here. You’ll also join Esferas, the letter I write every Sunday. You can leave whenever you want.',
  boton='Open the guide', acepto='I accept the <a href="/en/privacy/">privacy policy</a> and to receive Esferas',
  m=('Please enter a valid email.', 'To open it, please accept the privacy policy.', 'Sending...', 'It could not be sent. Please try again in a moment.'),
  gracias='Thank you for coming this far', correo='Now check your email, to see if my welcome letter has reached you well. If you don’t see it, look in spam or promotions.',
  leer='Read the guide', comunidad='/community/', unir='Join the community', precio='The first week in the community is free. After that it’s $30 a month plus VAT, charged automatically, and you can leave whenever you want.',
  instruccion='Copy this guide and paste it into your AI so that it adjusts its general instructions.', copiar='Copy the guide', completa='Copy the full guide', breve='Copy the short version', copiada='Copied', cual='The full guide is the best choice. The short one is for the instructions of ChatGPT and other AIs where the full one doesn’t fit: it holds the essentials in under 1,500 characters, with fewer examples and without the questions of “The first time”.', donde_t='How to give it to your AI',
  donde=['Copy the guide and paste it as the first message of a conversation. Your AI will ask you five questions, and with your answers it will write “My temple”.',
         'So that it always has it present, paste the guide and “My temple” into its personal instructions, inside the settings. In Claude they are in Settings, in the instructions of your profile.',
         'In ChatGPT the full guide doesn’t fit there. Paste the short version and, if there is room, “My temple”. If they don’t fit, create a project and upload the guide and “My temple” as files: it will have them present in the conversations of that project.'],
  cierre_t='What a trellis can’t give you', cierre=['The trellis gives support, but the plant grows because there is light, and light is not something that an artificial intelligence or a trellis can give you. It comes from another place: it is the presence of God in you and in others.', 'That presence is what we cultivate together in Between Heaven and Earth, my community.', 'If you want to try it, come in here:'],
  video_alt='Welcome video by Antonio', hueco='Your welcome video goes here', nota='Preview: any email works and nothing is sent.'),
}


def linea(s):
    s = html.escape(s, quote=False).replace("'", '’')
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)


def md(texto):
    """Markdown mínimo: el que usa la guía. Devuelve (título, subtítulo, html)."""
    b = re.split(r'\n\s*\n', texto.strip())
    tit, sub, out, abierta = b[0][2:], b[1], [], False
    for x in b[2:]:
        if x.startswith('## '):
            if abierta: out.append('</section>')
            m = re.match(r'## (?:(\d)\. )?(.+)', x)
            out.append('<section>' + (f'<p class="num" aria-hidden="true">{m[1]}</p>' if m[1] else '') + f'<h3>{linea(m[2])}</h3>')
            abierta = True
        elif x.startswith('> '):
            out.append(f'<blockquote><p>{linea(x[2:])}</p></blockquote>')
        elif x.startswith('- **'):
            filas = [re.match(r'- \*\*(.+?):\*\* (.+)', l) for l in x.split('\n')]
            out.append('<dl>' + ''.join(f'<div><dt>{linea(f[1])}</dt><dd>{linea(f[2])}</dd></div>' for f in filas) + '</dl>')
        elif x.startswith('- '):
            out.append('<ul>' + ''.join(f'<li>{linea(l[2:])}</li>' for l in x.split('\n')) + '</ul>')
        elif re.match(r'\d\. ', x):
            out.append('<ol>' + ''.join(f'<li>{linea(l[3:])}</li>' for l in x.split('\n')) + '</ol>')
        else:
            out.append(f'<p>{linea(x)}</p>')
    if abierta: out.append('</section>')
    return tit, sub, '\n'.join(out)


CSS = '''
.pag-templo .alta-carta{margin-top:44px;scroll-margin-top:84px}
.pag-templo .lamina{margin-top:14px;margin-bottom:34px}
.pag-templo .cabeza{text-align:center}
@font-face{font-family:"Titulos";font-style:italic;font-weight:400;font-display:swap;src:url(/assets/titulos.woff2) format("woff2")}
.pag-templo .cabeza h1{width:auto;text-wrap:balance;font-family:"Titulos",adobe-caslon-pro,Georgia,serif;font-weight:400;font-feature-settings:"swsh";font-size:58px;line-height:1.1;letter-spacing:0}
@media (max-width:820px){.pag-templo .cabeza h1{font-size:min(44px,10.2vw)}}
.pag-templo .cabeza h1 span{font-feature-settings:"swsh" 0}
.pag-templo [hidden]{display:none!important}
.bienvenida{max-width:680px;margin:44px auto 0;text-align:center;scroll-margin-top:90px}
.bienvenida h2,.cierre h2,.donde h2{text-wrap:balance}
.bienvenida h2,.cierre h2{font-size:34px}
.bienvenida .botones .pastilla,.cierre .pastilla,.copias .pastilla{margin:18px 5px 0;font-family:inherit;letter-spacing:.04em;cursor:pointer}
.copias .pastilla:not(.clara){border:0}
.video{position:relative;aspect-ratio:16/9;margin:26px 0 22px;border-radius:18px;overflow:hidden;background:var(--b3)}
.video iframe{position:absolute;inset:0;width:100%;height:100%;border:0}
.video .hueco{position:absolute;inset:0;display:grid;place-items:center;font-style:italic;color:var(--muted);padding:20px}
.guia{max-width:760px;margin:64px auto 0;padding:64px 72px 60px;border-radius:20px;background:var(--b1);font-size:19px;line-height:1.75;scroll-margin-top:84px}
.guia .titulo{text-align:center;font-weight:400;font-style:italic;font-size:46px;line-height:1.15;margin:0}
.guia .de{text-align:center;font-style:italic;color:var(--soft);margin:6px 0 40px}
.guia .copia-arriba{margin:0 0 44px;padding:26px 28px 24px;border-radius:14px;background:var(--b2);text-align:center}
.guia .copia-arriba p{margin:0;font-style:italic;font-size:21px;line-height:1.45;text-wrap:balance}
.copia-arriba .pastilla{margin:16px 0 0;border:0;font-family:inherit;cursor:pointer;font-size:17px;padding:11px 28px 7px}
.guia p{text-wrap:pretty}
.guia>p,.guia section>p,.guia section>ul,.guia section>ol{margin:0 0 1.05em}
.guia section{padding:0;margin-top:58px;text-align:left}
.guia section>*{max-width:none}
.guia .num{margin:0;text-align:center;font-style:italic;font-size:21px;line-height:1;color:var(--gold)}
.guia h3{border:0;padding:0;margin:8px 0 22px;text-align:center;font-size:31px;line-height:1.25;text-wrap:balance}
.guia ul,.guia ol{padding-left:1.15em}
.guia li+li{margin-top:.4em}
.guia li::marker{color:var(--gold)}
.guia blockquote{margin:0 0 1.5em;padding:20px 26px 17px;border:0;border-radius:14px;background:var(--cream);font-style:italic;color:var(--navy)}
.guia blockquote p{margin:0}
.guia dl{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:6px 0 1.4em}
.guia dl div{padding:18px 20px 14px;border-radius:14px;background:var(--b2)}
.guia dt{font-style:italic;font-size:21px;line-height:1.3;margin-bottom:4px}
.guia dd{font-size:17px;line-height:1.6;color:var(--muted)}
.copias{text-align:center;margin-top:44px}
.pag-templo .precio{max-width:460px;margin:16px auto 0;font-size:17px;line-height:1.6;color:var(--muted);text-wrap:balance}
.guia .cual{max-width:520px;margin:20px auto 0;text-align:center;font-size:17px;line-height:1.6;color:var(--muted);text-wrap:balance}
.donde{max-width:680px;margin:56px auto 0}
.donde h2{font-size:30px;text-align:center;margin-bottom:18px}
.donde ol{padding-left:1.2em}
.donde li+li{margin-top:.6em}
.pag-templo .cuerpo li::marker,.donde li::marker{color:var(--gold)}
.cierre{max-width:680px;margin:72px auto 56px;text-align:center}
.cierre p{margin-top:14px;text-wrap:pretty}
@media (max-width:820px){.guia{padding:40px 22px 38px;margin-top:48px;font-size:18px}.guia .titulo{font-size:37px}.guia h3{font-size:27px}.guia dl{grid-template-columns:minmax(0,1fr)}.guia blockquote{padding:17px 20px 14px}.bienvenida h2,.cierre h2{font-size:29px}}
'''

JS = r'''
(function(){
  var f=document.getElementById('abrir-guia'), d=f.dataset, m=f.querySelector('.mensaje'), btn=f.querySelector('button'),
      alta=document.getElementById('alta'), dentro=document.getElementById('dentro'), t0=Date.now(), previa='previa' in d;
  function abre(mover){
    var v=dentro.querySelector('.video');
    if(v.dataset.yt&&!v.firstElementChild){var i=document.createElement('iframe');i.src='https://www.youtube-nocookie.com/embed/'+v.dataset.yt+'?rel=0';i.title=v.dataset.titulo;i.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';i.allowFullscreen=true;v.appendChild(i);}
    alta.hidden=true;dentro.hidden=false;
    if(mover){var g=dentro.querySelector('.bienvenida');g.scrollIntoView();g.querySelector('h2').focus({preventScroll:true});}
  }
  function guarda(){try{localStorage.setItem('guia-ia','1');}catch(e){}}
  try{if(!previa&&localStorage.getItem('guia-ia'))abre(false);}catch(e){}
  f.addEventListener('submit',function(e){
    e.preventDefault();
    var email=f.Email.value.trim();
    if(!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)){m.textContent=d.mEmail;f.Email.focus();return;}
    if(!f.Newsletter.checked){m.textContent=d.mPriv;return;}
    if(previa){abre(true);return;}
    // Trampa antispam: el bot ve la guía, pero su email no se envía
    if(f.website.value||Date.now()-t0<1500){abre(true);return;}
    btn.disabled=true;m.textContent=d.mEnv;
    fetch(d.hook,{method:'POST',mode:'no-cors',body:new URLSearchParams({Email:email,Idioma:d.idioma,Newsletter:'on'})})
      .then(function(){guarda();abre(true);})
      .catch(function(){m.textContent=d.mErr;})
      .finally(function(){btn.disabled=false;});
  });
  document.querySelectorAll('[data-copia]').forEach(function(b){
    var txt=b.textContent;
    b.addEventListener('click',function(){
      var s=document.getElementById(b.dataset.copia).value;
      function ok(){b.textContent=b.dataset.ok;setTimeout(function(){b.textContent=txt;},2200);}
      function viejo(){var a=document.createElement('textarea');a.value=s;a.style.position='fixed';a.style.opacity=0;document.body.appendChild(a);a.select();if(document.execCommand('copy'))ok();a.remove();}
      if(navigator.clipboard)navigator.clipboard.writeText(s).then(ok,viejo);else viejo();
    });
  });
})();
'''


def pagina(lang, previa=False):
    t = T[lang]
    modelo = (RAIZ / t['modelo']).read_text()
    cabecera = re.search(r'<header>.*?</header>', modelo, re.S)[0].replace(' aria-current="page"', '')
    vieja = {'es': ('/sobre/', '/en/about/'), 'en': ('/en/about/', '/sobre/')}[lang]
    ini, idi = cabecera.split('<span class="idiomas">')
    idi = idi.replace(vieja[0], t['url']).replace(vieja[1], t['otra'])
    cabecera = ini + '<span class="idiomas">' + idi
    if len(PUBLICADOS) == 1:
        cabecera = re.sub(r'<span class="idiomas">.*?</span>(?=</nav>)', '', cabecera, flags=re.S)
    pie = re.search(r'<footer.*?</footer>', modelo, re.S)[0]
    css_v = re.search(r'estilo\.css\?v=\d+', (RAIZ / 'index.html').read_text())[0]
    texto = (RAIZ / f'datos/guia/{lang}.md').read_text().strip()
    copia = (RAIZ / f'datos/guia/{lang}-copia.txt').read_text().strip() + '\n\n' + texto
    breve = (RAIZ / f'datos/guia/{lang}-breve.txt').read_text().strip()
    tit, sub, cuerpo = md(texto)
    e = html.escape
    me = t['m']
    intro = '\n'.join(f'<p>{e(p, quote=False)}</p>' if isinstance(p, str) else
                      '<ul>' + ''.join(f'<li>{e(x, quote=False)}</li>' for x in p) + '</ul>' for p in t['intro'])
    alternas = '' if len(PUBLICADOS) == 1 else ''.join(
        f'<link rel="alternate" hreflang="{h}" href="{SITIO}{u}">\n' for h, u in
        (('es', T['es']['url']), ('en', T['en']['url']), ('x-default', T['en']['url'])))
    copias = (f'<p class="copias"><button type="button" class="pastilla" data-copia="txt-guia" data-ok="{t["copiada"]}">{t["completa"]}</button>'
              f'<button type="button" class="pastilla clara" data-copia="txt-breve" data-ok="{t["copiada"]}">{t["breve"]}</button></p>\n<p class="cual">{t["cual"]}</p>')
    yt = VIDEO[lang]
    hueco = f'<div class="hueco">{t["hueco"]}</div>' if previa and not yt else ''
    video = f'<div class="video" data-yt="{yt}" data-titulo="{t["video_alt"]}"{"" if yt or previa else " hidden"}>{hueco}</div>'
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["titulo"]} · Antonio de Arcas</title>
<meta name="description" content="{t["desc"]}">
<meta property="og:title" content="{t["titulo"]}">
<meta property="og:description" content="{t["desc"]}">
<meta property="og:image" content="{SITIO}/assets/espaldera.jpg">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITIO}{t["url"]}">
<meta property="og:site_name" content="Antonio de Arcas">
<meta property="og:locale" content="{t["locale"]}">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{SITIO}{t["url"]}">
{alternas}<link rel="icon" href="/assets/favicon.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="preload" href="/assets/titulos.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="https://use.typekit.net/jjg8lnx.css">
<link rel="stylesheet" href="/assets/{css_v}">
<link rel="stylesheet" href="/assets/cartas.css?v=9">
<style>{CSS}</style>
</head>
<body class="cartas pag-carta pag-templo">
{cabecera}
<main class="carta-pag">
<article>
  <figure class="lamina"><img src="/assets/espaldera.jpg" width="1456" height="790" alt="{t["foto"]}" fetchpriority="high"></figure>
  <div class="cabeza">
  <h1>{t["titulo"].replace("AI", "A<span>I</span>")}</h1>
  <p class="subtitulo">{t["sub"]}</p>
  </div>
  <div class="cuerpo">
{intro}
  </div>
</article>
<aside class="alta-carta" id="alta">
  <h2>{t["alta_t"]}</h2>
  <p>{t["alta_p"]}</p>
  <form class="form" id="abrir-guia" novalidate{" data-previa" if previa else ""} data-hook="https://hook.us2.make.com/xwe37csw8iec3acyn64el68eee1eo6qp" data-idioma="{t["idioma"]}" data-m-email="{me[0]}" data-m-priv="{me[1]}" data-m-env="{me[2]}" data-m-err="{me[3]}">
    <input type="email" id="email" name="Email" placeholder="Email" autocomplete="email" required aria-label="Email">
    <label class="check"><input type="checkbox" id="acepto" name="Newsletter" required> <span>{t["acepto"]}</span></label>
    <div class="trampa" aria-hidden="true"><input type="text" name="website" tabindex="-1" autocomplete="off"></div>
    <button class="boton" type="submit">{t["boton"]}</button>
    <p class="mensaje" role="status" aria-live="polite">{t["nota"] if previa else ""}</p>
  </form>
</aside>
<div id="dentro" hidden>
<div class="bienvenida">
  <h2 tabindex="-1" style="outline:0">{t["gracias"]}</h2>
  {video}
  <p>{t["correo"]}</p>
  <p class="botones"><a class="pastilla" href="#guia">{t["leer"]}</a><a class="pastilla clara" href="{t["comunidad"]}">{t["unir"]}</a></p>
  <p class="precio">{t["precio"]}</p>
</div>
<section class="guia" id="guia">
<h2 class="titulo">{tit}</h2>
<p class="de">{sub}</p>
<div class="copia-arriba"><p>{t["instruccion"]}</p><button type="button" class="pastilla" data-copia="txt-guia" data-ok="{t["copiada"]}">{t["copiar"]}</button></div>
{cuerpo}
{copias}
</section>
<div class="donde">
<h2>{t["donde_t"]}</h2>
<ol>{"".join(f"<li>{x}</li>" for x in t["donde"])}</ol>
</div>
<div class="cierre">
<h2>{t["cierre_t"]}</h2>
{"".join(f"<p>{x}</p>" for x in t["cierre"][:-1])}
<p class="precio">{t["precio"]}</p>
<p>{t["cierre"][-1]}</p>
<p><a class="pastilla" href="{t["comunidad"]}">{t["unir"]}</a></p>
</div>
<textarea id="txt-guia" hidden readonly>{e(copia, quote=False)}</textarea>
<textarea id="txt-breve" hidden readonly>{e(breve, quote=False)}</textarea>
</div>
</main>
{pie}
<script src="/assets/cartas.js?v=9" defer></script>
<script>{JS}</script>
</body>
</html>
'''


def redirige(u):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Teach your AI to help you build your temple · Antonio de Arcas</title>
<link rel="icon" href="/assets/favicon.png">
<link rel="canonical" href="{SITIO}{u}">
<script>location.replace("{u}"+location.search+location.hash);</script>
<meta http-equiv="refresh" content="0; url={u}">
</head>
<body><p><a href="{u}">Open the guide</a></p></body>
</html>
'''


if __name__ == '__main__':
    if '--previa' in sys.argv:
        dest = pathlib.Path(sys.argv[sys.argv.index('--previa') + 1])
        dest.mkdir(parents=True, exist_ok=True)
        for l in T: (dest / f'{l}.html').write_text(pagina(l, True))
    else:
        for l, t in T.items():
            p = RAIZ / t['url'].strip('/') / 'index.html'
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(pagina(l) if l in PUBLICADOS else redirige(T[PUBLICADOS[0]]['url']))
            print(p.relative_to(RAIZ))
