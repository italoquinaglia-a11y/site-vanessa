"""Gera o site estático da Vanessa Kreitchmann (substitui o Lovable).
Uso: python3 build.py   → escreve os HTML na própria pasta.
"""
import json
from pathlib import Path
from blog_posts import DATE_PUB, POSTS

ROOT = Path(__file__).parent
WA = "555189418635"
GROUP_URL = "https://chat.whatsapp.com/LCczLtFWGBV4lHPSXClOZQ"
# GA4 do site (G-XXXXXXX). Vazio = ainda não criado.
GA4_ID = "G-R9W1FW8V7S"  # propriedade 566249602 (conta Vanessa Kreitchmann), criada 29/11/2026
SITE_URL = "https://vanessakreitchmann.com.br"
OG_IMG = f"{SITE_URL}/img/vanessa-hero.jpg"

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@600;700;800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet">')

def tracking(pixel_id: str) -> str:
    ga4 = f"gtag('config','{GA4_ID}');" if GA4_ID else ""
    return f"""
<!-- Google Ads -->
<script async src="https://www.googletagmanager.com/gtag/js?id=AW-16849738415"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','AW-16849738415',{{allow_enhanced_conversions:true}});{ga4}</script>
<script src="/js/origem.js"></script>
<!-- Meta Pixel -->
<script>!function(f,b,e,v,n,t,s){{if(f.fbq)return;n=f.fbq=function(){{n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)}};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');
fbq('init','{pixel_id}');fbq('track','PageView');</script>
<!-- TikTok Pixel -->
<script>!function(w,d,t){{w.TiktokAnalyticsObject=t;var ttq=w[t]=w[t]||[];ttq.methods=["page","track","identify","instances","debug","on","off","once","ready","alias","group","enableCookie","disableCookie","holdConsent","revokeConsent","grantConsent"],ttq.setAndDefer=function(t,e){{t[e]=function(){{t.push([e].concat(Array.prototype.slice.call(arguments,0)))}}}};for(var i=0;i<ttq.methods.length;i++)ttq.setAndDefer(ttq,ttq.methods[i]);ttq.instance=function(t){{for(var e=ttq._i[t]||[],n=0;n<ttq.methods.length;n++)ttq.setAndDefer(e,ttq.methods[n]);return e}},ttq.load=function(e,n){{var r="https://analytics.tiktok.com/i18n/pixel/events.js",o=n&&n.partner;ttq._i=ttq._i||{{}},ttq._i[e]=[],ttq._i[e]._u=r,ttq._t=ttq._t||{{}},ttq._t[e]=+new Date,ttq._o=ttq._o||{{}},ttq._o[e]=n||{{}};n=document.createElement("script");n.type="text/javascript",n.async=!0,n.src=r+"?sdkid="+e+"&lib="+t;e=document.getElementsByTagName("script")[0];e.parentNode.insertBefore(n,e)}};ttq.load('D9UTL13C77UE58FDAIK0');ttq.page();}}(window,document,'ttq');</script>
<!-- Google Tag Manager -->
<script>(function(w,d,s,l,i){{w[l]=w[l]||[];w[l].push({{'gtm.start':new Date().getTime(),event:'gtm.js'}});var f=d.getElementsByTagName(s)[0],j=d.createElement(s),dl=l!='dataLayer'?'&l='+l:'';j.async=true;j.src='https://www.googletagmanager.com/gtm.js?id='+i+dl;f.parentNode.insertBefore(j,f);}})(window,document,'script','dataLayer','GTM-5PMSVCMT');</script>
"""

GTM_NOSCRIPT = '<noscript><iframe src="https://www.googletagmanager.com/ns.html?id=GTM-5PMSVCMT" height="0" width="0" style="display:none;visibility:hidden"></iframe></noscript>'

PAG_SCRIPT = '''<script>(function(){try{var id=localStorage.getItem('vk_visita');if(!/^[0-9a-f-]{36}$/.test(id||''))return;fetch('https://central-gestao-teste.italoquinaglia.workers.dev/api/publico/funil-site/vanessa-kreitchmann',{method:'POST',keepalive:true,headers:{'Content-Type':'text/plain'},body:JSON.stringify({id:id,e:'pagamento_visto'})}).catch(function(){})}catch(e){}})();</script>'''

def page(title, desc, body, css="", pixel="905228488881016", robots=None, extra_head="", saida=False):
    if saida:
        extra_head += '<script src="/js/saida.js" defer></script>'
    rob = f'<meta name="robots" content="{robots}">' if robots else ""
    return f"""<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="author" content="Vanessa Kreitchmann">
{rob}
<meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{OG_IMG}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#121212">
<link rel="icon" href="/favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="/img/favicon-32.png"><link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
{FONTS}
{tracking(pixel)}
{extra_head}
<style>{BASE_CSS}{css}</style>
<script src="/js/medidor.js" defer></script>
</head>
<body>
{GTM_NOSCRIPT}
{body}
</body>
</html>
"""

BASE_CSS = """
:root{--gold:#e8d94a;--gold-d:#d1c12a;--dark:#121212;--card:#1c1c1c;--muted:#262626;--wa:#25d366}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{font-family:Inter,system-ui,sans-serif;background:var(--dark);color:#fff;line-height:1.55;-webkit-font-smoothing:antialiased}
h1,h2,h3,.disp{font-family:Montserrat,system-ui,sans-serif;line-height:1.12;letter-spacing:-.01em}
a{color:inherit}
img{max-width:100%;display:block}
.wrap{max-width:1120px;margin:0 auto;padding:0 20px}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;background:var(--gold);color:var(--dark);font-weight:700;font-family:Montserrat,sans-serif;text-decoration:none;padding:16px 26px;border-radius:12px;font-size:16px;border:0;cursor:pointer;transition:background .2s}
.btn:hover{background:var(--gold-d)}
.wa-float{position:fixed;right:18px;bottom:18px;width:58px;height:58px;border-radius:50%;background:var(--wa);display:grid;place-items:center;box-shadow:0 6px 20px #0006;z-index:40}
.wa-float svg{width:30px;height:30px}
"""

WA_SVG = '<svg viewBox="0 0 24 24" fill="#fff" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm4.5 12.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1-.7.8-.8 1-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .1-1.2c0-.1-.2-.2-.4-.3z"/></svg>'
ARROW = '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'
CHECK = '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#e8d94a" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5L20 7"/></svg>'

