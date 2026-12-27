# Dziennik nauki

Jeden wpis = jedna sesja. Od najnowszych na górze.

Format wpisu:

```
## RRRR-MM-DD — temat

**Co robiłem:**
**Czego się nauczyłem:**
**Co nie wyszło / do sprawdzenia:**
**Następny krok:**
```

---

## 2026-12-27 — system ścienny 1:64: od kratki do szyny

**Co robiłem:** modułowy system na ścianę (`projekty/system-scienny-1-64/`).
Najpierw kratka z klinami (w1), po obejrzeniu rolki z szyną na przyprawy
przeróbka na poziomą szynę i zawieszane półki (w2).

**Czego się nauczyłem:**

1. **Skos 45° jako zawieszka (french cleat).** Hak półki wchodzi za ściętą krawędź
   szyny, więc ciężar sam dociska półkę do ściany. Zatrzask niepotrzebny.
2. **Hak musi być u góry.** Auto przechyla półkę do przodu, więc górę trzeba trzymać,
   a dół sam opiera się o ścianę. Hak na dole by się wypiął.
3. **W systemie modułowym złącze to standard.** Przekrój szyny zamrażam przed
   pierwszą sprzedażą.

**Co nie wyszło / do sprawdzenia:** nic nie wydrukowane. Luz 0,20 mm i mostek 19 mm
w plecach półki to założenia.

**Następny krok:** wydrukować `probka` i ustalić luz.

---

## 2026-11-15 — garaż 1:64: części jednokolorowe łączone bez kleju

**Co robiłem:** po analizie, co warto drukować na Vinted, powstał testowy projekt
garażu 1:64 z podnośnikiem (`projekty/garaz-1-64-podnosnik/`). Osiem części,
każda w jednym kolorze, łączone na wsuw i wcisk.

**Czego się nauczyłem:**

1. **Rodzaj połączenia dobiera się do kierunku, w którym część chce uciec.**
   Ścianę da się wyrwać do góry, więc dostała jaskółczy ogon, który blokuje ten
   kierunek kształtem. Słupka nic do góry nie ciągnie, więc wystarcza czop na wcisk.

2. **Pół-jaskółczy ogon rozwiązuje problem orientacji druku.** Pełny ogon jest
   szerszy od ściany i wystawałby pod nią, więc ściana nie leżałaby płasko.
   Z jedną stroną pionową pióro leży na stole, a skos patrzy w górę.

3. **Cienki słupek z rowkami drukuje się na leżąco.** Na stojąco każdy rowek
   byłby miejscem, gdzie warstwy rozchodzą się w osi Z.

4. **Kolor można zrobić podziałem na części zamiast AMS.** Zero wymian filamentu,
   zero wieży czyszczącej, a kolory i tak są rozdzielone ostrą krawędzią.

5. **Próbka pasowań przed pełnym wydrukiem.** Kilkanaście minut druku sprawdza
   wszystkie trzy rodzaje połączeń, zanim pójdzie na to ponad 100 g filamentu.

**Co nie wyszło / do sprawdzenia:** luzy 0,20 mm (wsuw) i 0,10 mm (wcisk) są
z literatury, nie z pomiaru na mojej A1. Nic nie jest jeszcze wydrukowane.

**Następny krok:** wydrukować `probka` + jeden `wozek`, ustalić luzy, zapisać je
w `kalibracja/`, zmierzyć auto suwmiarką i dopiero wtedy drukować całość.

---

## 2026-08-29 — uchwyt na telefon: pierwszy projekt parametryczny

**Co robiłem:** zaprojektowałem uchwyt na telefon na biurko (zacisk na krawędź
blatu, obrót w dwóch osiach) w OpenSCAD, w pełni parametrycznie.
Projekt: `projekty/uchwyt-telefon-biurko/`.

**Czego się nauczyłem:**

1. **Bryły w `union()` muszą się przenikać, nie stykać.** Grzbiet zacisku i jego
   ramiona miały wspólną płaszczyznę o zerowej grubości — CGAL zostawił z tego
   trzy rozłączne bryły zamiast jednej. Nachodzenie o 0,5–1 mm rozwiązuje sprawę.
   Sygnał ostrzegawczy: `Volumes:` większe niż 2 przy pojedynczej części.

2. **Kąt zwisu trzeba policzyć, nie ocenić okiem.** Skarpa pod zaczepem osi
   wyglądała dobrze na renderze, a wychodziła 46° — ponad limit. Liczy się
   styczna od podstawy skarpy do walca, nie linia między ich środkami.

3. **Orientacja druku potrafi wymusić zmianę konstrukcji.** Ogranicznik obrotu
   zrobiłem najpierw jako ząbek pod tarczą — a wtedy tarcza nie ma na czym leżeć
   na stole. Zamiana na rowek w tarczy + kołek na zacisku daje ten sam ruch
   i drukuje się bez podpór.

4. **Kinematykę da się przetestować przed drukiem**: przecięcie brył w różnych
   pozycjach. Gdy część wspólna jest pusta, OpenSCAD nie zapisuje pliku —
   to gotowy test „tak/nie”. Trzeba tylko sprawdzić kontrolą pozytywną, że
   detektor w ogóle działa; dwa razy dałem się nabrać na fałszywe „brak kolizji”
   (raz odczyt starego pliku, raz zepsuta ścieżka `include`).

5. **Render pokazał błąd, którego liczby nie pokazały**: telefon patrzył w głąb
   biurka, a skok ±90° nie pozwalał obrócić go do siebie. Geometria była poprawna,
   sens użytkowy nie.

**Co nie wyszło / do sprawdzenia:** nic jeszcze nie wydrukowane. Tolerancje
(`luz_ruchomy = 0,35`) wciąż z literatury, nie z pomiaru na mojej A1.

**Następny krok:** test tolerancji pasowań w `kalibracja/`, a potem druk uchwytu —
w tej kolejności, bo zaczep w widelcu i kołek w rowku stoją na tej jednej liczbie.

---

## 2026-08-29 — założenie repozytorium

**Co robiłem:** utworzyłem strukturę repo, `.gitignore` i szablon projektu.

**Czego się nauczyłem:** —

**Co nie wyszło / do sprawdzenia:** brak jeszcze jakichkolwiek pomiarów
z mojej A1 — wszystkie tolerancje w `CLAUDE.md` to na razie wartości
startowe z literatury, nie zmierzone na moim sprzęcie.

**Następny krok:** pierwszy druk kalibracyjny (test tolerancji pasowań),
żeby liczby w `kalibracja/` przestały być teoretyczne.
