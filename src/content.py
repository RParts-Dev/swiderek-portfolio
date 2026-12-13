PROJECTS = [
dict(slug="r-parts-develop",title="R-Parts Develop",category="Oprogramowanie",status="W rozwoju",subtitle="Własny ekosystem automatyzacji sprzedaży, produkcji i integracji katalogów dostawców.",description="Własny ekosystem automatyzacji sprzedaży, magazynu i produkcji. Rozwijany na podstawie rzeczywistych potrzeb firmy R-Parts, obejmuje także import katalogów dostawców do niezależnej bazy danych.",tags=["SQL","PowerShell","JavaScript","Git","API"],sections=[("Cel projektu","Ograniczyć ręczne przepisywanie danych, uporządkować przepływ informacji i połączyć istniejące narzędzia bez konieczności wymiany całego zaplecza informatycznego."),("Zakres prac","Integracje z Subiektem GT i Sello NX, synchronizacja stanów magazynowych, obsługa procesów sprzedaży oraz własne narzędzia przeglądarkowe. Rozwijany jest także panel wspomagający organizację produkcji."),("Kierunek rozwoju","Modułowa architektura, zarządzanie wersjami w Git, większa odporność na błędy i kolejne integracje z dostawcami. Szczegóły konfiguracji i kod produkcyjny pozostają niepubliczne.")],kind="software"),
dict(slug="olejarka",title="Automatyczna olejarka łańcucha",category="Elektronika",status="W rozwoju",subtitle="Kompaktowy sterownik smarowania do motocykla.",description="Kolejna generacja własnej olejarki motocyklowej: od analogowego układu czasowego do kompaktowego sterownika opartego na mikrokontrolerze.",tags=["ATtiny85","NE555","12 V","Prototyp"],sections=[("Punkt wyjścia","Pierwsza konstrukcja wykorzystywała układ czasowy NE555. Projekt powstawał z myślą o wygodnej regulacji dawkowania oleju podczas jazdy."),("Nowa generacja","Rozważany jest niewielki moduł Digispark ATtiny85 z regulacją czasu i sterowaniem elektrozaworem. Priorytetem jest mały rozmiar, prostota obsługi i odporność na warunki motocyklowe."),("Następne kroki","Prototyp elektroniki, test sterowania zaworem i projektu obudowy drukowanej w 3D. Schemat i parametry końcowe zostaną opisane po weryfikacji.")],kind="oiler"),
dict(slug="elektronika",title="Elektronika i sterowniki",category="Elektronika",status="Obszar projektowy",subtitle="Małe układy zaprojektowane do konkretnych zastosowań.",description="Praktyczna elektronika: sterowanie, elementy wykonawcze, prototypowanie i szukanie możliwie prostych rozwiązań.",tags=["Układy czasowe","Mikrokontrolery","Prototypowanie"],sections=[("Podejście","Najpierw funkcja i warunki pracy, później wybór układu. Istotne są dostępność części, prostota naprawy i kompaktowa konstrukcja."),("Obszary zainteresowań","Układy analogowe, mikrokontrolery, sterowanie cewkami i interfejsy użytkownika."),("Dokumentacja","Przyszłe wpisy będą obejmować założenia, prototypy i wnioski z prób.")],kind="electronics"),
dict(slug="laser-co2",title="Laser CO₂ i produkcja",category="Produkcja",status="W użyciu",subtitle="Od rysunku wektorowego do gotowego elementu.",description="Projektowanie uszczelek technicznych i przygotowywanie produkcji na własnym laserze CO₂. Połączenie pracy z geometrią, materiałem i optymalizacją cięcia.",tags=["CAD","SVG","CO₂","Uszczelki"],sections=[("Proces","Przygotowanie geometrii, kontrola konturów, rozłożenie elementów na arkuszu oraz wykonanie detali."),("Cel optymalizacji","Zmniejszenie strat materiału i ryzyka pokrywających się konturów, a także usprawnienie przygotowania zleceń."),("Dalszy rozwój","Automatyzacja układania elementów i kontroli plików wektorowych, bez publikowania katalogu produkcyjnego.")],kind="laser"),
dict(slug="druk-3d",title="Druk 3D",category="Produkcja",status="Obszar projektowy",subtitle="Obudowy, uchwyty i elementy warsztatowe.",description="Modelowanie elementów użytkowych, które rozwiązują konkretny problem konstrukcyjny i pozwalają szybko sprawdzić pomysł.",tags=["CAD","Obudowy","Prototypy"],sections=[("Zastosowania","Obudowy dla elektroniki, elementy organizacji pracy i prototypy części pomocniczych."),("Praktyka","Projekt uwzględnia montaż, dostęp do elementów, warunki użytkowania oraz możliwość kolejnej iteracji."),("Plany","Rozwój kompaktowej obudowy sterownika olejarki i publikacja zweryfikowanych wniosków projektowych.")],kind="print"),
dict(slug="mechanika",title="Mechanika i motocykle",category="Mechanika",status="Obszar projektowy",subtitle="Naprawy, modyfikacje i rozwiązania warsztatowe.",description="Wieloletnie doświadczenie z motocyklami, w tym odbudową silników i poszukiwaniem trwałych, funkcjonalnych rozwiązań.",tags=["Motocykle","Diagnostyka","Konstrukcja"],sections=[("Praktyka","Serwisowanie i odbudowywanie motocykli, w szczególności konstrukcji Yamaha XT i Ténéré, oraz diagnozowanie usterek mechanicznych."),("Podejście","Zrozumienie przyczyny problemu przed wymianą części, dbałość o możliwość serwisowania i dobór rozwiązań do rzeczywistej eksploatacji."),("Dziennik","Miejsce na opisy modyfikacji, własnych przyrządów i technicznych wniosków z eksploatacji.")],kind="mechanics"),
dict(slug="automatyka",title="Automatyka i PLC",category="Automatyka",status="Nauka i rozwój",subtitle="Sterowanie procesami i diagnostyka techniczna.",description="Rozwój kompetencji związanych ze sterowaniem maszynami i automatyką przemysłową, w oparciu o praktykę utrzymania ruchu.",tags=["PLC","CODESYS","Czujniki","Diagnostyka"],sections=[("Doświadczenie","Praca przy maszynach, diagnostyka czujników, silników i falowników, korzystanie ze schematów oraz wsparcie zespołów produkcyjnych."),("Nauka programowania","Plan nauki PLC z wykorzystaniem środowiska CODESYS i symulacji. To obszar rozwijany, nie deklaracja gotowych wdrożeń PLC."),("Kolejne tematy","Podstawy logiki sterowania, bloków funkcyjnych, sekwencji i diagnostyki algorytmów.")],kind="plc")
]
ENTRIES=[
dict(slug="katalog-projektow",date="2026-12-12",title="Otwarcie dziennika projektów",category="Portfolio",project=None,summary="Jedno miejsce na projekty, ich założenia i praktyczne wnioski.",body=["Portfolio łączy projekty informatyczne, elektroniczne i mechaniczne. Zamiast samej listy umiejętności będzie pokazywać konkretne problemy i sposoby ich rozwiązywania.","Dziennik ma dokumentować etapy pracy, decyzje projektowe oraz wnioski. Publikowane materiały będą wolne od danych klientów, haseł i konfiguracji produkcyjnych."]),
dict(slug="porzadkowanie-automatyzacji",date="2026-12-06",title="R-Parts Develop: porządkowanie kodu i wersji",category="Oprogramowanie",project="r-parts-develop",summary="Migracja własnych skryptów do repozytorium i uporządkowanie dokumentacji.",body=["Rozpoczęte porządkowanie skryptów automatyzujących pracę i wprowadzenie kontroli wersji w Git. Dokumentacja ma ułatwiać zrozumienie zależności między poszczególnymi narzędziami.","Kolejne wyzwanie to rozbudowa integracji i odporności na błędy bez zakłócania działających procesów. Publiczny opis pozostaje na poziomie architektury i doświadczeń."]),
dict(slug="olejarka-attiny85",date="2026-12-05",title="Olejarka: w stronę mniejszego sterownika",category="Elektronika",project="olejarka",summary="ATtiny85 jako punkt wyjścia do nowej generacji olejarki.",body=["Dotychczasowy układ oparty na NE555 stał się punktem wyjścia do kolejnej konstrukcji. Nowy sterownik ma zająć mniej miejsca i dawać swobodę w kształtowaniu logiki czasowej.","Na tym etapie wybierane są elementy sterowania, regulacji i obudowy. Finalne wartości oraz rozwiązania zostaną opublikowane dopiero po sprawdzeniu prototypu."])
]

