# Modułowy system ścienny na auta 1:64 (w1, testowa)

Baza przykręcana do ściany i nasuwane na nią półki. Każdą część da się sprzedać
osobno. Model: [`cad/system.scad`](cad/system.scad).

![złożenie](zdjecia/render-zlozenie.png)

## Cel

Linia do sklepu dla kolekcjonerów aut 1:64: klient kupuje zestaw startowy, a potem
dokupuje półki i kolejne bazy. Inspiracją był sam pomysł modułowego organizera
z rolki na Instagramie, konstrukcja i wygląd są własne.

| część | co to | gabaryty [mm] | bryła |
|---|---|---|---|
| `baza_2x4` | 4 półki w pionie | 88 × 176 × 6,4 | 48 cm³ |
| `baza_2x2` | 2 półki w pionie | 88 × 88 × 6,4 | 24 cm³ |
| `polka` | auto bokiem | 87 × 45 × 16 | 13 cm³ |
| `polka_przod` | auto przodem do widza | 43 × 90 × 16 | 12 cm³ |
| `tabliczka` | napis klienta | 87 × 7 × 20 | 6 cm³ |
| `lacznik` | spina sąsiednie bazy | 10 × 6 × 2,6 | 0,1 cm³ |

## Jak to się trzyma

![montaż](zdjecia/render-montaz.png)

Półka ma z tyłu klin (jaskółczy ogon). Wkładasz go w szersze okno i opuszczasz
o ok. 13 mm w prowadnicę. Kształt klina blokuje wyrwanie na wprost, a ciężar auta
dociska półkę w dół, więc zatrzask nie jest potrzebny. Każdą półkę zdejmiesz osobno,
bez ruszania tej wyżej.

**Standard złącza v1.** Siatka 44 mm i wymiary klina są w osobnej sekcji na górze
kodu. Po pierwszej sprzedaży ich nie ruszamy, bo nowe półki przestałyby pasować
do baz, które klienci mają już na ścianie. Luz koryguje się tylko w bazie.

## Materiał

PLA / PLA Matte: lekkie obciążenie, wnętrze mieszkania. Każda część w jednym kolorze.

## Ustawienia druku

> Wartości startowe, do sprawdzenia na A1.

| | |
|---|---|
| Warstwa | 0,2 mm |
| Wypełnienie | 15 % |
| Ścianki (perymetry) | 3 |
| Podpory | żadne |
| Orientacja | STL-e są już ustawione: baza plecami do stołu, półki dnem do stołu |

Baza leży plecami na stole, bo ścianki prowadnicy pochylają się wtedy tylko o 35°
od pionu. Półka stoi tak jak w użyciu, bo klin rośnie wtedy prosto w górę i wychodzi
najdokładniej.

## Kolejność

1. Wydrukuj `probka` (kawałek bazy i kawałek półki).
   Klin ma wchodzić bez siły i nie latać. Za ciasno: `luz_wsuw` +0,05, za luźno: −0,05.
2. Zmierz największe auto. Założenie: do 80 × 35 × 28 mm (`auto_*`), kod przerwie
   kompilację, jeśli coś się nie zmieści.
3. Baza 2×2 i dwie półki, dopiero potem reszta.

Baza ma dwa otwory pod wkręty 4 mm z łbem stożkowym (kołki dobrać do ściany).

## Status

`szkic`: zaprojektowane, nie wydrukowane.

Sprawdzone na modelu: części to zamknięte bryły, półki i tabliczka wchodzą oknem
i opadają na miejsce bez kolizji (test w 4 położeniach), po opuszczeniu klin blokuje
wyjęcie na wprost. Baza i półki nie mają zwisów powyżej 46°, w tabliczce są tylko
krótkie mostki w wygrawerowanych literach.

Niesprawdzone: luz 0,20 mm, luz łącznika 0,12 mm i nośność na prawdziwej ścianie.

## Wnioski

*(po pierwszym wydruku)*