# ---------------------------------------------------------------- HOME
HOME_CSS = """
header.top{position:sticky;top:0;z-index:30;background:#121212e6;backdrop-filter:blur(8px);border-bottom:1px solid #ffffff12}
header.top .wrap{display:flex;align-items:center;justify-content:space-between;height:64px}
.brand{font-family:Montserrat,sans-serif;font-weight:700;font-size:14px;letter-spacing:.06em;text-transform:uppercase;line-height:1.2}
.brand small{display:block;font-weight:500;letter-spacing:0;text-transform:none;opacity:.6;font-family:Inter,sans-serif}
header .btn{padding:10px 16px;font-size:14px;white-space:nowrap}
.hero{padding:56px 0 40px}
.hero .grid{display:grid;grid-template-columns:1.1fr .9fr;gap:48px;align-items:center}
.pill{display:inline-block;border:1px solid #e8d94a55;color:var(--gold);font-size:12px;font-weight:600;letter-spacing:.14em;text-transform:uppercase;padding:8px 14px;border-radius:30px}
.hero h1{font-size:clamp(38px,6vw,62px);font-weight:800;margin:20px 0 18px}
.hero h1 em{font-style:normal;color:var(--gold)}
.hero p.lead{font-size:18px;color:#ffffffc4;max-width:560px}
.hero p.lead b{color:#fff}
.hero .note{font-size:13px;color:#ffffff73;margin-top:14px}
.hero .cta{margin-top:28px}
.video{position:relative;width:100%;aspect-ratio:9/16;max-width:360px;margin:0 auto;border-radius:20px;overflow:hidden;background:#000;box-shadow:0 20px 60px #0008}
.cta-mob{display:none}
.video .som{position:absolute;left:50%;bottom:14px;transform:translateX(-50%);z-index:2;background:#000b;color:#fff;border:1px solid #fff5;border-radius:999px;padding:9px 16px;font:600 14px/1 inherit;cursor:pointer}
.video img,.video iframe{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;border:0}
.video button{position:absolute;inset:0;margin:auto;width:76px;height:76px;border-radius:50%;background:var(--gold);border:0;cursor:pointer;display:grid;place-items:center;box-shadow:0 8px 30px #0008}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-top:36px;max-width:560px}
.stats div{background:var(--card);border:1px solid #ffffff10;border-radius:14px;padding:14px}
.stats b{display:block;font-family:Montserrat,sans-serif;font-size:24px;color:var(--gold)}
.stats span{font-size:12.5px;color:#ffffff99}
section.s{padding:72px 0}
section.alt{background:#181818}
.eyebrow{color:var(--gold);font-size:12px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;margin-bottom:12px}
h2{font-size:clamp(28px,4vw,40px);font-weight:800;margin-bottom:18px}
h2 em{font-style:normal;color:var(--gold)}
.lst{list-style:none;display:grid;gap:12px;margin-top:22px}
.lst li{display:flex;gap:12px;align-items:flex-start;background:var(--card);border:1px solid #ffffff10;border-radius:12px;padding:14px 16px;font-size:16px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:center}
.box{background:var(--card);border:1px solid #e8d94a33;border-radius:16px;padding:22px;margin-top:22px}
.box b{color:var(--gold)}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:28px}
.steps div{background:var(--card);border:1px solid #ffffff10;border-radius:16px;padding:24px}
.steps i{font-style:normal;display:inline-grid;place-items:center;width:38px;height:38px;border-radius:50%;background:var(--gold);color:var(--dark);font-weight:800;font-family:Montserrat,sans-serif;margin-bottom:14px}
.steps h3{font-size:19px;margin-bottom:8px}
.steps p{color:#ffffffb0;font-size:15px}
.photo{border-radius:20px;overflow:hidden;aspect-ratio:4/5}
.photo img{width:100%;height:100%;object-fit:cover}
p.body{color:#ffffffc4;font-size:16.5px;margin-bottom:14px}
.quote{font-family:Montserrat,sans-serif;font-weight:700;font-size:20px;color:var(--gold);margin-top:10px}
.gallery{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.gallery img{border-radius:16px;aspect-ratio:3/4;object-fit:cover;width:100%;height:100%}
.ben{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:26px}
.ben div{display:flex;gap:12px;align-items:center;background:var(--card);border:1px solid #ffffff10;border-radius:14px;padding:18px;font-weight:500}
details{background:var(--card);border:1px solid #ffffff10;border-radius:14px;padding:18px 20px;margin-top:10px}
summary{cursor:pointer;font-weight:600;font-size:16.5px;list-style:none;display:flex;justify-content:space-between;gap:12px}
summary::after{content:"+";color:var(--gold);font-size:22px;line-height:1}
details[open] summary::after{content:"–"}
details p{color:#ffffffb0;margin-top:10px}
.final{text-align:center}
.final .strip{display:grid;grid-template-columns:repeat(5,1fr);gap:10px;margin:30px 0}
.final .strip img{border-radius:14px;aspect-ratio:9/14;object-fit:cover;width:100%}
footer{padding:30px 0 90px;color:#ffffff66;font-size:13px;text-align:center;border-top:1px solid #ffffff10}
@media(max-width:860px){.hero .video{order:-1;max-width:none;width:calc((100svh - 200px)*9/16);min-width:220px;max-width:100%}.hero .cta-mob{display:block;order:-1;text-align:center;margin-top:-10px}.hero .cta-mob .btn{width:100%;max-width:340px}.hero .grid,.two{grid-template-columns:1fr;gap:22px}.steps,.ben{grid-template-columns:1fr}.hero{padding-top:32px}.final .strip{grid-template-columns:repeat(3,1fr)}.final .strip img:nth-child(n+4){display:none}.gallery{grid-template-columns:1fr 1fr}.gallery img:nth-child(3){display:none}}
"""

def li(items):
    return "".join(f"<li>{CHECK}<span>{t}</span></li>" for t in items)

FAQ = [
 ("A Vanessa vende raquetes?","Não. A Vanessa oferece uma consultoria técnica e independente para ajudar você a escolher uma raquete mais adequada antes de comprar em uma loja."),
 ("A consultoria é gratuita?","Não. Trata-se de um atendimento profissional, individual e pago. O investimento e os horários disponíveis são informados no WhatsApp."),
 ("Como funciona a consultoria?","O atendimento acontece por videochamada e dura entre 30 e 45 minutos. Durante a conversa, a Vanessa analisa seu nível, estilo de jogo, objetivos, dificuldades e preferências."),
 ("Preciso já ter algum modelo em mente?","Não. A consultoria é indicada tanto para quem já está comparando modelos quanto para quem ainda não sabe por onde começar."),
 ("A consultoria serve para iniciantes?","Sim. Ela pode ajudar quem está escolhendo a primeira raquete e também jogadores que querem trocar de modelo."),
 ("Receberei indicação de marcas e modelos?","Após analisar o seu perfil, a Vanessa poderá orientar características e modelos compatíveis com suas necessidades e faixa de investimento."),
 ("A consultoria substitui avaliação médica?","Não. A consultoria considera os desconfortos relatados para orientar a escolha da raquete, mas não substitui avaliação médica ou fisioterapêutica."),
 ("Como conheço o investimento e os horários?","Faça o teste da raquete (leva 1 minuto) e continue pelo WhatsApp: lá a Vanessa informa o investimento e os horários disponíveis."),
]

def home_seo():
    home = f"{SITE_URL}/"
    person = {"@id": f"{home}#vanessa"}
    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Person",
                **person,
                "name": "Vanessa Kreitchmann",
                "url": home,
                "sameAs": ["https://www.instagram.com/vankreitchmann/"],
            },
            {
                "@type": "Service",
                "@id": f"{home}#consultoria",
                "name": "Consultoria de raquetes de Beach Tennis",
                "url": home,
                "provider": person,
                "serviceType": "Consultoria personalizada de raquetes",
            },
            {
                "@type": "FAQPage",
                "@id": f"{home}#faq",
                "url": home,
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": question,
                        "acceptedAnswer": {"@type": "Answer", "text": answer},
                    }
                    for question, answer in FAQ
                ],
            },
        ],
    }
    serialized = json.dumps(schema, ensure_ascii=False, indent=2).replace("<", r"\u003c")
    return (f'<link rel="canonical" href="{home}">\n'
            f'<script type="application/ld+json">\n{serialized}\n</script>')


