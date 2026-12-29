# Wersja w PEŁNI RASTROWA na czarną koszulkę: jeden kolor (biały), wszystko z kropek.
#  - postać wycięta maską alfa (BiRefNet, wytnij.py), krawędzie miękko przechodzą w kropki,
#  - jasność * alfa -> wielkość kropki (raster AM, kąt 22,5°); czerń zawsze z koszulki,
#  - żadnych pełnych plam: biel max ~90% pokrycia, najmniejsze kropki odrzucone (drukowalność).
# Użycie: polton_pelny.py przygotowane.png alfa.png wynik.svg SZEROKOSC_MM LPI
import sys, math, cv2, numpy as np, potrace
src, alf, out, width_mm, lpi = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), float(sys.argv[5])
g = cv2.imread(src, 0).astype(np.float32) / 255
a = cv2.imread(alf, 0).astype(np.float32) / 255
ys, xs = np.where(a > 0.05); pad = 40
y0, y1, x0, x1 = max(ys.min() - pad, 0), ys.max() + pad, max(xs.min() - pad, 0), xs.max() + pad
g, a = g[y0:y1, x0:x1], a[y0:y1, x0:x1]
cp = 11.0                                                  # px na komórkę rastra
W = int(width_mm / (25.4 / lpi) * cp); s = W / g.shape[1]; H = int(g.shape[0] * s)
L = cv2.resize(g, (W, H), interpolation=cv2.INTER_CUBIC)
A = cv2.resize(a, (W, H), interpolation=cv2.INTER_CUBIC)
L = np.clip(L + 0.6 * (L - cv2.GaussianBlur(L, (0, 0), 2.5 * s)), 0, 1)   # wyostrzenie detali
V = np.clip(L, 0, 1) * np.clip(A, 0, 1)                                    # biel do wydrukowania
V = np.clip((V - 0.08) / 0.86, 0, 1) ** 1.25 * 0.90                         # krzywa + limit 90%
ang = math.radians(22.5)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
u = (xx * math.cos(ang) + yy * math.sin(ang)) / cp * 2 * math.pi
v = (-xx * math.sin(ang) + yy * math.cos(ang)) / cp * 2 * math.pi
spot = (np.cos(u) + np.cos(v)) / 4 + 0.5
white = V > 1 - spot
print("rozdzielczość robocza", W, "x", H)
tr = potrace.Bitmap(~white).trace(turdsize=6, alphamax=1.0, opticurve=True, opttolerance=0.2)
k = width_mm / W
f = lambda p: f"{p.x * k:.3f},{p.y * k:.3f}"
d = []
for c in tr:
    d.append("M" + f(c.start_point))
    for seg in c.segments:
        d.append(("L" + f(seg.c) + "L" + f(seg.end_point)) if seg.is_corner else ("C" + f(seg.c1) + " " + f(seg.c2) + " " + f(seg.end_point)))
    d.append("Z")
hmm = H * k
open(out, "w").write(f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{width_mm:.2f}mm" height="{hmm:.2f}mm" viewBox="0 0 {width_mm:.3f} {hmm:.3f}">
 <title>Anioł VENI VIDI VICI - czarna koszulka, pełny raster (biały)</title>
 <path id="bialy-nadruk" fill="#FFFFFF" fill-rule="evenodd" d="{"".join(d)}"/>
</svg>
''')
print(f"{out}: {width_mm:.1f} x {hmm:.1f} mm, konturów {len(tr)}")
