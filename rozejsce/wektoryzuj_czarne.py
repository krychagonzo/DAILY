# Wektoryzacja czarnych grafik na białym tle -> jedna ścieżka krzywych, tło przezroczyste.
# Obraz nakładany na białe tło (kanał alfa), powiększany 4x, lekko wygładzany (usuwa schodki pikseli),
# progowany i obrysowywany potrace.
# Użycie: wektoryzuj.py zrodlo.png wynik.svg KOLOR SZEROKOSC_MM [WYGLADZENIE_PX] [PROG]
import sys, cv2, numpy as np, potrace
src, out, color, width_mm = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
smooth = float(sys.argv[5]) if len(sys.argv) > 5 else 0.6        # w pikselach oryginału
thr = float(sys.argv[6]) if len(sys.argv) > 6 else 128            # próg jasności (wyżej = grubsza kreska)
a = cv2.imread(src, cv2.IMREAD_UNCHANGED).astype(np.float32)
rgb = a[:, :, :3]
if a.shape[2] == 4:
    al = a[:, :, 3:4] / 255; rgb = rgb * al + 255 * (1 - al)      # na białe tło
g = cv2.cvtColor(rgb.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)
SC = 4
big = cv2.resize(g, None, fx=SC, fy=SC, interpolation=cv2.INTER_CUBIC)
if smooth > 0: big = cv2.GaussianBlur(big, (0, 0), smooth * SC)
ink = big < thr
ys, xs = np.where(ink); pad = 10 * SC
x0, y0 = max(xs.min() - pad, 0), max(ys.min() - pad, 0)
x1, y1 = min(xs.max() + pad, ink.shape[1]), min(ys.max() + pad, ink.shape[0])
ink = ink[y0:y1, x0:x1]
path = potrace.Bitmap(~ink).trace(turdsize=12, alphamax=1.1, opticurve=True, opttolerance=0.3)  # potracer: kształt = False
s = width_mm / (x1 - x0)
f = lambda p: f"{p.x * s:.3f},{p.y * s:.3f}"
d = []
for c in path:
    d.append("M" + f(c.start_point))
    for seg in c.segments:
        d.append(("L" + f(seg.c) + "L" + f(seg.end_point)) if seg.is_corner else ("C" + f(seg.c1) + " " + f(seg.c2) + " " + f(seg.end_point)))
    d.append("Z")
wmm, hmm = (x1 - x0) * s, (y1 - y0) * s
name = out.rsplit("/", 1)[-1].rsplit(".", 1)[0]
open(out, "w").write(f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{wmm:.2f}mm" height="{hmm:.2f}mm" viewBox="0 0 {wmm:.3f} {hmm:.3f}">
 <title>{name}</title>
 <path id="grafika" fill="{color}" fill-rule="evenodd" d="{''.join(d)}"/>
</svg>
''')
print(f"{out}: {wmm:.1f} x {hmm:.1f} mm, konturów {len(path)}")
