---
title: Screen Time History na Maca — funkcje i konfiguracja
description: Screen Time History na Maca zachowuje dane dłużej niż cztery tygodnie, także z iPhone’a dzięki opcji Na wszystkich urządzeniach. Poznaj konfigurację.
question: Czy istnieje aplikacja na Maca zachowująca historię Czasu przed ekranem?
updated: 2026-12-01
related: keep-screen-time-history-forever, screen-time-history-vs-apple-screen-time, mac-screen-time-history, share-across-devices-not-working, export-screen-time-data-mac
schema: howto
faq: true
---
**Tak: Screen Time History to aplikacja na Maca zapisująca Czas przed ekranem każdego dnia, aby dane nie ginęły po około czterech tygodniach.** Odczytuje te same dane, które Mac już rejestruje, a po włączeniu opcji Na wszystkich urządzeniach obejmuje też iPhone’a. Wymaga macOS 14 lub nowszego i pełnego dostępu do dysku. Zachowuje historię od dnia instalacji — nie przywróci dni usuniętych wcześniej przez Apple.

## Konfiguracja

1. Pobierz aplikację ze [strony pobierania](/) i otwórz plik DMG.
2. Przeciągnij **Screen Time History** do folderu **Aplikacje** i uruchom ją z tego folderu.
3. Otwórz **menu Apple** > **Ustawienia systemowe** > **Prywatność i ochrona** > **Pełny dostęp do dysku**.
4. Włącz przełącznik obok **Screen Time History**. Jeśli aplikacji nie ma na liście, kliknij przycisk dodawania (+) i wybierz ją z folderu Aplikacje. Jeśli poprosi o ponowne uruchomienie, zrób to.
5. Na iPhonie otwórz **Ustawienia** > **Czas przed ekranem** > **Zarządzaj czasem przed ekranem** i włącz **Na wszystkich urządzeniach** (w iOS 26 i starszych opcja jest bezpośrednio w **Ustawienia** > **Czas przed ekranem**).
6. Na Macu otwórz **Ustawienia systemowe** > **Czas przed ekranem** i również włącz **Na wszystkich urządzeniach**. Oba urządzenia muszą używać tego samego konta Apple.

Aplikacja jest poświadczona przez Apple i aktualizuje się automatycznie. Jeśli dane iPhone’a nie pojawią się od razu, daj iCloud czas na synchronizację lub zobacz [co zrobić, gdy opcja Na wszystkich urządzeniach nie działa](/share-across-devices-not-working/).

## Co pokazuje aplikacja

- **Sumy i średnie dzienne** dla dowolnego dnia, tygodnia, miesiąca lub roku ze zmianą względem poprzedniego okresu.
- **Kategorie** i **najczęściej używane aplikacje** dla dnia lub wybranego okresu.
- **Mapę cieplną pór dnia** z sumami dla nocy, poranka, popołudnia i wieczoru.
- **Aktywacje ekranu** i **pierwszą aplikację używaną po każdej aktywacji**.
- **iPhone’a i Maca obok siebie**, aby było widać, z którego urządzenia pochodzi czas.
- **Eksport** dziennego czasu poszczególnych aplikacji z całej zapisanej historii.

## Dlaczego wymaga pełnego dostępu do dysku

macOS przechowuje Czas przed ekranem w chronionych bazach systemowych. Pełny dostęp do dysku to jedyny sposób, w jaki pozwala aplikacji je odczytać. Screen Time History używa tego uprawnienia do odczytu danych Czasu przed ekranem i nie wymaga konta.

## Prywatność

Nie ma konta ani analityki. Kopia zapisanej historii trafia na Twoje własne iCloud, do folderu aplikacji. Nic nie jest wysyłane do twórcy aplikacji.

## Ograniczenia bez niedomówień

- **Historia zaczyna się w dniu instalacji.** Dni usuniętych wcześniej przez Apple nie odzyska ani ta aplikacja, ani żadna inna. Im wcześniej ją zainstalujesz, tym więcej zachowasz.
- **Wymagany Mac.** Aplikacja działa na Macu z macOS 14 lub nowszym.
- **Dane iPhone’a zależą od synchronizacji Apple.** Bez opcji Na wszystkich urządzeniach na obu urządzeniach i tego samego konta Apple uwzględniany jest tylko Mac. Opóźnienia synchronizacji Apple oznaczają też opóźnione dane iPhone’a w aplikacji.
- **Pokazuje to, co rejestruje Apple.** Jeśli Czas przed ekranem źle coś policzy, aplikacja pokaże tę samą liczbę. Zobacz [dlaczego Czas przed ekranem bywa błędny](/screen-time-wrong/).
- **Nie blokuje aplikacji.** Nie oferuje funkcji Limity czasu ani Harmonogram Czasu przed ekranem (w iOS 26 i starszych: Czas bez urządzenia i Limity aplikacji) ani kontroli rodzicielskiej. Do tego nadal służy funkcja Apple — ta aplikacja działa obok niej. Porównanie znajdziesz na stronie [Screen Time History a Czas przed ekranem Apple](/screen-time-history-vs-apple-screen-time/).

## Częste pytania

### Czy działa bez Maca?

Nie. Działa na Macu i tam odczytuje dane Czasu przed ekranem. Dane iPhone’a trafiają do niej przez opcję Na wszystkich urządzeniach.

### Czy zmienia ustawienia Czasu przed ekranem?

Nie. Odczytuje dane, nie blokuje ani nie ogranicza aplikacji i nie zastępuje ustawień Apple. Czas przed ekranem działa tak jak wcześniej.

### Co się stanie po ponownej instalacji macOS lub zmianie Maca?

Kopia historii jest przechowywana na Twoim własnym iCloud w folderze aplikacji, więc dane nie znajdują się wyłącznie na dysku jednego Maca.

## W czym pomaga Screen Time History

Ta strona opisuje samą aplikację [Screen Time History](/). W skrócie: zainstaluj ją jak najwcześniej, włącz Na wszystkich urządzeniach na iPhonie i Macu, a od tej chwili każdy dzień będzie zachowywany do widoków miesięcznych i rocznych, porównań oraz eksportu — niezależnie od czterotygodniowego zakresu Apple.
