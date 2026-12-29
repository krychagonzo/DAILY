# Wycięcie postaci modelem BiRefNet (rembg, lokalnie): dwa przebiegi -
#  zwykły (ostre górne pióra) i na obrazie z gammą 3 (pełne, jasne dolne pióra) - łączone maksimum.
# Wynik: alfa.png (skala jak przygotowane.png). Wymaga: pip install rembg onnxruntime
import cv2, numpy as np
from rembg import new_session, remove
from PIL import Image
g = cv2.imread("przygotowane.png", 0).astype(np.float32) / 255
h, w = g.shape
sess = new_session("birefnet-general")
alphas = []
for gam in (1.0, 3.0):
    x = cv2.resize((g ** gam * 255).astype(np.uint8), (w // 2, h // 2), interpolation=cv2.INTER_AREA)
    m = np.asarray(remove(Image.fromarray(x).convert("RGB"), session=sess, only_mask=True))
    alphas.append(cv2.resize(m, (w, h), interpolation=cv2.INTER_CUBIC).astype(np.float32) / 255)
a = np.maximum(*alphas)
a = np.clip((a - 0.2) / 0.6, 0, 1)                    # wyraźniejsza krawędź
cv2.imwrite("alfa.png", (a * 255).astype(np.uint8))
