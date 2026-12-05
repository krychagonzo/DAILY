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
`poprawki/popraw_szybe_zdjecie1.py` wstawia w tych dwóch miejscach (znak ze słupkiem, samochód z tablicą)
wierne, niepoprawiane przez AI powiększenie oryginału (odszumienie bloków JPEG + powiększenie +
lekkie wyostrzenie), z miękkim przejściem; reszta zdjęcia zostaje z Topaza.
Porównanie: `porownania/zdjecie1_szyba_poprawka.jpg`. 

## Poprawka zdjęcia 2 (odbicia w witrynach)
W obie witryny (lewą i prawą) wstawione wierne, niepoprawiane przez AI powiększenie oryginału;
złote ramy i reszta zdjęcia z Topaza. Polecenie:
`python3 poprawki/popraw_lokalnie.py 00-oryginaly/zdjecie2.jpg topaz-2x/zdjecie2.png wynik.png "-20,-20;478,-20;480,372;542,1662;-20,1662" "2385,-20;3092,-20;3092,1652;2340,1652"`
Porównanie: `porownania/zdjecie2_odbicia_poprawka.jpg`.

## Poprawka zdjęcia 6 (odbicia w witrynach)
Jak w zdjęciu 2 – obie witryny z niepoprawianego oryginału, ramy i reszta z Topaza:
`python3 poprawki/popraw_lokalnie.py 00-oryginaly/zdjecie6.jpg topaz-2x/zdjecie6.png wynik.png "-20,-20;535,-20;536,305;600,1646;-20,1646" "2456,-20;3092,-20;3092,1646;2408,1646"`
Porównanie: `porownania/zdjecie6_odbicia_poprawka.jpg`.

## Przegląd zdjęć 2–6 pod kątem zmyśleń
Sprawdzone przed/po: witryny, napisy, dłonie, pierścionki, paznokcie, guziki, buty, graffiti.
Lustrzane logo „Florek” w witrynie (zdjęcia 2 i 6) zostaje w wersji z Topaza – zaakceptowane.
Zdjęcia 3, 4 i 5 są bez poprawek. `poprawki/popraw_lokalnie.py` zostaje jako narzędzie do lokalnych
poprawek (prostokąty `x1,y1,x2,y2` w układzie 3072×4096).
