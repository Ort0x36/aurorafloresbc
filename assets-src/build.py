"""Gera ../index.html, favicon.svg, logo.svg, robots.txt e sitemap.xml a partir de index.src.html.
Uso: python3 assets-src/build.py   (rodar dentro de <projeto>/site)
O _ferramentas/publicar.py troca SITE sozinho pelo domínio real da Vercel."""
import json, pathlib
HERE = pathlib.Path(__file__).resolve().parent; SITE_DIR = HERE.parent
SITE = "https://aurorafloresbc.vercel.app/"
OG_VER = 1
PREVIEW = True   # noindex enquanto for prévia

# Logo da Aurora redesenhado em vetor (nunca recorte do Instagram):
# - "AURORA" em curvas da Forum + o rabo do primeiro R passando por baixo do O (desenhado à mão);
# - "BOUTIQUE DE FLORES" em curvas da Golos Text;
# - flor de seis pétalas só no contorno, pétalas iguais a cada 60 graus (como no logo).
# Os paths saem de logo_paths.json (gerado por logo_paths.py) e vão uma vez só no <defs> da página.
P = json.load(open(HERE / "logo_paths.json"))
RABO = "M359 409.5C387 470 426 513.5 502 528.7C445.5 533 393.6 511.3 371.9 461.5C366.5 448.5 362 429 359 409.5Z"

def petala(a, cx=450, cy=462, L=352, w=162):
    return f'<path transform="rotate({a} {cx} {cy})" d="M{cx} {cy}Q{cx+w} {cy-L/2} {cx} {cy-L}Q{cx-w} {cy-L/2} {cx} {cy}Z"/>'

FLOR = "".join(petala(a) for a in (0, 60, 120, 180, 240, 300))
# defs: uma vez no começo do <body>
DEFS = ('<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>'
        f'<path id="lg-nome" d="{P["nome"]} {RABO}"/>'
        f'<path id="lg-sub" d="{P["sub"]}"/>'
        f'<g id="lg-flor">{FLOR}</g>'
        # pétalas para recorte de foto (objectBoundingBox): de cima e de baixo, encontrando no centro
        '<clipPath id="corte-petalas" clipPathUnits="objectBoundingBox">'
        '<path d="M.5 .5Q.8 .25 .5 0Q.2 .25 .5 .5Z"/><path d="M.5 .5Q.8 .75 .5 1Q.2 .75 .5 .5Z"/></clipPath>'
        '</defs></svg>')

# logo completo (abertura, rodapé): flor atrás, nome e subtítulo na frente
MARCA = ('<svg viewBox="0 0 900 900" role="img" aria-label="Aurora Boutique de Flores">'
         '<use href="#lg-flor" style="fill:none;stroke:var(--lg-flor,#A39A8A);stroke-width:7.5"/>'
         '<use href="#lg-nome" style="fill:var(--lg-txt,#3E3226);stroke:var(--lg-txt,#3E3226);stroke-width:3.5"/>'
         '<use href="#lg-sub" style="fill:var(--lg-txt,#3E3226);stroke:var(--lg-txt,#3E3226);stroke-width:1.6"/></svg>')
# só o letreiro (topo): recorte do viewBox em volta de AURORA
LETREIRO = ('<svg viewBox="28 300 845 240" role="img" aria-label="Aurora Boutique de Flores">'
            '<use href="#lg-nome" style="fill:currentColor;stroke:currentColor;stroke-width:3.5"/></svg>')
# só a flor (enfeites, botão, peça da abertura)
FLORSVG = ('<svg viewBox="90 100 720 720" aria-hidden="true">'
           '<use href="#lg-flor" style="fill:none;stroke:currentColor;stroke-width:var(--flor-traco,36)"/></svg>')

# arquivos soltos (favicon e logo.svg) precisam dos paths por extenso
def solto(fundo=True):
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 900">'
            + ('<rect width="900" height="900" rx="160" fill="#D2C9B9"/>' if fundo else '')
            + f'<g fill="none" stroke="#A39A8A" stroke-width="{18 if fundo else 7.5}">{FLOR}</g>'
            + f'<path d="{P["nome"]} {RABO}" fill="#3E3226" stroke="#3E3226" stroke-width="3.5"/>'
            + ('' if fundo else f'<path d="{P["sub"]}" fill="#3E3226" stroke="#3E3226" stroke-width="1.6"/>')
            + '</svg>')
FAVICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 900"><rect width="900" height="900" rx="200" fill="#D2C9B9"/>'
           f'<g fill="none" stroke="#5E5446" stroke-width="34">{FLOR}</g></svg>')

I = {
 "DEFS": DEFS, "MARCA": MARCA, "LETREIRO": LETREIRO, "FLOR": FLORSVG,
 "WA": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15L2 22l5.2-1.4A10 10 0 1 0 12 2zm5.2 14c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.3 0 .5l-.4.6c-.1.1-.3.3-.1.6.7 1.1 1.5 1.8 2.6 2.4.3.1.5.1.6-.1l.8-1c.2-.2.4-.2.6-.1l1.9.9c.3.1.4.2.5.3.1.3.1.8-.1 1.4z"/></svg>',
 "PIN": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 "TEL": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>',
 "IG": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="1" fill="currentColor"/></svg>',
 "SETA": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 "ESQ": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M15 6l-6 6 6 6"/></svg>',
 "DIR": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 6l6 6-6 6"/></svg>',
}
t = (HERE / "index.src.html").read_text(encoding="utf-8")
t = t.replace("{{SITE}}", SITE).replace("{{OG_VER}}", str(OG_VER)).replace("{{ROBOTS}}", '<meta name="robots" content="noindex">' if PREVIEW else "")
for k, v in I.items():
    t = t.replace("{{%s}}" % k, v)
assert "{{" not in t, "marcador sem valor: " + t[t.index("{{"):t.index("{{") + 30]
(SITE_DIR / "index.html").write_text(t, encoding="utf-8")
(SITE_DIR / "favicon.svg").write_text(FAVICON, encoding="utf-8")
(SITE_DIR / "logo.svg").write_text(solto(False).replace('viewBox="0 0 900 900"', 'viewBox="0 0 900 900" width="900" height="900"'), encoding="utf-8")
(SITE_DIR / "robots.txt").write_text(("User-agent: *\nDisallow: /\n" if PREVIEW else "User-agent: *\nAllow: /\n") + f"Sitemap: {SITE}sitemap.xml\n", encoding="utf-8")
(SITE_DIR / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE}</loc></url></urlset>\n', encoding="utf-8")
print("index.html", (SITE_DIR / "index.html").stat().st_size // 1024, "KB")
