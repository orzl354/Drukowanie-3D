# Płaski organizer na biurko

![render](zdjecia/render.png)

## Cel
Jedno miejsce na iPhone'a 17, dwie pary AirPods Pro (2 i 3) i zegarek. Styl jak `podkladka-szklanka`: czarny, płaski, z niską obramówką.

- całość 144 × 293 × 2,4 mm (dno 1,0 mm + obramówka 1,4 mm),
- gniazda = podany wymiar + 0,5 mm luzu na stronę: telefon 81 × 161, AirPods 2× 71 × 61, zegarek 56 × 261,
- dwie połówki, bo zegarek (260 mm) jest dłuższy niż stół A1 (256 mm). Cięcie idzie przez środek gniazda telefonu i zegarka, więc złącze leży pod nimi. Widać tylko cienką kreskę na obramówkach.

## Materiał
Czarny PLA (filament 4). Leży na biurku, nic go nie grzeje. Żeby pasował odcieniem do podkładki z PETG, drukuj oba z tego samego filamentu.

## Ustawienia druku
| | |
|---|---|
| Warstwa | 0,20 mm |
| Wypełnienie | bez znaczenia (same pełne warstwy) |
| Orientacja na stole | spodem na stole |
| Podpory | brak |
| Uwagi | ściana zewnętrzna 100 mm/s. Masa z modelu: ok. 29 g + 34 g |

Pliki w `stl/`:
1. `PROJEKT-BAMBU-0-probka-zlacza.3mf`: **najpierw to** (ok. 1–2 g), sprawdza pasowanie złącza (luz 0,15 mm na stronę),
2. `PROJEKT-BAMBU-1-polowka-gorna.3mf`,
3. `PROJEKT-BAMBU-2-polowka-dolna.3mf`.

Złącze za ciasne → `luz_zl = 0.2`, za luźne → `0.1` w `cad/organizer.scad`, potem `python3 cad/eksport.py`.

## Status
`szkic`: zaprojektowany, czeka na wydruk próbki złącza.

## Wnioski
Kontrole w modelu (rozmiar stołu, cięcie z dala od końców gniazd, grubość obramówki) sprawdzone kontrolą pozytywną. Połówki nie kolidują.
