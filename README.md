# SWIDEREK.EU — Engineering & Development

Polskojęzyczne statyczne portfolio techniczne Artura Świderka. Nie wymaga serwera aplikacji, bazy danych ani kluczy API.

## Struktura
- `src/content.py` — publiczne opisy projektów oraz wpisy dziennika
- `src/build.py` — generator HTML i autorskich ilustracji koncepcyjnych SVG
- `src/style.css` — responsywna identyfikacja wizualna
- `dist/` — gotowa witryna statyczna, wersjonowana w repozytorium

## Lokalnie
Python 3 (bez bibliotek zewnętrznych):
```sh
python3 src/build.py
python3 src/build_panel_produkcji.py
python3 src/build_ecommerce.py
python3 src/build_flow.py
python3 -m http.server 8000 --directory dist
```
Otwórz http://localhost:8000. Po edycji treści ponownie uruchom generator.

## GitHub + Cloudflare Pages
1. Utwórz osobne repozytorium (np. `swiderek-portfolio`), nie mieszaj z produkcyjnym R-Parts Automation. Prześlij katalogi src oraz dist i README. Nie przesyłaj katalogu .openai (dotyczy wyłącznie podglądu w ChatGPT).
2. W Cloudflare Pages połącz repozytorium GitHub. Ustaw framework preset None, build command pozostaw pusty, build output directory: dist. Branch produkcyjny: main. Gotowy katalog dist jest już w repozytorium.
3. Przy aktualizacji edytuj src/content.py, wykonaj kolejno wszystkie skrypty budowania z sekcji „Lokalnie” i commituj zarówno źródło, jak i dist. Zmiany wypchnięte do gałęzi produkcyjnej uruchomią wdrożenie.
4. Po sprawdzeniu podglądu dodaj własną domenę swiderek.eu w ustawieniach Custom domains. Zastosuj rekordy DNS podane przez Cloudflare, nie usuwając istniejących rekordów poczty.
5. Weryfikuj domenę i certyfikat TLS przed ogłoszeniem publikacji.

Treści są opracowane jako pierwsza wersja redakcyjna. Ilustracje SVG przedstawiają wyłącznie schematy poglądowe, nie rzeczywiste zdjęcia, schematy wykonawcze ani zrzuty firmowych systemów. Przed publikacją publiczną sprawdź treści i uzupełnij ewentualny kontakt. Nie publikuj danych klientów, kodu produkcyjnego, konfiguracji, adresów wewnętrznych ani danych dostępowych.

Studium przypadku e-commerce z 24.12.2026: treść w `src/ecommerce-case.html`, style i trzy schematy w `src/ecommerce-*`. Uruchom `python3 src/build_ecommerce.py` po generatorze głównym i pozostałych generatorach dodatków. Generator aktualizuje tylko nowy wpis, odpowiednie odsyłacze oraz moduł e-commerce; nie regeneruje pozostałych artykułów. Ponieważ część starszych stron w dist była aktualizowana osobno, przed pełnym przebudowaniem porównaj zmiany z aktualną wersją dist.
