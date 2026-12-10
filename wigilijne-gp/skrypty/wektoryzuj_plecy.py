# Wektoryzacja grafik pleców "Wigilijne Grand Prix 2026" (render 1807x2000, przezroczyste tło, płaskie kolory).
# Zostaje: nazwisko + numer z przecinającym go paskiem (czerwony + biały). Usuwane: napis u góry, linia
# pod nazwiskiem z szachownicą, znaczniki po bokach numeru, linie/FLEXGRAF/napis na dole.
# Każdy kolor = osobna, nazwana warstwa krzywych; warstwy ułożone od spodu (każda niższa warstwa sięga
# pod wyższe), więc między kolorami nie ma szczelin. Zero fontów, zero obrysów, zero masek.
# Użycie: wektoryzuj_plecy.py zrodlo.webp plecy.svg rekaw.svg SZER_PLECY_MM SZER_REKAW_MM
import sys, cv2, numpy as np, potrace
src, out_back, out_sleeve = sys.argv[1:4]
W_BACK_MM, W_SLEEVE_MM = float(sys.argv[4]), float(sys.argv[5])
PALETTE = [  # kolejność = kolejność warstw od spodu
    ("ciemnoczerwony", "#B30400"), ("czerwony", "#E20600"), ("bialy", "#FFFFFF"),
    ("bardzo-jasny", "#EEF1F7"), ("jasnoszary", "#E7EAF2"), ("szary", "#C3CAD6"), ("ciemnoszary", "#93A0B3")]
a = cv2.imread(src, cv2.IMREAD_UNCHANGED)
H, W = a.shape[:2]
alpha = a[:, :, 3].astype(np.float32) / 255
rgb = a[:, :, :3][:, :, ::-1].astype(np.float32)
pal = np.array([[int(h[i:i + 2], 16) for i in (1, 3, 5)] for _, h in PALETTE], np.float32)
lab = np.argmin(((rgb[:, :, None, :] - pal[None, None]) ** 2).sum(-1), axis=2)

# ---------- które kształty zostają
n, cc, st, cen = cv2.connectedComponentsWithStats((alpha > 0.08).astype(np.uint8), 8)
keep_name = np.zeros(n, bool); keep_num = np.zeros(n, bool)
for i in range(1, n):
    x, y, w, h, area = st[i]; cy = cen[i][1]
    if area < 40: continue
    if 180 < cy < 412 and w < 900 and y + h < 430 and y > 170:     # nazwisko (litery, cień, znaki diakrytyczne)
        keep_name[i] = True
    if area > 60000 and 520 < cy < 1560:                          # numer + przecinający go pasek
        keep_num[i] = True
name_m = keep_name[cc]; num_m = keep_num[cc]
print("nazwisko: %d kształtów, numer+pasek: %d" % (keep_name.sum(), keep_num.sum()))

def trace_layers(keep, scale_mm_per_px, x0, y0, SC=2):
    """zwraca listę (nazwa, kolor, d) – każda warstwa to suma kolorów od niej w górę"""
    layers = []
    for k, (name, col) in enumerate(PALETTE):
        hard = ((lab >= k) & keep).astype(np.float32)
        soft = alpha * keep if k == 0 else cv2.GaussianBlur(hard, (0, 0), 0.7) * (alpha > 0.5)
        crop = soft[y0:, x0:]
        big = cv2.resize(crop, None, fx=SC, fy=SC, interpolation=cv2.INTER_CUBIC)
        bm = big >= 0.5
        if bm.sum() < 50: continue
        path = potrace.Bitmap(~bm).trace(  # potracer obrysowuje piksele False
            turdsize=12, alphamax=1.0, opticurve=True, opttolerance=0.15)
        f = lambda p: f"{p.x / SC * scale_mm_per_px:.3f},{p.y / SC * scale_mm_per_px:.3f}"
        d = []
        for c in path:
            d.append("M" + f(c.start_point))
            for s in c.segments:
                if s.is_corner: d.append("L" + f(s.c) + "L" + f(s.end_point))
                else: d.append("C" + f(s.c1) + " " + f(s.c2) + " " + f(s.end_point))
            d.append("Z")
        layers.append((name, col, "".join(d)))
    return layers

def write(out, keep, width_mm, title):
    ys, xs = np.where(keep & (alpha > 0.08))
    pad = 12
    x0, x1, y0, y1 = max(xs.min() - pad, 0), min(xs.max() + pad, W), max(ys.min() - pad, 0), min(ys.max() + pad, H)
    k = np.zeros_like(keep); k[y0:y1, x0:x1] = keep[y0:y1, x0:x1]
    s = width_mm / (x1 - x0)
    layers = trace_layers(k, s, x0, y0)
    wmm, hmm = (x1 - x0) * s, (y1 - y0) * s
    body = "\n".join(f'  <path id="{nm}" fill="{col}" fill-rule="evenodd" d="{d}"/>' for nm, col, d in layers)
    open(out, "w").write(f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{wmm:.2f}mm" height="{hmm:.2f}mm" viewBox="0 0 {wmm:.3f} {hmm:.3f}">
 <title>{title}</title>
 <g id="grafika">
{body}
 </g>
</svg>
''')
    print(out, f"{wmm:.1f} x {hmm:.1f} mm, warstwy: {len(layers)}")

write(out_back, name_m | num_m, W_BACK_MM, "Wigilijne Grand Prix 2026 - plecy")
write(out_sleeve, num_m, W_SLEEVE_MM, "Wigilijne Grand Prix 2026 - rekaw")
