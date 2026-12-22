# Stojak na zapalniczki Zippo

![Stojak na 18 szt.](zdjecia/render-18szt.png)

## Cel
Schodkowy stojak na **18 zapalniczek Zippo**, na prezent. Inspiracją był drewniany ekspozytor
ze schodkami, a podział na płyty i rozmieszczenie gniazd pochodzą z moich szkiców
(`zdjecia/szkic-tomka.webp`).

Stojak to **3 moduły obok siebie** (razem 468 × 96 × 57 mm z oparciami; schodek 15 mm):

| Moduł | Gniazda (przód-środek-tył) | Szerokość płyt (dół / środek / góra) |
|---|---|---|
| lewy | 3-2-1, góra E | 156 / 124 / 72 |
| środkowy | **1-2-3, odwrócona piramida** | 156 / 156 / 156 |
| prawy | 3-2-1, góra E | 156 / 124 / 72 |

Zasada szerokości: płyta nigdy nie jest węższa od tej, która na niej leży. Boczne moduły to
piramidy 156 / 124 / 72, a środkowy ma pełne 156 mm na wszystkich piętrach, bo na górze ma 3 gniazda.

**Płyta średnia modułu środkowego ma ścięte przednie rogi** (28 × 28 mm), płynnie zaokrąglone R8
(szkic z 2026-12-19). Tył zostaje pełny, z rogami R2, bo leży na nim szeroka płyta górna. W bocznych
modułach płyta średnia jest zwykłym, skróconym prostokątem 124 mm. Wysokości, głębokości schodków i kołki boczne są we wszystkich modułach
takie same, więc wszystko do siebie pasuje.

![Piramidy](zdjecia/render-18szt-pusty.png)

![Z przodu](zdjecia/render-18szt.png)

![Widok z góry](zdjecia/render-18szt-z-gory.png)

Rząd 2-gniazdowy wypada dokładnie **między** gniazdami rzędu 3-gniazdowego (na mijankę).
Dzięki temu tylna zapalniczka nie stoi w linii za przednią, więc widać ją od frontu w całości,
a nie tylko wystający czubek.

### Wersja końcowa: druk po płytach (9 płyt + 16 kołków)
Każdy moduł drukuje się w **3 częściach: najniższa, średnia i najwyższa płyta**. Płyty łączą się
pionowymi **kołkami Ø6** (po 2 między poziomami), a moduły łączą się bokiem 4 kołkami.
Nieudany wydruk to wtedy jedna płyta, a nie cały moduł, więc idzie w kosz dużo mniej materiału.
Przy okazji każdą płytę można wydrukować w innym kolorze bez żadnej zmiany filamentu w trakcie.

Pliki do druku są w **`stl/DO-DRUKU/`**: **folder na każdy moduł, w nim 4 pliki** (12 razem).
Każda płyta jest wyśrodkowana na stole A1. Instrukcja w `CZYTAJ.txt`.

| Plik w folderze modułu | Co to | Wymiar [mm] |
|---|---|---|
| `1-najnizsza.3mf` (lewy, prawy) | 3 gniazda + otwory boczne od strony modułu środkowego | 156 × 96 × 27 |
| `1-najnizsza.3mf` w środkowym | 1 gniazdo, otwory boczne po obu stronach | 156 × 96 × 27 |
| `2-srednia.3mf` | 2 gniazda; boczne 124 mm, środkowy 156 mm ze ściętym przodem | 124 (156) × 64 × 27 |
| `3-najwyzsza-E-po-pomiarze-wzoru.3mf` (lewy, prawy) | 1 gniazdo E | 72 × 32 × 27 |
| `3-najwyzsza.3mf` (środkowy) | 3 gniazda | 156 × 32 × 27 |
| `4-kolki-5szt.3mf` / `4-kolki-9szt.3mf` | kołki 6×20 (środkowy ma też 4 boczne łączące moduły) | Ø6 × 20 |

(27 mm = 15 mm płyty + 12 mm oparcia nad nią.)

**Składanie:** kołki wcisnąć do połowy w płytę niższą, nałożyć płytę wyższą. Kołki stoją tylko
tam, gdzie płyty na siebie zachodzą, więc płyta wyższa da się założyć tylko w jednym położeniu.
Sprawdziłem w modelu, że kołki wchodzą w otwory obu płyt bez kolizji: część wspólna kołków
i płyt jest pusta, a przy kołkach przesuniętych o 1 mm (kontrola pozytywna) już nie.
Otwór ma Ø6,2 na kołek Ø6, a pasowanie **nie jest jeszcze sprawdzone wydrukiem**: jak kołek lata,
kropla kleju, a jak nie wchodzi, rozwiercić wiertłem 6,5. Zamiast drukowanych można dać bukowe
kołki meblowe 6×30 przycięte na 20 mm.

