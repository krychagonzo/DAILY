# Anioł – VENI VIDI VICI – wersja na CZARNĄ koszulkę

`aniol_veni_vidi_vici_czarna_koszulka.svg`: 280 × 222,6 mm, jeden kolor, biały (#FFFFFF), same krzywe.
- Zadrukowana jest tylko sylwetka rysunku, wycięta po kresce: każde pióro wzdłuż swojego konturu, ze szpicami i szczelinami. Szara mgiełka wokół skrzydeł i prześwit między głową a ramieniem zostają kolorem koszulki.
- Jasne partie to biały tusz. Kreska i cienie to czerń koszulki.
- Półtony: raster AM 40 lpi (kąt 22,5°). Ostre kreski są bez rastra.
- Wstęga: środek był w oryginale ucięty. Został dorysowany od zawinięcia do zawinięcia.
  Pełny napis VENI VIDI VICI jest złożony krojem Cinzel (OFL), ułożony po łuku i zamieniony na krzywe.

Skrypty:
1. `python3 przygotuj.py` – źródło `zrodlo.jpg`. Wyrównuje tło i dorysowuje wstęgę z napisem; wynik to `przygotowane.png`.
2. `python3 polton_czarna_koszulka.py przygotowane.png wynik.svg 280 40 4` – szerokość w mm, liniatura w lpi, skala źródła.

Podglądy: `podglad_czarna_koszulka.png`, `zblizenie_skrzydla.png`, `zblizenie_tors.png`, `zblizenie_wstega.png`.

## Wersja W PEŁNI RASTROWA (zalecana) – `aniol_veni_vidi_vici_pelny_raster.svg`
280 × 221,9 mm, jeden kolor (biały), same krzywe.
- Postać wycięta modelem BiRefNet (`wytnij.py`, maska `alfa.png`): ostre szpice piór i głębokie szczeliny między nimi.
- Całość z kropek: raster AM 35 lpi, kąt 22,5°. Brak pełnych plam (biel maks. ~90% pokrycia). Czerń to wyłącznie koszulka.
- Krawędzie postaci przechodzą miękko w kropki.
Skrypt: `python3 polton_pelny.py przygotowane.png alfa.png wynik.svg 280 35`.
Podglądy: `podglad_pelny_raster.png`, `zblizenie_skrzydla_pelny_raster.png`, `zblizenie_tors_pelny_raster.png`.
