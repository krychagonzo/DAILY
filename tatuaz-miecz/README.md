# Miecz ze skrzydłami i koroną + strzała z piórem – wektory

| Plik | Opis |
|---|---|
| `miecz_strzala_czarny.svg` | jeden kolor (czarny) – kreska, np. szablon / nadruk jednokolorowy |
| `miecz_strzala_3tony.svg` | 3 warstwy tonalne: jasnoszary #B4B4B4, ciemnoszary #666666, czarny – zachowane cieniowanie |
| `podglad.png` | podgląd obu wersji |

Krzywe, bez obrysów, fontów i bitmap; 200 × 253,5 mm (dowolnie skalowalne). Warstwy tonów nazwane
(`id="jasnoszary"` itd.), ułożone od najjaśniejszej – bez szczelin między tonami.
Usunięta przypadkowa plamka nad strzałą (ślad w pliku źródłowym).
Skrypt: `python3 wektoryzuj.py zrodlo.webp wynik.svg jeden|tony 200`

## Wersja na CZARNĄ koszulkę (biały nadruk z półtonami)
`miecz_strzala_czarna_koszulka.svg` – 250 × 317 mm, jeden kolor: biały (#FFFFFF), krzywe.
- zadrukowana tylko sylwetka rysunku (tło wokół zostaje kolorem koszulki),
- jasne partie = biały tusz, ciemna kreska/kreskowanie = czerń koszulki (efekt grawerunku na ciemnym tle),
- szare cieniowanie jako raster AM 40 lpi (kąt 22,5°, kropka okrągła), ostre kreski bez rastra,
- pełna biel i głęboka czerń bez kropek; lekka kompensacja przyrostu punktu.
Podgląd: `podglad_czarna_koszulka.png`, zbliżenie: `zblizenie_czarna_koszulka.png`.
Skrypt: `python3 polton_czarna_koszulka.py zrodlo.webp wynik.svg 250 40` (szerokość mm, liniatura lpi).
