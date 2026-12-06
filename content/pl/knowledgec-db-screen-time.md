---
title: knowledgeC.db a Czas przed ekranem na Macu — co warto wiedzieć?
description: knowledgeC.db to baza SQLite macOS z danymi użycia aplikacji. Sprawdź, gdzie jest, jak bezpiecznie ją odczytać i dlaczego zawiera tylko kilka tygodni.
question: Czym jest knowledgeC.db i jak odczytać z niej dane Czasu przed ekranem?
updated: 2026-12-01
related: screen-time-csv-export, export-screen-time-data-mac, mac-screen-time-history, see-screen-time-from-months-ago, keep-screen-time-history-forever
faq: true
---
**knowledgeC.db to baza SQLite, w której macOS zapisuje aktywność, na przykład kiedy i z jakiej aplikacji korzystano.** Kopia użytkownika znajduje się w `~/Library/Application Support/Knowledge/knowledgeC.db` i jest jednym ze źródeł Czasu przed ekranem. Możesz ją odczytać wbudowanym narzędziem `sqlite3`, gdy Terminal otrzyma pełny dostęp do dysku — najlepiej pracować na kopii. Baza nie jest udokumentowana, obejmuje mniej więcej te same cztery tygodnie co raport, a w nowszych wersjach macOS wiele danych użycia trafiło do nowszego magazynu Biome.

## Gdzie jest i co zawiera

Plik znajduje się w bibliotece użytkownika obok plików zakończonych na `-wal` i `-shm`, które przechowują ostatnie zapisy. Główna tabela to `ZOBJECT`. Każdy wiersz jest zdarzeniem z czasem początku i końca oraz nazwą „strumienia”, określającą rodzaj zdarzenia. Dla Czasu przed ekranem istotne są:

- `/app/usage`: aplikacja działająca na pierwszym planie; pole `ZVALUESTRING` zawiera identyfikator jej pakietu (np. `com.apple.Safari`).
- `/app/webUsage`: czas spędzony w witrynach, zapisany dla przeglądarek.

`ZSTARTDATE` i `ZENDDATE` używają czasu bezwzględnego Maca: sekund od 1 stycznia 2001 roku. Dodaj 978307200, aby uzyskać czas uniksowy. Kolumna `ZSOURCE` wskazuje tabelę `ZSOURCE`, która zawiera identyfikator urządzenia. Pozwala to odróżnić wiersze zsynchronizowane z innych urządzeń.

Istnieje też kopia ogólnosystemowa w `/private/var/db/CoreDuet/Knowledge/`, objęta ściślejszą ochroną. Do własnych danych użycia sprawdzaj kopię w swojej bibliotece.

## Jak bezpiecznie ją odczytać

1. Otwórz **menu Apple > Ustawienia systemowe > Prywatność i ochrona > Pełny dostęp do dysku** i włącz uprawnienie dla aplikacji **Terminal**. Zamknij Terminal i otwórz go ponownie.
2. Skopiuj bazę i jej pliki towarzyszące do własnego folderu: `mkdir -p ~/kc && cp ~/Library/Application\ Support/Knowledge/knowledgeC.db* ~/kc/`
3. Otwórz kopię: `sqlite3 ~/kc/knowledgeC.db`
4. Wyświetl strumienie rejestrowane przez Maca: `SELECT ZSTREAMNAME, COUNT(*) FROM ZOBJECT GROUP BY ZSTREAMNAME;`
5. Sprawdź zakres dat: `SELECT datetime(MIN(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime'), datetime(MAX(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime') FROM ZOBJECT WHERE ZSTREAMNAME = '/app/usage';`
6. Po zakończeniu wpisz `.quit`. Jeśli pełny dostęp do dysku nie jest już potrzebny, wyłącz go dla Terminala.

Dlaczego najpierw kopia? System korzysta z oryginalnego pliku. Odczyt kopii nie zakłóci jego pracy i nie zmienisz niczego przypadkiem. Skopiuj też plik `-wal`, inaczej może brakować najnowszych rekordów.

Gotowe zapytanie zapisujące czas według aplikacji i dni do pliku arkusza znajdziesz na stronie [eksport Czasu przed ekranem do CSV](/screen-time-csv-export/).

## Ograniczenia, o których trzeba pamiętać

- **Ten sam krótki okres.** Rekordy są usuwane mniej więcej w tym samym tempie co dane Czasu przed ekranem — po około czterech tygodniach. Baza nie jest ukrytym wieloletnim archiwum i nie odzyskasz z niej usuniętych dni.
- **Biome.** Od macOS 13 i iOS 16 Apple zapisuje wiele danych użycia w Biome, w `~/Library/Biome`, w nieudokumentowanym formacie. W zależności od wersji `knowledgeC.db` może zawierać mniej niż raport, a niektóre strumienie mogą być puste.
- **Brak dokumentacji i zmiany.** Apple może zmienić nazwy tabel i strumieni przy każdej aktualizacji. Zapytanie działające dziś po aktualizacji może nie zwrócić niczego.
- **Sumy nie zawsze będą zgodne.** Czas przed ekranem stosuje własne reguły wobec nakładających się i bardzo krótkich sesji, więc Twoje sumy mogą różnić się od raportu Apple.
- **Dane iPhone’a.** Trafiają na Maca tylko przy włączonej opcji Na wszystkich urządzeniach, a miejsce ich przechowywania zależy od wersji macOS.

## Częste pytania

### Czy mogę otworzyć knowledgeC.db bez pełnego dostępu do dysku?

Nie. macOS chroni folder Knowledge, więc Terminal (lub inna aplikacja) zwróci „Operation not permitted”, dopóki nie otrzyma pełnego dostępu do dysku. Tylko w ten sposób macOS pozwala odczytać dane Czasu przed ekranem.

### Czy knowledgeC.db zawiera starsze dane niż Ustawienia systemowe?

W praktyce nie. Jest czyszczona mniej więcej w tym samym tempie, więc zwykle zobaczysz kilka tygodni, a nie miesięcy.

### Czy knowledgeC.db istnieje na iPhonie?

iOS ma podobne bazy, ale na zwykłym iPhonie nie są dostępne. Aplikacje i użytkownicy nie mogą ich otwierać, dlatego do odczytu tych danych w praktyce służy Mac.

### Czy mogę ją usunąć lub edytować?

Nie rób tego. Edytowanie baz systemowych może zepsuć Czas przed ekranem lub inne funkcje i nie przynosi korzyści. Pracuj wyłącznie na kopiach.

## W czym pomaga Screen Time History

[Screen Time History](/) to aplikacja na Maca odczytująca dane Czasu przed ekranem dzięki pełnemu dostępowi do dysku. Nie musisz samodzielnie pisać zapytań ani śledzić zmian formatu. Zachowuje każdy dzień od instalacji, także z iPhone’a po włączeniu opcji Na wszystkich urządzeniach. Nie przywróci dni, które system już usunął.
