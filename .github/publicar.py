"""Publica en la web las entradas de .github/entradas.json cuya hora (Madrid) ya ha llegado.
Toma la entrada y sus imágenes de la rama borradores-regalos. Si ya está publicada, no hace nada."""
import json, os, re, subprocess, sys
from datetime import datetime
from email.utils import format_datetime
from html import escape
from pathlib import Path
from zoneinfo import ZoneInfo

Z = ZoneInfo("Europe/Madrid")
RAMA = "origin/borradores-regalos"
WEB = "https://juanlulab.github.io/"
ahora = datetime.fromisoformat(os.environ["AHORA"]).replace(tzinfo=Z) if os.environ.get("AHORA") else datetime.now(Z)

def cambia(ruta, viejo, nuevo):
    t = Path(ruta).read_text(encoding="utf-8")
    if t.count(viejo) != 1:
        sys.exit(f"{ruta}: esperaba encontrar una vez {viejo[:60]!r} y hay {t.count(viejo)}")
    Path(ruta).write_text(t.replace(viejo, nuevo), encoding="utf-8")

def saca(ruta):
    d = subprocess.run(["git", "show", f"{RAMA}:{ruta}"], check=True, capture_output=True).stdout
    Path(ruta).parent.mkdir(parents=True, exist_ok=True)
    Path(ruta).write_bytes(d)

