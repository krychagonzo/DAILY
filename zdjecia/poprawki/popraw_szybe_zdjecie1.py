# Zdjęcie 1 – poprawka odbicia w szybie (na bazie wyniku Topaza):
#  1. znak drogowy: wyprostowany (obrót o -4° wokół podstawy słupka, żeby słupek i tablica stały pionowo)
#  2. tablica rejestracyjna: zmyślone znaki usunięte – zostaje miękka, nieczytelna tablica z ramką,
#     tak jak wygląda tablica w odbiciu za szybą (nic nie jest dorabiane)
import sys, cv2, numpy as np
topaz, out = sys.argv[1:3]
T = cv2.imread(topaz).astype(np.float32); H, W = T.shape[:2]
R = T.copy()
# --- 1. znak: obrót całego fragmentu wokół podstawy słupka
PIVOT, ANGLE = (551, 1575), -4.0
M = cv2.getRotationMatrix2D(PIVOT, ANGLE, 1.0)
rot = cv2.warpAffine(T, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
m = np.zeros((H, W), np.float32)
cv2.fillPoly(m, [np.array([(468, 1140), (598, 1140), (590, 1585), (500, 1585)], np.int32)], 1.0)
m = cv2.GaussianBlur(m, (0, 0), 7)[..., None]
R = R * (1 - m) + rot * m
# --- 2. tablica: wnętrze bez znaków (mocne rozmycie tylko w środku tablicy, ramka zostaje)
x1, y1, x2, y2 = 520, 1768, 575, 1816
inner = R[y1 - 20:y2 + 20, x1 - 20:x2 + 20].copy()
soft = cv2.GaussianBlur(inner, (0, 0), 3.5)
base = np.median(R[y1:y2, x1:x2].reshape(-1, 3), axis=0)          # kolor tablicy
soft = 0.85 * soft + 0.15 * base                                   # zostaje tylko delikatny ślad znaków
pm = np.zeros(inner.shape[:2], np.float32); cv2.rectangle(pm, (20, 20), (20 + x2 - x1, 20 + y2 - y1), 1.0, -1)
pm = cv2.GaussianBlur(pm, (0, 0), 2)[..., None]
R[y1 - 20:y2 + 20, x1 - 20:x2 + 20] = inner * (1 - pm) + soft * pm
cv2.imwrite(out, np.clip(R, 0, 255).astype(np.uint8))
