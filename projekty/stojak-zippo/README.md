# Stojak na zapalniczki Zippo

![Stojak na 18 szt.](zdjecia/render-18szt.png)

## Cel
Schodkowy stojak na **18 zapalniczek Zippo**, na prezent. Inspiracją był drewniany ekspozytor
ze schodkami, a podział na płyty i rozmieszczenie gniazd pochodzą z moich szkiców
(`zdjecia/szkic-tomka.webp`).

Stojak to **3 moduły obok siebie** (razem ok. 468 × 96 × 75 mm). Każdy moduł ma 3 schodki,
a liczba gniazd zmienia się na zmianę:

| Moduł | Przód (najniżej) | Środek | Tył (najwyżej) |
|---|---|---|---|
| lewy | 3 | 2 | 1 |
| środkowy | 1 | 2 | 3 |
| prawy | 3 | 2 | 1 |

![Widok z góry](zdjecia/render-18szt-z-gory.png)

Rząd 2-gniazdowy wypada dokładnie **między** gniazdami rzędu 3-gniazdowego (na mijankę).
Dzięki temu tylna zapalniczka nie stoi w linii za przednią, więc widać ją od frontu w całości,
a nie tylko wystający czubek.

Każdy moduł to **3 płyty** drukowane osobno (podstawa, środek i góra) połączone pionowymi
**kołkami Ø6**. Moduły łączą się bokiem 2 kołkami w podstawach.

| Część | Ilość | Gniazda | Wymiar [mm] |
|---|---|---|---|
| `podstawa_lewa` | 1 | 3 | 156 × 96 × 25, otwory boczne po prawej |
| `podstawa_srodkowa` | 1 | 1 | 156 × 96 × 25, otwory boczne po obu stronach |
| `podstawa_prawa` | 1 | 3 | 156 × 96 × 25, otwory boczne po lewej |
| `srodek_2` | 3 | 2 | 156 × 64 × 25 |
| `gora_1_emblemat` | 2 | 1 schodkowe (E) | 156 × 32 × 25 |
| `gora_3` | 1 | 3 | 156 × 32 × 25 |
| `kolek` (albo kołek meblowy 6×30) | 16 | — | Ø6 × 30 (12 pionowych + 4 boczne) |

![Rozstrzelony stojak](zdjecia/render-18szt-rozstrzel.png)

**Wersja 9 szt.** (jeden moduł 3-3-3, bez otworów bocznych) dalej jest w pliku: `modul9`,
`podstawa`, `srodek`, `gora`, a komplet do druku to `stl/stojak-9szt-komplet.3mf`.

### Dlaczego tak
- **Płyty zamiast jednej bryły schodków:** każda płyta to prosty płaski klocek bez zwisów, drukowany
  bez podpór. Linia między płytami wygląda jak warstwy deski, tak jak na zdjęciu inspiracji.
- **Kołki zamiast samego kleju:** ustawiają płyty dokładnie w miejscu. Klej bez kołków zawsze
  „pływa” przy dociskaniu.
- **Gdzie są kołki:** tam, gdzie żadna płyta nie ma gniazda. Między podstawą a środkiem siedzą
  pod najwyższym schodkiem. Między środkiem a górą siedzą w osi gniazd górnego schodka, ale obok
  gniazd. Model ma asercję, która przerywa eksport, gdyby przy innym układzie kołek trafił w gniazdo.
  Sprawdziłem ją kontrolą pozytywną: układ z 2 gniazdami na górze faktycznie ją wywala.
- **Boczne otwory w kształcie łzy:** poziomy okrągły otwór ma u góry zwis prawie 90° i drukuje
  się poszarpany. Czubek łzy ma 45°, więc drukuje się czysto bez podpór.
- **Faza na dole płyt:** kompensuje „stopę słonia”, czyli rozlaną pierwszą warstwę, więc płyty
  przylegają do siebie bez szpary. Faza u góry daje ładny rowek na łączeniu.
- **Schodek 25 mm wysokości / 32 mm głębokości, gniazdo 18 mm:** z każdej zapalniczki widać ok. 39 mm.

### Gniazdo
Stojak jest na prezent, więc nie znam wszystkich zapalniczek z kolekcji (mogą mieć emblematy,
grawery albo być w wersji Armor). Dlatego gniazdo ma większy zapas niż przy zwykłym pasowaniu luźnym:
- wymiary bazowe 39 × 13 × 57 mm (pomiar jednej sztuki, z dokładnością ok. 1 mm),
- luz 1,0 mm na szerokość i 1,4 mm na grubość, czyli **gniazdo 40,0 × 14,4 mm**,
- sprawdzone próbką `test_gniazdo` (wynik w Wnioskach).

### Gniazda E: zapalniczki z wypukłym wzorem
Dwie zapalniczki z kolekcji mają wypukły wzór, który zaczyna się **2 mm nad spodem**. W zwykłym
gnieździe wzór oparłby się o krawędź i zapalniczka nie weszłaby na pełne 18 mm. Dlatego dwa najwyższe
pojedyncze gniazda (górne schodki modułu lewego i prawego, płyta `gora_1_emblemat`) są **schodkowe**:
- dolne 2 mm mają zwykły wymiar 40 × 14,4, więc trzymają spód zapalniczki w miejscu,
- wyżej gniazdo jest poszerzone na wzór (`emblemat_grub` + luz 0,6).