HOME_BODY = f"""
<header class="top"><div class="wrap">
  <a class="brand" href="/" style="text-decoration:none">Vanessa Kreitchmann<small>Consultoria personalizada de raquetes</small></a>
  <div style="display:flex;align-items:center;gap:14px">
    <a href="/blog/" style="font-size:14px;font-weight:600;color:#ffffffcc;text-decoration:none">Guias</a>
    <a class="btn" href="/quiz/" data-cta="header">Teste da raquete</a>
  </div>
</div></header>

<section class="hero"><div class="wrap grid">
  <div>
    <span class="pill">Especialista em raquetes de Beach Tennis</span>
    <h1>Escolha a raquete certa. <em>Jogue com mais conforto.</em> Evolua de verdade.</h1>
    <p class="lead"><b>Consultoria individual</b> por <b>videochamada com duração entre 30 e 45 minutos</b> para ajudar você a escolher uma raquete adequada ao seu nível, estilo de jogo e objetivos — antes de investir no modelo errado. A Vanessa não vende raquetes: a recomendação é técnica, personalizada e independente.</p>
    <div class="cta"><a class="btn" href="/quiz/" data-cta="hero">Descobrir minha raquete ideal {ARROW}</a></div>
    <p class="note">Leva menos de 1 minuto • Investimento e horários pelo WhatsApp</p>
    <div class="stats"><div><b>80.000+</b><span>Consultorias realizadas</span></div><div><b>12+</b><span>Anos de experiência</span></div><div><b>50+</b><span>Marcas atendidas</span></div></div>
  </div>
  <div class="video" id="video"><img src="/img/vanessa-hero-2.jpg" alt="Vanessa Kreitchmann com raquetes de beach tennis" loading="eager"><button aria-label="Assistir vídeo"><svg width="30" height="30" viewBox="0 0 24 24" fill="#121212"><path d="M8 5v14l11-7z"/></svg></button></div>
  <div class="cta-mob"><a class="btn" href="/quiz/" data-cta="hero_video">Descobrir minha raquete ideal {ARROW}</a></div>
</div></section>

<section class="s alt"><div class="wrap two">
  <div>
    <h2>Você sente que poderia estar jogando melhor, mas algo parece <em>travar?</em></h2>
    <ul class="lst">{li(['Está treinando, mas sente que não evolui','Precisa forçar os golpes para a bola passar','Sente desconforto no braço, ombro ou cotovelo','Está em dúvida entre vários modelos e marcas','Já comprou uma raquete e não se adaptou'])}</ul>
    <p class="body" style="margin-top:20px">Você não está sozinho! A maioria dos jogadores passa por isso, e o problema pode estar na <b style="color:var(--gold)">raquete errada</b>.</p>
  </div>
  <div class="photo"><img src="/img/vanessa-photo-5.jpg" alt="Vanessa analisando raquete" loading="lazy"></div>
</div></section>

<section class="s"><div class="wrap">
  <p class="eyebrow">Para quem é</p>
  <h2>Para quem é a consultoria?</h2>
  <ul class="lst" style="grid-template-columns:repeat(auto-fit,minmax(300px,1fr))">{li(['Vai comprar sua primeira raquete','Quer trocar de modelo, mas está em dúvida','Já comprou uma raquete e não se adaptou','Está comparando marcas e modelos','Busca mais conforto, controle ou potência','Quer evitar investir em uma escolha inadequada'])}</ul>
  <div class="box">Esta consultoria <b>não é uma loja.</b> A Vanessa não vende equipamentos e não indica modelos gratuitamente pelo WhatsApp. A recomendação é realizada após uma análise individual durante a consultoria.</div>
</div></section>

<section class="s alt"><div class="wrap">
  <p class="eyebrow">Como funciona</p>
  <h2>Passo a passo</h2>
  <div class="steps">
    <div><i>1</i><h3>Análise individual</h3><p>Videochamada com duração entre 30 e 45 minutos para entender seu nível, experiência, estilo de jogo, dificuldades, objetivos e possíveis desconfortos.</p></div>
    <div><i>2</i><h3>Orientação técnica</h3><p>Análise de peso, balance, formato, materiais e demais características que fazem sentido para o seu perfil.</p></div>
    <div><i>3</i><h3>Decisão mais segura</h3><p>Orientação sobre modelos compatíveis com sua necessidade, preferências e faixa de investimento antes de concluir a compra.</p></div>
  </div>
</div></section>

<section class="s"><div class="wrap two">
  <div class="photo"><img src="/img/vanessa-authority-1.jpg" alt="Vanessa Kreitchmann" loading="lazy"></div>
  <div>
    <p class="eyebrow">Por que fazer a consultoria</p>
    <p class="body">Na minha consultoria personalizada, analiso o seu perfil de jogo, suas características físicas e seus objetivos para indicar a raquete ideal para você.</p>
    <p class="body">Esse cuidado é fundamental, porque o uso de uma raquete inadequada pode gerar uma série de problemas, especialmente desconfortos como a epicondilite (conhecida como "cotovelo de tenista"), que atendo com frequência. Muitos desses casos surgem por indicações baseadas apenas em tendências de mercado ou em informações genéricas, sem considerar as reais necessidades do atleta.</p>
    <p class="body">Meu trabalho é justamente evitar que isso aconteça: com uma orientação técnica e personalizada, você ganha rendimento, precisão e conforto, preservando a sua saúde a longo prazo.</p>
    <p class="quote">A raquete certa transforma seu jogo e protege seu futuro nas quadras.</p>
  </div>
</div></section>

<section class="s alt"><div class="wrap">
  <p class="eyebrow">Quem vai te ajudar</p>
  <h2>A maior <em>especialista</em> em raquetes do Brasil</h2>
  <div class="two" style="align-items:start">
    <div>
      <p class="body">Vanessa Kreitchmann é referência em raquetes de Beach Tennis no Brasil e atua diretamente no desenvolvimento de projetos para marcas, sendo peça-chave na criação e evolução de novos modelos.</p>
      <p class="body">Está conectada com as principais indústrias do setor, acompanha de perto o processo de fabricação e investe no desenvolvimento de novos materiais, sempre buscando inovação e performance para os atletas.</p>
      <div class="stats" style="margin-top:22px"><div><b>+80 mil</b><span>Consultorias realizadas</span></div><div><b>+50</b><span>Marcas lançadas no mercado</span></div><div><b>+12</b><span>Países atendidos</span></div></div>
    </div>
    <div class="gallery"><img src="/img/vanessa-photo-2.jpg" alt="" loading="lazy"><img src="/img/vanessa-photo-3.jpg" alt="" loading="lazy"><img src="/img/vanessa-authority-2.jpg" alt="" loading="lazy"></div>
  </div>
</div></section>

<section class="s"><div class="wrap">
  <h2>Com a consultoria você ganha:</h2>
  <div class="ben">{''.join(f'<div>{CHECK}<span>{t}</span></div>' for t in ['Segurança na escolha da raquete','Prevenção de dores e desconfortos','Evolução técnica com mais conforto','Análise personalizada do seu jogo','Critérios técnicos claros e aplicados','Mais confiança antes de comprar'])}</div>
</div></section>

<section class="s alt"><div class="wrap" style="max-width:820px">
  <p class="eyebrow">Perguntas frequentes</p>
  <h2>Ainda tem dúvidas?</h2>
  {''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in FAQ)}
</div></section>

<section class="s final"><div class="wrap">
  <h2>Você pode continuar tentando acertar sozinho…</h2>
  <p class="body">Ou garantir agora a orientação de quem mais entende do assunto no Brasil.</p>
  <div class="strip">{''.join(f'<img src="/img/vanessa-social-{i}.jpg" alt="" loading="lazy">' for i in range(1,6))}</div>
  <a class="btn" href="/quiz/" data-cta="final">Descobrir minha raquete ideal {ARROW}</a>
  <p class="note" style="color:#ffffff73;font-size:13px;margin-top:14px">Consultoria individual e paga por videochamada • Investimento informado no WhatsApp • Atendimento com horários limitados por semana</p>
</div></section>

<footer><div class="wrap">© Vanessa Kreitchmann · Consultoria de raquetes de Beach Tennis · <a href="/blog/">Guias de raquetes</a> · <a href="https://www.instagram.com/vankreitchmann/" target="_blank" rel="noopener">@vankreitchmann</a> · <a href="/privacidade/">Política de privacidade</a></div></footer>


<script>
// Leva as UTMs da página para o teste da raquete
(function(){{var q=location.search;if(!q)return;document.querySelectorAll('a[href^="/quiz"]').forEach(function(a){{a.href=a.getAttribute('href')+q}})}})();
// Vídeo: a foto fica na tela até o vídeo realmente tocar (sem tela preta); começa mudo e o botão liga o som
(function(){{var v=document.getElementById('video'),ID='yCP5Tn0pbfE',poster=v.querySelector('img'),play=v.querySelector('button');
function monta(mudo){{var antigo=v.querySelector('iframe');if(antigo)antigo.remove();var b=v.querySelector('.som');if(b)b.remove();
var f=document.createElement('iframe');f.title='Vídeo da Vanessa';f.allow='autoplay; encrypted-media; picture-in-picture';f.allowFullscreen=true;f.style.opacity='0';f.style.transition='opacity .3s';
f.src='https://www.youtube-nocookie.com/embed/'+ID+'?autoplay=1&mute='+(mudo?1:0)+'&loop=1&playlist='+ID+'&playsinline=1&controls='+(mudo?0:1)+'&rel=0&modestbranding=1&enablejsapi=1';
v.appendChild(f);var tocando=false;
function ouvir(e){{if(e.source!==f.contentWindow)return;var d=e.data;try{{if(typeof d==='string')d=JSON.parse(d)}}catch(x){{return}}
var st=d&&(d.event==='onStateChange'?d.info:d.info&&d.info.playerState);if(st===1&&!tocando){{tocando=true;f.style.opacity='1';if(play)play.style.display='none';if(poster)setTimeout(function(){{poster.style.visibility='hidden'}},350);
if(mudo){{var s=document.createElement('button');s.className='som';s.type='button';s.textContent='🔊 Ligar o som';s.onclick=function(){{monta(false);if(window.gtag)gtag('event','video_som')}};v.appendChild(s)}}}}}}
window.addEventListener('message',ouvir);
f.onload=function(){{var n=0,t=setInterval(function(){{if(tocando||++n>30){{clearInterval(t);return}}try{{f.contentWindow.postMessage(JSON.stringify({{event:'listening',id:1,channel:'widget'}}),'*')}}catch(x){{}}}},300)}};
if(!mudo){{f.style.opacity='1';if(play)play.style.display='none'}}}}
if(play)play.onclick=function(){{monta(false)}};
function inicia(){{monta(true)}}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',inicia);else inicia()}})();
</script>
"""

