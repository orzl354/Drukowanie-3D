# Modułowy system ścienny na auta 1:64 (w2: szyna)

Pozioma szyna na ścianie, a na niej wieszane półki, które można przesuwać w bok.
Każdą część da się sprzedać osobno. Model: [`cad/system.scad`](cad/system.scad).

![złożenie](zdjecia/render-zlozenie.png)

## Cel

Linia do sklepu dla kolekcjonerów aut 1:64: zestaw startowy, a potem dokupowane
półki i kolejne odcinki szyny.

Pomysł „jedna szyna, dużo różnych elementów” podpatrzony w rolce @theprint_factory
(tam szyna na przyprawy i narzędzia). Złącze, wymiary i wygląd są własne, plików
ani nazwy z tamtego projektu nie używamy.

| część | co to | gabaryty na stole [mm] | bryła |
|---|---|---|---|
| `szyna_176` | miejsce na 2 półki bokiem albo 4 przodem | 176 × 14 × 5 | 10 cm³ |
| `szyna_88` | krótki odcinek | 88 × 14 × 5 | 5 cm³ |
| `lacznik` | spina odcinki szyny | 14 × 7 × 2,2 | 0,2 cm³ |
| `polka` | auto bokiem | 87 × 27 × 46 | 19 cm³ |
| `polka_przod` | auto przodem do widza | 43 × 27 × 91 | 14 cm³ |
| `tabliczka` | napis klienta | 87 × 27 × 8 | 9 cm³ |

## Jak to się trzyma

![przekrój](zdjecia/render-przekroj.png)

Górna krawędź szyny jest od tyłu ścięta pod 45°. Hak w plecach półki wchodzi w ten
skos i dociska półkę do ściany tym mocniej, im jest cięższa. Zakładanie: przyłóż
półkę wyżej i opuść. Zdejmowanie: unieś o ok. 5 mm i pociągnij do siebie. Nie trzeba
zsuwać sąsiednich półek.

**Standard złącza v2.** Przekrój szyny jest w osobnej sekcji na górze kodu.
Po pierwszej sprzedaży go nie ruszamy, bo nowe półki przestałyby pasować do szyn,
które klienci mają już na ścianie.

Poprzednia wersja (kratka z klinami) leży w [`cad/archiwum/w1-kratka.scad`](cad/archiwum/w1-kratka.scad).
Szyna wygrała, bo odstępy w pionie i w poziomie ustawia sobie klient, a część
na ścianie jest mała i tania w druku.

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
| Orientacja | STL-e są już ustawione: wszystko plecami (stroną od ściany) do stołu |

Półka drukuje się na plecach, więc nad kanałem na szynę powstaje **mostek ok. 19 mm**.
A1 powinna go zrobić bez podpór, a powierzchnia i tak chowa się za półką, ale to pierwsza
rzecz do obejrzenia na próbce: jeśli mostek zwiśnie, będzie tarł o szynę.

## Kolejność

1. Wydrukuj `probka`: 44 mm szyny i kawałek półki. Półka ma wejść bez siły i dać się
   przesuwać. Za ciasno: `luz_wsuw` +0,05, za luźno: −0,05.
2. Zmierz największe auto. Założenie: do 80 × 35 × 28 mm (`auto_*`), kod przerwie
   kompilację, jeśli się nie zmieści.
3. Jedna `szyna_176` i dwie półki, dopiero potem reszta.

Szyny wieszaj minimum 36 mm jedna nad drugą, wygodniej 45–50 mm. Otwory są pod wkręt
4 mm z łbem stożkowym, co 44 mm. Kołki dobrać do ściany.

## Animacja

W `animacja/` jest filmik z montażu (pion 720×1280, 14,5 s, wersja z napisami i bez), scena
`animacja.blend` (Blender 5.2) i skrypt `animacja.py`, który buduje ją z plików z `stl/`.
Po zmianie wymiarów: wyeksportuj STL-e i odpal skrypt jeszcze raz (komendy są na górze pliku).
To render modelu, a nie test wydruku: pasowanie sprawdza dopiero `probka.stl`.

## Status

`szkic`: zaprojektowane, nie wydrukowane.

Sprawdzone na modelu: części to zamknięte bryły, półki i tabliczka zakładają się
i siedzą na szynie bez kolizji, a po opuszczeniu hak blokuje pociągnięcie do siebie.

Niesprawdzone: luz 0,20 mm, jakość mostka, nośność na prawdziwej ścianie i to,
czy lekkie auto nie da się zrzucić razem z półką przypadkowym uderzeniem od dołu.

## Wnioski

*(po pierwszym wydruku)*