# Publiczny opis architektury. Nie zawiera konfiguracji ani kodu wdrożeniowego.
RPARTS = {
    "modules": [
        ('Sprzedaż i zamówienia', 'Działa', 'Subiekt GT, Sello NX', 'Porządkowanie informacji handlowych i przekazywanie danych potrzebnych do realizacji zamówień. Wykorzystanie pól własnych do prezentowania lokalizacji produktów podczas pakowania.'),
        ('Synchronizacja stanów', 'Działa', 'SQL, PowerShell', 'Automatyzacja cyklicznych aktualizacji stanów i kontrola spójności danych pomiędzy wykorzystywanymi systemami.'),
        ('Panel produkcji', 'Działa', 'Google Apps Script', 'Własny panel organizuje przygotowanie elementów i priorytety cięcia laserowego. Uwzględnia stany magazynowe, rezerwacje, dwukierunkowe powiązania uszczelek oraz czasowe zmiany materiału, wspierając efektywne wykorzystanie arkusza.'),
        ('Automatyzacja przeglądarki', 'Działa / rozwój', 'JavaScript, Tampermonkey', 'Uzupełnienie brakujących funkcji systemów za pomocą skryptów wspierających obsługę sprzedaży i logistyki.'),
        ('Nadzór i kopie zapasowe', 'Działa / rozwój', 'PowerShell, Git, SQL Server', 'Nadzór nad zadaniami, szyfrowane archiwa, weryfikacja integralności i retencja kopii. Kopie bazy integracyjnej są częścią systemu backupu; procedura odtworzenia została sprawdzona na osobnej bazie testowej.'),
        ('RParts Integrator', 'Działa / rozwój', 'PowerShell, JavaScript, SQL Server', 'Pierwsza działająca integracja katalogu hurtowni: automatyczne pobieranie cennika, sprawdzanie jego poprawności i transakcyjny import cen oraz dostępności. Panel handlowy i powiązania z kartotekami to następny etap.'),
    ],
    "timeline": [
        ('Początek', 'Narzędzia odpowiadające na realne potrzeby', 'Pierwsze skrypty i automatyzacje powstały jako uzupełnienie programów wykorzystywanych w bieżącej działalności.'),
        ('2026', 'Własny panel i automatyzacja procesów', 'Połączenie doświadczenia z produkcją laserową, sprzedażą, stanami magazynowymi i pakowaniem.'),
        ('06.12.2026', 'Porządkowanie architektury i wersjonowanie', 'Rozpoczęcie migracji własnych skryptów do repozytorium Git oraz dokumentowania struktury rozwiązania.'),
        ('07.12.2026', 'Nowe kierunki integracji', 'Rozpoznanie możliwości współpracy z hurtowniami i rozbudowy własnego integratora, także z myślą o części samochodowej.'),
        ('13.12.2026', 'Pierwsza działająca integracja hurtowni', 'Automatyczne pobranie i zweryfikowany import katalogu 13 797 produktów do własnej bazy SQL Server. Rozbudowa systemu kopii zapasowych i test odtwarzania bazy.'),
        ('Kolejny etap', 'Rozwój bez zakłócania działających procesów', 'Dalsze rozdzielanie modułów, rozwijanie mechanizmów nadzoru i stopniowe wdrażanie zweryfikowanych integracji.'),
    ]
}
PROJECTS[0]["sections"] = [
    ("Dlaczego powstał R-Parts Develop?", "W sprzedaży i produkcji część operacji wymagała ręcznej obsługi, a gotowe aplikacje nie zawsze oferowały potrzebne funkcje. Zamiast wymieniać całe zaplecze, rozwijam własne narzędzia uzupełniające istniejące systemy. Celem jest mniej ręcznej pracy i większa spójność danych."),
    ("Założenia techniczne", "Projekt jest rozwijany modułowo: istniejące systemy pozostają podstawą pracy, a własne skrypty, integracje i panele rozwiązują konkretne problemy. Kontrola wersji, nadzór i kopie zapasowe pomagają rozwijać narzędzia w sposób uporządkowany."),
]
ENTRIES.insert(0, dict(slug="r-parts-architektura",date="2026-12-12",title="R-Parts Develop: od skryptów do ekosystemu",category="Oprogramowanie",project="r-parts-develop",summary="Publiczny przegląd modułów, przepływu danych i kierunków integracji.",body=["R-Parts Develop wyrasta z praktycznych potrzeb prowadzenia sprzedaży części i organizacji produkcji. Zamiast budować wszystko od zera, rozwijane są narzędzia współpracujące z istniejącymi aplikacjami.", "W aktualnym opisie rozdzielam automatyzację sprzedaży, synchronizację stanów, panel produkcji, narzędzia przeglądarkowe oraz nadzór. Rozpoznanie integracji dostawców jest osobnym obszarem rozwoju, nie gotową deklaracją funkcjonalności.", "Dokumentacja publiczna opisuje cele, technologie i zależności na poziomie koncepcyjnym. Kod produkcyjny, konfiguracja połączeń, dane klientów oraz dostępy nie są publikowane."]))