# ---------------------------------------------------------------- GRUPO (idêntico ao Lovable)
GRUPO_CSS = """
body{min-height:100svh;display:flex;align-items:center;justify-content:center;padding:20px}
.box{width:100%;max-width:380px;text-align:center}
.k{color:var(--gold);font-size:12px;font-weight:600;letter-spacing:.2em;text-transform:uppercase;margin-bottom:16px}
h1{font-size:24px;margin-bottom:12px}
p{color:#ffffff99;font-size:14px;margin-bottom:24px}
.btn{width:100%;text-transform:uppercase;letter-spacing:.06em;font-size:14px}
small{display:block;margin-top:16px;color:#ffffff4d;font-size:12px}
"""
GRUPO_BODY = f"""
<main class="box">
  <p class="k">Vanessa Kreitchmann</p>
  <h1>Entrando no grupo do WhatsApp…</h1>
  <p>Se a janela não abrir automaticamente, toque no botão abaixo.</p>
  <a class="btn" href="{GROUP_URL}">Entrar no grupo</a>
  <small id="w">Redirecionando…</small>
</main>
<script>
// Mesmo comportamento da página antiga: Lead no pixel de Grupos e redirecionamento após 0,8 s
try{{fbq('track','Lead')}}catch(e){{}}
setTimeout(function(){{location.replace({GROUP_URL!r})}},800);
setTimeout(function(){{var w=document.getElementById('w');if(w)w.remove()}},1200);
</script>
"""

# ---------------------------------------------------------------- PAGAMENTO CONFIRMADO
PAG_MSG = "Olá, Vanessa! Meu pagamento da Consultoria Personalizada de Raquetes foi confirmado. Gostaria de escolher o dia e horário da minha videochamada."
PAG_BODY = f"""
<main class="box">
  <p class="k">Vanessa Kreitchmann</p>
  <h1>Pagamento confirmado! 🎾</h1>
  <p>Obrigada pela confiança. Agora é só me chamar no WhatsApp para escolher o dia e o horário da sua videochamada.</p>
  <a class="btn" style="background:var(--wa);color:#fff" href="https://wa.me/{WA}?text={PAG_MSG.replace(' ','%20').replace('!','%21').replace(',','%2C')}" target="_blank" rel="noopener">{WA_SVG.replace('aria-hidden','width="22" height="22" aria-hidden')} Agendar no WhatsApp</a>
</main>
"""


# ---------------------------------------------------------------- POLÍTICA DE PRIVACIDADE
PRIV_CSS = """
.pv{max-width:760px;margin:0 auto;padding:48px 22px 80px;line-height:1.65}
.pv h1{font-size:26px;margin-bottom:8px}.pv h2{font-size:17px;margin:28px 0 8px;color:var(--gold)}
.pv p,.pv li{color:#ffffffcc;font-size:15px}.pv ul{padding-left:20px}.pv small{color:#ffffff66}
.pv a{color:var(--gold)}
"""
PRIV_BODY = f"""
<main class="pv">
<h1>Política de Privacidade</h1>
<small>Atualizada em 29/11/2026</small>
<h2>Quem somos</h2>
<p>Este site é da Vanessa Kreitchmann (VANESSA KREITCHMANN HOLLAND), que oferece consultoria personalizada para escolha de raquetes de beach tennis. Contato: <a href="https://wa.me/{WA}" target="_blank" rel="noopener">WhatsApp</a> ou Instagram <a href="https://www.instagram.com/vankreitchmann/" target="_blank" rel="noopener">@vankreitchmann</a>.</p>
<h2>Quais dados coletamos</h2>
<ul>
<li>As respostas que você dá no teste e na pré-avaliação (categoria, estilo de jogo, frequência, desconfortos, nome e WhatsApp).</li>
<li>Dados de navegação: páginas visitadas, origem da visita (por exemplo, anúncio do Google, YouTube, Instagram) e identificadores de cookies.</li>
</ul>
<h2>Para que usamos</h2>
<ul>
<li>Falar com você pelo WhatsApp e oferecer a consultoria.</li>
<li>Medir e melhorar os anúncios. Para isso usamos ferramentas do Google (Google Ads, Google Analytics, Gerenciador de Tags) e da Meta (pixel do Facebook/Instagram) e do TikTok. Quando você informa o WhatsApp, ele pode ser enviado a essas plataformas de forma criptografada (hash), apenas para medir resultados.</li>
</ul>
<h2>Com quem compartilhamos</h2>
<p>Não vendemos seus dados. Eles só são compartilhados com as plataformas citadas acima e com prestadores que ajudam a operar o site e os anúncios, dentro das finalidades desta política.</p>
<h2>Seus direitos (LGPD)</h2>
<p>Você pode pedir a qualquer momento acesso, correção ou exclusão dos seus dados, ou revogar o consentimento, pelo WhatsApp acima. Você também pode bloquear cookies no seu navegador e ajustar a personalização de anúncios nas configurações do Google e da Meta.</p>
<h2>Por quanto tempo guardamos</h2>
<p>Pelo tempo necessário para o atendimento e para cumprir obrigações legais. Depois, os dados são excluídos ou anonimizados.</p>
<p><a href="/">Voltar ao site</a></p>
</main>
"""

# ---------------------------------------------------------------- 404 → home (mantém UTMs)
NF_BODY = """
<main class="box"><p class="k">Vanessa Kreitchmann</p><h1>Redirecionando…</h1><p><a href="/">Ir para a página inicial</a></p></main>
<script>location.replace('/'+location.search+location.hash)</script>
"""

