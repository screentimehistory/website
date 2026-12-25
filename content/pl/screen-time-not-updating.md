---
title: Czas przed ekranem nie aktualizuje się — jak to naprawić?
description: Czas przed ekranem może utknąć po aktualizacji lub przy wolnej synchronizacji. Uruchom urządzenie ponownie i sprawdź opcję Na wszystkich urządzeniach.
question: Dlaczego mój Czas przed ekranem się nie aktualizuje?
updated: 2026-12-01
related: screen-time-not-showing, share-across-devices-not-working, screen-time-wrong, screen-time-reset-after-ios-update, screen-time-on-mac
schema: howto
---
**Zwykle to opóźnienie, nie utrata danych.** Na samym urządzeniu Czas przed ekranem zazwyczaj aktualizuje się w ciągu kilku minut. Raport może jednak utknąć po aktualizacji systemu, przy niskim poziomie baterii lub gdy dane z innego urządzenia jeszcze się nie zsynchronizowały. Na jednym urządzeniu najczęściej pomaga ponowne uruchomienie. Jeśli zastygłe liczby dotyczą innego urządzenia — iPhone’a oglądanego na Macu lub telefonu dziecka na urządzeniu rodzica — przyczyną niemal zawsze jest synchronizacja, która może opóźniać się o godziny.

## Jak przywrócić aktualizowanie Czasu przed ekranem

1. Całkowicie zamknij Ustawienia (lub Ustawienia systemowe na Macu) i otwórz je ponownie. Raport nie zawsze odświeża się, gdy pozostaje otwarty.
2. Sprawdź, czy **Aktywność w aplikacjach i witrynach** nadal jest włączona w **Ustawienia** > **Czas przed ekranem**.
3. Uruchom urządzenie ponownie.
4. Zainstaluj oczekujące aktualizacje w **Ustawienia** > **Ogólne** > **Uaktualnienia** (Mac: **Ustawienia systemowe** > **Ogólne** > **Uaktualnienia**).
5. Sprawdź poprawność daty i godziny: włącz automatyczne ustawianie w **Ustawienia** > **Ogólne** > **Data i czas**.
6. Dla danych innego urządzenia podłącz oba do Wi-Fi, odblokuj i zostaw na jakiś czas. Sprawdź, czy opcja **Na wszystkich urządzeniach** jest włączona w ustawieniach Czasu przed ekranem na obu.

## Dlaczego Czas przed ekranem przestaje się aktualizować

### Wolna synchronizacja między urządzeniami

Dane użycia z innych urządzeń przechodzą przez iCloud. Apple nie gwarantuje konkretnego czasu — w praktyce trwa to od minut do wielu godzin. Urządzenie uśpione, offline lub z niskim poziomem baterii może wysłać dane później. To najczęstszy powód, dla którego Mac pokazuje wynik iPhone’a sprzed kilku godzin.

### Tryb niskiego zużycia energii i ograniczenia w tle

Tryb niskiego zużycia energii ogranicza działanie w tle, w tym część synchronizacji. Relacje społeczności sugerują, że może też spowalniać synchronizację Czasu przed ekranem. Apple nie dokumentuje tego konkretnie dla tej funkcji, więc traktuj to jako prawdopodobny, a nie potwierdzony czynnik.

### Tuż po aktualizacji iOS lub macOS

Użytkownicy często zgłaszają zawieszony lub pusty raport przez mniej więcej dzień po dużej aktualizacji. Zwykle pomaga restart, a czasem po prostu upływ czasu. Jeśli jest poprawka, najczęściej trafia do późniejszej aktualizacji uzupełniającej, więc instaluj kolejne wersje.

### Zmiana daty, godziny lub strefy czasowej

Gdy zegar przeskoczy, Czas przed ekranem może przypisać użycie do niewłaściwego dnia. Wygląda to tak, jakby dzisiejszy wynik stał w miejscu. Podróż między strefami daje podobny efekt przez jeden dzień.

### Zawieszony raport dziecka

W Chmurze rodzinnej urządzenie dziecka musi być online i zalogowane na jego konto Apple, aby rodzic widział nowe liczby. Najpierw spróbuj uruchomić urządzenie dziecka ponownie.

## Ostateczne kroki

Jeśli raport nie zmienia się od kilku dni:

- Wyloguj się z konta Apple i zaloguj ponownie (Ustawienia > Twoje imię > **Wyloguj się**). Może to wyzerować Czas przed ekranem na tym urządzeniu.
- Wyłącz i włącz **Aktywność w aplikacjach i witrynach**. To częsta porada na forach społeczności Apple. Przywraca raportowanie, ale usuwa historię na urządzeniu.
- Jeśli żaden sposób nie pomaga, skontaktuj się ze Wsparciem Apple.

Przed tymi próbami zrób zrzuty wszystkiego, co chcesz zachować. Jeśli raport jest pusty, a nie zawieszony, zobacz [Czas przed ekranem nie pokazuje danych](/screen-time-not-showing/).

## W czym pomaga Screen Time History

[Screen Time History](/) odczytuje dane na Macu, więc pokazuje to, co Apple zarejestrowało i zsynchronizowało. Dotyczą go te same opóźnienia: dni iPhone’a pojawią się po synchronizacji z Makiem. Różnica polega na zachowywaniu zarejestrowanych dni od instalacji. Dzięki temu ostateczne wyzerowanie danych na Macu nie usuwa historii już zapisanej w aplikacji.
