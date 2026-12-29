# Wersja na CZARNĄ koszulkę: jeden kolor (biały) z półtonami.
#  1. sylwetka rysunku (obszar obiektu) - tło wokół nie jest zadrukowane
#  2. w sylwetce drukujemy jasność: jasne partie = biały tusz, ciemna kreska = czerń koszulki
#  3. półtony jako raster AM (kropki, kąt 22,5°), który działa tylko w szarościach - ostre kreski
#     i kreskowanie zostają nienaruszone; całość obrysowana do krzywych (potrace)
# Użycie: polton_czarna_koszulka.py zrodlo wynik.svg SZEROKOSC_MM LPI
import sys, math, cv2, numpy as np, potrace
src, out, width_mm, lpi = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
K = int(sys.argv[5]) if len(sys.argv) > 5 else 1          # skala źródła (powierzchnie i jądra morfologii)
a = cv2.imread(src, cv2.IMREAD_UNCHANGED).astype(np.float32)
if a.ndim == 2: a = np.dstack([a, a, a])
rgb = a[:, :, :3]
if a.shape[2] == 4:
    al = a[:, :, 3:4] / 255; rgb = rgb * al + 255 * (1 - al)
g = cv2.cvtColor(rgb.astype(np.uint8), cv2.COLOR_BGR2GRAY)
# --- sylwetka po KRESCE rysunku (black-hat = cienkie ciemne linie), nie po jasności:
#     szara mgiełka wokół skrzydeł nie ma kreski, więc zostaje tłem, a pióra są wycięte
#     wzdłuż swoich konturów (szpice piór i szczeliny między nimi)
gs = cv2.GaussianBlur(g, (0, 0), 0.6 * K).astype(np.float32)
bh = cv2.morphologyEx(gs, cv2.MORPH_BLACKHAT, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9 * K | 1, 9 * K | 1)))
stroke = ((bh > 20) | (gs < 150)).astype(np.uint8)
n, lab, st, _ = cv2.connectedComponentsWithStats(stroke, 8)
stroke = np.isin(lab, [i for i in range(1, n) if st[i][4] >= 40 * K * K]).astype(np.uint8)
closed = cv2.morphologyEx(stroke, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (8 * K | 1, 8 * K | 1)))
ff = closed.copy(); h, w = ff.shape
cv2.floodFill(ff, np.zeros((h + 2, w + 2), np.uint8), (0, 0), 2)
mask = (ff != 2).astype(np.uint8)
# zamknięte, gładkie i jasne pola bez faktury = prześwit tła (między głową a ramieniem);
# pomijamy wstęgę (y > 780 w skali oryginału) i małe pola (blik na klatce piersiowej)
f = g.astype(np.float32); mu = cv2.blur(f, (6 * K, 6 * K))
sd = np.sqrt(np.maximum(cv2.blur(f * f, (6 * K, 6 * K)) - mu * mu, 0))
n, lab, st, _ = cv2.connectedComponentsWithStats(((mu > 232) & (sd < 6) & (closed == 0) & (mask > 0)).astype(np.uint8), 8)
mask[np.isin(lab, [i for i in range(1, n) if st[i][4] > 1000 * K * K and st[i][1] < 780 * K])] = 0
n, lab, st, _ = cv2.connectedComponentsWithStats(mask, 8)
mask = np.isin(lab, [i for i in range(1, n) if st[i][4] >= 300 * K * K]).astype(np.uint8)
mask = cv2.erode(mask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (K + 1, K + 1)))   # bez jasnej obwódki
g = g.astype(np.uint8)
ys, xs = np.where(mask > 0); pad = 12 * K
x0, y0, x1, y1 = max(xs.min() - pad, 0), max(ys.min() - pad, 0), min(xs.max() + pad, w), min(ys.max() + pad, h)
g = g[y0:y1, x0:x1].astype(np.float32) / 255; mask = mask[y0:y1, x0:x1].astype(np.float32)
# --- rozdzielczość robocza: ~11 px na komórkę rastra
cell_mm = 25.4 / lpi
px_per_mm = 11 / cell_mm
W = int(width_mm * px_per_mm); s = W / g.shape[1]; H = int(g.shape[0] * s)
L = cv2.resize(g, (W, H), interpolation=cv2.INTER_CUBIC)
L = np.clip(L + 0.5 * (L - cv2.GaussianBlur(L, (0, 0), 2 * s)), 0, 1)      # lekko wyostrzone detale
M = cv2.resize(cv2.GaussianBlur(mask, (0, 0), 0.6 * K), (W, H), interpolation=cv2.INTER_LINEAR) > 0.5
# --- raster AM: kropka eliptyczno-okrągła, kąt 22,5°
ang = math.radians(22.5); cp = 11.0
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
u = (xx * math.cos(ang) + yy * math.sin(ang)) / cp * 2 * math.pi
v = (-xx * math.sin(ang) + yy * math.cos(ang)) / cp * 2 * math.pi
spot = (np.cos(u) + np.cos(v)) / 4 + 0.5                            # 0..1
T = np.clip((L - 0.06) / 0.88, 0, 1) ** 1.15                        # biel 0..1 (kompensacja przyrostu punktu)
white = (T > 1 - spot) & M
white |= (L > 0.94) & M                                             # pełna biel bez rastra
white &= ~((L < 0.10))                                              # głęboka czerń bez kropek
print("rozdzielczość robocza", W, "x", H, "px")
path = potrace.Bitmap(~white).trace(turdsize=3, alphamax=1.0, opticurve=True, opttolerance=0.2)  # potracer: kształt = False
k = width_mm / W
f = lambda p: f"{p.x * k:.3f},{p.y * k:.3f}"
d = []
for c in path:
    d.append("M" + f(c.start_point))
    for seg in c.segments:
        d.append(("L" + f(seg.c) + "L" + f(seg.end_point)) if seg.is_corner else ("C" + f(seg.c1) + " " + f(seg.c2) + " " + f(seg.end_point)))
    d.append("Z")
hmm = H * k
open(out, "w").write(f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{width_mm:.2f}mm" height="{hmm:.2f}mm" viewBox="0 0 {width_mm:.3f} {hmm:.3f}">
 <title>Anioł VENI VIDI VICI - czarna koszulka (biały nadruk z półtonami)</title>
 <path id="bialy-nadruk" fill="#FFFFFF" fill-rule="evenodd" d="{"".join(d)}"/>
</svg>
''')
print(f"{out}: {width_mm:.1f} x {hmm:.1f} mm, konturów {len(path)}")