![Rozstrzelony stojak](zdjecia/render-18szt-rozstrzel.png)

### Wersja w całości (alternatywa): 3 wydruki
Każdy moduł jednym wydrukiem (156 × 96 × 57 mm), bez kołków pionowych, kolory przez zmianę
filamentu na wysokości 15 i 30 mm: `stl/stojak18-{1,2,3}-modul-*.3mf`. Mniej składania, ale
nieudany wydruk to cały moduł do kosza.

![Moduł w całości](zdjecia/render-modul-lewy.png)

**Wersja 9 szt.** (jeden moduł 3-3-3, bez otworów bocznych) dalej jest w pliku: `modul9`,
`podstawa`, `srodek`, `gora`, a komplet do druku to `stl/stojak-9szt-komplet.3mf`.

### Dlaczego tak
- **Bryła złożona z płyt:** model buduje moduł z trzech płyt. Każda to prosty klocek bez zwisów,
  a fazy na ich krawędziach robią rowki „jak warstwy deski”, tak jak na zdjęciu inspiracji.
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
- **Schodek 15 mm wysokości / 32 mm głębokości** (było 25 mm; zmiana 2026-12-19, ok. 30 % mniej filamentu,
  a dzięki gniazdom na mijankę tylne rzędy dalej widać, patrz `zdjecia/porownanie-wysokosci-schodka.png`). Przy pochyleniu 10° plecy przedniej zapalniczki
  mijają przód następnego schodka o ok. 6,8 mm, a tył oparcia o ok. 5 mm. Model pilnuje obu rzeczy
  asercjami: 20° już nie przejdzie, więc większy kąt wymaga głębszych schodków.

### Gniazdo pochylone z oparciem
Zapalniczki są **pochylone o 10° do tyłu**, żeby było widać prawie całą (szkic z 2026-12-18):
- **dno jest prostopadłe do osi zapalniczki**, więc stoi na całym spodzie,
- **oparciem jest tylna ścianka gniazda przedłużona 12 mm ponad płytę** (szer. 30, gr. 4).
  Oparcie jest węższe od zapalniczki (39 mm), więc z przodu chowa się za nią,
- **z przodu trzyma ją warga 6 mm**, i tylko tyle zapalniczki się chowa (wcześniej 18 mm).

Najpierw było 15° bez oparcia ponad płytę. Próbka trzymała, ale zapalniczka „łatwo mogłaby wypaść”,
więc kąt zmniejszyłem do 10°, a oparcie podniosłem.

Fizyka: przy 15° środek ciężkości (ok. 28 mm nad spodem) był 7,2 mm za środkiem spodu, czyli za tylną
krawędzią spodu (6,5 mm), więc zapalniczka sama „kładła się” na oparcie. Przy 10° jest to 4,9 mm:
zapalniczka już się nie kładzie, ale dalej zsuwa się po pochyłym dnie do oparcia, tylko dociska słabiej.
Dlatego wyższe oparcie, które trzyma ją na dłuższym odcinku.

Druk bez podpór: przednia ściana gniazda ma zwis 10°, dno jest pochyłe, a oparcie pochyla się do tyłu
o 10° (granica to ok. 45°). Oparcie dokleja się do płyty przed wycięciem gniazda, z zakładem, który
kieszeń sama przycina. Ściana i oparcie tworzą wtedy jedną płaszczyznę, a siatka jest szczelna
(każdy STL sprawdzony: każda krawędź ma dokładnie 2 ściany).

![Pochylone gniazdo z oparciem w przekroju](zdjecia/render-gniazdo-pochylone.png)

![Stojak z boku](zdjecia/render-bok.png)

### Wymiary gniazda
Stojak jest na prezent, więc nie znam wszystkich zapalniczek z kolekcji (mogą mieć emblematy,
grawery albo być w wersji Armor). Dlatego gniazdo ma większy zapas niż przy zwykłym pasowaniu luźnym:
- wymiary bazowe 39 × 13 × 57 mm (pomiar jednej sztuki, z dokładnością ok. 1 mm),
- luz 1,0 mm na szerokość i 1,4 mm na grubość, czyli **gniazdo 40,0 × 14,4 mm**,
- wymiar 40 × 14,4 i wersja pochylona 10° z oparciem sprawdzone próbkami `test_gniazdo`
  (wyniki w Wnioskach).

