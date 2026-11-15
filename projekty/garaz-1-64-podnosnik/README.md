# Garaż 1:64 z podnośnikiem (w1, testowa)

Diorama pod auta 1:64 z podnośnikiem dwukolumnowym, na którym auto da się ustawić
na czterech wysokościach. Model w pełni parametryczny: [`cad/garaz.scad`](cad/garaz.scad).

![złożenie](zdjecia/render-zlozenie.png)

## Cel

Produkt testowy na Vinted dla kolekcjonerów aut 1:64 (Mini GT, Kaido House,
Hot Wheels Premium). Dwa założenia, które ustawiły całą konstrukcję:

1. **Każda część drukuje się w jednym kolorze.** Bez zmian filamentu w AMS, czyli
   bez wieży czyszczącej i bez odpadu. Kolory biorą się z tego, że części są osobne.
2. **Wszystko łączy się bez kleju i śrub** i ma się trzymać po złożeniu.

Projekt jest własny, więc wydruki można sprzedawać bez licencji od kogokolwiek.
Na wydruku nie ma żadnych cudzych znaków towarowych i tak ma zostać.

## Jak części się trzymają

Trzy rodzaje połączeń, każdy dobrany do tego, co ma robić:

| połączenie | gdzie | dlaczego takie |
|---|---|---|
| **pół-jaskółczy ogon, wsuwany** | ściany w podłodze | Skos blokuje ścianę przed wyjęciem do góry niezależnie od tarcia, więc trzyma nawet przy luźnym pasowaniu. Wersja „pół” (jedna strona pionowa) pozwala położyć ścianę płasko na stole. |
| **czop wciskany w gniazdo** | podnośnik, szafka, opony, szyld | Części stoją pionowo i nic ich nie ciągnie do góry, wystarczy ciasne pasowanie. |
| **widełki z zatrzaskiem** | wózki na słupkach | Wózek wchodzi w rowki z boku, garb na końcu widełek przeskakuje za słupek. Obciążenie od auta przenoszą rowki, nie tarcie. |

Narożnik ścian jest dodatkowo spięty: koniec ściany tylnej wchodzi 1,5 mm w pionowy
rowek ściany bocznej. To trzyma kąt prosty i usztywnia górę ścian.

![części rozstrzelone](zdjecia/render-rozstrzelone.png)

## Materiał

**PLA albo PLA Matte.** To model wystawowy, stoi na półce i nic go nie obciąża,
więc PETG ani ASA nie dają tu żadnej korzyści, a PLA daje najładniejszą powierzchnię
i najmniejszy warping na otwartej A1. Matowy PLA lepiej wychodzi na zdjęciach,
bo nie odbija lampy.

| część | szt. | kolor (propozycja) |
|---|---|---|
| `podloga` | 1 | szary |
| `sciana_tyl`, `sciana_bok` | 1 + 1 | biały / jasnoszary |
| `podnosnik` | 1 | niebieski |
| `wozek` | **2** | czarny |
| `szafka` | 1 | czerwony |
| `opony` | 1 | czarny |
| `szyld` | 1 | czarny |

Cztery kolory to cztery osobne zadania druku. Części jednego koloru wrzuć na jedną płytę.

Bryły mają razem ok. 190 cm³. Przy 15 % wypełnienia szacuję **110–130 g filamentu**,
ale to rachunek z objętości, nie ze slicera. Wiarygodną liczbę i czas druku da
dopiero Bambu Studio.

## Ustawienia druku

> Wartości startowe, nie sprawdzone jeszcze na moim egzemplarzu A1.

| | |
|---|---|
| Warstwa | 0,2 mm (wózek ma 2,4 mm grubości = równo 12 warstw) |
| Wypełnienie | 15 % (ściany, podłoga, szafka), 30–40 % (podnośnik) |
| Ścianki (perymetry) | 2, dla `podnosnik` i `wozek` 3–4 |
| Podpory | **żadna część ich nie potrzebuje** |
| Brim | niepotrzebny; przy ścianach dopiero wtedy, gdy narożniki się podnoszą |
| Kompensacja słoniowej stopy | zostaw włączoną (domyślna w profilach Bambu) |

### Orientacja na stole

Eksport z pliku `.scad` daje każdą część **od razu w orientacji druku**.

| część | jak leży | dlaczego |
|---|---|---|
| `podloga` | wierzchem do góry | Rowki jaskółcze mają skos 30° od pionu, drukuje się bez podpór. |
| `sciana_tyl`, `sciana_bok` | zewnętrzną stroną na stole | Pióro leży na stole, a jego skos patrzy w górę, więc nie ma żadnego zwisu. Widoczna strona wewnętrzna to górna warstwa wydruku. |
| `podnosnik` | na płasko | Warstwy biegną **wzdłuż** słupków. Stojący słupek pękłby na pierwszym rowku, bo tam warstwy byłyby rozrywane w osi Z. |
| `wozek` | na płasko | Widełki uginają się przy zatrzasku w płaszczyźnie warstwy, a nie w poprzek. |
| `szafka` | plecami na stole | Front z szufladami wychodzi jako górna powierzchnia, czopy leżą na stole. |
| `opony` | wierzchem (felgą) do stołu, czopem do góry | Czop nie może być pod spodem, bo część nie miałaby na czym stać. |
| `szyld` | napisem do góry | Litery wypukłe 0,8 mm. |

