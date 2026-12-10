# Logo "Wigilijne Grand Prix 2026" (tarcza) w 100% krzywych – wersja z podglądu całości.
# Geometria tarczy z pliku rekaw_logo_oryginal.svg (układ 900x900 = 90x90 mm); obrysy zamienione na
# wypełnione kształty, napisy krojem Open Sans Condensed ExtraBold Italic (OFL) zamienione na krzywe.
# Użycie: logo_gp.py font.ttf wynik.svg
import sys, math, numpy as np, pathops
from shapely.geometry import Polygon, Point
from shapely import affinity
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
fontp, out = sys.argv[1:3]
WHITE, RED, GREY = "#FFFFFF", "#E20600", "#C3CAD6"
font = instantiateVariableFont(TTFont(fontp), {"wght": 800, "wdth": 75})
gs = font.getGlyphSet(); cmap = font.getBestCmap(); upm = font["head"].unitsPerEm
kern = {}

def bez(p0, p1, p2, p3, n=120):
    t = np.linspace(0, 1, n)[:, None]; p0, p1, p2, p3 = map(np.array, (p0, p1, p2, p3))
    return list(map(tuple, (1-t)**3*p0 + 3*(1-t)**2*t*p1 + 3*(1-t)*t*t*p2 + t**3*p3))
def shield(a):   # a = (top, tr, br, c1, c2, bottom, c3, c4, bl, tl) – jak w ścieżce SVG
    top, tr, br, c1, c2, bot, c3, c4, bl, tl = a
    return Polygon([top, tr] + bez(br, c1, c2, bot) + bez(bot, c3, c4, bl)[1:] + [tl])
outer = shield([(450, 40), (800, 175), (765, 565), (745, 715), (615, 805), (450, 860), (285, 805), (155, 715), (135, 565), (100, 175)])
inner = shield([(450, 78), (762, 198), (731, 555), (714, 685), (598, 766), (450, 816), (302, 766), (186, 685), (169, 555), (138, 198)])
def stroke(poly, w):   # obrys -> wypełniony pierścień (ostre narożniki jak stroke-linejoin=miter)
    return poly.buffer(w / 2, join_style=2, mitre_limit=10).difference(poly.buffer(-w / 2, join_style=2, mitre_limit=10))
shapes = {WHITE: [], RED: [], GREY: []}
order = []   # (kolor, d) w kolejności rysowania
def poly_d(g):
    geoms = getattr(g, "geoms", [g]); d = []
    for p in geoms:
        for ring in [p.exterior] + list(p.interiors):
            c = list(ring.coords)[:-1]
            d.append("M" + "L".join(f"{x:.2f},{y:.2f}" for x, y in c) + "Z")
    return "".join(d)
def add(color, g): order.append((color, poly_d(g)))
SK = math.tan(math.radians(12))
def skew(g, y0): return affinity.skew(g, xs=-12, origin=(450, y0))
# --- tarcza
add(WHITE, stroke(outer, 26))
add(RED, stroke(inner, 12))
# --- szachownica (2 rzędy, pochylona) + czerwona linia
blocks = []
BW = 44   # 5 pól w rzędzie, jak na podglądzie
for i in range(5): x = 236 + 2 * i * BW; blocks.append(Polygon([(x, 183), (x + BW, 183), (x + BW, 218), (x, 218)]))
for i in range(5): x = 236 + BW + 2 * i * BW; blocks.append(Polygon([(x, 218), (x + BW, 218), (x + BW, 253), (x, 253)]))
from shapely.ops import unary_union
add(WHITE, skew(unary_union([b.buffer(0.01, join_style=2) for b in blocks]), 219))
add(RED, skew(Polygon([(238, 267), (662, 267), (662, 276), (238, 276)]), 271))
# --- róża wiatrów
C = (450, 338)
add(GREY, Point(C).buffer(45, 128).difference(Point(C).buffer(40, 128)))
star = Polygon([(0, -50), (9, -9), (50, 0), (9, 9), (0, 50), (-9, 9), (-50, 0), (-9, -9)])
add(WHITE, affinity.translate(star, *C))
xstar = affinity.rotate(affinity.scale(star, 0.62, 0.62, origin=(0, 0)), 45, origin=(0, 0))
add(RED, affinity.translate(xstar, *C))
add(RED, Point(C).buffer(9, 64))
add(WHITE, Point(C).buffer(3.5, 64))
# --- napisy (krzywe z fontu)
def text_d(s, size, cx, base, spacing):
    sc = size / upm; x = 0; items = []
    for ch in s:
        gn = cmap[ord(ch)]; items.append((gn, x)); x += gs[gn].width + spacing / sc
    total = x - spacing / sc
    p = pathops.Path(); pen = p.getPen()
    for gn, gx in items:
        gs[gn].draw(TransformPen(pen, (sc, 0, 0, -sc, cx - total * sc / 2 + gx * sc, base)))
    p = pathops.simplify(p, fix_winding=True)
    sp = SVGPathPen(None, ntos=lambda v: f"{v:.2f}"); p.draw(sp); return sp.getCommands()
order.append((WHITE, text_d("WIGILIJNE", 88, 450, 458, 4)))
add(RED, Polygon([(163, 485), (757, 485), (732, 597), (138, 597)]))
order.append((WHITE, text_d("GRAND PRIX", 94, 447, 574, 3)))
# --- 2026 ze strzałkami
def chevron(x, cy, w, h, t, flip=False):
    pts = [(0, -h / 2), (t, -h / 2), (t + w, 0), (t, h / 2), (0, h / 2), (w, 0)]
    if flip: pts = [(-px, py) for px, py in pts]
    return Polygon([(x + px, cy + py) for px, py in pts])
cy = 702
add(RED, unary_union([chevron(236, cy, 26, 42, 9), chevron(664, cy, 26, 42, 9, True)]))
add(GREY, unary_union([chevron(262, cy, 26, 42, 17), chevron(638, cy, 26, 42, 17, True)]))
order.append((WHITE, text_d("2026", 118, 450, 742, 6)))
body = "\n".join(f'  <path fill="{c}" d="{d}"/>' for c, d in order)
open(out, "w").write(f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="90mm" height="90mm" viewBox="0 0 900 900">
 <title>Wigilijne Grand Prix 2026 - logo</title>
 <g id="logo-gp-2026">
{body}
 </g>
</svg>
''')
print(out)