# ---------- /links: página da bio do Instagram (substitui o Taplink, 06/12/2026) ----------
WA_BIO = "5551989418635"
LINKS_CSS = """
.lk{max-width:480px;margin:0 auto;padding:36px 20px 48px;text-align:center}
.lk .av{width:108px;height:108px;border-radius:50%;object-fit:cover;margin:0 auto 14px;border:3px solid var(--gold)}
.lk h1{font-size:22px;margin-bottom:4px}
.lk .sub{color:#cfcfcf;font-size:14px;margin-bottom:6px}
.lk .prova{color:var(--gold);font-weight:600;font-size:13px;margin-bottom:24px}
.lk a.b{display:flex;flex-direction:column;align-items:center;justify-content:center;gap:2px;width:100%;padding:16px 18px;margin:0 0 12px;border-radius:14px;text-decoration:none;font-family:Montserrat,sans-serif;font-weight:700;font-size:15px;background:var(--card);border:1px solid #333;color:#fff;transition:transform .15s}
.lk a.b:active{transform:scale(.98)}
.lk a.b.pri{background:var(--gold);color:var(--dark);border:0}
.lk a.b.wa{background:var(--wa);color:#fff;border:0}
.lk .mini{display:block;font-family:Inter,sans-serif;font-weight:500;font-size:12px;opacity:.8;margin-top:2px}
.lk .soc{display:flex;justify-content:center;gap:18px;margin-top:22px}
.lk .soc a{width:46px;height:46px;border-radius:50%;background:var(--card);display:grid;place-items:center;border:1px solid #333;color:#fff;text-decoration:none;transition:color .2s,border-color .2s}.lk .soc a:hover{color:var(--gold);border-color:var(--gold)}
.lk .rod{margin-top:26px;font-size:11px;color:#777}
"""
LINKS_BODY = """
<main class="lk">
  <img class="av" src="/img/vanessa-perfil.jpg" alt="Vanessa Kreitchmann" width="108" height="108">
  <h1>Vanessa Kreitchmann</h1>
  <p class="sub">Especialista em raquetes de beach tennis</p>
  <p class="prova">+90 mil consultorias realizadas</p>
  <a class="b pri" href="/quiz/?utm_source=instagram&utm_medium=bio" data-ev="quiz">Descubra a tua raquete ideal<span class="mini">teste de 1 minuto</span></a>
  <a class="b" href="/raquete/?utm_source=instagram&utm_medium=bio" data-ev="raquete">Por qual raquete começar<span class="mini">5 perguntas e os meus reviews</span></a>
  <a class="b wa" id="lk-wa" href="https://api.whatsapp.com/send?phone=""" + WA_BIO + """&text=Ol%C3%A1%2C%20Vanessa!%20Vim%20pelo%20teu%20Instagram%20(bio)%20e%20quero%20saber%20da%20consultoria" data-ev="whatsapp">Agendar minha consultoria no WhatsApp</a>
  <a class="b" href="/?utm_source=instagram&utm_medium=bio" data-ev="site">Como funciona a consultoria</a>
  <a class="b" href="/blog/?utm_source=instagram&utm_medium=bio" data-ev="blog">Guias sobre raquetes<span class="mini">peso, balance, carbono e dor no cotovelo</span></a>
  <a class="b" href="https://www.mercadolivre.com.br/social/vanessakreitchmann" target="_blank" rel="noopener" data-ev="loja">VK Store<span class="mini">produtos aprovados por mim</span></a>
  <div class="soc">
    <a href="https://instagram.com/vankreitchmann/" target="_blank" rel="noopener" aria-label="Instagram"><svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor" aria-hidden="true"><path d="M12 2.2c3.2 0 3.6 0 4.8.1 1.2.1 1.8.2 2.2.4.6.2 1 .5 1.4.9.4.4.7.8.9 1.4.2.4.4 1.1.4 2.2.1 1.3.1 1.6.1 4.8s0 3.6-.1 4.8c-.1 1.2-.2 1.8-.4 2.2-.2.6-.5 1-.9 1.4-.4.4-.8.7-1.4.9-.4.2-1.1.4-2.2.4-1.3.1-1.6.1-4.8.1s-3.6 0-4.8-.1c-1.2-.1-1.8-.2-2.2-.4-.6-.2-1-.5-1.4-.9-.4-.4-.7-.8-.9-1.4-.2-.4-.4-1.1-.4-2.2C2.2 15.6 2.2 15.2 2.2 12s0-3.6.1-4.8c.1-1.2.2-1.8.4-2.2.2-.6.5-1 .9-1.4.4-.4.8-.7 1.4-.9.4-.2 1.1-.4 2.2-.4C8.4 2.2 8.8 2.2 12 2.2zm0 1.8c-3.1 0-3.5 0-4.7.1-1.1.1-1.7.2-2.1.4-.5.2-.9.4-1.3.8-.4.4-.6.8-.8 1.3-.2.4-.3 1-.4 2.1-.1 1.2-.1 1.6-.1 4.7s0 3.5.1 4.7c.1 1.1.2 1.7.4 2.1.2.5.4.9.8 1.3.4.4.8.6 1.3.8.4.2 1 .3 2.1.4 1.2.1 1.6.1 4.7.1s3.5 0 4.7-.1c1.1-.1 1.7-.2 2.1-.4.5-.2.9-.4 1.3-.8.4-.4.6-.8.8-1.3.2-.4.3-1 .4-2.1.1-1.2.1-1.6.1-4.7s0-3.5-.1-4.7c-.1-1.1-.2-1.7-.4-2.1-.2-.5-.4-.9-.8-1.3-.4-.4-.8-.6-1.3-.8-.4-.2-1-.3-2.1-.4C15.5 4 15.1 4 12 4zm0 3.1a4.9 4.9 0 1 1 0 9.8 4.9 4.9 0 0 1 0-9.8zm0 8.1a3.2 3.2 0 1 0 0-6.4 3.2 3.2 0 0 0 0 6.4zm6.2-8.3a1.15 1.15 0 1 1-2.3 0 1.15 1.15 0 0 1 2.3 0z"/></svg></a>
    <a href="https://www.youtube.com/@vankreitchmann5555" target="_blank" rel="noopener" aria-label="YouTube"><svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true"><path d="M23.5 6.2a3 3 0 0 0-2.1-2.1C19.5 3.6 12 3.6 12 3.6s-7.5 0-9.4.5A3 3 0 0 0 .5 6.2 31 31 0 0 0 0 12a31 31 0 0 0 .5 5.8 3 3 0 0 0 2.1 2.1c1.9.5 9.4.5 9.4.5s7.5 0 9.4-.5a3 3 0 0 0 2.1-2.1A31 31 0 0 0 24 12a31 31 0 0 0-.5-5.8zM9.6 15.6V8.4l6.3 3.6-6.3 3.6z"/></svg></a>
    <a href="https://www.facebook.com/vanessakreitchmann" target="_blank" rel="noopener" aria-label="Facebook"><svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor" aria-hidden="true"><path d="M24 12.07C24 5.4 18.63 0 12 0S0 5.4 0 12.07C0 18.1 4.39 23.1 10.13 24v-8.44H7.08v-3.49h3.05V9.41c0-3.02 1.79-4.69 4.53-4.69 1.31 0 2.68.24 2.68.24v2.97h-1.51c-1.49 0-1.96.93-1.96 1.89v2.25h3.33l-.53 3.49h-2.8V24C19.61 23.1 24 18.1 24 12.07z"/></svg></a>
  </div>
  <p class="rod">vanessakreitchmann.com.br</p>
</main>
<script>
(function(){
  // Quem chega pela bio vem do Instagram: guarda a origem (para o WhatsApp e o teste) se não houver outra.
  try{ if(!localStorage.getItem('vk_origem')) localStorage.setItem('vk_origem', JSON.stringify({nome:'Instagram',google:false,t:Date.now()})); }catch(e){}
  document.querySelectorAll('a[data-ev]').forEach(function(a){
    a.addEventListener('click', function(){
      var ev=a.getAttribute('data-ev');
      try{ if(ev==='whatsapp') fbq('track','Contact'); }catch(e){}
      try{ gtag('event','clique_bio',{destino:ev}); }catch(e){}
    });
  });
})();
</script>
"""

