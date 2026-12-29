# Przygotowanie źródła: wyrównanie szarego tła do bieli, dołożenie miejsca u dołu
# i przerysowanie środkowej części wstęgi (w oryginale ucięta) z pełnym napisem VENI VIDI VICI.
# Wynik: przygotowane.png (skala x4 względem oryginału).
import cv2, numpy as np, math
from PIL import Image, ImageDraw, ImageFont
g = cv2.imread("zrodlo.jpg", 0).astype(np.float32)
# --- tło (gradient) -> biel: szacunek tła = zamknięcie morfologiczne + rozmycie
bg = cv2.morphologyEx(g, cv2.MORPH_CLOSE, np.ones((41, 41), np.uint8))
bg = cv2.GaussianBlur(bg, (0, 0), 25)
g = np.clip(g / bg * 255 * 1.02, 0, 255)
PAD = 60
g = np.vstack([g, np.full((PAD, g.shape[1]), 255, np.float32)])
SC = 4
G = cv2.resize(g, None, fx=SC, fy=SC, interpolation=cv2.INTER_CUBIC)
H, W = G.shape
# --- geometria wstęgi (współrzędne oryginału)
# od zawinięcia lewego (x≈258) do prawego (x≈561) - zawinięcia zostają z oryginału
from scipy.interpolate import CubicSpline
X0, XC, X1 = 257, 410, 561
kx = [250, 300, 345, 410, 475, 515, 568]
T = CubicSpline(kx, [822, 814, 822, 841, 824, 811, 819])     # górna krawędź
B = CubicSpline(kx, [847, 847, 860, 884, 861, 843, 837])     # dolna krawędź
Md = lambda x: (T(x, 1) + B(x, 1)) / 2
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32) / SC
inside = (xx >= X0) & (xx <= X1) & (yy >= T(xx)) & (yy <= B(xx))
# pas pod starą wstęgą (resztki uciętych liter) - wymazujemy
below = (xx >= X0 - 4) & (xx <= X1 + 4) & (yy > B(xx)) & (yy < 870)
G[below] = 255
# wypełnienie: jasne z delikatną fakturą jak na końcach wstęgi
rng = np.random.default_rng(7)
noise = cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 1.6 * SC)
noise = noise / noise.std()
tex = 246 - 9 * np.clip(noise, 0, None)
specks = (cv2.GaussianBlur(rng.random((H, W)).astype(np.float32), (0, 0), 0.7 * SC) > 0.62)
tex[specks] -= 85
# cień przy krawędziach (wstęga wygięta)
t = np.clip((yy - T(xx)) / (B(xx) - T(xx) + 1e-3), 0, 1)
tex -= 30 * np.exp(-((t) / 0.10) ** 2) + 22 * np.exp(-((1 - t) / 0.08) ** 2)
G[inside] = np.clip(tex[inside], 0, 255)
# kontury: górny i dolny łuk
img = Image.fromarray(np.clip(G, 0, 255).astype(np.uint8))
d = ImageDraw.Draw(img)
xs = np.linspace(X0, X1, 400)
d.line([(x * SC, T(x) * SC) for x in xs], fill=25, width=int(2.4 * SC), joint="curve")
d.line([(x * SC, B(x) * SC) for x in xs], fill=25, width=int(2.4 * SC), joint="curve")
# końce wstęgi: lekko wygięte krawędzie zawinięć + cień przy zawinięciu
for xe, sgn in ((X0, 1), (X1, -1)):
    ys_ = np.linspace(float(T(xe)), float(B(xe)), 60)
    u = (ys_ - ys_[0]) / (ys_[-1] - ys_[0])
    pts = [((xe - sgn * 3.2 * math.sin(math.pi * uu) + sgn * 1.5 * uu) * SC, yv * SC) for uu, yv in zip(u, ys_)]
    shade = Image.new("L", img.size, 0); ds = ImageDraw.Draw(shade)
    for k in range(10):
        ds.line([(px + sgn * k * 0.6 * SC, py) for px, py in pts], fill=int(70 * (1 - k / 10)), width=int(0.8 * SC))
    arr = np.asarray(img).astype(np.float32) - np.asarray(shade).astype(np.float32) * inside
    img = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(img)
    d.line(pts, fill=25, width=int(2.4 * SC), joint="curve")
# napis po łuku (środek pasa), każda litera obrócona wg stycznej
txt = "VENI VIDI VICI"
font = ImageFont.truetype("Cinzel.ttf", int(22 * SC)); font.set_variation_by_axes([560])
M = lambda x: (T(x) + B(x)) / 2 + 1.0
# długość łuku -> rozmieszczenie
xsd = np.linspace(X0, X1, 4000); ys = M(xsd)
s = np.concatenate([[0], np.cumsum(np.hypot(np.diff(xsd), np.diff(ys)))])
track = 1.6 * SC
widths = [font.getlength(ch) + (track if ch != " " else 0) for ch in txt]
total = sum(widths) - track
s_mid = np.interp(XC + 0, xsd, s)
pos = s_mid * SC - total / 2
for ch, wdt in zip(txt, widths):
    sc_ = (pos + (wdt - track) / 2) / SC
    x = np.interp(sc_, s, xsd); y = M(x)
    ang = math.degrees(math.atan(Md(x)))
    if ch != " ":
        L = Image.new("L", (int(60 * SC), int(60 * SC)), 0)
        ImageDraw.Draw(L).text((L.width / 2, L.height / 2), ch, font=font, fill=255, anchor="mm")
        L = L.rotate(-ang, resample=Image.BICUBIC)
        img.paste(Image.new("L", L.size, 20), (int(x * SC - L.width / 2), int(y * SC - L.height / 2)), L)
    pos += wdt
img.save("przygotowane.png")
print("zapisano przygotowane.png", img.size)
