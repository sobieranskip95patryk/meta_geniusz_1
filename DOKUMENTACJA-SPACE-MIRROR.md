# META-GENIUSZ™ SPACE MIRROR 002

Standard odwzorowania przestrzeni na stronie publicznej.
Jedno źródło danych, generowanie automatyczne, walidacja przed publikacją.

## Źródło danych

- `dane/przestrzenie.json` — jedyne źródło danych mapy i podstron
  (26 przestrzeni, stabilne id i kod, gałąź 00–05, rodzic, status, wersja,
  data, akcent, przeznaczenie, opis karty, funkcje rzeczywiste, koncepcje,
  powiązania, podstrona; gałęzie z opisem i etykietą filtra).
- Fenrir: warstwa przekrojowa ewaluacji nad piramidą.
- Prywatne wnętrze przestrzeni i pamięci systemu nie jest publikowane.

## Narzędzia (narzedzia/)

- `waliduj.py` — sprawdza unikalność ID i kodów, wymagane pola, relacje
  rodzic–dziecko, gałęzie 00–05, statusy, linki podstron i powiązania.
- `generuj.py` — najpierw waliduje; błędny rejestr blokuje generowanie
  i nic nie zapisuje. Generuje mapę w `index.html` między znacznikami
  SPACE-MIRROR oraz podstrony `przestrzenie/*.html` według wspólnego
  szablonu. SWINGERS INTELLIGENCE™ zachowuje własną
  `swingers-intelligence.html`.
- `test_zgodnosci.py` — wygenerowana mapa i podstrony muszą odpowiadać
  rejestrowi: liczba kart, ID, gałęzie, statusy, linki, treści.

## Aktualizacja przestrzeni

1. Zmień wpis w `dane/przestrzenie.json` (podbij wersję i datę).
2. `python3 narzedzia/generuj.py`
3. `python3 narzedzia/test_zgodnosci.py`
4. Opublikuj zmiany. Nie edytuj ręcznie wygenerowanego HTML.

Podstrona oddziela funkcje rzeczywiste od koncepcji i nie deklaruje
funkcji, których nie ma. Karty mapy linkują do odwzorowań;
filtrowanie gałęzi bez zmian.
