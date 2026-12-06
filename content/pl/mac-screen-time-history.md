---
title: Jak sprawdzić historię Czasu przed ekranem na Macu?
description: Historię znajdziesz w Ustawienia systemowe > Czas przed ekranem > Aktywność w aplikacjach i witrynach. Obejmuje około czterech tygodni.
question: Jak sprawdzić historię Czasu przed ekranem na Macu?
updated: 2026-12-01
related: screen-time-on-mac, see-screen-time-from-months-ago, knowledgec-db-screen-time, export-screen-time-data-mac, keep-screen-time-history-forever, screen-time-history-app-mac
faq: true
---
**Otwórz Ustawienia systemowe > Czas przed ekranem > Aktywność w aplikacjach i witrynach i cofaj się strzałkami lub za pomocą menu daty.** Możesz przeglądać pojedyncze dni lub całe tygodnie, dla samego Maca albo wszystkich urządzeń. Historia sięga tylko około czterech tygodni: macOS usuwa starsze dni i nie ma ustawienia, eksportu ani kopii iCloud, które zachowywałyby je dłużej.

## Przeglądanie wcześniejszych dni i tygodni na Macu

1. Wybierz **menu Apple** > **Ustawienia systemowe** i kliknij w **Czas przed ekranem** na pasku bocznym.
2. Kliknij w **Aktywność w aplikacjach i witrynach**.
3. W menu podręcznym **Urządzenie** wybierz tego Maca, iPhone’a lub **Wszystkie urządzenia**.
4. **Strzałkami w lewo i w prawo** przechodź o jeden dzień albo otwórz **menu podręczne daty** i wybierz tydzień, na przykład poprzedni.
5. W menu podręcznym **Pokaż** pod wykresem przełączaj aplikacje i kategorie. Kliknij aplikację, aby zobaczyć jej czas w wybranym okresie.
6. Kliknij w **Dzisiaj**, aby wrócić do bieżącego dnia.

Historię aktywacji i powiadomień znajdziesz po powrocie do panelu Czas przed ekranem i otwarciu sekcji **Aktywacje ekranu** lub **Powiadomienia**. Mają podobne elementy sterujące datą.

Jeśli iPhone nie pojawia się w menu **Urządzenie**, włącz **Na wszystkich urządzeniach** na iPhonie i Macu. Konfigurację opisujemy na stronie [Czas przed ekranem na Macu](/screen-time-on-mac/).

## Jak daleko sięga historia i dlaczego

Apple nie podaje konkretnej liczby, ale raport na Macu zachowuje mniej więcej te same cztery tygodnie co iPhone. Gdy dzień stanie się zbyt stary, znika zarówno z Ustawień systemowych, jak i z bazy danych. Nie ma widoku miesiąca ani roku, więc sam raport Apple nie odpowie na pytanie „ile czasu spędzam na Macu w marcu?”. Więcej informacji: [jak daleko sięga historia Czasu przed ekranem](/see-screen-time-from-months-ago/).

## Gdzie na dysku znajduje się historia

Na Macu dane Czasu przed ekranem są przechowywane w bazach systemowych, a nie w pliku, który można po prostu otworzyć. Historycznie główną bazą jest `knowledgeC.db` w `~/Library/Application Support/Knowledge/`, z danymi użycia w tabeli `ZOBJECT` pod nazwami strumieni takimi jak `/app/usage`. Od macOS 13 Apple zapisuje też wiele tych danych w Biome (`~/Library/Biome`), którego formaty nie są udokumentowane i zmieniają się między wersjami.

Odczyt plików wymaga nadania Terminalowi lub innemu narzędziu pełnego dostępu do dysku. Jeśli próbujesz to zrobić, najpierw skopiuj plik i odpytuj kopię. Rekordy obejmują ten sam krótki okres, więc nie odkryjesz w ten sposób starszej historii. Zobacz [knowledgeC.db a Czas przed ekranem](/knowledgec-db-screen-time/).

## Częste pytania

### Czy mogę wyeksportować historię Czasu przed ekranem z Maca?

Nie z Ustawień systemowych — nie ma tam przycisku eksportu. Możesz zrobić zrzuty ekranu, przepisać liczby, samodzielnie odpytać bazę albo użyć aplikacji, która ją odczytuje. Zobacz [eksport danych Czasu przed ekranem na Macu](/export-screen-time-data-mac/).

### Dlaczego Mac pokazuje mniej dni niż iPhone?

Każde urządzenie zachowuje własny zakres od chwili włączenia na nim Czasu przed ekranem. Jeśli na Macu niedawno włączono tę funkcję lub opcję Na wszystkich urządzeniach, wyzerowano Maca albo zalogowano inne konto Apple, ma mniej danych do wyświetlenia.

### Czy kopia Time Machine zachowuje dawny Czas przed ekranem?

Kopia Time Machine może zawierać te bazy systemowe, ale Apple nie oferuje sposobu przywrócenia z niej historii. Ręczna podmiana baz może powodować problemy. Nie traktuj jej jako archiwum historii.

## W czym pomaga Screen Time History

[Screen Time History](/) to aplikacja na Maca, która za Twoją zgodą (pełny dostęp do dysku) odczytuje te same dane i zachowuje każdy dzień od instalacji. Udostępnia widoki miesięcy i lat, średnie dzienne, czas aplikacji i eksport całej historii. Po włączeniu opcji Na wszystkich urządzeniach obejmuje też iPhone’a. Nie przywróci dni usuniętych przez macOS przed instalacją.
