# Zdjęcie 1: w odbiciu w szybie Topaz "wymyślił" tablicę rejestracyjną i wygiął znak drogowy.
# W tych miejscach wstawiamy wierne powiększenie oryginału (Lanczos + lekkie wyostrzenie),
# reszta szyby (balkony, naklejka) zostaje z Topaza. Maska z miękkim przejściem.
import sys, cv2, numpy as np
orig, topaz, out, mask_out = sys.argv[1:5]
T = cv2.imread(topaz).astype(np.float32)
H, W = T.shape[:2]
src = cv2.imread(orig)
src = cv2.fastNlMeansDenoisingColored(src, None, 4, 4, 7, 21)     # usuwa bloki kompresji JPEG
O = cv2.resize(src, (W, H), interpolation=cv2.INTER_CUBIC)
O = cv2.bilateralFilter(O, 9, 12, 5).astype(np.float32)           # wygładza schodki po powiększeniu
blur = cv2.GaussianBlur(O, (0, 0), 1.6)
O = np.clip(O + 0.8 * (O - blur), 0, 255)                     # lekkie wyostrzenie
# tylko dwa miejsca, gdzie Topaz zmyślił treść: znak drogowy ze słupkiem i samochód z tablicą
m = np.zeros((H, W), np.float32)
cv2.rectangle(m, (455, 1150), (650, 1590), 1.0, -1)          # znak + słupek
cv2.rectangle(m, (455, 1690), (585, 1990), 1.0, -1)          # samochód + tablica (do krawędzi płaszcza)
glass = np.zeros((H, W), np.float32)
cv2.fillPoly(glass, [np.array([(292, 70), (685, 70), (800, 2075), (445, 2095)], np.int32)], 1.0)
m *= cv2.erode(glass, np.ones((29, 29), np.uint8))           # nie wychodzi poza szybę
m = cv2.GaussianBlur(m, (0, 0), 12)[..., None]                 # miękkie przejście
R = T * (1 - m) + O * m
cv2.imwrite(out, np.clip(R, 0, 255).astype(np.uint8))
cv2.imwrite(mask_out, (m[..., 0] * 255).astype(np.uint8))