### Gniazda E: zapalniczki z wypukłym wzorem
Dwie zapalniczki z kolekcji mają wypukły wzór, który zaczyna się **2 mm nad spodem**. W zwykłym
gnieździe wzór oparłby się o krawędź wargi i zapalniczka nie usiadłaby na dnie. Dlatego dwa najwyższe
pojedyncze gniazda (górne schodki modułu lewego i prawego, płyta `gora_1_emblemat`) są **schodkowe**:
- dolne 2 mm mają zwykły wymiar 40 × 14,4, więc trzymają spód zapalniczki w miejscu,
- wyżej gniazdo jest poszerzone na wzór (`emblemat_grub` + luz 0,6).

Stopień jest liczony w układzie zapalniczki, czyli pochyla się razem z gniazdem.
Zapalniczka siada na dnie i stoi tak samo stabilnie jak w zwykłym gnieździe.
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
Profil **oszczędny, ale solidny przy gniazdach**. Wartości startowe, do sprawdzenia w Bambu Studio:

| Bambu Studio → Proces → Wytrzymałość (Strength) | Wartość | Po co |
|---|---|---|
| Warstwa | 0.2 mm | ładne schodki i rowki, bez przesady z czasem |
| Pętle ścian (Wall loops) | **3** (ok. 1,3 mm) | ściany idą też wokół każdego gniazda i oparcia |
| Górne warstwy (Top shell layers) | **5** (1,0 mm) | pełne dno gniazd i gładkie blaty schodków bez prześwitów |
| Dolne warstwy (Bottom shell layers) | 3 | spód nic nie dźwiga |
| Gęstość wypełnienia (Sparse infill density) | **8 %** | środek bryły tylko „żeby się trzymał” |
| Wzór wypełnienia (Sparse infill pattern) | Gyroid | równo podpiera duże blaty przy małej gęstości |
| Podpory | **brak** | nic nie wymaga |
| Orientacja | płyta spodem na stół, oparcia do góry | tak jak się wczyta |
| Kolory schodków | każda płyta w swoim kolorze (druk po płytach) | bez zmian filamentu w trakcie |

**Dlaczego to wystarczy przy gniazdach:** w modelu gniazdo to otwór, a slicer prowadzi pętle ścian
wokół każdego otworu tak samo jak wokół zewnętrznej krawędzi. Każde gniazdo ma więc ok. 1,3 mm
litych ścian, dno z 5 pełnych warstw, a oparcie (4 mm) jest prawie w całości ścianami. Rzadkie jest
tylko wnętrze schodków, którego nikt nie widzi i które nic nie dźwiga.

**Szacunek materiału** (schodek 15 mm, liczony z powierzchni i objętości siatki, przybliżony,
dokładnie policzy slicer):

| Ustawienia | Po płytach (9 płyt + 16 kołków) | Moduły w całości (3 + 4 kołki) |
|---|---|---|
| domyślne Bambu (2 ściany, 15 %) | ok. 460 g | ok. 380 g |
| **3 ściany, 5 górnych warstw, 8 %** (zalecane) | **ok. 425 g** | **ok. 335 g** |
| 3 ściany, 5 % (minimum) | ok. 390 g | ok. 300 g |

(Schodek 15 mm, boczne piramidy 156/124/72, środkowy 156 ze ściętym przodem płyty średniej.
Przy schodku 25 mm było ok. 500 g w całości.)

**Podział na płyty kosztuje ok. 90 g więcej** niż moduły w całości: na każdym styku płyt dochodzą
ukryte warstwy górne i dolne na całej powierzchni styku. Podział pionowy po schodkach sprawdziłem
dla porównania i wychodzi podobnie (ok. 450 g), bo narzut bierze się z samego dzielenia na części.
Dla porównania przy schodku 25 mm było ok. 500 g (moduły w całości).

Przy takiej bryle większość materiału idzie w ściany i warstwy wierzchnie, nie w wypełnienie.
Dlatego 4 ściany przy 8 % dają prawie tyle co ustawienia domyślne, a zejście z wypełnieniem
z 8 % na 5 % oszczędza już niewiele. Poniżej 5 % duże blaty schodków mogą się zapadać między
żebrami wypełnienia (tzw. „pillowing”).