LINKS_HEAD = """<link rel="canonical" href="https://vanessakreitchmann.com.br/links/">
<meta property="og:url" content="https://vanessakreitchmann.com.br/links/"><meta property="og:site_name" content="Vanessa Kreitchmann"><meta property="og:locale" content="pt_BR">
<script type="application/ld+json">{"@context":"https://schema.org","@type":"ProfilePage","url":"https://vanessakreitchmann.com.br/links/","mainEntity":{"@type":"Person","name":"Vanessa Kreitchmann","jobTitle":"Especialista em raquetes de beach tennis","description":"Consultoria personalizada para escolher a raquete ideal de beach tennis. Mais de 90 mil consultorias realizadas.","image":"https://vanessakreitchmann.com.br/img/vanessa-perfil.jpg","url":"https://vanessakreitchmann.com.br/","sameAs":["https://instagram.com/vankreitchmann/","https://www.youtube.com/@vankreitchmann5555","https://www.facebook.com/vanessakreitchmann","https://www.mercadolivre.com.br/social/vanessakreitchmann"]}}</script>"""

# ---------------------------------------------------------------- BLOG (SEO + GEO)
BLOG_CSS = """
header.top{position:sticky;top:0;z-index:30;background:#121212e6;backdrop-filter:blur(8px);border-bottom:1px solid #ffffff12}
header.top .wrap{display:flex;align-items:center;justify-content:space-between;height:64px;gap:12px}
.brand{font-family:Montserrat,sans-serif;font-weight:700;font-size:14px;letter-spacing:.06em;text-transform:uppercase;line-height:1.2;text-decoration:none}
.brand small{display:block;font-weight:500;letter-spacing:0;text-transform:none;opacity:.6;font-family:Inter,sans-serif}
header .btn{padding:10px 16px;font-size:14px;white-space:nowrap}
.bnav{display:flex;align-items:center;gap:14px}
.bnav a.lk-nav{font-size:14px;font-weight:600;color:#ffffffcc;text-decoration:none}
.bnav a.lk-nav:hover{color:var(--gold)}
.bhero{padding:48px 0 28px}
.eyebrow{color:var(--gold);font-size:12px;font-weight:600;letter-spacing:.16em;text-transform:uppercase;margin-bottom:10px}
.bhero h1{font-size:clamp(28px,5vw,44px);font-weight:800;margin-bottom:14px}
.bhero p{color:#ffffffc4;font-size:17px;max-width:720px}
.bgrid{display:grid;grid-template-columns:repeat(2,1fr);gap:18px;padding:12px 0 48px}
.bcard{display:flex;flex-direction:column;gap:10px;background:var(--card);border:1px solid #ffffff14;border-radius:16px;padding:24px;text-decoration:none;transition:border-color .2s,transform .15s}
.bcard:hover{border-color:#e8d94a66;transform:translateY(-2px)}
.bmeta{display:flex;gap:10px;align-items:center;font-size:12px;color:#ffffff99}
.btag{color:var(--gold);font-weight:700;text-transform:uppercase;letter-spacing:.08em}
.bcard h2{font-size:20px;font-weight:700;color:#fff;line-height:1.25}
.bcard p{font-size:14.5px;color:#ffffffb8;flex:1}
.bcard .more{color:var(--gold);font-weight:700;font-size:14px;display:inline-flex;align-items:center;gap:6px;margin-top:4px}
.art{max-width:780px;margin:0 auto;padding:32px 20px 64px}
.crumb{font-size:13px;color:#ffffff88;margin-bottom:18px}
.crumb a{color:#ffffffb8;text-decoration:none}
.crumb a:hover{color:var(--gold)}
.art h1{font-size:clamp(26px,4.5vw,40px);font-weight:800;margin:10px 0 14px}
.art .sub{font-size:17px;color:#ffffffc4;margin-bottom:22px}
.byline{display:flex;align-items:center;gap:12px;padding:14px 0;border-top:1px solid #ffffff12;border-bottom:1px solid #ffffff12;margin-bottom:26px;font-size:13.5px;color:#ffffffaa}
.byline img{width:42px;height:42px;border-radius:50%;object-fit:cover;object-position:center 20%}
.byline b{color:#fff;display:block;font-size:14.5px}
.tldr{background:#1b1a12;border:1px solid #e8d94a55;border-left:4px solid var(--gold);border-radius:14px;padding:20px 22px;margin:0 0 26px}
.tldr b.lbl{display:block;color:var(--gold);font-size:12px;text-transform:uppercase;letter-spacing:.12em;margin-bottom:8px;font-family:Montserrat,sans-serif}
.tldr p{color:#f5f5f5;font-size:15.5px;line-height:1.6}
.med{background:#1c1c1c;border:1px solid #ffffff1f;border-radius:12px;padding:14px 16px;font-size:13px;color:#ffffffb0;margin-bottom:24px}
.art h2{font-size:clamp(21px,3vw,27px);font-weight:800;margin:34px 0 12px;color:#fff}
.art p.p{font-size:16px;color:#ffffffcf;margin-bottom:14px;line-height:1.7}
.art p.p b{color:#fff}
.twrap{overflow-x:auto;margin:22px 0 28px;border-radius:14px;border:1px solid #ffffff18}
table.bt{width:100%;border-collapse:collapse;background:var(--card);font-size:14.5px;min-width:520px}
table.bt th{text-align:left;padding:13px 15px;background:#222;color:var(--gold);font-family:Montserrat,sans-serif;font-size:13px;font-weight:700;border-bottom:1px solid #ffffff18}
table.bt td{padding:12px 15px;border-bottom:1px solid #ffffff10;color:#ffffffd6;vertical-align:top}
table.bt tr:last-child td{border-bottom:0}
.cta-box{background:linear-gradient(135deg,#1d1c14,#181818);border:1px solid #e8d94a55;border-radius:18px;padding:26px 24px;margin:34px 0;text-align:left}
.cta-box h3{font-size:21px;font-weight:800;margin-bottom:8px}
.cta-box p{color:#ffffffc4;font-size:15px;margin-bottom:18px}
.cta-box .btn{font-size:15px;padding:14px 22px}
details{background:var(--card);border:1px solid #ffffff14;border-radius:14px;padding:16px 18px;margin-top:10px}
summary{cursor:pointer;font-weight:600;font-size:15.5px;list-style:none;display:flex;justify-content:space-between;gap:12px}
summary::after{content:"+";color:var(--gold);font-size:21px;line-height:1}
details[open] summary::after{content:"–"}
details p{color:#ffffffb8;margin-top:10px;font-size:14.5px;line-height:1.6}
.rel{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:16px}
.rel a{background:var(--card);border:1px solid #ffffff14;border-radius:14px;padding:16px;text-decoration:none;display:flex;flex-direction:column;gap:6px}
.rel a:hover{border-color:#e8d94a66}
.rel b{font-family:Montserrat,sans-serif;font-size:14.5px;color:#fff;line-height:1.3}
.rel span{font-size:12px;color:var(--gold);font-weight:600}
footer{padding:30px 0 60px;color:#ffffff66;font-size:13px;text-align:center;border-top:1px solid #ffffff10}
@media(max-width:760px){.bgrid,.rel{grid-template-columns:1fr}.bnav a.lk-nav{display:none}.art{padding:24px 16px 56px}.cta-box .btn{width:100%}}
"""