def publica(e):
    slug, sale = e["slug"], datetime.fromisoformat(e["sale"]).replace(tzinfo=Z)
    dia, punto = sale.strftime("%Y-%m-%d"), sale.strftime("%d·%m·%Y")
    pag = f"blog/{slug}/index.html"
    saca(pag)
    t = Path(pag).read_text(encoding="utf-8")
    for img in sorted(set(re.findall(r'assets/posts/[\w.\-]+', t))):
        if not Path(img).exists():
            saca(img)
    titulo = re.search(r"<h1>(.*?)</h1>", t)[1]
    desc = re.search(r'<meta name="description" content="([^"]*)"', t)[1]
    portada = re.search(r'<figure class="hero"><img src="\.\./\.\./([^"]+)"', t)[1]
    # Entrada anterior: la más reciente del blog antes de publicar esta
    b = Path("blog/index.html").read_text(encoding="utf-8")
    ant = re.search(r'<a class="row" href="([^"]+)"><time[^>]*>[^<]*</time><span class="t">(.*?)</span>', b)
    nav = f'<nav class="pn" aria-label="Entradas"><a href="../{ant[1]}"><span class="mono">← Anterior</span><div class="t">{ant[2]}</div></a></nav>'
    t = re.sub(r'<nav class="pn".*?</nav>', "", t, flags=re.S)
    assert t.count("</section></div></article></main>") == 1
    t = t.replace("</section></div></article></main>", f"</section>{nav}</div></article></main>")
    t = re.sub(r'(article:published_time" content=")[^"]*', rf"\g<1>{dia}", t)
    Path(pag).write_text(t, encoding="utf-8")
    # Enlace «Siguiente» en la entrada anterior
    pa = f"blog/{ant[1]}index.html"
    a = Path(pa).read_text(encoding="utf-8")
    sig = f'<a class="r" href="../{slug}/"><span class="mono">Siguiente →</span><div class="t">{titulo}</div></a>'
    m = re.search(r'<nav class="pn".*?</nav>', a, flags=re.S)
    if m and 'class="r"' not in m[0]:
        Path(pa).write_text(a.replace(m[0], m[0].replace("</nav>", sig + "</nav>")), encoding="utf-8")
    # Blog
    fila = lambda pre: f'<a class="row" href="{pre}{slug}/"><time datetime="{dia}">{punto}</time><span class="t">{titulo}</span><span class="k">Excel</span></a></li>'
    grupo = '<ul class="list nb" style="grid-column:4/13">'
    li = f'<li data-cat="metodologia">{fila("")}'
    primero = re.search(r'<p class="year">(\d{4})</p>' + re.escape(grupo), b)
    if primero[1] == str(sale.year):
        cambia("blog/index.html", primero[0], primero[0] + li)
    else:
        cambia("blog/index.html", primero[0], f'<p class="year">{sale.year}</p>{grupo}{li}</ul>{primero[0]}')
    # Portada: últimas entradas (se mantienen las que había) y herramientas
    h = Path("index.html").read_text(encoding="utf-8")
    lista = re.search(r'<ul class="list">(.*?)</ul>', h, flags=re.S)
    filas = re.findall(r"<li>.*?</li>", lista[1], flags=re.S)
    cambia("index.html", lista[0], '<ul class="list"><li>' + fila("blog/") + "".join(filas[:-1]) + "</ul>")
    n = int(re.search(r"Ver las (\d+) entradas", h)[1])
    cambia("index.html", f"Ver las {n} entradas", f"Ver las {n+1} entradas")
    x = Path("index.html").read_text(encoding="utf-8")
    Path("index.html").write_text(re.sub(rf"Desde 2016 · {n} entradas", f"Desde 2016 · {n+1} entradas", x), encoding="utf-8")
    tar, res = escape(e["tarjeta"]), escape(e["resumen"])
    corto = res.split(". ")[0] + ". " + res.split(". ")[1].rstrip(".") + "."
    arts = re.search(r'<div class="tool3">\s*(.*?)</div><p class="morel">', h, flags=re.S)[1]
    piezas = re.findall(r"<article.*?</article>", arts, flags=re.S)
    normales = [p for p in piezas if 'class="next"' not in p]
    aviso = [p for p in piezas if 'class="next"' in p]
    nuevo = f'<article><a class="timg2" href="blog/{slug}/#descarga" tabindex="-1" aria-hidden="true"><img src="{portada}" alt="" loading="lazy"></a><div class="tb2"><span class="free">Gratis · Excel</span><h3><a class="ul" href="blog/{slug}/">{tar}</a></h3><p>{corto}</p></div></article>'
    cambia("index.html", arts, "".join(([nuevo] + normales)[:1] + aviso))
    # Herramientas
    cambia("herramientas/index.html", '<div class="tcards">', f'<div class="tcards"><article class="tcard"><a class="timg" href="../blog/{slug}/" tabindex="-1" aria-hidden="true"><img src="../{portada}" alt="" loading="lazy"></a><div class="tb"><span class="free">Gratis · Excel</span><h2><a class="ul" href="../blog/{slug}/">{tar}</a></h2><p>{res}</p><div class="tact"><a class="dl" href="../blog/{slug}/#descarga">Descargar</a><a class="ul" href="../blog/{slug}/">Cómo se usa →</a></div></div></article>')
    # «en cuanto salga la primera» deja de ser cierto con la primera herramienta
    for f in ("index.html", "herramientas/index.html"):
        p = Path(f); x = p.read_text(encoding="utf-8")
        p.write_text(x.replace("te aviso en cuanto salga la primera", "te aviso en cuanto salga la siguiente"), encoding="utf-8")
    # Feed y mapa del sitio
    u = f"{WEB}blog/{slug}/"
    cambia("feed.xml", "<language>es</language>", f"<language>es</language><item><title>{titulo}</title><link>{u}</link><guid>{u}</guid><pubDate>{format_datetime(sale)}</pubDate><description>{desc}</description></item>")
    cambia("sitemap.xml", f"<url><loc>{WEB}contacto/</loc>", f"<url><loc>{u}</loc><lastmod>{dia}</lastmod></url>\n<url><loc>{WEB}contacto/</loc>")
    return u

hechas = []
for e in sorted(json.loads(Path(".github/entradas.json").read_text(encoding="utf-8")), key=lambda e: e["sale"]):
    if datetime.fromisoformat(e["sale"]).replace(tzinfo=Z) <= ahora and not Path(f"blog/{e['slug']}/index.html").exists():
        hechas.append(publica(e))
print("\n".join(hechas))
