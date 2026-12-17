# Stojak na zapalniczki Zippo

![Stojak na 9 szt.](zdjecia/render-9szt.png)

## Cel
Schodkowy stojak na **9 zapalniczek Zippo** (3 schodki po 3 sztuki), na prezent.
Inspiracją był drewniany ekspozytor ze schodkami, a podział na płyty pochodzi z mojego szkicu
(`zdjecia/szkic-tomka.webp`).

Stojak (156 × 96 × 75 mm) to **3 płyty** drukowane osobno: podstawa, środek i góra.
Płyty łączą się pionowymi **kołkami Ø6**.

| Część | Ilość | Wymiar [mm] | Objętość bryły |
|---|---|---|---|
| `podstawa` | 1 | 156 × 96 × 25 | 342 cm³ |
| `srodek` | 1 | 156 × 64 × 25 | 217 cm³ |
| `gora` | 1 | 156 × 32 × 25 | 93 cm³ |
| `kolek` (albo kołek meblowy 6×30) | 4 | Ø6 × 30 | — |

**Opcja 18 szt.:** dwa takie moduły obok siebie. Zamiast `podstawa` drukuje się `podstawa_L`
i `podstawa_P`, które mają po dwa boczne otwory na kołki łączące moduły (otwory od środka, nie na
zewnętrznych bokach). Środki i góry są takie same, a kołków trzeba 4 + 4 + 2.
Wersji na 9 szt. nie da się później dopiąć do drugiego modułu, bo jej podstawa nie ma bocznych otworów.

![Rozstrzelony moduł](zdjecia/render-rozstrzel.png)

Więcej widoków jest w `zdjecia/` (`render-rozstrzel-od-spodu.png`, `render-bok.png`, a dla
wersji 18 szt. `render-zlozenie.png` i `render-rozstrzel-calosc.png`).

### Dlaczego tak
- **Płyty zamiast jednej bryły schodków:** każda płyta to prosty płaski klocek bez zwisów, drukowany
  bez podpór. Linia między płytami wygląda jak warstwy deski, tak jak na zdjęciu inspiracji.
- **Kołki zamiast samego kleju:** ustawiają płyty dokładnie w miejscu. Klej bez kołków zawsze
  „pływa” przy dociskaniu.
- **Gdzie są kołki:** tam, gdzie żadna płyta nie ma gniazda. Między podstawą a środkiem siedzą
  pod najwyższym schodkiem, a między środkiem a górą siedzą między gniazdami górnego rzędu
  (zostaje ok. 3 mm ścianki).
- **Boczne otwory w kształcie łzy** (tylko w wersji 18 szt.): poziomy okrągły otwór ma u góry zwis
  prawie 90° i drukuje się poszarpany. Czubek łzy ma 45°, więc drukuje się czysto bez podpór.
- **Faza na dole płyt:** kompensuje „stopę słonia”, czyli rozlaną pierwszą warstwę, więc płyty
  przylegają do siebie bez szpary. Faza u góry daje ładny rowek na łączeniu.
- **Schodek 25 mm wysokości / 32 mm głębokości, gniazdo 18 mm:** z każdej zapalniczki widać ok. 39 mm.
  Patrząc z góry pod kątem ok. 25° lub większym, tylny rząd nie chowa się za przednim.

### Gniazdo
Stojak jest na prezent, więc nie znam wszystkich zapalniczek z kolekcji (mogą mieć emblematy,
grawery albo być w wersji Armor). Dlatego gniazdo ma większy zapas niż przy zwykłym pasowaniu luźnym:
- wymiary bazowe 39 × 13 × 57 mm (pomiar jednej sztuki, z dokładnością ok. 1 mm),
- luz 1,0 mm na szerokość i 1,4 mm na grubość, czyli **gniazdo 40,0 × 14,4 mm**.

Więcej luzu dałem na grubość, bo emblemat pogrubia zapalniczkę, a nie poszerza.

