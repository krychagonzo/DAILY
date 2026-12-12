# Wektoryzacja grafiki "czaszka z talerzem 20 kg": białe kształty (z fakturą) na przezroczystym tle.
# Powiększenie 3x + próg + potrace; pojedyncze drobinki szumu z czarnego tła są pomijane.
# Użycie: wektoryzuj_czaszke.py zrodlo.png wynik.svg KOLOR SZEROKOSC_MM
import sys, cv2, numpy as np, potrace
src, out, color, width_mm = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
g = cv2.cvtColor(cv2.imread(src)[:, :, :3], cv2.COLOR_BGR2GRAY).astype(np.float32)
SC = 3
big = cv2.resize(g, None, fx=SC, fy=SC, interpolation=cv2.INTER_CUBIC)
ink = big >= 128                                   # biel = kształt
ys, xs = np.where(ink); pad = 20 * SC
x0, y0 = max(xs.min() - pad, 0), max(ys.min() - pad, 0)
x1, y1 = min(xs.max() + pad, ink.shape[1]), min(ys.max() + pad, ink.shape[0])
ink = ink[y0:y1, x0:x1]
path = potrace.Bitmap(~ink).trace(turdsize=4, alphamax=1.0, opticurve=True, opttolerance=0.2)  # potracer: kształt = False
s = width_mm / (x1 - x0)
f = lambda p: f"{p.x * s:.3f},{p.y * s:.3f}"
d = []
for c in path:
    d.append("M" + f(c.start_point))
    for seg in c.segments:
        d.append(("L" + f(seg.c) + "L" + f(seg.end_point)) if seg.is_corner else ("C" + f(seg.c1) + " " + f(seg.c2) + " " + f(seg.end_point)))
    d.append("Z")
wmm, hmm = (x1 - x0) * s, (y1 - y0) * s
open(out, "w").write(f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{wmm:.2f}mm" height="{hmm:.2f}mm" viewBox="0 0 {wmm:.3f} {hmm:.3f}">
 <title>Czaszka z talerzem 20 kg</title>
 <path id="grafika" fill="{color}" fill-rule="evenodd" d="{''.join(d)}"/>
</svg>
''')
print(out, f"{wmm:.1f} x {hmm:.1f} mm, konturów: {len(path)}")
