# Zdjęcia – powiększenie jakości (Comfy Cloud)

Model: **Topaz Wonder 4** (szablon `api_topaz_image_enhance_wonder4`), powiększenie 2×:
1536×2048 → 3072×4096 px. Generatywne odtworzenie detali z zachowaniem oryginału
(twarz, kolory, kadr bez zmian) – najlepszy do miękkich, skompresowanych zdjęć.

| Folder | Zawartość |
|---|---|
| `00-oryginaly/` | zdjęcia źródłowe (zdjecie1–6) |
| `pelna-rozdzielczosc/` | wynik 3072×4096, JPEG q95 (4:4:4) |
| `instagram/` | 1080×1440 (3:4 – pełna szerokość na Instagramie, bez przycinania), sRGB, lekkie wyostrzenie po zmniejszeniu, JPEG q92 |
| `porownania/` | wycinki 100%: przed / po |

`topaz-2x/` (bezstratne PNG z Comfy, ~22 MB/szt.) nie jest w repozytorium.

Status: wszystkie 6 zdjęć gotowe (koszt ok. 38 kredytów/zdjęcie).

## Poprawka zdjęcia 1 (odbicie w szybie)
Topaz zmyślił w odbiciu tablicę rejestracyjną (nieistniejące znaki) i wygiął znak drogowy.
`poprawki/popraw_szybe_zdjecie1.py` wstawia w tych dwóch miejscach wierne powiększenie oryginału
(odszumienie bloków JPEG + powiększenie + lekkie wyostrzenie), z miękkim przejściem;
reszta szyby (balkony, naklejka „UWAGA MONITORING”) zostaje z Topaza.
Porównanie: `porownania/zdjecie1_szyba_poprawka.jpg`.

## Przegląd zdjęć 2–6 pod kątem zmyśleń
Sprawdzone przed/po: witryny, napisy, dłonie, pierścionki, paznokcie, guziki, buty, graffiti.
Jedyny błąd: lustrzane logo „Florek” w lewej witrynie (zdjęcia 2 i 6) – Topaz zamienił je w
nieistniejące znaki i dorobił linijkę fałszywego tekstu. Poprawione `poprawki/popraw_lokalnie.py`:
- zdjęcie 6: `195,1215,505,1410`
- zdjęcie 2: `195,1245,535,1395`
Porównanie: `porownania/zdjecia2i6_witryna_poprawka.jpg`. Zdjęcia 3, 4, 5 bez zmian.
