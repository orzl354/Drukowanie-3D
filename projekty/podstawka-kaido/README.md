# Podstawka pod model Kaido House (Mini GT 1:64)

## Cel
Ekspozytor 2w1: oryginalne pudełko Kaido House wsuwa się do środka (okładką do przodu),
a samochodzik stoi na górze. Otwór z tyłu służy do wypchnięcia pudełka.
Sprzedawane na Vinted.

## Materiał
PLA (Bambu PLA Basic), kolory na życzenie: żółty, niebieski, czerwony, czarny, zielony, szary.

## Ustawienia druku (v1, z pliku 3MF)
A1, 0,20 mm Standard, 2 ściany, 15% grid, 5 górnych i 3 dolne warstwy, bez podpór, auto brim.
Leży na boku (wysokość 60 mm na stole).

## Wymiary v1 (zmierzone z pliku)
- obrys 116 × 74 × 60 mm,
- wnętrze ok. 111,6 × 52,5 mm (pasuje na pudełko, wersja „poprawiona”),
- ścianki 2,2–2,8 mm, czyli praktycznie lite przy 2 perymetrach,
- objętość 114 cm³, w PLA do ~140 g na litym materiale (realnie ok. 120–130 g, trzeba sprawdzić w slicerze).

## Wersja 2 (`cad/podstawka.scad`)
![v2](zdjecia/v2-render.png)

Założenie: **jeden wydruk = jeden kolor**, zero zmian filamentu w trakcie.

| | v1 | v2 |
|---|---|---|
| obrys (szer. × gł. × wys.) | 116 × 60 × 74 | 114,7 × 55,0 × 65,4 |
| wlot na pudełko (szer. × wys.), głębokość | 111,5 × 52,5, gł. 53,0 | bez zmian (zmierzone w obu plikach) |
| ścianki | 2,2–6,5 mm | 1,6 mm (tył 2,0) |
| pochylenie płyty pod auto | 15° | 10° (od v2.2) |
| objętość | 114 cm³ | 45 cm³ (−60%) |
| boki klina pod płytą | otwarte (trójkąty widać z boku) | zamknięte |

Zmiany i dlaczego:
- **Cieńsze ścianki**: pudełko nic nie nosi, a 1,6 mm to 4 obrysy przy dyszy 0,4. Tył 2,0 mm, bo leży na stole i ma otwór.
- **Bez wewnętrznego sufitu nad pudełkiem**: pochylona płyta sama zamyka komorę. Z przodu otwór ma dalej 52,5 mm, a pudełko i tak leży na dnie.
- **Zamknięte boki klina** i zaokrąglone krawędzie R2: z boku pełna bryła zamiast trójkątnej dziury.
- **Listwa z przodu płyty**: ogranicznik, żeby auto nie zjechało (tył listwy pod 45°, więc drukuje się bez podpór), ze szczeliną 2,2 mm na tabliczkę.
- **Tabliczka z nazwą jako osobna część**: drukujesz ją jako osobny wydruk w innym kolorze, więc dwa kolory bez żadnej zmiany filamentu w trakcie. Napis wypukły 0,6 mm, czyli widać go też w tym samym kolorze co tabliczka (przez cień).
- **Faza 0,8 mm na wlocie**: pudełko łatwiej wchodzi.
- Asercja w kodzie pilnuje, żeby szczelina nie przebiła płyty na wylot (kontrola: na starych wartościach asercja wywala błąd).

### Pliki do druku (`stl/DO-DRUKU/`)
| plik | orientacja | uwagi |
|---|---|---|
| `1-podstawka-v2.3mf` | tyłem na stole (otwór na dole); w Bambu spód podstawki wypada **od przodu stołu** (od strony uchwytu płyty) | bez podpór; najlepiej użyć pliku PROJEKT-BAMBU (szew wymuszony w rowku) |
| `2-tabliczka.3mf` | płasko, napis do góry | 100 × 9,3 mm, warstwa 0,12–0,16 dla ostrzejszych liter |

