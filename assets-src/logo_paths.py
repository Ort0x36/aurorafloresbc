"""Gera os paths do logo da Aurora (letreiro AURORA em curvas a partir da Forum, subtítulo em Golos Text)
e grava logo_paths.json. Rodar uma vez: python3 assets-src/logo_paths.py <forum.woff2>
A flor de seis pétalas é desenhada à mão no build.py."""
import json, sys, pathlib
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
HERE = pathlib.Path(__file__).resolve().parent

def texto(fonte, s, x0, base, tam, track=0):
    f = TTFont(fonte); gs = f.getGlyphSet(); cmap = f.getBestCmap(); upm = f["head"].unitsPerEm
    k = tam / upm; pen = SVGPathPen(gs, lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    x = x0
    for ch in s:
        if ch == " ":
            x += gs[cmap[32]].width * k + track; continue
        g = gs[cmap[ord(ch)]]
        g.draw(TransformPen(pen, (k, 0, 0, -k, x, base)))
        x += g.width * k + track
    return pen.getCommands(), x - track

forum = sys.argv[1]
golos = str(HERE.parent / "fonts" / "golos.woff2")
# mede a largura para centralizar em 900
_, w1 = texto(forum, "AURORA", 0, 0, 222, 5)
d1, _ = texto(forum, "AURORA", (900 - w1) / 2, 494, 222, 5)
_, w2 = texto(golos, "BOUTIQUE DE FLORES", 0, 0, 44, 9)
d2, _ = texto(golos, "BOUTIQUE DE FLORES", (900 - w2) / 2, 596, 44, 9)
json.dump({"nome": d1, "sub": d2, "w_nome": w1}, open(HERE / "logo_paths.json", "w"))
print("ok", round(w1), round(w2), len(d1) + len(d2))
