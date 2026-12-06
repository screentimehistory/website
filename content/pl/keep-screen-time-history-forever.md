---
title: Jak zachować historię Czasu przed ekranem na zawsze?
description: Czas przed ekranem usuwa dane po około czterech tygodniach. Zachowuj je wcześniej: rób zrzuty, prowadź notatki lub użyj aplikacji zapisującej każdy dzień.
question: Jak zachować historię Czasu przed ekranem bez ograniczeń czasowych?
updated: 2026-12-01
related: see-screen-time-from-months-ago, screen-time-history-app-mac, export-screen-time-data-mac, screen-time-csv-export, total-screen-time-all-time
schema: howto
---
**Zapisuj dane, zanim Apple je usunie.** Czas przed ekranem zachowuje tylko około czterech tygodni i nie ma ustawienia, które wydłużałoby ten okres. „Na zawsze” oznacza więc kopiowanie danych w inne miejsce przynajmniej raz na kilka tygodni: jako zrzuty ekranu, ręczne zapiski lub za pomocą aplikacji, która przechowuje je automatycznie. Nie da się zachować dni, które już zniknęły. Im wcześniej zaczniesz, tym dłuższa będzie historia.

## Cotygodniowy nawyk bez dodatkowej aplikacji

1. Wybierz stały dzień, na przykład każdy poniedziałek, i ustaw cykliczne przypomnienie.
2. Na iPhonie otwórz **Ustawienia > Czas przed ekranem > Średnia dzienna** (w iOS 26 i starszych: **Cała aktywność (aplikacje i witryny)**).
3. Stuknij w **Tydzień** i cofnij się do zakończonego właśnie tygodnia.
4. Zrób zrzut wykresu z sumą i średnią dzienną.
5. Przewiń niżej i zapisz zrzut listy najczęściej używanych aplikacji, a jeśli Cię interesują — także sekcji **Aktywacje ekranu** i **Powiadomienia**.
6. Przepisz sumę tygodniową i średnią dzienną do arkusza lub notatki: jeden wiersz na tydzień.
7. Umieść zrzuty w albumie Zdjęć o nazwie „Czas przed ekranem”, żeby się nie zgubiły.

Na Macu ten sam raport znajdziesz w **menu Apple > Ustawienia systemowe > Czas przed ekranem > Aktywność w aplikacjach i witrynach**. Wybierz urządzenie w menu podręcznym **Urządzenie**, aby zapisy dotyczyły zawsze tego samego zakresu.

Ponieważ Apple zachowuje mniej więcej cztery tygodnie, pominięcie jednego poniedziałku nie jest problemem. Pominięcie całego miesiąca zostawi trwałą lukę.

## Porównanie dostępnych sposobów

### Zrzuty ekranu

Szybko zachowują wszystko, co widać na ekranie, ale później trudno je przeszukiwać lub sumować. Dobrze sprawdzają się jako uzupełnienie zapisków.

### Ręczne zapiski

Arkusz z datą, sumą tygodniową, średnią dzienną i trzema najważniejszymi aplikacjami. Łatwo sumować go według miesięcy i lat oraz tworzyć wykresy. Zawiera jednak tylko to, co wpiszesz, więc szczegóły poszczególnych aplikacji są zwykle ograniczone.

### Samodzielny odczyt bazy danych (Mac, dla zaawansowanych)

Na Macu dane Czasu przed ekranem znajdują się w bazach systemowych, takich jak [knowledgeC.db](/knowledgec-db-screen-time/). Po nadaniu Terminalowi pełnego dostępu do dysku możesz skopiować bazę, odpytać ją przez `sqlite3` i zapisać wyniki. Zawiera tylko te same kilka tygodni, więc trzeba regularnie powtarzać operację. Apple zmienia sposób przechowywania danych między wersjami macOS bez uprzedzenia. Instrukcję znajdziesz na stronie [eksport Czasu przed ekranem do CSV](/screen-time-csv-export/).

### Aplikacja zapisująca każdy dzień

Aplikacja na Maca z pełnym dostępem do dysku może odczytywać te same dane i na bieżąco zachowywać każdy dzień. Nie musisz pamiętać o poniedziałkowych zapisach i zachowujesz szczegóły poszczególnych aplikacji.

## Co może przerwać historię

- **Wyłączenie Czasu przed ekranem.** Opcja **Wyłącz Aktywność w aplikacjach i witrynach** czyści historię na danym urządzeniu. Najpierw zachowaj potrzebne dane.
- **Nowe urządzenie.** Nowy iPhone lub Mac zwykle zaczyna od zera, nawet po odtworzeniu kopii zapasowej.
- **Zmiana konta Apple.** Wylogowanie lub używanie innego konta może wyzerować raport.
- **Wyłączona opcja Na wszystkich urządzeniach.** Bez niej Mac nie widzi danych iPhone’a, więc zapisywanie na Macu obejmuje tylko jego własne użycie.

Synchronizacja Czasu przed ekranem przez iCloud nie jest kopią zapasową. Udostępnia ten sam krótki okres między urządzeniami i usuwa stare dni w tym samym tempie.

## Czego nie obejmie „na zawsze”

Nie dodasz dni sprzed rozpoczęcia zapisywania. Jeśli potrzebujesz starszych liczb, poszukaj dawnych zrzutów w Zdjęciach i Wiadomościach. To, co można odzyskać, opisujemy na stronie [Czas przed ekranem sprzed kilku miesięcy](/see-screen-time-from-months-ago/).

## W czym pomaga Screen Time History

[Screen Time History](/) to aplikacja na Maca (macOS 14 lub nowszy), która odczytuje te same dane i zachowuje każdy dzień od instalacji, także z iPhone’a po włączeniu opcji Na wszystkich urządzeniach. Kopia historii jest zapisywana na Twoim własnym iCloud, a dzienny czas poszczególnych aplikacji można wyeksportować z całego okresu. Aplikacja wymaga pełnego dostępu do dysku i nie odzyska dni usuniętych przed instalacją.