**Najprościej: pliki projektu Bambu Studio z ustawieniami w środku** (szablon: Twój projekt v1, A1 + PLA Basic + 0,20 mm):
- `PROJEKT-BAMBU-1-podstawka-v2.4-SZEW-W-DOLNEJ-KRAWEDZI.3mf`: szew „Wyrównany” + **wymuszony w lewej dolnej krawędzi** (ostra, z mikrofazą 0,4 mm) i w rowku w dnie komory, ściana zewnętrzna 100 mm/s, filament 4 (czarny PLA),
- `PROJEKT-BAMBU-2-tabliczka.3mf`: warstwa 0,16 mm, filament 2 (żółty PLA).

Budowane przez `python3 cad/bambu_projekt.py` (po `eksport.py`).

Tabliczka z innym napisem: `python3 cad/eksport.py "SILVIA S15"` → `stl/DO-DRUKU/2-tabliczka-silvia-s15.3mf`.

Ustawienia jak w v1 (0,20 mm, PLA). Przy 1,6 mm ścianki wychodzą z samych obrysów, więc wypełnienie nie ma znaczenia.

**Do sprawdzenia na pierwszym wydruku:**
- czy pudełko dalej pasuje (komora skopiowana 1:1 z v1, ale ścianki są cieńsze, więc mogą się minimalnie wyginać),
- pasowanie tabliczki w szczelinie (2,2 mm na 2,0 mm; za luźno → `szczel_gr = 2.1`),
- przednia ścianka listwy nad szczeliną w druku wisi ok. 2,8 mm w poziomie. Powinna wyjść, ale sprawdź, czy nie opadła i nie zwęziła szczeliny,
- masę i czas druku podane przez slicer (szacunek: ok. 50–60 g zamiast ok. 125 g).

## Status
- v1: sprzedana na Vinted za 20 zł (wystawiona ok. października 2026: 648 wyświetleń, 23 polubienia).
- v2 próbka (wydruk 23.12.2026): **pudełko Kaido House pasuje**. Wady:
  - szorstkie placki na bocznej ściance: szew na płaskiej ściance (zaokrąglone narożniki nie mają ostrego rogu, w którym slicer by go schował),
  - odstający rant przy krawędzi na stole: „stopa słonia”.
- v2.1: faza 0,5 mm na krawędziach przy stole + model obrócony, żeby z szwem „Z tyłu” szew trafiał na spód. **Nie zadziałało**: w Bambu spód wypadł od przodu stołu, więc „Z tyłu” dało szew na krawędziach płyty pod auto. Wniosek: nie polegać na stronie stołu, tylko wymuszać szew malowaniem.
- v2.2: pochylenie płyty pod auto zmniejszone z 15° do 10° (prośba po obejrzeniu próbki), tył niższy o 5 mm. Porównanie: `zdjecia/porownanie-kat-15-10.png`.
- v2.2 wydruk (24.12.2026): szew pomalowany na całym spodzie dał wyraźną kreskę przez środek spodu (slicer miał dowolność na płaskiej ścianie), a przy końcu listwy dalej był guz.
- v2.3: **listwa na całą szerokość, równo z bokami** (koniec listwy robił wklęsły narożnik, w którym „Wyrównany” lubi stawiać szew), **rowki V 1,2 × 0,6 mm** na spodzie i w dnie komory, malowanie szwu tylko w rowkach, ściana zewnętrzna 100 mm/s. Losowego szwu nie dajemy: zamiast jednej linii robi pryszcze po całej ściance.
- v2.4: **ostre dolne krawędzie** (mikrofaza 0,4 mm) zamiast zaokrąglonych, szew wymuszony w lewej dolnej krawędzi zamiast w rowku na środku spodu. Narożnik to miejsce, gdzie szew widać najmniej. Góra, przód i boki dalej zaokrąglone R2.

## Wnioski
- Produkt się sprzedaje (ok. 3,5% polubień na wyświetlenie to dobry wynik), ale marża jest słaba:
  przy ok. 125 g filamentu za ok. 10 zł z 20 zł idzie na sam materiał.
- Ścianki 2,2–6,5 mm (tył i sufit były najgrubsze) to za dużo jak na pudełko, które nic nie nosi. W v2: 1,6 mm.
- Pole „Marka: Kaido House” na Vinted może wyglądać jak podróbka. Lepiej „inna marka”,
  a w tytule „do Kaido House / Mini GT”.