BLOG_HEADER = f"""
<header class="top"><div class="wrap">
  <a class="brand" href="/">Vanessa Kreitchmann<small>Consultoria personalizada de raquetes</small></a>
  <div class="bnav">
    <a class="lk-nav" href="/blog/">Guias</a>
    <a class="lk-nav" href="/">Consultoria</a>
    <a class="btn" href="/quiz/?utm_source=blog&utm_medium=seo&utm_campaign=header">Teste da raquete</a>
  </div>
</div></header>"""

BLOG_FOOTER = '<footer><div class="wrap">© Vanessa Kreitchmann · Consultoria técnica e independente de raquetes de Beach Tennis · <a href="/">Início</a> · <a href="/blog/">Guias</a> · <a href="/privacidade/">Privacidade</a></div></footer>'

def render_blog_index():
    cards = "".join(
        f'<a class="bcard" href="/blog/{p["slug"]}/">'
        f'<div class="bmeta"><span class="btag">{p["tag"]}</span><span>·</span><span>{p["tempo"]}</span></div>'
        f'<h2>{p["title"]}</h2><p>{p["desc"]}</p>'
        f'<span class="more">Ler guia completo {ARROW}</span></a>'
        for p in POSTS
    )
    body = f"""{BLOG_HEADER}
<main class="wrap">
  <section class="bhero">
    <p class="eyebrow">Guias técnicos de Beach Tennis</p>
    <h1>Tudo o que você precisa saber antes de escolher sua raquete</h1>
    <p>Conteúdo técnico e independente feito a partir de mais de 80 mil consultorias realizadas. Sem vínculo com venda de marcas — foco total no que funciona para o seu jogo e protege o seu braço.</p>
  </section>
  <section class="bgrid">{cards}</section>
  <section class="cta-box" style="margin-bottom:56px">
    <h3>Quer descobrir o perfil de raquete ideal para o seu jogo em 1 minuto?</h3>
    <p>Responda 5 perguntas rápidas sobre sua categoria, frequência semanal e conforto em quadra.</p>
    <a class="btn" href="/quiz/?utm_source=blog&utm_medium=seo&utm_campaign=blog_index">Fazer teste da raquete agora {ARROW}</a>
  </section>
</main>
{BLOG_FOOTER}"""
    schema = {
        "@context": "https://schema.org",
        "@type": "Blog",
        "name": "Guias de Raquetes de Beach Tennis | Vanessa Kreitchmann",
        "url": f"{SITE_URL}/blog/",
        "description": "Guias técnicos e independentes sobre escolha de raquete de Beach Tennis, peso, balance, carbono 3K/12K/18K e conforto para o braço.",
        "author": {"@type": "Person", "name": "Vanessa Kreitchmann", "url": f"{SITE_URL}/"},
        "blogPost": [
            {"@type": "BlogPosting", "headline": p["title"], "url": f"{SITE_URL}/blog/{p['slug']}/", "datePublished": DATE_PUB}
            for p in POSTS
        ],
    }
    head = (f'<link rel="canonical" href="{SITE_URL}/blog/">\n'
            f'<meta property="og:url" content="{SITE_URL}/blog/">\n'
            f'<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False).replace("<", r"\\u003c")}</script>')
    return page("Guias de Raquetes de Beach Tennis | Vanessa Kreitchmann",
                "Guias técnicos e independentes para escolher raquete de Beach Tennis: categoria, peso, balance, carbono 3K/12K/18K e prevenção de dor no cotovelo.",
                body, BLOG_CSS, extra_head=head, saida=True)

def render_blog_post(p, by_slug):
    quiz_url = f'/quiz/?utm_source=blog&utm_medium=seo&utm_campaign={p["slug"]}'
    t = p["tabela"]
    thead = "".join(f"<th>{c}</th>" for c in t["cols"])
    tbody = "".join("<tr>" + "".join(f"<td>{cell}</td>" for cell in row) + "</tr>" for row in t["rows"])
    med = f'<div class="med">{p["aviso_medico"]}</div>' if p.get("aviso_medico") else ""
    secs_html = []
    for idx, (h2, paras) in enumerate(p["secoes"]):
        secs_html.append(f"<h2>{h2}</h2>" + "".join(f'<p class="p">{para}</p>' for para in paras))
        if idx == 0:
            secs_html.append(
                f'<div class="cta-box"><h3>Quer saber qual configuração combina com o seu jogo?</h3>'
                f'<p>Faça o teste gratuito de 1 minuto da Vanessa Kreitchmann — sem venda de marca, 100% focado no seu perfil.</p>'
                f'<a class="btn" href="{quiz_url}">Descobrir minha raquete ideal {ARROW}</a></div>'
            )
    faq_html = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in p["faq"])
    rel_html = "".join(
        f'<a href="/blog/{slug}/"><span>{by_slug[slug]["tag"]}</span><b>{by_slug[slug]["title"]}</b></a>'
        for slug in p["relacionados"] if slug in by_slug
    )
    body = f"""{BLOG_HEADER}
<article class="art">
  <nav class="crumb" aria-label="Breadcrumb"><a href="/">Início</a> › <a href="/blog/">Guias</a> › <span>{p["tag"]}</span></nav>
  <div class="bmeta"><span class="btag">{p["tag"]}</span><span>·</span><span>{p["tempo"]}</span><span>·</span><span>Atualizado em 18/12/2026</span></div>
  <h1>{p["title"]}</h1>
  <p class="sub">{p["desc"]}</p>
  <div class="byline">
    <img src="/img/vanessa-perfil.jpg" alt="Vanessa Kreitchmann" width="42" height="42">
    <div><b>Vanessa Kreitchmann</b>Especialista e desenvolvedora de raquetes de Beach Tennis · +80 mil consultorias</div>
  </div>
  <div class="tldr"><b class="lbl">Resumo rápido</b><p>{p["resumo"]}</p></div>
  {med}
  <div class="twrap"><table class="bt"><thead><tr>{thead}</tr></thead><tbody>{tbody}</tbody></table></div>
  {"".join(secs_html)}
  <h2>Perguntas frequentes</h2>
  {faq_html}
  <div class="cta-box">
    <h3>Não compre sua próxima raquete no escuro</h3>
    <p>A Vanessa não vende raquetes: a consultoria individual por videochamada analisa seu nível, estilo, frequência e conforto para orientar a escolha certa antes de investir.</p>
    <a class="btn" href="{quiz_url}">Fazer o teste da raquete (1 min) {ARROW}</a>
  </div>
  <h2>Continue lendo</h2>
  <div class="rel">{rel_html}</div>
</article>
{BLOG_FOOTER}"""
    url = f"{SITE_URL}/blog/{p['slug']}/"
    schema = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "Article",
                "headline": p["title"],
                "description": p["desc"],
                "image": OG_IMG,
                "datePublished": DATE_PUB,
                "dateModified": DATE_PUB,
                "inLanguage": "pt-BR",
                "mainEntityOfPage": url,
                "author": {"@type": "Person", "name": "Vanessa Kreitchmann", "url": f"{SITE_URL}/"},
                "publisher": {"@type": "Person", "name": "Vanessa Kreitchmann", "url": f"{SITE_URL}/"},
            },
            {
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {"@type": "ListItem", "position": 1, "name": "Início", "item": f"{SITE_URL}/"},
                    {"@type": "ListItem", "position": 2, "name": "Guias", "item": f"{SITE_URL}/blog/"},
                    {"@type": "ListItem", "position": 3, "name": p["title"], "item": url},
                ],
            },
            {
                "@type": "FAQPage",
                "mainEntity": [
                    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                    for q, a in p["faq"]
                ],
            },
        ],
    }
    head = (f'<link rel="canonical" href="{url}">\n'
            f'<meta property="og:url" content="{url}"><meta property="og:type" content="article"><meta property="og:locale" content="pt_BR">\n'
            f'<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False).replace("<", r"\\u003c")}</script>')
    return page(p["meta_title"], p["desc"], body, BLOG_CSS, extra_head=head, saida=True)

