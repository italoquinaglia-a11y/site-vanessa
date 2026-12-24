"""Páginas de prévia dos vídeos dos anúncios (/v/<n>/) e o mapa nome do anúncio -> página (js/videos.js).

Para que serve: quem chega ao site por um anúncio manda no WhatsApp "Vi este vídeo: <link>".
O WhatsApp mostra a capa do vídeo como prévia, e a Vanessa sabe de qual anúncio a pessoa veio.
A capa vem da Central (rota pública /api/publico/capa-anuncio), sempre atualizada pela Meta.

Uso: python3 videos.py   (lê videos.json; anúncio novo = acrescentar no videos.json e rodar de novo)
"""
import html
import json
from pathlib import Path

ROOT = Path(__file__).parent
SITE = "https://vanessakreitchmann.com.br"
CAPA = "https://central-gestao-teste.italoquinaglia.workers.dev/api/publico/capa-anuncio/vanessa-kreitchmann/{}.jpg"

PAGINA = """<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Vídeo da Vanessa Kreitchmann</title>
<meta name="description" content="Consultoria personalizada para escolher a raquete ideal de beach tennis.">
<meta name="robots" content="noindex, nofollow">
<meta property="og:type" content="video.other">
<meta property="og:site_name" content="Vanessa Kreitchmann">
<meta property="og:title" content="Vídeo da Vanessa Kreitchmann">
<meta property="og:description" content="Consultoria de raquetes de beach tennis">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{capa}">
<meta property="og:image:type" content="image/jpeg">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{capa}">
<link rel="icon" href="/favicon.ico" sizes="any">
<style>
body{{margin:0;background:#121212;color:#fff;font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;display:flex;min-height:100vh;align-items:center;justify-content:center}}
main{{max-width:420px;padding:24px;text-align:center}}
img{{width:100%;border-radius:16px;background:#222;aspect-ratio:1/1;object-fit:cover}}
a{{display:block;margin-top:18px;padding:14px 18px;border-radius:999px;background:#25D366;color:#fff;font-weight:700;text-decoration:none}}
</style>
<script src="/js/medidor.js" defer></script>
</head>
<body>
<main>
<img src="{capa}" alt="Vídeo da Vanessa Kreitchmann">
<a href="/quiz/">Descobrir a minha raquete ideal</a>
</main>
</body>
</html>
"""


def main():
    videos = json.loads((ROOT / "videos.json").read_text(encoding="utf-8"))
    mapa = {}
    for v in videos:
        n, cid = int(v["n"]), str(v["creative"])
        assert cid.isdigit()
        url = f"{SITE}/v/{n}/"
        p = ROOT / "v" / str(n) / "index.html"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(PAGINA.format(url=html.escape(url), capa=html.escape(CAPA.format(cid))), encoding="utf-8")
        for nome in v["anuncios"]:
            mapa[nome] = n
    js = ("/* Gerado por videos.py: nome do anúncio (utm_content) -> página /v/<n>/ com a capa do vídeo. */\n"
          "window.VK_VIDEOS=" + json.dumps(mapa, ensure_ascii=False, separators=(",", ":")) + ";\n")
    (ROOT / "js" / "videos.js").write_text(js, encoding="utf-8")
    print("ok", len(videos), "páginas,", len(mapa), "anúncios")


if __name__ == "__main__":
    main()
