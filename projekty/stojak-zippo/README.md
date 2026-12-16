# Stojak na zapalniczki Zippo

![Złożenie](zdjecia/render-zlozenie.png)

## Cel
Schodkowy stojak na kolekcję **18 zapalniczek Zippo**: 3 schodki po 6 sztuk.
Inspiracja to drewniany ekspozytor ze schodkami, a podział na płyty pochodzi z mojego szkicu
(`zdjecia/szkic-tomka.webp`).

Cały stojak ma ok. 312 × 96 × 75 mm i nie zmieści się na stole A1 (256 mm), dlatego jest podzielony:
- **2 moduły** (lewy + prawy), każdy po 3 kolumny × 3 schodki = 9 gniazd,
- każdy moduł to **3 płyty** drukowane osobno: podstawa, środek i góra,
- płyty łączą się pionowymi **kołkami Ø6**, a moduły łączą się bokiem dwoma kołkami w podstawach.

| Część | Ilość | Wymiar [mm] | Objętość bryły |
|---|---|---|---|
| `podstawa_L` | 1 | 156 × 96 × 25 | 344 cm³ |
| `podstawa_P` | 1 | 156 × 96 × 25 | 344 cm³ |
| `srodek` | 2 | 156 × 64 × 25 | 220 cm³ |
| `gora` | 2 | 156 × 32 × 25 | 96 cm³ |
| `kolek` (albo kołek meblowy 6×30) | 10 | Ø6 × 30 | — |

Podstawy L i P różnią się tylko stroną z otworami na boczne kołki, bo otwory mają być
od środka, a nie na zewnętrznych bokach.

![Rozstrzelony stojak](zdjecia/render-rozstrzel-calosc.png)

Więcej widoków jest w `zdjecia/`: `render-rozstrzel.png`, `render-rozstrzel-od-spodu.png`,
`render-pusty.png` i `render-bok.png`.

### Dlaczego tak
- **Płyty zamiast jednej bryły schodków:** każda płyta to prosty płaski klocek bez zwisów, drukowany
  bez podpór. Każdy poziom może mieć inny kolor bez wieży czyszczącej AMS. Do tego linia między płytami
  wygląda jak warstwy deski, tak jak na zdjęciu inspiracji.
- **Kołki zamiast samego kleju:** ustawiają płyty dokładnie w miejscu. Klej bez kołków zawsze
  „pływa” przy dociskaniu.
- **Gdzie są kołki:** tam, gdzie żadna płyta nie ma gniazda. Między podstawą a środkiem siedzą
  pod najwyższym schodkiem, a między środkiem a górą siedzą między gniazdami górnego rzędu
  (zostaje ok. 3,5 mm ścianki).
- **Boczne otwory w kształcie łzy:** poziomy okrągły otwór ma u góry zwis prawie 90° i drukuje
  się poszarpany. Czubek łzy ma 45°, więc drukuje się czysto bez podpór.
- **Faza na dole płyt:** kompensuje „stopę słonia”, czyli rozlaną pierwszą warstwę, więc płyty
  przylegają do siebie bez szpary. Faza u góry daje ładny rowek na łączeniu.
- **Schodek 25 mm wysokości / 32 mm głębokości, gniazdo 18 mm:** z każdej zapalniczki widać ok. 39 mm.
  Patrząc z góry pod kątem ok. 25° lub większym, tylny rząd nie chowa się za przednim.

## Materiał
**PLA Matte** (bezpiecznie) albo **PLA Wood**, jeśli ma przypominać drewno. To czysta ekspozycja:
bez obciążeń i bez temperatury, więc PETG/ASA nie mają sensu.
PLA Wood ma w sobie włókna drewna. **Do sprawdzenia na mojej A1 z dyszą 0.4**, czy się nie zapycha.

## Ustawienia druku
Wartości startowe, **do sprawdzenia w Bambu Studio / na wydruku**:

| | |
|---|---|
| Warstwa | 0.2 mm (płyty), 0.12–0.16 mm dla `test` i `kolek` |
| Wypełnienie | 10–15 % gyroid (stojak nic nie dźwiga, a bryły są duże) |
| Ścianki (perymetry) | 3 |
| Orientacja na stole | płyty: spodem na stół, gniazda do góry. Kołki pionowo |
| Podpory | **brak** |
| Uwagi | najpierw wydrukować `test` (ok. 28 cm³ bryły) |

Ile pójdzie filamentu, poda slicer. Bryła wszystkich płyt razem to ok. 1320 cm³, ale przy 15 %
wypełnienia realnie wyjdzie dużo mniej.

## Jak używać pliku
`cad/stojak.scad`. Na górze są zmienne z wymiarami zapalniczki, luzami i układem.
```bash
openscad -D 'czesc="test"' -o stl/test.stl cad/stojak.scad
```
Części: `zlozenie`, `pusty`, `rozstrzel`, `rozstrzel_calosc` (podglądy), `podstawa_L`, `podstawa_P`, `srodek`, `gora`, `kolek`, `test`.

## Rysunek techniczny
`rysunek/stojak-modul-A3.pdf` (i `.png`): rysunek złożeniowy jednego modułu (9 szt.) na A3, w skali 1:1.
Zawiera widok z przodu, widok z góry, przekrój A-A, widok izometryczny, listę części i tabliczkę.
Rzutowanie europejskie (metoda E), czyli widok z góry jest **pod** widokiem z przodu.

Rysunek generuje skrypt, który czyta wymiary ze `stojak.scad`, więc po zmianie parametrów
wystarczy go uruchomić ponownie:
```bash
python3 cad/rysunek.py
```
Potrzebuje `matplotlib`, `pillow` i OpenSCAD (render izometryczny).

![Rysunek](rysunek/stojak-modul-A3.png)

## Status
`szkic`. Model gotowy, nic jeszcze nie wydrukowane.

Stojak jest **na prezent**, więc nie znam wszystkich zapalniczek z kolekcji. Mogą mieć
emblematy, wypukłe grawery albo być w wersji Armor. Dlatego gniazdo ma większy zapas niż przy
zwykłym pasowaniu luźnym:
- wymiary bazowe 39 × 13 × 57 mm (pomiar jednej sztuki, z dokładnością ok. 1 mm),
- luz 1,0 mm na szerokość i 1,4 mm na grubość, czyli gniazdo 40,0 × 14,4 mm.

Więcej luzu dałem na grubość, bo emblemat pogrubia zapalniczkę, a nie poszerza.
Koszt: zapalniczka może się pochylić o ok. 4°.

Kolejność:
0. Najszybciej: `stl/test_gniazdo.3mf`, czyli samo gniazdo w ściankach 3 mm (46 × 20,4 × 20 mm),
   z wymiarem gniazda wytłoczonym z przodu. Służy tylko do sprawdzenia pasowania zapalniczki.
1. Wydrukować `test` i sprawdzić, czy zapalniczka wpada swobodnie i jak bardzo się kiwa.
   Do tego sprawdzić, czy kołek wchodzi w otwór pionowy i poziomy. W razie czego poprawić
   `luz_x`, `luz_y` i `luz_kolka`.
2. Dopiero potem drukować płyty.

## Wnioski
—
