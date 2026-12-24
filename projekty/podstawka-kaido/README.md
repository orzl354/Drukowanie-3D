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

## Wersja 2 (`cad/podstawka.scad`), aktualnie v2.5
![v2.5](zdjecia/v2.5-render.png)

Założenie: **jeden wydruk = jeden kolor**, zero zmian filamentu w trakcie.

| | v1 | v2.5 |
|---|---|---|
| obrys (szer. × gł. × wys.) | 116 × 60 × 74 | 114,7 × 55,0 × 65,4 |
| wlot na pudełko (szer. × wys.), głębokość | 111,5 × 52,5, gł. 53,0 | bez zmian (zmierzone w obu plikach) |
| ścianki | 2,2–6,5 mm | 1,6 mm (tył 2,0) |
| pochylenie płyty pod auto | 15° | 10° |
| objętość (slicer) | ~125 g | 43 cm³, ~53 g wg slicera dla v2.3 |
| boki klina pod płytą | otwarte (trójkąty widać z boku) | zamknięte |
| dolne krawędzie | ostre | ostre z mikrofazą 0,4 mm (w lewej siedzi szew) |
| pozostałe krawędzie | ostre | zaokrąglone R2 |

Zmiany i dlaczego:
- **Cieńsze ścianki**: pudełko nic nie nosi, a 1,6 mm to 4 obrysy przy dyszy 0,4. Tył 2,0 mm, bo leży na stole i ma otwór.
- **Bez wewnętrznego sufitu nad pudełkiem**: pochylona płyta sama zamyka komorę. Z przodu otwór ma dalej 52,5 mm, a pudełko i tak leży na dnie.
- **Zamknięte boki klina** i zaokrąglone krawędzie R2: z boku pełna bryła zamiast trójkątnej dziury.
- **Faza 0,8 mm na wlocie** (pudełko łatwiej wchodzi) i **0,5 mm przy stole** (chowa „stopę słonia”).
- **Szew**: wymuszony malowaniem w lewej ostrej dolnej krawędzi (tam, gdzie podstawka stoi na półce). Ścianki komory: „Wyrównany” chowa szew w ostrym wewnętrznym narożniku pod pudełkiem.
- **Bez listwy i tabliczki** (od v2.5): gładka płyta jak w v1. Listwa i tabliczka zostały w kodzie (`z_listwa = true`), gdyby kiedyś wróciły.

### Pliki do druku (`stl/DO-DRUKU/`)
- **`PROJEKT-BAMBU-podstawka-v2.5-SZEW-W-DOLNEJ-KRAWEDZI.3mf`: ten otwierasz** (Plik → Otwórz projekt). Szablon: Twój projekt v1 (A1, PLA Basic, 0,20 mm), szew „Wyrównany” + wymuszony w lewej dolnej krawędzi, ściana zewnętrzna 100 mm/s, filament 4 (czarny PLA).
- `podstawka-v2.5-sama-geometria.3mf`: zapas, sama geometria bez ustawień.

Budowane przez `python3 cad/eksport.py`, potem `python3 cad/bambu_projekt.py`.
Leży tyłem na stole (otwór do wypychania na dole), bez podpór. W Bambu spód podstawki wypada od przodu stołu (od strony uchwytu płyty).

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
- v2.4 podgląd: szew w narożniku, tak jak chciał Tomek. Rowek w dnie komory i końce listwy okazały się niepotrzebne.
- v2.5: **bez listwy i tabliczki**, bez rowka w dnie komory. Szew dalej w lewej dolnej krawędzi.

## Wnioski
- Produkt się sprzedaje (ok. 3,5% polubień na wyświetlenie to dobry wynik), ale marża jest słaba:
  przy ok. 125 g filamentu za ok. 10 zł z 20 zł idzie na sam materiał.
- Ścianki 2,2–6,5 mm (tył i sufit były najgrubsze) to za dużo jak na pudełko, które nic nie nosi. W v2: 1,6 mm.
- Pole „Marka: Kaido House” na Vinted może wyglądać jak podróbka. Lepiej „inna marka”,
  a w tytule „do Kaido House / Mini GT”.