![części w orientacji druku](zdjecia/render-plyta-druku.png)

### Napis na szyldzie

Litery są wypukłe, w kolorze szyldu. Żeby były czytelne z daleka, są dwie drogi
bez wieży czyszczącej: przetrzeć litery białym markerem akrylowym albo ustawić
w slicerze **jedną** zmianę filamentu na wysokości 2,4 mm (ostatnie 4 warstwy).

## Kolejność pracy

### 1. Najpierw próbka pasowań

```bash
cd cad
openscad -D 'czesc="probka"' --export-format binstl -o ../stl/probka.stl garaz.scad
```

Trzy małe elementy: kawałek podłogi z rowkiem i gniazdami, kawałek ściany z piórem,
kawałek słupka z czopem i rowkiem. Do tego wydrukuj jeden `wozek`. Razem to kilkanaście
minut i kilka gramów zamiast kilku godzin na pełny zestaw.

![próbka](zdjecia/render-probka.png)

| sprawdzasz | ma być | jeśli nie |
|---|---|---|
| ściana w rowku | wsuwa się palcami z wyczuwalnym oporem, nie wypada po odwróceniu | za ciasno: `luz_wsuw` +0,05; lata: −0,05 |
| słupek w gnieździe | wchodzi z dociskiem kciuka, nie chwieje się | za ciasno: `luz_wcisk` +0,05; luźno: −0,05 |
| wózek na słupku | wchodzi z kliknięciem, nie spada | nie klika: `zatrzask` +0,1; nie da się wcisnąć: −0,1 |

Próbka ma 30 mm długości, a ściana 145 mm. Długie pióro trafia na więcej nierówności,
więc jeśli próbka wchodzi „na styk”, dla pełnej ściany dodaj 0,05 mm luzu.

Po ustaleniu luzów wpisz je na górze `garaz.scad` i wyeksportuj części od nowa.
Wynik zapisz też w `kalibracja/`, bo te same wartości przydadzą się w kolejnych projektach.

### 2. Zmierz swoje auto

Sekcja `AUTO` na górze pliku. Od tych wymiarów zależy rozstaw słupków, położenie łap
wózka i liczba stopni. Kod sam przerwie kompilację, jeśli auto nie zmieści się między
słupkami albo dach uderzy w belkę.

### 3. Montaż

1. Wsuń **ścianę boczną** od przodu podłogi do oporu.
2. Wsuń **ścianę tylną** od prawej strony, aż jej koniec wejdzie w rowek ściany bocznej.
3. Wciśnij **podnośnik** czopami w dwa kwadratowe gniazda.
4. Wsuń **wózki** w rowki słupków od strony auta, aż klikną. Oba na tej samej wysokości.
5. Wciśnij **szafkę**, **opony** i **szyld** (szyld na dwa wypusty na ścianie).

Czopy są przelotowe: jeśli coś usiądzie za ciasno, da się je wypchnąć od spodu podłogi.

## Parametry, które warto znać

| zmienna | domyślnie | co robi |
|---|---|---|
| `luz_wsuw`, `luz_wcisk` | 0,20 / 0,10 | luzy na stronę, do ustalenia próbką |
| `auto_*`, `rozstaw_osi`, `kolo_d` | 72 × 30 × 21, 41, 11,5 | wymiary auta |
| `W`, `D`, `sc_wys` | 150, 112, 76 | wielkość dioramy |
| `poz_n`, `poz_skok` | 4, 9 | liczba stopni podnośnika i odstęp |
| `zatrzask` | 0,45 | wysokość garbu; 0 wyłącza zatrzask |
| `szyld_tekst` | `"GARAGE"` | napis |
| `fuga_szer` | 0,6 | 0 daje gładką podłogę bez płytek |

Podgląd: `czesc="zlozenie"`, `"rozstrzelone"`, `"plyta"`. Zmienna `pozycja` ustawia,
na którym stopniu stoją wózki w podglądzie.

## Status

`szkic` — **zaprojektowane, nie wydrukowane.**

Sprawdzone obliczeniowo ([`weryfikacja.txt`](weryfikacja.txt)): wszystkie części to
zamknięte bryły, każda leży na stole, w złożeniu nic się nie przenika na żadnym
z czterech stopni, zatrzask wózka zahacza o słupek.

Niesprawdzone, bo wymaga wydruku: czy luzy 0,20 / 0,10 mm dają na A1 właściwy opór.

## Wnioski

*(do uzupełnienia po pierwszym wydruku)*

Do sprawdzenia na wydruku:

- Czy 145 mm pióra wsuwa się na całej długości bez klinowania.
- Czy czop 9 × 9 × 4,6 mm trzyma podnośnik pionowo, czy brama chwieje się przód–tył.
  Jeśli tak, w w2 do rozważenia grubsza podłoga i dłuższy czop.
- Czy widełki 2,2 mm przeżywają wielokrotne zakładanie i zdejmowanie wózka.
- Czy podwozie mojego auta faktycznie siada na łapach, czy łapy trafiają w coś pod spodem.
- Czy fugi 0,4 mm są widoczne po druku, czy trzeba je pogłębić.
- Ile to realnie waży i ile trwa, żeby policzyć cenę.

Pomysły na w2: ramiona wózka obracane na sworzniach, brama rolowana jako wkładka
w ścianie tylnej, druga ściana boczna jako opcja.
