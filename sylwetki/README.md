# Sylwetki i grafiki sportowe – wektory

7 grafik: biegacz, taniec (5 postaci), 3 piłkarzy w biegu, piłkarze ukosem, piłkarz z piłką,
goryl ze sztangą, „Theory of Evolution”.

| Folder | Zawartość |
|---|---|
| `czarne/` | czarne kształty, tło przezroczyste – na jasne podłoże |
| `biale/` | to samo w bieli – na ciemną koszulkę |
| `00-zrodla/` | grafiki źródłowe |

Każdy plik: jedna ścieżka krzywych, bez obrysów, fontów i bitmap; szerokość 250 mm (dowolnie skalowalne).
„Theory of Evolution” w źródle nie miało wygładzonych krawędzi – schodki pikseli wygładzone,
postrzępiony styl liter zachowany.
Skrypt: `python3 wektoryzuj.py zrodlo.png wynik.svg "#000000" 250 [wygładzenie_px]`