Zapalniczka wchodzi na pełną głębokość i stoi tak samo stabilnie jak w zwykłym gnieździe.
Płytkie gniazdo 2 mm odpadło, bo Zippo ma środek ciężkości ok. 28 mm nad spodem i stałoby
praktycznie jak na gołym blacie. Półka stopnia jest skierowana do góry, więc drukuje się bez podpór.

![Gniazdo schodkowe w przekroju](zdjecia/render-gniazdo-emblemat.png)

**Do zmierzenia:** `emblemat_grub` (grubość zapalniczki razem ze wzorem) i `emblemat_szer`
(szerokość w miejscu wzoru). Teraz w modelu są wartości zgadywane: 16,0 i 39,0 mm.
Po pomiarze wpisz je w `stojak.scad`, przeeksportuj `gora_1_emblemat` i sprawdź próbką
`test_gniazdo_emblemat` (ma wytłoczony wymiar „E …”).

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

Pliki do Bambu Studio (sama geometria, a drukarkę, filament i proces wybierasz po otwarciu).
Jeden plik to jeden stół A1, a każda część jest osobnym obiektem z nazwą:
- `stl/stojak18-modul-lewy.3mf`: 3 płyty + 5 kołków (1 zapasowy),
- `stl/stojak18-modul-srodkowy.3mf`: 3 płyty + 9 kołków (w tym 4 boczne do łączenia modułów),
- `stl/stojak18-modul-prawy.3mf`: 3 płyty + 5 kołków.

**Kolory a AMS:** jeśli każdy schodek ma mieć inny kolor, **nie drukuj modułu naraz**.
Podstawa i środek mają te same wysokości warstw, więc AMS zmieniałby filament na każdej warstwie,
czyli ok. 125 razy, a każda zmiana to odpad na wieżę czyszczącą. Lepiej każdą płytę na osobnej
płycie roboczej (w Bambu Studio: prawy klik na obiekt → przenieś na nową płytę). Przy jednym
kolorze drukujesz cały moduł naraz.

Ile pójdzie filamentu i ile to potrwa, poda slicer.

## Jak używać plików
`cad/stojak.scad`: na górze są zmienne z wymiarami zapalniczki, luzami i układem. Liczby gniazd
na schodkach to `uklad_A = [3, 2, 1]` i `uklad_B = [1, 2, 3]` (przód, środek, tył).
```bash
openscad -D 'czesc="podstawa_lewa"' -o stl/podstawa_lewa.stl cad/stojak.scad
```
Lista wszystkich części i podglądów jest na górze pliku. Pliki 3MF składa skrypt z gotowych STL-i:
```bash
python3 cad/plyta_3mf.py
```

## Rysunek techniczny
- `rysunek/stojak-18szt-A3.pdf` (i `.png`), nr **D3D-SZ-02**: cały stojak na 18 szt., A3, skala 1:2.
  Zawiera widok z przodu, widok z góry, przekroje A-A i B-B, szczegół Z gniazda w 1:1,
  widok izometryczny i listę 7 pozycji.
- `rysunek/stojak-9szt-A3.pdf`, nr **D3D-SZ-01 R1**: wersja 9 szt. (3-3-3), skala 1:1.

Rzutowanie europejskie (metoda E), czyli widok z góry jest **pod** widokiem z przodu.
Przekroje są opisane literami, więc mogą leżeć w dowolnym miejscu arkusza.

![Rysunek 18 szt.](rysunek/stojak-18szt-A3.png)

Rysunki generują skrypty, które czytają wymiary i układy gniazd ze `stojak.scad`:
```bash
python3 cad/rysunek_18szt.py
```
```bash
python3 cad/rysunek_9szt.py
```
Wspólne narzędzia (wymiary, kreskowanie, tabliczka) są w `cad/rysunek_wspolne.py`.
Potrzebują `matplotlib`, `pillow` i OpenSCAD (render izometryczny).

## Status
`gniazdo sprawdzone`. Płyty jeszcze nie wydrukowane.

- [x] Wymiary zapalniczki: 39 × 13 × 57 mm.
- [x] Próbka `test_gniazdo` (gniazdo 40 × 14,4): **pasuje**.
- [x] Układ 18 szt. według szkicu: 3 moduły, 3-2-1 / 1-2-3 / 3-2-1.
- [ ] Pomiar zapalniczek ze wzorem (`emblemat_grub`, `emblemat_szer`) i próbka `test_gniazdo_emblemat`.
- [ ] Druk płyt i kołków, sprawdzenie, czy kołki dobrze siedzą w otworach (`luz_kolka = 0,2`).
- [x] Rysunek techniczny układu 18 szt. (D3D-SZ-02).
- [ ] Złożenie i zdjęcia do `zdjecia/`.

## Wnioski
- **2026-12-17, test gniazda 40 × 14,4 mm:** zapalniczka (39 × 13) siedzi z minimalnym luzem
  i nie wypada. Wymiary gniazda zostają bez zmian. Pasowanie kołków jeszcze nie sprawdzone.
