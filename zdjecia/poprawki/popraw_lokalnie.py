# Lokalna poprawka miejsc, w których Topaz zmyślił treść (napisy, tablice, znaki):
# w podanych prostokątach wstawia wierne powiększenie oryginału (odszumienie bloków JPEG,
# powiększenie, lekkie wyostrzenie) z miękkim przejściem; reszta zdjęcia zostaje z Topaza.
# Użycie: popraw_lokalnie.py oryginal.jpg topaz.png wynik.png x1,y1,x2,y2 [x1,y1,x2,y2 ...]
import sys, cv2, numpy as np
orig, topaz, out = sys.argv[1:4]
T = cv2.imread(topaz).astype(np.float32); H, W = T.shape[:2]
src = cv2.fastNlMeansDenoisingColored(cv2.imread(orig), None, 4, 4, 7, 21)
O = cv2.bilateralFilter(cv2.resize(src, (W, H), interpolation=cv2.INTER_CUBIC), 9, 12, 5).astype(np.float32)
O = np.clip(O + 0.8 * (O - cv2.GaussianBlur(O, (0, 0), 1.6)), 0, 255)
m = np.zeros((H, W), np.float32)
for r in sys.argv[4:]:
    x1, y1, x2, y2 = map(int, r.split(",")); cv2.rectangle(m, (x1, y1), (x2, y2), 1.0, -1)
m = cv2.GaussianBlur(m, (0, 0), 12)[..., None]
cv2.imwrite(out, np.clip(T * (1 - m) + O * m, 0, 255).astype(np.uint8))
