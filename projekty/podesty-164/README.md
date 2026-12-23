# Podesty pod auta 1:64

![render](zdjecia/render-v1.png)

## Cel
Osobny podest („cokół”) pod każdy samochodzik 1:64: Hot Wheels, Mini GT, Matchbox, Tomica.
Produkt na sprzedaż (Vinted / Allegro), w paczkach po 6.
- Stoi na biurku lub półce **albo wisi na ścianie** jako mini-półka: z tyłu jest dziurka na wkręt, jak w ramce na zdjęcie.
- Podesty łączą się w rząd **kluczykiem-motylkiem od spodu**, którego nie widać. Można je też stawiać luzem.
- Płytkie zagłębienie (84 × 38 × 1,2 mm) trzyma auto, żeby nie zjechało, ważne zwłaszcza na ścianie.
- Bez tła i bez logo marek (nikt nie zdejmie ogłoszenia za znak towarowy).

## Wymiary
- podest: 94 × 46 × 18 mm (dolny stopień 4 mm wystaje 2 mm z przodu i z boków, z tyłu jest równo, żeby przylegał do ściany),
- zagłębienie na auto: 84 × 38 mm. Największe 1:64 mają ok. 80 × 35, małe (Tomica) też się zmieszczą, tylko z luzem,
- kluczyk: 16 × 10 × 3 mm, gniazdo z luzem 0,15 mm na stronę (wcisk),
- dziurka: łeb wkrętu/gwoździa do ok. 7 mm, trzpień do ok. 3,8 mm, podest zjeżdża 6 mm w dół.

## Materiał
PLA (matowe ładnie wygląda pod auta). Każdy wydruk w jednym kolorze.

## Ustawienia druku
| | |
|---|---|
| Warstwa | 0,20 mm |
| Wypełnienie | 10–15% (do testu: wystarczy, bo podest nic nie nosi) |
| Ścianki (perymetry) | 3 |
| Orientacja na stole | podest normalnie, spodem na stole; kluczyki płasko |
| Podpory | brak (sufity w dziurce to mostki do 7,5 mm, gniazda kluczyków to mostki ok. 10 mm) |
| Uwagi | szacunek ok. 26 g na podest, ok. 160 g paczka 6 szt. Sprawdź w slicerze |

Pliki w `stl/DO-DRUKU/`:
- `probka-1-podest-2-kluczyki.3mf`: **zacznij od tego**: sprawdź wcisk kluczyka, dziurkę na wkręt i czy Twoje auta pasują,
- `paczka-6-podestow-12-kluczykow.3mf`: cała paczka na jednym stole (244 × 154 mm), każdy element jako osobny obiekt.

Eksport po zmianie parametrów: `python3 cad/eksport.py`.

## Kontrole w kodzie (każda sprawdzona kontrolą pozytywną)
- kanał dziurki nie może podejść bliżej niż 1,2 mm pod zagłębienie na auto,
- gniazda kluczyków nie wchodzą w zaokrąglone narożniki,
- dziurka nie koliduje z gniazdami kluczyków.

## Status
`szkic`: zaprojektowane, czeka na wydruk próbki.

## Wnioski
- Dziurka na wkręt jest „wysoka”: łeb 7,5 + skok 6 + 2 mm dna. Ze skośnymi daszkami nie mieściła się pod zagłębieniem, dlatego sufity są płaskie (krótkie mostki). Stąd też wysokość 18 mm.
- Do sprawdzenia po wydruku: wcisk kluczyka (za ciasno → `kl_luz = 0.2`), czy auto stoi pewnie w zagłębieniu i czy 1,3 mm nad kanałem dziurki nie prześwituje w zagłębieniu.