Pliki do Bambu Studio to sama geometria: drukarkę, filament i proces wybierasz po otwarciu.
**Kolejność:** najpierw `kolki-18szt.3mf` i jedna płyta najniższa (żeby sprawdzić, jak kołek siedzi
w otworze), potem reszta. Szacunek materiału z tabeli dotyczy modułu w całości; po płytach wychodzi
trochę więcej (dochodzą ściany i warstwy na stykach płyt), dokładnie pokaże slicer.

Przy wersji w całości kolory schodków robi się zmianą filamentu na wysokości: po Slice przesuń
suwak warstw na 15,0 mm, kliknij „+” i wybierz szpulę z AMS Lite, to samo na 30,0 mm.

Pliki 3MF niosą tylko geometrię, bez ustawień procesu: profil wyżej ustawiasz raz w Bambu Studio
i zapisujesz jako własny (np. „PLA oszczędny 8%”), wtedy przyda się do wszystkich płyt.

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

## Instrukcja składania
`instrukcja/instrukcja-skladania.pdf`: 5 stron A4 z renderami, do dołączenia do prezentu albo sprzedaży.
`instrukcja/instrukcja-1-strona.pdf`: skrócona wersja na jedną kartkę A4 (do wydruku i włożenia do pudełka).
Zawiera: części z oznaczeniami (L1–L3, S1–S3, P1–P3 i 16 kołków), jak rozpoznać płyty, składanie
modułu środkowego, modułów bocznych i łączenie modułów, wkładanie zapalniczek, pielęgnację (PLA mięknie
w ok. 60 °C) i co zrobić, gdy kołek jest za ciasny albo za luźny. Podglądy stron: `instrukcja/podglad-strona-*.png`.

Nazwy „Zippo” używam tylko opisowo („pasuje do zapalniczek typu Zippo”), bo to zastrzeżony znak.

Instrukcję generuje skrypt (rendery z `cad/instrukcja_widoki.scad`), więc po zmianie modelu
wystarczy go uruchomić ponownie:
```bash
python3 cad/instrukcja.py
```

![Strona 2](instrukcja/podglad-strona-2.png)

## Rysunek techniczny
`rysunek/stojak-18szt-A3.pdf` (i `.png`), nr **D3D-SZ-02 R11**: cały stojak na 18 szt., A3, skala 1:2.
Zawiera widok z przodu, widok z góry, przekroje A-A i B-B, szczegół Z (2:1) z przekrojem pochylonego
gniazda (warga 6, kąt 10°, szerokość 14,4, oparcie 12 nad płytą), widok izometryczny i listę 7 pozycji (płyty + 16 kołków).

Arkusz wersji 9 szt. (D3D-SZ-01) usunąłem przy przejściu na pochylone gniazda, bo pokazywał
pionowe. Model wersji 9 szt. dalej działa (`modul9`, `stojak-9szt-komplet.3mf`).

Rzutowanie europejskie (metoda E), czyli widok z góry jest **pod** widokiem z przodu.
Przekroje są opisane literami, więc mogą leżeć w dowolnym miejscu arkusza.

![Rysunek 18 szt.](rysunek/stojak-18szt-A3.png)

Rysunek generuje skrypt, który czyta wymiary, układy gniazd i kąt ze `stojak.scad`:
```bash
python3 cad/rysunek_18szt.py
```
Wspólne narzędzia (wymiary, kreskowanie, tabliczka) są w `cad/rysunek_wspolne.py`.
Potrzebują `matplotlib`, `pillow` i OpenSCAD (render izometryczny).

## Status
`gotowe do druku`. Gniazdo sprawdzone próbką, moduły jeszcze nie wydrukowane.

- [x] Wymiary zapalniczki: 39 × 13 × 57 mm.
- [x] Próbka `test_gniazdo` (gniazdo 40 × 14,4, pionowa): **pasuje**.
- [x] Gniazda pochylone 15° z wargą 6 mm (szkic 2026-12-18): próbka trzyma, ale za luźno.
- [x] Zmiana na 10° + oparcie 12 mm ponad płytę.
- [x] Próbka `test_gniazdo` (10°, z oparciem): **trzyma idealnie** (2026-12-19).
- [x] Wersja końcowa: druk po płytach, 9 płyt + 16 kołków (`stl/DO-DRUKU/`), każda płyta osobnym plikiem.
- [x] Układ 18 szt. według szkicu: 3 moduły, 3-2-1 / 1-2-3 / 3-2-1.
- [ ] Pomiar zapalniczek ze wzorem (`emblemat_grub`, `emblemat_szer`) i próbka `test_gniazdo_emblemat`.
- [ ] Druk 9 płyt i 16 kołków, sprawdzenie, czy kołki dobrze siedzą (`luz_kolka = 0,2`).
- [x] Rysunek techniczny (D3D-SZ-02 R11: boczne piramidy 156/124/72, środkowy 156 ze ściętym przodem, schodek 15 mm).
- [x] Instrukcja składania (PDF).
- [ ] Złożenie i zdjęcia do `zdjecia/`.

