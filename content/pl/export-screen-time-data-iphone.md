---
title: Jak wyeksportować dane Czasu przed ekranem z iPhone’a?
description: iPhone nie oferuje eksportu Czasu przed ekranem. Zapisz raport ręcznie lub zsynchronizuj dane z Makiem opcją Na wszystkich urządzeniach.
question: Jak wyeksportować dane Czasu przed ekranem z iPhone’a?
updated: 2026-12-01
related: export-screen-time-data-mac, screen-time-csv-export, share-across-devices-not-working, keep-screen-time-history-forever, knowledgec-db-screen-time
faq: true
---
**Na iPhonie nie ma opcji eksportu.** Czas przed ekranem w iOS nie ma przycisku eksportowania, udostępniania ani pobierania, a aplikacje nie mogą odczytać surowych danych na telefonie. Masz dwie praktyczne możliwości: ręcznie skopiować raport (zrzuty ekranu lub notatki) albo włączyć opcję **Na wszystkich urządzeniach**, by dane iPhone’a trafiły na Maca, i wyeksportować je stamtąd. W obu przypadkach uzyskasz tylko ostatnie około cztery tygodnie, bo tylko tyle zachowuje Apple.

## Sposób 1: ręczne kopiowanie raportu

1. Otwórz **Ustawienia > Czas przed ekranem** i stuknij w **Średnia dzienna** (w iOS 26 i starszych: **Cała aktywność (aplikacje i witryny)**).
2. Stuknij w **Tydzień** (lub **Dzień**, jeśli chcesz zapisać pojedyncze dni).
3. Zrób zrzut wykresu z sumą i średnią dzienną.
4. Przewiń niżej i w razie potrzeby zrób zrzuty listy najczęściej używanych aplikacji, sekcji **Aktywacje ekranu**, listy aplikacji używanych jako pierwsze po aktywacji oraz sekcji **Powiadomienia**. Najpierw rozwiń pełną listę aplikacji przyciskiem pod nią.
5. Cofnij się do wcześniejszych tygodni i powtórz czynności dla każdego, który chcesz zachować.
6. Jeśli potrzebujesz liczb w arkuszu, przepisz je ze zrzutów. Funkcja Tekst na żywo pozwala zaznaczać i kopiować tekst ze zrzutu ekranu, co przyspiesza pracę.

To działa na każdym iPhonie, nie wymaga komputera, a zrzuty można udostępniać bezpośrednio ze Zdjęć. Przy szczegółowych danych dla wielu aplikacji i dni zajmuje jednak dużo czasu.

## Sposób 2: synchronizacja z Makiem i eksport na nim

Jeśli masz Maca z tym samym kontem Apple, może on wyświetlać dane Czasu przed ekranem z iPhone’a:

1. Na iPhonie otwórz **Ustawienia > Czas przed ekranem > Zarządzaj czasem przed ekranem** i włącz **Na wszystkich urządzeniach** (w iOS 26 i starszych opcja jest bezpośrednio w **Ustawienia > Czas przed ekranem**).
2. Na Macu otwórz **menu Apple > Ustawienia systemowe > Czas przed ekranem** i włącz **Na wszystkich urządzeniach** w dolnej części panelu.
3. Daj urządzeniom czas na synchronizację, a potem na Macu otwórz **Aktywność w aplikacjach i witrynach** i wybierz iPhone’a w menu podręcznym **Urządzenie**.

Gdy dane iPhone’a znajdą się na Macu, masz więcej możliwości: odczyt z bazy systemowej za pomocą `sqlite3` albo aplikację na Maca odczytującą dane Czasu przed ekranem. Zobacz [eksport danych Czasu przed ekranem na Macu](/export-screen-time-data-mac/) oraz instrukcję [eksportu do CSV](/screen-time-csv-export/).

Jeśli iPhone w ogóle nie pojawia się na liście urządzeń, zobacz [co zrobić, gdy opcja Na wszystkich urządzeniach nie działa](/share-across-devices-not-working/).

## Co nie zadziała

- **Kopie zapasowe iPhone’a.** Kopia z Findera lub iCloud nie jest czytelnym eksportem Czasu przed ekranem, a jej odtworzenie nie przywraca dawnych raportów.
- **Aplikacje z App Store.** Interfejsy programistyczne Apple pozwalają aplikacjom ustawiać limity i pokazywać część statystyk we własnym interfejsie, ale nie przekazują im surowej historii użycia do eksportu.

## Częste pytania

### Czy z iPhone’a można wyeksportować Czas przed ekranem do CSV?

Nie. Czas przed ekranem w iOS nie oferuje eksportu do CSV ani do żadnego innego pliku. Na samym telefonie najbliższe temu rozwiązanie to przepisanie liczb ze zrzutów do arkusza.

### Jak daleko wstecz mogę wyeksportować dane?

Tylko tak daleko, jak sięga widoczny raport — około czterech tygodni. Starsze dni są usuwane i żadna metoda ich nie wyeksportuje.

### Czy potrzebuję Maca?

Tylko do drugiego sposobu. Zrzuty ekranu i ręczne notatki wymagają wyłącznie iPhone’a.

### Czy dane iPhone’a dziecka zsynchronizują się z moim Makiem?

Nie można na tym polegać. Opcja Na wszystkich urządzeniach synchronizuje urządzenia z tym samym kontem Apple, a dziecko ma własne konto. Chmura rodzinna pozwala oglądać raport dziecka, ale niezawodnym sposobem zachowania jego wyników są zrzuty tego raportu.

## W czym pomaga Screen Time History

[Screen Time History](/) to aplikacja na Maca, więc korzysta z drugiego sposobu: po włączeniu opcji Na wszystkich urządzeniach odczytuje dane iPhone’a zsynchronizowane z Makiem, zachowuje każdy dzień od instalacji i pozwala wyeksportować dzienny czas poszczególnych aplikacji z całej historii. Nie wyeksportuje dni usuniętych przez Apple przed instalacją.
