# Wigilijne Grand Prix 2026 – koszulki (wektory do druku)

Wszystkie pliki: SVG, 100% krzywe – zero fontów, zero obrysów (stroke), zero masek, zero bitmap.
Każdy kolor to osobna, nazwana warstwa (`<path id="czerwony">` itd.). Tło przezroczyste – grafiki
na ciemną koszulkę (białe elementy). Wymiary w mm, plik da się dowolnie skalować.

| Folder | Zawartość | Rozmiar |
|---|---|---|
| `plecy/` | nazwisko + numer z przecinającym paskiem (7 zawodników) | 300 mm szer. |
| `rekaw/` | sam numer z paskiem (7 numerów) | 90 mm szer. |
| `przod/logo_gp_2026.svg` | logo Wigilijne Grand Prix 2026 (tarcza) na klatkę | 90 × 90 mm |
| `00-zrodla/` | grafiki źródłowe od klienta | |

Plecy: z grafik źródłowych usunięto napis u góry, linię i szachownicę pod nazwiskiem, znaczniki obok
numeru, linie pod numerem, FLEXGRAF i napis na dole (`skrypty/wektoryzuj_plecy.py`).

Paleta: biały #FFFFFF, czerwony #E20600, ciemnoczerwony #B30400, jasnoszary #E7EAF2,
bardzo jasny #EEF1F7, szary #C3CAD6, ciemnoszary #93A0B3.

Logo GP: odtworzone w wersji z podglądu (szachownica, róża wiatrów, strzałki przy 2026), geometria
tarczy z `00-zrodla/rekaw_logo_oryginal.svg`, napisy krojem Open Sans Condensed ExtraBold Italic
(licencja OFL, `fonty/`) zamienionym na krzywe (`skrypty/logo_gp.py`).

**Do zrobienia:** przód = logo GP + sponsorzy pod spodem – czeka na oryginalne pliki logotypów
(FLEXGRAF, STALLOFT, BARBER-INK, FryDay, SCALOVA).