## Materiał
**PLA Matte** (bezpiecznie) albo **PLA Wood**, jeśli ma przypominać drewno. To czysta ekspozycja:
bez obciążeń i bez temperatury, więc PETG/ASA nie mają sensu.
PLA Wood ma w sobie włókna drewna. **Do sprawdzenia na mojej A1 z dyszą 0.4**, czy się nie zapycha.

## Ustawienia druku
Wartości startowe, **do sprawdzenia w Bambu Studio / na wydruku**:

| | |
|---|---|
| Warstwa | 0.2 mm |
| Wypełnienie | 10–15 % gyroid (stojak nic nie dźwiga, a bryły są duże) |
| Ścianki (perymetry) | 3 |
| Orientacja na stole | płyty spodem na stół, gniazda do góry; kołki pionowo |
| Podpory | **brak** |

Gotowy komplet na jeden stół A1 to `stl/stojak-9szt-komplet.3mf`: 3 płyty i 5 kołków
(1 zapasowy). Każda część jest osobnym obiektem z nazwą.

![Rozkład na stole](zdjecia/render-plyta-A1.png)

**Kolory a AMS:** jeśli każdy schodek ma mieć inny kolor, **nie drukuj wszystkiego naraz**.
Podstawa i środek mają te same wysokości warstw, więc AMS zmieniałby filament na każdej warstwie,
czyli ok. 125 razy, a każda zmiana to odpad na wieżę czyszczącą. Lepiej każdą płytę na osobnej
płycie roboczej (w Bambu Studio: prawy klik na obiekt → przenieś na nową płytę). Przy jednym
kolorze drukujesz cały komplet naraz.

Ile pójdzie filamentu i ile to potrwa, poda slicer.

## Jak używać plików
`cad/stojak.scad`: na górze są zmienne z wymiarami zapalniczki, luzami i układem.
```bash
openscad -D 'czesc="podstawa"' -o stl/podstawa.stl cad/stojak.scad
```
Części: `podstawa`, `srodek`, `gora`, `kolek`, `test`, `test_gniazdo`, a do wersji 18 szt.
`podstawa_L` i `podstawa_P`. Podglądy: `modul9`, `rozstrzel`, `zlozenie`, `pusty`, `rozstrzel_calosc`.

Komplet 3MF składa skrypt (z gotowych STL-i):
```bash
python3 cad/plyta_3mf.py
```

## Rysunek techniczny
`rysunek/stojak-modul-A3.pdf` (i `.png`): rysunek złożeniowy stojaka na 9 szt., A3, skala 1:1.
Zawiera widok z przodu, widok z góry, przekrój A-A, widok izometryczny, listę części i tabliczkę.
Rzutowanie europejskie (metoda E), czyli widok z góry jest **pod** widokiem z przodu.

Rysunek generuje skrypt, który czyta wymiary ze `stojak.scad`:
```bash
python3 cad/rysunek.py
```
Potrzebuje `matplotlib`, `pillow` i OpenSCAD (render izometryczny). Przełącznik `BOCZNE = True`
na górze skryptu rysuje podstawę L do wersji 18 szt.

![Rysunek](rysunek/stojak-modul-A3.png)

## Status
`gniazdo sprawdzone`. Płyty jeszcze nie wydrukowane.

- [x] Wymiary zapalniczki: 39 × 13 × 57 mm.
- [x] Próbka `test_gniazdo` (gniazdo 40 × 14,4): **pasuje**.
- [ ] Druk płyt i kołków, sprawdzenie, czy kołki dobrze siedzą w otworach (`luz_kolka = 0,2`).
- [ ] Złożenie i zdjęcia do `zdjecia/`.

## Wnioski
- **2026-12-17, test gniazda 40 × 14,4 mm:** zapalniczka (39 × 13) siedzi z minimalnym luzem
  i nie wypada. Wymiary gniazda zostają bez zmian. Pasowanie kołków jeszcze nie sprawdzone.
