#!/usr/bin/env python3
"""Genera /templo/ y /en/temple/: la guía para la IA que se abre al apuntarse a Esferas.

El texto de la guía vive en datos/guia/ (es.md, en.md y las versiones breves). Tras cambiarlo:
    python3 scripts/templo.py
El vídeo de bienvenida: pon el id de YouTube en VIDEO y vuelve a ejecutar.
Con --previa RUTA escribe una página suelta para revisar (sin envío real del formulario).
"""
import html, pathlib, re, sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SITIO = 'https://antoniodearcas.com'
VIDEO = {'es': '', 'en': ''}

T = {
 'es': dict(
  url='/templo/', otra='/en/temple/', modelo='sobre/index.html', locale='es_ES', idioma='Español',
  titulo='Enseña a tu IA a ayudarte a construir tu templo', sub='Una guía para tu IA',
  desc='Una guía gratuita para dársela a tu IA: que te ayude a reconocer la virtud, a dejarlo a tiempo y a volver a las personas que quieres.',
  intro=['He perdido muchas horas con la inteligencia artificial construyendo cosas que luego no he usado. Es increíblemente inteligente, pero la sabiduría la tenemos que poner nosotros.',
         'Un templo es una estructura de este mundo orientada por entero hacia Dios. Tu vida también puede ser un templo. La IA puede hacer su parte del trabajo y liberar tu atención y tu tiempo para:',
         ['tocar el piano', 'rezar', 'llamar a tu madre o a un amigo', 'jugar con tu hijo', 'pasear con tu perro'],
         'Y para estar ahí de verdad mientras lo haces.',
         'Esas cosas no ocurren de forma espontánea. Cuando nuestro tiempo se libera, tenemos que escogerlas conscientemente. Si no, la IA y las redes sociales pueden convertirse en una distracción, en lugar de una herramienta que nos ayude a construir un templo.',
         'Para eso es esta guía: para darle a tu IA las reglas con las que ayudarte a construir la vida que de verdad quieres vivir. Te ayudará a:',
         ['crecer en virtud', 'saber cuándo sería bueno dejarlo por hoy', 'dirigir tu mente de vuelta a la acción útil', 'dirigir tu presencia de vuelta a las personas y a las cosas que quieres']],
  alta_t='Abre la guía', alta_p='Déjame tu email y la guía se abre aquí mismo. Te unes también a Esferas, la carta que escribo cada domingo. Puedes irte cuando quieras.',
  boton='Abrir la guía', acepto='Acepto la <a href="/privacidad/">política de privacidad</a> y recibir Esferas',
  m=('Escribe un email válido.', 'Para abrirla, acepta la política de privacidad.', 'Enviando...', 'No se ha podido enviar. Inténtalo de nuevo en un momento.'),
  gracias='Gracias por llegar hasta aquí', correo='Mira ahora tu correo, para ver si te ha llegado bien mi carta de bienvenida. Si no la ves, busca en spam o en promociones.',
  leer='Leer la guía', comunidad='/comunidad/', unir='Unirme a la comunidad',
  copiar='Copiar la guía entera', breve='Copiar la versión breve', copiada='Copiada', donde_t='Cómo dársela a tu IA',
  donde=['Copia la guía entera y pégala como primer mensaje de una conversación. Tu IA te hará cinco preguntas, y con tus respuestas escribirá «Mi templo».',
         'Si quieres que la tenga siempre presente, pégala en sus instrucciones personales, dentro de los ajustes. En Claude están en Ajustes, en las instrucciones de tu perfil.',
         'Si no cabe, usa la versión breve: dice lo mismo en menos de 1.500 caracteres.'],
  cierre_t='Lo que una guía no puede darte', cierre=['La espaldera sostiene, pero la planta crece porque hay luz. Esa luz es la presencia de Dios en ti y en los demás, y eso no te lo puede dar ninguna IA, ni tampoco una guía.', 'Es lo que cultivamos juntos en Entre el Cielo y la Tierra, mi comunidad. Si quieres probarlo, entra aquí:'],
  video_alt='Vídeo de bienvenida de Antonio', hueco='Aquí irá tu vídeo de bienvenida', nota='Prueba: vale cualquier email y no se envía nada.'),
 'en': dict(
  url='/en/temple/', otra='/templo/', modelo='en/about/index.html', locale='en_US', idioma='English',
  titulo='Teach your AI to help you build your temple', sub='A guide for your AI',
  desc='A free guide to give to your AI, so that it helps you recognize virtue, stop in time and go back to the people you love.',
  intro=['I’ve lost so many hours with AI building things that I haven’t used. It is incredibly intelligent, but we’re the ones who need to bring wisdom into it.',
         'A temple is a structure in this world that is totally oriented towards God. Your life can be a temple too. AI can do its part of the work to free your attention and your time for:',
         ['playing the piano', 'praying', 'calling your mother or a friend', 'playing with your child', 'walking your dog'],
         'And for really being there while you do it.',
         'Those things do not happen spontaneously. When our time is liberated, we need to choose them consciously. Otherwise, AI and social media can become a distraction instead of a tool to help us build a temple.',
         'That is what this guide is for: giving your AI the rules to help you build the life that you actually want to live. It will help you:',
         ['grow in virtue', 'know when it would be good to stop for the day', 'direct your mind back to useful action', 'direct your presence back to the people and the things that you love']],
  alta_t='Open the guide', alta_p='Leave me your email and the guide opens right here. You’ll also join Esferas, the letter I write every Sunday. You can leave whenever you want.',
  boton='Open the guide', acepto='I accept the <a href="/en/privacy/">privacy policy</a> and to receive Esferas',
  m=('Please enter a valid email.', 'To open it, please accept the privacy policy.', 'Sending...', 'It could not be sent. Please try again in a moment.'),
  gracias='Thank you for coming this far', correo='Now check your email, to see if my welcome letter has reached you well. If you don’t see it, look in spam or promotions.',
  leer='Read the guide', comunidad='/community/', unir='Join the community',
  copiar='Copy the whole guide', breve='Copy the short version', copiada='Copied', donde_t='How to give it to your AI',
  donde=['Copy the whole guide and paste it as the first message of a conversation. Your AI will ask you five questions, and with your answers it will write “My temple”.',
         'If you want it to always have it present, paste it into its personal instructions, inside the settings. In Claude they are in Settings, in the instructions of your profile.',
         'If it doesn’t fit, use the short version: it says the same in under 1,500 characters.'],
  cierre_t='What a guide can’t give you', cierre=['The trellis gives support, but the plant grows because there is light. That light is the presence of God in you and in others, and no AI can give you that, and neither can a guide.', 'It is what we cultivate together in Between Heaven and Earth, my community. If you want to try it, come in here:'],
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


def dibujo():
    """La espaldera: una cuadrícula baja y tres plantas distintas que crecen por encima de ella."""
    v = ''.join(f'<path d="M{x} 214V128"/>' for x in range(90, 331, 40))
    h = ''.join(f'<path d="M78 {y}H342"/>' for y in (140, 168, 196))
    tallos = ['M130 214C122 186 142 168 130 140C120 112 104 98 108 66',
              'M210 214C222 190 198 170 210 140C222 104 206 74 212 28',
              'M290 214C282 190 302 172 290 140C282 116 306 100 318 78']
    hojas = [(126,186,-35),(136,162,30),(119,112,-30),(108,88,35),(108,64,-12),(215,188,30),(204,166,-35),(214,112,30),(211,82,-35),(210,56,32),(212,26,0),
             (287,188,-30),(295,164,35),(290,126,-35),(302,99,25),(319,76,40)]
    hoja = ''.join(f'<path transform="translate({x} {y}) rotate({r})" d="M0 0C-9 -7 -8 -18 0 -25C8 -18 9 -7 0 0Z"/>' for x, y, r in hojas)
    return ('<svg class="espaldera" viewBox="60 0 300 222" aria-hidden="true" fill="none" stroke-linecap="round">'
            f'<g class="reja">{v}{h}</g><g class="tallo">{"".join(f"<path d={chr(34)}{t}{chr(34)}/>" for t in tallos)}</g><g class="hoja">{hoja}</g></svg>')


CSS = '''
.pag-templo .alta-carta{margin-top:44px;scroll-margin-top:84px}
#saltar .pastilla{margin:20px 0 0}
.espaldera{display:block;width:240px;height:auto;margin:22px auto 6px}
.espaldera .reja{stroke:var(--soft);stroke-width:1.3;opacity:.6}
.espaldera .tallo{stroke:var(--gold);stroke-width:2}
.espaldera .hoja{fill:var(--gold);opacity:.85}
.pag-templo .cabeza{text-align:center}
.pag-templo .cabeza h1{width:auto;text-wrap:balance}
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
    alta.hidden=true;document.getElementById('saltar').hidden=true;dentro.hidden=false;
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
    pie = re.search(r'<footer.*?</footer>', modelo, re.S)[0]
    css_v = re.search(r'estilo\.css\?v=\d+', (RAIZ / 'index.html').read_text())[0]
    texto = (RAIZ / f'datos/guia/{lang}.md').read_text().strip()
    breve = (RAIZ / f'datos/guia/{lang}-breve.txt').read_text().strip()
    tit, sub, cuerpo = md(texto)
    e = html.escape
    me = t['m']
    intro = '\n'.join(f'<p>{e(p, quote=False)}</p>' if isinstance(p, str) else
                      '<ul>' + ''.join(f'<li>{e(x, quote=False)}</li>' for x in p) + '</ul>' for p in t['intro'])
    es, en = ('/templo/', '/en/temple/')
    copias = (f'<p class="copias"><button type="button" class="pastilla" data-copia="txt-guia" data-ok="{t["copiada"]}">{t["copiar"]}</button>'
              f'<button type="button" class="pastilla clara" data-copia="txt-breve" data-ok="{t["copiada"]}">{t["breve"]}</button></p>')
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
<meta property="og:image" content="{SITIO}/assets/foto.jpg">
<meta property="og:type" content="website">
<meta property="og:url" content="{SITIO}{t["url"]}">
<meta property="og:site_name" content="Antonio de Arcas">
<meta property="og:locale" content="{t["locale"]}">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{SITIO}{t["url"]}">
<link rel="alternate" hreflang="es" href="{SITIO}{es}">
<link rel="alternate" hreflang="en" href="{SITIO}{en}">
<link rel="alternate" hreflang="x-default" href="{SITIO}{en}">
<link rel="icon" href="/assets/favicon.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="stylesheet" href="https://use.typekit.net/jjg8lnx.css">
<link rel="stylesheet" href="/assets/{css_v}">
<link rel="stylesheet" href="/assets/cartas.css?v=9">
<style>{CSS}</style>
</head>
<body class="cartas pag-carta pag-templo">
{cabecera}
<main class="carta-pag">
<article>
  <div class="cabeza">
  {dibujo()}
  <h1>{t["titulo"]}</h1>
  <p class="subtitulo">{t["sub"]}</p>
  <p id="saltar"><a class="pastilla" href="#alta">{t["boton"]}</a></p>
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
</div>
<section class="guia" id="guia">
<h2 class="titulo">{tit}</h2>
<p class="de">{sub}</p>
{cuerpo}
{copias}
</section>
<div class="donde">
<h2>{t["donde_t"]}</h2>
<ol>{"".join(f"<li>{x}</li>" for x in t["donde"])}</ol>
</div>
<div class="cierre">
<h2>{t["cierre_t"]}</h2>
{"".join(f"<p>{x}</p>" for x in t["cierre"])}
<p><a class="pastilla" href="{t["comunidad"]}">{t["unir"]}</a></p>
</div>
<textarea id="txt-guia" hidden readonly>{e(texto, quote=False)}</textarea>
<textarea id="txt-breve" hidden readonly>{e(breve, quote=False)}</textarea>
</div>
</main>
{pie}
<script src="/assets/cartas.js?v=9" defer></script>
<script>{JS}</script>
</body>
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
            p.write_text(pagina(l))
            print(p.relative_to(RAIZ))
