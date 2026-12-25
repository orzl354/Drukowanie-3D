# Stojaczek na ladę: NFC + kod QR

![render](zdjecia/render.png)

## Cel
Produkt dla lokalnych firm (barber, kosmetyczka, warsztat, kawiarnia): klient przykłada telefon albo skanuje kod i otwiera stronę z opiniami, Instagram, menu lub rezerwację.

Dwie części:
- **tabliczka** 75 × 113 × 2,4 mm + napisy i kod QR wypukłe 0,6 mm; z tyłu, dokładnie pod kodem, gniazdo Ø26 × 0,6 mm na naklejkę NFC Ø25,
- **podpórka** 89 × 63 × 50 mm: wstęga 2 mm, tabliczka leży pod kątem 45° (wsuwana, bez kleju). Pionowa przewracałaby się przy przykładaniu telefonu.

## Nowa firma
```bash
pip install segno pillow
python3 cad/generuj.py "Nazwa firmy" "https://link" "Zostaw nam opinię"
```
Trzeci argument (nagłówek) jest opcjonalny. Wynik: `stl/<nazwa>/PROJEKT-BAMBU-1-tabliczka.3mf` i `PROJEKT-BAMBU-2-podporka.3mf`.
Link do ok. 120 znaków. Dłuższy generator odrzuci, bo moduły kodu wyszłyby poniżej 1,2 mm. Krótszy link = większe moduły = łatwiejszy skan.

## Materiał
PLA, stoi w środku. Kod musi być **ciemny na jasnym tle**; odwrotnie część telefonów go nie odczyta.

## Ustawienia druku
| | Tabliczka | Podpórka |
|---|---|---|
| Orientacja | płasko, napisami do góry | **bokiem** (profil na stole), wys. 50 mm |
| Kolory | jasna tabliczka (filament 1) + czarne napisy (4), **1 zmiana** przy 2,4 mm | czarny (4) |
| Warstwa | 0,20 mm | 0,20 mm |
| Podpory | brak | brak |

Podpórka bokiem, bo wtedy linie druku idą wzdłuż wstęgi i siła jej nie rozwarstwia, a skosy nie potrzebują podpór.
Masa z modelu (lite): tabliczka ok. 26 g, podpórka ok. 31 g, plus wieża czyszcząca.

## Status
`szkic`: wzór pokazowy (`stl/twoj-salon/`, link example.com), czeka na wydruk.
Sprawdzone komputerowo: kod odczytany z siatki na wprost, pod kątem, rozmyty i z uszkodzeniem; tabliczka nie koliduje z podpórką; siatki szczelne.

## Wnioski
Do sprawdzenia po wydruku: skan telefonem, luz tabliczki w zaczepie (0,4 mm), czytelność liter 4 mm, stabilność przy przykładaniu telefonu (w razie czego gumowe nóżki), odczyt NFC przez 2,4 mm plastiku.
