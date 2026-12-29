# Wektoryzacja ilustracji (miecz ze skrzydłami i koroną + strzała z piórem).
# Tryb "jeden": jedna czarna ścieżka (próg jasności).
# Tryb "tony": 3 warstwy tonalne ułożone od najjaśniejszej (każda niższa sięga pod ciemniejsze) –
#   jasnoszary (<205), ciemnoszary (<145), czarny (<85); bez szczelin między tonami.
# Użycie: wektoryzuj.py zrodlo wynik.svg jeden|tony SZEROKOSC_MM
import sys, cv2, numpy as np, potrace
src, out, mode, width_mm = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4])
a = cv2.imread(src, cv2.IMREAD_UNCHANGED).astype(np.float32)
rgb = a[:, :, :3]
if a.shape[2] == 4:
    al = a[:, :, 3:4] / 255; rgb = rgb * al + 255 * (1 - al)          # na białe tło
g = cv2.cvtColor(rgb.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32)
# drobne, odosobnione plamki (np. ślad nad strzałą) – nie są częścią rysunku
n, lab, st, _ = cv2.connectedComponentsWithStats((g < 205).astype(np.uint8), 8)
big_m = np.isin(lab, [i for i in range(1, n) if st[i][4] >= 400])
near = cv2.dilate(big_m.astype(np.uint8), np.ones((15, 15), np.uint8)) > 0
for i in range(1, n):
    if st[i][4] < 400 and not near[lab == i].any(): g[lab == i] = 255
SC = 3
big = cv2.GaussianBlur(cv2.resize(g, None, fx=SC, fy=SC, interpolation=cv2.INTER_CUBIC), (0, 0), 0.35 * SC)
layers = [("czarny", "#000000", 112)] if mode == "jeden" else \
         [("jasnoszary", "#B4B4B4", 205), ("ciemnoszary", "#666666", 145), ("czarny", "#000000", 85)]
ys, xs = np.where(big < max(t for _, _, t in layers)); pad = 10 * SC
x0, y0 = max(xs.min() - pad, 0), max(ys.min() - pad, 0)
x1, y1 = min(xs.max() + pad, big.shape[1]), min(ys.max() + pad, big.shape[0])
crop = big[y0:y1, x0:x1]
s = width_mm / (x1 - x0)
f = lambda p: f"{p.x * s:.3f},{p.y * s:.3f}"
paths = []
for name, col, thr in layers:
    ink = crop < thr
    tr = potrace.Bitmap(~ink).trace(turdsize=6, alphamax=1.0, opticurve=True, opttolerance=0.2)  # potracer: kształt = False
    d = []
    for c in tr:
        d.append("M" + f(c.start_point))
        for seg in c.segments:
            d.append(("L" + f(seg.c) + "L" + f(seg.end_point)) if seg.is_corner else ("C" + f(seg.c1) + " " + f(seg.c2) + " " + f(seg.end_point)))
        d.append("Z")
    paths.append(f'  <path id="{name}" fill="{col}" fill-rule="evenodd" d="{"".join(d)}"/>')
    print(f"  warstwa {name}: {len(tr)} konturów")
wmm, hmm = (x1 - x0) * s, (y1 - y0) * s
open(out, "w").write(f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{wmm:.2f}mm" height="{hmm:.2f}mm" viewBox="0 0 {wmm:.3f} {hmm:.3f}">
 <title>Miecz ze skrzydłami i strzała z piórem</title>
{chr(10).join(paths)}
</svg>
''')
print(f"{out}: {wmm:.1f} x {hmm:.1f} mm")