RPARTS["integrator"] = {'title': 'RParts Integrator',
 'summary': 'Własna warstwa danych dostawców, niezależna od magazynu firmy.',
 'stats': [('13 797', 'Unikalnych pozycji w pierwszym zaimportowanym katalogu hurtowni.'),
           ('67 sekund',
            'Cały przebieg pobrania, walidacji, importu i retencji w udanej próbie z 13.12.2026.'),
           ('0 duplikatów', 'Wynik kontroli kodów produktów w tym imporcie.')],
 'blocks': [('h2', 'Co już działa?'),
            ('p',
             'Automatyzacja pobiera katalog XLSX za pomocą funkcji eksportu dostępnej na platformie B2B. '
             'Dedykowany profil przeglądarki Firefox, JavaScript i PowerShell obsługują proces pobrania z '
             'ograniczonym czasem oczekiwania. Dane są sprawdzane przed zapisem do osobnej bazy Microsoft '
             'SQL Server.'),
            ('p',
             'Importer zachowuje historię importów oraz rozróżnia dokładny stan od dostępności podanej jako '
             'dolna granica. Kontroluje duplikaty, poprawność rekordów i skrót SHA-256 pliku, chroniąc przed '
             'ponownym importem tego samego źródła. Zapis wykonywany jest w transakcji. Mechanizm retencji '
             'zachowuje trzy ostatnie poprawnie zaimportowane cenniki.'),
            ('p',
             'Kopie zapasowe bazy są weryfikowane, a ich odtworzenie sprawdzono w odizolowanej bazie '
             'testowej przed pierwszym importem produktów. Nowy moduł nie zmienia bezpośrednio kartotek, '
             'stanów magazynu własnego ani aktywnych ofert.'),
            ('h2', 'Kierunek dalszego rozwoju'),
            ('p',
             'Planowany panel integratora umożliwi ręczne powiązania kartotek Subiekt GT z kodami wielu '
             'dostawców, wybór alternatywnych źródeł zakupu, kalkulację rentowności i analizę rotacji. '
             'Kolejnym krokiem będzie kontrola dostępności oraz czasu realizacji ofert z rozróżnieniem '
             'magazynu własnego i dostępności u dostawców.')],
 'note': 'Etap pozyskiwania i zapisu danych działa. Panel zarządzania asortymentem, automatyczna '
         'aktualizacja ofert i reguły handlowe są na etapie planowania.'}

