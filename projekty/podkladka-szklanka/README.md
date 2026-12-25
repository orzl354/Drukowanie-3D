# Podkładka pod szklankę Ø82 mm

![render](zdjecia/render.png)

## Cel
Czysta, płaska, czarna podkładka z niską obramówką, w którą wchodzi szklanka o średnicy 82 mm.

- zewnątrz Ø86,8 mm, wewnątrz Ø82,8 mm (0,4 mm luzu na stronę),
- wysokość 2,4 mm: dno 1,0 mm + obramówka 1,4 mm. Miało być ok. 2,5, ale 2,4 to równo 12 warstw po 0,2 mm,
- fazy 0,4 mm: u góry łagodna krawędź, na dole chowa „stopę słonia”.

## Materiał
Czarny PETG. PLA mięknie przy ok. 60 °C, więc gorący napój mógłby odkształcić cienkie dno. Do samych zimnych napojów PLA wystarczy.

## Ustawienia druku
| | |
|---|---|
| Warstwa | 0,20 mm |
| Wypełnienie | bez znaczenia (dno to 5 pełnych warstw) |
| Orientacja na stole | spodem na stole |
| Podpory | brak |
| Uwagi | szew skośny (scarf) na ścianie zewnętrznej i ściana 100 mm/s: okrąg nie ma narożnika, w którym dałoby się schować szew. **Do testu** |

Plik: `stl/PROJEKT-BAMBU-podkladka-82mm.3mf` (filament 3 = czarny PETG Basic). Inna szklanka: zmień `srednica_szklanki` w `cad/podkladka.scad` i uruchom `python3 cad/eksport.py`.

## Status
`szkic`: zaprojektowana, czeka na wydruk.

## Wnioski
Po wydruku sprawdzić luz szklanki, widoczność szwu i czy mokra szklanka nie przykleja się do gładkiego dna.
