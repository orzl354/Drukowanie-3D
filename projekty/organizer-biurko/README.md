# Płaski organizer na biurko

![render](zdjecia/render.png)

## Cel
Jedno miejsce na zegarek, dwa telefony i dwie pary AirPods Pro. Styl jak `podkladka-szklanka`: czarny, płaski, z niską obramówką.

- całość 223 × 255 × 2,4 mm **w jednym kawałku** (dno 1,0 mm + obramówka 1,4 mm, wszystkie ścianki 2 mm),
- gniazda: zegarek 55 × 251, telefony 2× 80 × 160, AirPods 2× 70 × 60 mm,
- układ: zegarek po lewej na całej długości, telefony pionowo na dole, AirPodsy nad nimi.

Rozmiary rzeczy oszacowane ze zdjęcia (skala z iPhone'a 17, dokładność ok. 2–3 mm): zegarek 248 × 47, telefon w etui 158 × 75, telefon bez etui 150 × 71, AirPods w etui 67 × 53. Telefony będą więc miały luz.

## Materiał
Czarny PLA (filament 4). Żeby pasował odcieniem do podkładki z PETG, drukuj oba z tego samego filamentu.

## Ustawienia druku
| | |
|---|---|
| Warstwa | 0,20 mm |
| Wypełnienie | bez znaczenia (same pełne warstwy) |
| Orientacja na stole | spodem na stole, długi bok wzdłuż X |
| Podpory | brak |
| Brim | **wyłączony**: przy 255 mm wyszedłby poza stół 256 mm |
| Uwagi | nie przesuwać: od X 0,5 do 255,5 i od Y 5 do 228. Przy Y od −0,5 do 1 drukarka kładzie linię testową dyszy. Masa z modelu: ok. 86 g |

Plik: `stl/PROJEKT-BAMBU-organizer.3mf`. Eksport po zmianie wymiarów: `python3 cad/eksport.py`.

## Wariant: tacka tylko na 2 telefony
![tacka](zdjecia/tacka-2-telefony.png)

166 × 164 × 2,4 mm, dwa gniazda 80 × 160 mm, te same ścianki 2 mm. Ok. 36 g. Mieści się na stole z zapasem, więc nie wymaga specjalnego ułożenia.
Plik: `stl/PROJEKT-BAMBU-tacka-2-telefony.3mf`.

## Status
`szkic`: zaprojektowany, czeka na wydruk.

## Wnioski
- Pierwsza wersja (144 × 293 mm) była z dwóch połówek na złącze. Po skróceniu do 255 mm wchodzi na stół w całości i złącze jest niepotrzebne.
- Do sprawdzenia: przyczepność rogów bez brimu (duża, cienka płyta) i luz telefonów.