ENTRIES.insert(0, {'slug': 'r-parts-integrator',
 'date': '2026-12-13',
 'title': 'RParts Integrator: pierwsza integracja hurtowni',
 'category': 'Oprogramowanie',
 'project': 'r-parts-develop',
 'summary': 'Automatyczny import 13 797 produktów do SQL Server, walidacja danych i zabezpieczenie ciągłości '
            'pracy.',
 'body': [],
 'blocks': [('h2', 'Od katalogu hurtowni do własnej bazy danych'),
            ('p',
             'Kolejnym obszarem rozwoju R-Parts Develop jest integrator dostawców. Chcę móc oceniać '
             'dostępność i opłacalność asortymentu bez ręcznego sprawdzania kolejnych produktów oraz bez '
             'uzależniania dalszej rozbudowy systemu od jednego dostawcy.'),
            ('p',
             'Pierwszy etap polegał na automatyzacji dostępnej w panelu B2B funkcji eksportu cennika. Po '
             'pobraniu pliku XLSX uruchamiany jest importer PowerShell, który weryfikuje dane i zapisuje je '
             'do niezależnej bazy SQL Server. Rozwiązanie korzysta z dedykowanego profilu przeglądarki oraz '
             'skryptu JavaScript.'),
            ('h2', 'Wyniki pierwszej integracji'),
            ('ul', [[(True, '13 797'), (False, ' produktów i tyle samo unikalnych kodów dostawcy.')],
 [(True, '10 678'),
  (False, ' pozycji z dokładną ilością i '),
  (True, '3 119'),
  (False, ' z dostępnością przedstawioną jako dolna granica (20+).')],
 [(True, '0'), (False, ' zduplikowanych kodów i błędnych rekordów w zweryfikowanym cenniku.')],
 [(True, '67 sekund'),
  (False,
   ' od uruchomienia procesu do zakończenia importu i retencji w udanej próbie z 13 '
   'grudnia.')]]),
             ('h2', 'Integralność i odporność na awarie'),
            ('p',
             'Import obejmuje kontrolę struktury i poprawności danych, sumy SHA-256 plików, historię '
             'operacji oraz zapis transakcyjny. Ponowne wczytanie identycznego pliku jest pomijane, a dane '
             'nie są zastępowane niekompletnym lub niepoprawnym katalogiem bez kontroli. Mechanizm retencji '
             'usuwa zbędne cenniki, zachowując trzy ostatnie poprawnie zaimportowane źródła.'),
            ('p',
             'Równolegle rozbudowałem system kopii zapasowych o natywny backup bazy SQL Server z weryfikacją '
             'oraz szyfrowane archiwum. Przed pierwszym importem produktów przeprowadziłem próbę odtworzenia '
             'bazy w osobnym środowisku testowym i sprawdziłem integralność odtworzonej struktury. Kopie '
             'archiwów podlegają 30-dniowej retencji zgodnie z przyjętymi regułami ochrony.'),
            ('h2', 'Co dalej?'),
            ('p',
             'Sam katalog dostawcy jest dopiero podstawą przyszłego integratora. W kolejnym etapie planuję '
             'lokalny panel do ręcznego powiązania kartotek Subiekt GT z ofertami różnych dostawców. Zależy '
             'mi również na możliwości wyboru spośród kilku alternatywnych źródeł zakupu, a nie na '
             'przywiązaniu jednej kartoteki do jednego kodu hurtowni.'),
            ('p',
             'Docelowo dane mają pomóc oceniać rentowność i rotację asortymentu oraz rozróżniać produkty '
             'dostępne we własnym magazynie od produktów sprowadzanych na zamówienie. Te mechanizmy są '
             'planowane; obecnie działa etap pozyskiwania, walidacji i zapisu danych, bez automatycznej '
             'zmiany ofert lub stanów magazynu własnego.')],
 'note': 'Opis publiczny przedstawia funkcje i wyniki testów. Nie zawiera danych dostępowych, cen zakupu, '
         'kodu produkcyjnego ani informacji identyfikujących dostawcę.',
 'project_anchor': 'integrator',
 'project_label': 'Zobacz moduł RParts Integrator'})

# Zachowujemy historyczną treść wcześniejszego wpisu i dodajemy odsyłacz do aktualizacji.
next(en for en in ENTRIES if en["slug"] == "r-parts-architektura")["update"] = {"date": "13.12.2026", "text": "pierwsza integracja katalogu hurtowni działa. Szczegóły kolejnego etapu: ", "slug": "r-parts-integrator", "title": 'RParts Integrator: pierwsza integracja hurtowni'}

# Katalog pokazuje integrator jako osobną pozycję; pełny opis pozostaje w R-Parts Develop.
INTEGRATOR_CARD = dict(slug="r-parts-integrator", title="RParts Integrator", category="Oprogramowanie", subtitle="Moduł R-Parts Develop: automatyczny import katalogów dostawców, cen i dostępności do SQL Server.", tags=["SQL Server", "PowerShell", "Integracje", "B2B"], kind="integrator", href="/projekty/r-parts-develop/#integrator")