## Wnioski
- **2026-12-17, test gniazda 40 × 14,4 mm:** zapalniczka (39 × 13) siedzi z minimalnym luzem
  i nie wypada. Wymiary gniazda zostają bez zmian. Pasowanie kołków jeszcze nie sprawdzone.
- **2026-12-19, próbka gniazda pochylonego 15° (warga 6, bez oparcia nad płytą):** zapalniczka
  się trzyma, ale można ją łatwo wytrącić. Zmiana: 10° i oparcie 12 mm ponad płytę.
- **2026-12-19, próbka 10° z oparciem 12 mm:** trzyma idealnie. Ta geometria idzie do wszystkich
  18 gniazd. Decyzja: każdy moduł drukowany w całości, kolory schodków przez zmianę filamentu na wysokości.
- **2026-12-19, decyzja o druku:** po płytach zamiast modułów w całości, bo nieudany wydruk
  kosztuje wtedy jedną płytę, a nie cały moduł.
- **2026-12-19, oszczędność filamentu:** schodek 25 → 15 mm (kołki 30 → 20 mm). Szacunek dla
  modułów w całości 500 → 360 g. Zwężenie rozstawu (52 → 46) odrzucone: tylko ok. 35 g mniej,
  a między gniazdami nie ma już miejsca na kołki. Druk po płytach to ok. 470 g.
- **2026-12-19, piramida (szkic „trójkąt”):** wszystkie moduły 3-2-1, płyty 156 / 124 / 72 mm.
  Po płytach ok. 470 → 405 g. Model pilnuje asercją, żeby kołki mieściły się w węższych płytach
  (sprawdzone kontrolą pozytywną: przy bocznym marginesie 6 mm asercja przerywa eksport).
  Pliki do druku: folder na moduł, 4 pliki w każdym (12 razem).
- **2026-12-19, moduł środkowy odwrócony (1-2-3):** boczne zostają piramidami 3-2-1. W środkowym
  płyty mają pełną szerokość (156/156/156), bo płyta nie może być węższa od tej, która na niej leży.
  Nowa część: `srodek_2_pelny` (2 gniazda, 156 mm). Kołki sprawdzone w modelu (kontrola pozytywna
  z przesunięciem 1 mm), ścianki otwór-gniazdo ≥ 1 mm (kontrola z układem 1-2-2). Po płytach ok. 425 g.
- **2026-12-19, płyta średnia pełnej szerokości:** w bocznych modułach płyta średnia 124 → 156 mm,
  żeby ładnie zakrywała podstawę. Zwęża się już tylko najwyższa płyta (72 mm). Wszystkie trzy płyty
  średnie są identyczne (`srodek_2`). Koszt: ok. +20 g, po płytach ok. 445 g.
- **2026-12-19, ścięte rogi płyty średniej (szkic z liniami):** boczne moduły mają ścięte tylne
  rogi, środkowy przednie, wszystkie zaokrąglone R8. Kołki podstawa-środek w bocznych modułach
  przeniesione do przodu. Sprawdzone w modelu (każde z kontrolą pozytywną): kołki trafiają
  w otwory, mają ≥ 2 mm ścianki w obrysie płyty, płyta górna jest w całości podparta (to wyłapało
  błąd: rogi R8 z tyłu modułu środkowego zostawiały narożniki płyty górnej w powietrzu, poprawione
  na R2), otwory ≥ 1 mm od gniazd. Fazy płyty o nieprostokątnym obrysie robione schodkowo
  (4 × 0,2 mm), bo wersja przez minkowski() dawała zdegenerowane trójkąty w STL.
  Po płytach ok. 415 g.
- **2026-12-19, ostateczny kształt płyt średnich:** ścięty przód zostaje tylko w module środkowym,
  boczne wracają do skróconej płyty 124 mm (ścięte tylne rogi wycofane), a kołki wracają tam do
  sprawdzonych pozycji (x = 26 i 130, y = 80). Kołki sprawdzone w modelu z kontrolą pozytywną,
  płyta środkowa identyczna jak w poprzedniej wersji. Po płytach ok. 425 g.
