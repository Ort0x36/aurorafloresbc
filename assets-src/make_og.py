"""Gera ../og-image.jpg (1200x630), a prévia do link no WhatsApp. Uso: python3 assets-src/make_og.py
Logo grande, frase do que é, foto real em forma de pétala, selos verdadeiros (nota e avaliações do Google, bairro)."""
import json, pathlib
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent; SITE = HERE.parent
P = json.load(open(HERE / "logo_paths.json"))
RABO = "M359 409.5C387 470 426 513.5 502 528.7C445.5 533 393.6 511.3 371.9 461.5C366.5 448.5 362 429 359 409.5Z"
def pet(a, cx, cy, L, w): return f'<path transform="rotate({a} {cx} {cy})" d="M{cx} {cy}Q{cx+w} {cy-L/2} {cx} {cy-L}Q{cx-w} {cy-L/2} {cx} {cy}Z"/>'
FLOR = "".join(pet(a, 450, 462, 352, 162) for a in (0, 60, 120, 180, 240, 300))
fontes = (SITE / "fonts").as_uri()
foto = (SITE / "img" / "vermelho.jpg").as_uri()
HTML = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Castoro;src:url({fontes}/castoro-400.woff2)}}
@font-face{{font-family:Castoro;font-style:italic;src:url({fontes}/castoro-400i.woff2)}}
@font-face{{font-family:Golos;src:url({fontes}/golos.woff2);font-weight:400 900}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:630px;overflow:hidden;background:#F5F0E8;color:#3E3226;font-family:Golos;position:relative}}
.esq{{position:absolute;left:64px;top:44px;width:640px}}
.lg{{width:270px;height:270px;margin:-36px 0 -40px -38px}}
h1{{font-family:Castoro;font-weight:400;font-size:76px;line-height:1;margin-top:12px;white-space:nowrap}}
h1 em{{color:#4C5A26}}
p{{font-size:26px;line-height:1.38;margin-top:14px;color:#4D4337;max-width:560px}}
.selos{{display:flex;gap:12px;margin-top:26px}}
.selo{{padding:12px 20px;border-radius:999px;border:2px solid #D2C9B9;background:#FBF8F3;font-size:24px;font-weight:600}}
.dir{{position:absolute;right:30px;top:-6px;width:560px;height:642px}}
.dir svg{{position:absolute;inset:0;width:100%;height:100%}}
</style></head><body>
<div class="esq">
 <svg class="lg" viewBox="0 0 900 900"><g fill="none" stroke="#A39A8A" stroke-width="8">{FLOR}</g>
 <path d="{P['nome']} {RABO}" fill="#3E3226" stroke="#3E3226" stroke-width="3.5"/><path d="{P['sub']}" fill="#3E3226" stroke="#3E3226" stroke-width="1.6"/></svg>
 <h1>Respire <em>natureza.</em></h1>
 <p>Bouquets, box florais e arranjos na Praia Brava, Balneário Camboriú. Monte o presente e mande pronto pelo WhatsApp.</p>
 <div class="selos"><span class="selo">5,0 no Google · 227 avaliações</span><span class="selo">Praia Brava</span></div>
</div>
<div class="dir"><svg viewBox="0 0 200 228">
 <defs><clipPath id="c"><path d="M100 114Q166 57 100 0Q34 57 100 114ZM100 114Q166 171 100 228Q34 171 100 114Z"/></clipPath></defs>
 <image href="{foto}" x="10" y="0" width="180" height="228" preserveAspectRatio="xMidYMid slice" clip-path="url(#c)"/>
 <g fill="none" stroke="#A39A8A" stroke-width=".9">{''.join(pet(a,100,114,108,50) for a in (60,120,240,300))}</g>
</svg></div>
</body></html>"""
tmp = HERE / "og-image.html"; tmp.write_text(HTML, encoding="utf-8")
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1200, "height": 630})
    pg.goto(tmp.as_uri()); pg.wait_for_load_state("networkidle"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(600)
    pg.screenshot(path=str(SITE / "og-image.jpg"), type="jpeg", quality=86); b.close()
tmp.unlink()
kb = (SITE / "og-image.jpg").stat().st_size // 1024
print("og-image.jpg", kb, "KB", "(ATENÇÃO: acima de 300 KB)" if kb > 300 else "")
