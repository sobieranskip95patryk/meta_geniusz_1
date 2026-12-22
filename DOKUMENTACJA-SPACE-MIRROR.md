# META-GENIUSZ™ SPACE MIRROR 003

Jedno źródło danych, automatyczne generowanie mapy i podstron, walidacja przed publikacją.

## Źródło danych

- `dane/przestrzenie.json` — centralny rejestr 57 pozycji z zatwierdzonego eksportu Muse SPACE MIRROR 003 z 2026-12-22.
- Statusy: 42 aktywne, 5 archiwalnych, 10 koncepcyjnych.
- Gałęzie: 00 Centrum, 01 Generator Przychodu, 02 Laboratorium Technologii, 03 Rozwój i Inteligencja, 04 Życie i Czytanie, 05 Archiwum.
- Fenrir pozostaje warstwą przekrojową ewaluacji.
- `archiwum_mirror_002` zachowuje trzy pozycje wcześniejszego publicznego rejestru, których nie ma jako osobnych rekordów w aktualnym eksporcie Muse. Nie są liczone do bieżących 57.

## Narzędzia

- `narzedzia/waliduj.py` sprawdza unikalność ID i kodów, wymagane pola, gałęzie, statusy, ścieżki podstron i powiązania.
- `narzedzia/generuj.py` waliduje rejestr, generuje mapę w `index.html` oraz podstrony `przestrzenie/*.html`.
- `narzedzia/test_zgodnosci.py` porównuje karty i podstrony z rejestrem.

## Aktualizacja

1. Zaktualizuj `dane/przestrzenie.json` na podstawie zatwierdzonego eksportu Muse.
2. Uruchom `python3 narzedzia/waliduj.py`.
3. Uruchom `python3 narzedzia/generuj.py`.
4. Uruchom `python3 narzedzia/test_zgodnosci.py`.
5. Sprawdź stronę na telefonie i komputerze przed scaleniem.

Prywatne wnętrza przestrzeni nie są publikowane. Status koncepcyjny nie oznacza działającej funkcji.