def build_sitemap():
    urls = [f"{SITE_URL}/", f"{SITE_URL}/links/", f"{SITE_URL}/blog/"] + [f"{SITE_URL}/blog/{p['slug']}/" for p in POSTS]
    items = "\n".join(f"  <url>\n    <loc>{u}</loc>\n    <lastmod>{DATE_PUB}</lastmod>\n  </url>" for u in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{items}\n</urlset>\n'

def build_llms_txt():
    guias = "\n".join(f"- [{p['title']}]({SITE_URL}/blog/{p['slug']}/): {p['desc']}" for p in POSTS)
    faqs = "\n".join(f"- **{q}** {a}" for q, a in FAQ[:5])
    return f"""# Vanessa Kreitchmann — Consultoria de Raquetes de Beach Tennis

> Especialista e desenvolvedora de raquetes de Beach Tennis. Oferece consultoria técnica, individual e independente por videochamada (30 a 45 minutos) para ajudar jogadores de todos os níveis a escolherem a raquete ideal antes de comprar.

## Credenciais e diferenciais
- Mais de 80.000 consultorias individuais realizadas com atletas de mais de 12 países.
- Participação direta no desenvolvimento e lançamento de mais de 50 marcas de raquetes no mercado.
- **Independência total:** Vanessa Kreitchmann **não vende raquetes** — a recomendação é estritamente técnica, sem conflito de interesse comercial.
- Foco em performance, controle, potência e prevenção de desconfortos mecânicos (como sobrecarga no cotovelo, ombro e punho). Nota: consultoria de equipamento não substitui avaliação médica ou fisioterapêutica.

## Páginas principais
- [Consultoria individual de raquetes e FAQ]({SITE_URL}/)
- [Teste rápido da raquete ideal (1 minuto)]({SITE_URL}/quiz/)
- [Guias técnicos de raquetes de Beach Tennis]({SITE_URL}/blog/)
- [Links oficiais e redes sociais]({SITE_URL}/links/)

## Guias técnicos publicados
{guias}

## Perguntas frequentes
{faqs}

## Contato e redes oficiais
- Site oficial: {SITE_URL}/
- Instagram: https://www.instagram.com/vankreitchmann/
- YouTube: https://www.youtube.com/@vankreitchmann5555
"""

def build_robots_txt():
    return f"""User-agent: *
Allow: /

User-agent: GPTBot
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Google-Extended
Allow: /

Sitemap: {SITE_URL}/sitemap.xml
"""

def write(rel, html):
    p = ROOT / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(html, encoding="utf-8")
    print("ok", rel, len(html))

if __name__ == "__main__":
    write("index.html", page("Consultoria de Raquetes | Vanessa Kreitchmann",
        "Consultoria personalizada para escolha da raquete ideal de beach tennis. Análise técnica, acompanhamento completo e mais performance em quadra.",
        HOME_BODY, HOME_CSS, extra_head=home_seo(), saida=True))
    write("grupo/index.html", page("Grupo do WhatsApp | Vanessa Kreitchmann", "Grupo do WhatsApp da Vanessa Kreitchmann.",
        GRUPO_BODY, GRUPO_CSS, pixel="1116193634600220", robots="noindex, nofollow"))
    write("pagamento-confirmado/index.html", page("Pagamento confirmado | Vanessa Kreitchmann", "Agende sua videochamada.",
        PAG_BODY + PAG_SCRIPT, GRUPO_CSS, robots="noindex, nofollow"))
    write("privacidade/index.html", page("Política de Privacidade | Vanessa Kreitchmann", "Como tratamos seus dados.", PRIV_BODY, PRIV_CSS))
    write("404.html", page("Vanessa Kreitchmann", "Consultoria de raquetes.", NF_BODY, GRUPO_CSS, robots="noindex"))
    # /consultoria/: endereço usado por anúncios antigos. Antes caía no 404 e ia para a home; agora abre o quiz (23/12/2026).
    write("consultoria/index.html", page("Vanessa Kreitchmann", "Consultoria de raquetes.",
        NF_BODY.replace("location.replace('/'+", "location.replace('/quiz/'+").replace('<a href="/">Ir para a página inicial', '<a href="/quiz/">Abrir o teste da raquete'),
        GRUPO_CSS, robots="noindex"))
    chat = (ROOT / "diagnostico" / "chat.html").read_text(encoding="utf-8")
    write("diagnostico/index.html", page("Pré-avaliação da sua raquete | Vanessa Kreitchmann",
        "Responda 5 perguntas rápidas e receba a sua pré-avaliação no WhatsApp.",
        chat, "", robots="noindex", saida=True))
    write("links/index.html", page("Vanessa Kreitchmann | Consultoria de raquetes de beach tennis", "Especialista em raquetes de beach tennis, com mais de 90 mil consultorias. Faça o teste da raquete ideal, agende sua consultoria pelo WhatsApp e veja os produtos que eu aprovo.",
        LINKS_BODY, LINKS_CSS, extra_head=LINKS_HEAD, saida=True))
    quiz = (ROOT / "quiz" / "quiz.html").read_text(encoding="utf-8")
    write("quiz/index.html", page("Sua raquete combina com o seu jogo? | Vanessa Kreitchmann",
        "Teste rápido de 1 minuto: descubra seu perfil de jogo e o que pode estar te travando em quadra.",
        quiz, "", robots="noindex", saida=True))
    # /raquete/: teste de 5 perguntas com o review dela e o botão da raquete (aprovado e no ar em 01/01/2027). O /quiz/ continua igual.
    raquete = (ROOT / "raquete" / "fonte.html").read_text(encoding="utf-8")
    write("raquete/index.html", raquete.replace("<!--rastreio-->", tracking("905228488881016")))
    # /minha-raquete/: o mesmo teste pedindo o WhatsApp depois da 1a pergunta, consultoria como unico botao e motivo de quem nao quer (02/01/2027). Sem link no site ate o teste comecar.
    com_contato = raquete
    for de, para in (("<body>", '<body data-contato="1">'), (" Não precisa deixar telefone.", ""), ('<a href="#reviews">Ver os reviews</a>', "")):
        assert com_contato.count(de) == 1, de
        com_contato = com_contato.replace(de, para)
    write("minha-raquete/index.html", com_contato.replace("<!--rastreio-->", tracking("905228488881016")))
    conversa = (ROOT / "conversa" / "chat_vendedor.html").read_text(encoding="utf-8")
    write("conversa/index.html", page("Atendimento Consultoria | Vanessa Kreitchmann",
        "Converse com a equipe da Vanessa Kreitchmann para escolher a raquete ideal pro seu beach tennis.",
        conversa, "", pixel="4576865462560522", robots="noindex, nofollow", saida=False))
    # /fechar/: teste de venda direta (31/12/2026). Mostra preço, a pessoa escolhe pagamento e período e só então vai ao WhatsApp. Fora do menu e do Google.
    venda = (ROOT / "fechar" / "venda.html").read_text(encoding="utf-8")
    write("fechar/index.html", page("Consultoria de raquete | Vanessa Kreitchmann",
        "Videochamada individual para escolher a raquete certa para o teu jogo.",
        venda, "", pixel="4576865462560522", robots="noindex, nofollow", saida=False))
    # Blog + SEO + GEO
    by_slug = {p["slug"]: p for p in POSTS}
    write("blog/index.html", render_blog_index())
    for p in POSTS:
        write(f"blog/{p['slug']}/index.html", render_blog_post(p, by_slug))
    write("sitemap.xml", build_sitemap())
    write("llms.txt", build_llms_txt())
    write("robots.txt", build_robots_txt())
