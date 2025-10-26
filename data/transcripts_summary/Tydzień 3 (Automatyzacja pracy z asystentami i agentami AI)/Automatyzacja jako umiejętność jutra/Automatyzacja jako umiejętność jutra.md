# Automatyzacja jako umiejętność jutra

Make.com jest centralnym narzędziem w zaproponowanych lekcjach, które pozwala łączyć aplikacje bez pisania kodu i tworzyć krótkie, wyspecjalizowane asystenty do codziennych zadań. Dzięki „klockom Lego” cyfrowych integracji użytkownik konfiguruje scenariusze A→B→C, by oszczędzać czas i energię na nudnych, powtarzalnych czynnościach. W budowaniu architektury automatyzacji kluczowe są proste elementy: trigger (zdarzenie uruchamiające), akcja (co się dzieje), a także możliwości testowania i dopasowywania danych. Platforma oferuje darmowy plan z aż tysiącem kredytów miesięcznie, co umożliwia praktyczne testy i naukę podstaw bez dużych kosztów. Make zachęca, by stać się architektem własnych procesów, a nie tylko ich użytkownikiem.

## Fundamenty budowania automatyzacji: trigger, akcja, mapowanie, testy i scheduling

- Automatyzacje budujemy na podstawie trzech podstawowych elementów: trigger (co uruchamia scenariusz), akcja (co się wydarza w odpowiedzi na trigger) oraz mapowanie danych z jednego kroku do drugiego. 
- Mapowanie danych pozwala wykorzystać wartości z jednego modułu (np. z formularza) jako dane wejściowe dla kolejnego (np. adres mailowy, imię). 
- Testowanie modułów można wykonywać pojedynczo (“RUN THIS MODULE ONLY”) w celu weryfikacji poprawności danych i przepływu.
- Make używa interwałów do uruchamiania automatyzacji; minimalny interwał wynosi 15 minut, co wpływa na to, jak szybko użytkownik otrzymuje odpowiedzi po zdarzeniu.
- Harmonogramy (scheduling) umożliwiają uruchamianie scenariuszy według wybranych godzin/dni (np. codziennie o określonej porze), co rozszerza możliwość automatyzacji poza natychmiastowe odpowiedzi na trigger.

## Scenariusz #1: Automatyczna obsługa formularzy kontaktowych

- Trigger to nowe zgłoszenie w Google Forms (Watch Responses), po połączeniu konta Google i wskazaniu formularza.
- Akcja to Gmail – Send Email, zmapowaniem danych z formularza do treści i odbiorcy maila (dynamiczne wartości zamiast ręcznego wprowadzania adresu).
- Temat maila: „Dziękujemy za dołączenie na webinar”; treść maila może być spersonalizowana dzięki wartościom z formularza (np. imię i nazwisko).
- Testowanie polega na wypełnieniu formularza i obserwacji, czy Make wykonał scenariusz oraz czy mail trafił do skrzynki odbiorczej.
- Make wyjaśnia ograniczenia: interwał 15 minut między kolejnymi próbami pobrania nowych zgłoszeń; w praktyce oznacza to, że potwierdzenia mogą być wysyłane z pewnym opóźnieniem, nie natychmiast po wypełnieniu formularza.

## Scenariusz #2: Automatyczne wysyłanie zbiorczych maili

- Źródłem danych jest Google Sheets (tabela z kolumnami: Imię, Nazwisko, E-mail, Zadanie, Deadline). Scenariusz zaczyna się od modułu Google Sheets – Search Rows, który zwraca wszystkie rekordy.
- Dla bezpieczeństwa na początku lepiej używać opcji CREATE A DRAFT (wersje robocze) zamiast bezpośredniego wysyłania maili; Make automatycznie iteruje po wszystkich rekordach arkusza.
- Odbiorcę maila mapujemy na kolumnę z e-mailem (np. kolumna C). W treści i temacie wykorzystujemy zmienne z arkusza (imię, zadanie, deadline) dla personalizacji.
- W treści maila stosujemy HTML, by zachować formatowanie (użycie znaczników HTML do wprowadzenia odstępów/enters). 
- Po przetestowaniu draftów można zweryfikować w Gmailu, że wszystkie wiadomości są poprawnie przygotowane. Mechanizm iteruje po wierszach aż do końca listy.
- W praktyce takie podejście pozwala wygodnie przygotować wiele spersonalizowanych maili bez ręcznego kopiowania i wklejania. 

## Scenariusz #3: Dodaj AI do swoich automatyzacji

- Cel: zintegrować Make z modelem językowym (AI) i zautomatyzować tworzenie personalizowanego podsumowania dnia na podstawie kalendarza.
- Trigger to harmonogram (Schedule); pobieramy wydarzenia z Google Calendar (Google Calendar – SEARCH EVENTS) dla następnego dnia i wyświetlamy je w przystępnej formie.
- Dane wejściowe przygotowuje Text Aggregator: z zestawu wydarzeń wybieramy organizatora, nazwę wydarzenia, miejsce, opis, szczegóły, start i koniec. Z danych gromadzonych przez moduł Calendar tworzymy zwięzły zestaw informacji.
- Gemini (Google) – Create a Completion przetwarza zmapowane dane według promptu. Model Flash-Lite jest rekomendowany do szybkiego przetwarzania tekstu; prompt ma formę roli USER, z parametrami dynamicznie dostarczanymi przez poprzednie moduły.
- Zwrócony wynik (podsumowanie) jest najpierw konwertowany z Markdown na HTML (Markdown to HTML), aby format maila był czytelny w Gmailu.
- W wiadomości e-mail ponownie używamy Gmail (odbiorca to sam siebie) z tematem „podsumowanie nadchodzących spotkań” i treścią z HTML-em z modułu Gemini. Następnie ustawiamy harmonogram (Everyday) na godzinę 23:59, aby wiadomość dotarła rano, np. o 7:00.
- Wnioskiem z tej części jest pokazanie, że AI może działać jako prosty, personalny asystent dla kalendarza i codziennych zadań, a Make zapewnia granice i łatwość integracji. Wskazano również na ochronę kluczy API (nie publikuj kluczy) i na możliwość korzystania z darmowych kluczy w testach, zanim podłączymy pełne konta płatne.

## Praktyczne wskazówki i ograniczenia

- Make działa na zasadzie „scenariuszy” – łatwo łączysz setki narzędzi (Gmail, Google Sheets, Slack, modele językowe) bez kodowania, a darmowy plan wystarcza do nauki podstaw i testów.
- Praca z automatyzacjami wymaga ostrożności: testuj pojedyncze moduły, aby upewnić się, że mapowanie danych jest prawidłowe i że wiadomości trafiają do właściwych odbiorców.
- Interwały i scheduling wpływają na czas realizacji. W przykładach ogólnych: triggery mogą być uruchamiane co 15 minut (lub zgodnie z zaplanowanym harmonogramem), a codzienne raporty mogą być wysyłane o wybranej godzinie (np. 23:59 dla podsumowania, które trafia do skrzynki o 7:00).
- Warto zaczynać od wersji roboczych (e.g., Drafty w Gmailu) przed pełnym wysyłaniem maili, aby uniknąć przypadkowych błędów.
- W integracjach AI używa się gotowych konstrukcji promptów i transformacji danych (Text Aggregator, Markdown to HTML), by przekształcić surowe dane w zwięzłe, czytelne odpowiedzi; pamiętaj o bezpieczeństwie kluczy API i korzystaj z darmowych limitów testowych w pierwszych eksperymentach.
- Rozwój automatyzacji nie wymaga natychmiastowego tworzenia „pełnych agentów” — prosty, dobrze zrobiony workflow często rozwiązuje realne problemy i oszczędza czas.

## Kluczowe wnioski

- Automatyzacja pracy z Make.com pozwala odzyskać czas dzięki łączeniu aplikacji bez programowania i tworzeniu cyfrowych asystentów.
- Trzy proste scenariusze pokazują, jak zautomatyzować codzienne zadania: obsługa formularzy (auto-mail potwierdzający), wysyłka zbiorczych maili z arkuszy oraz integracja AI z kalendarzem do generowania podsumowań.
- Udostępnione zasoby (trigger, akcja, mapowanie, testy, interwały) dają solidną bazę do budowania własnych, bezkodowych automatyzacji, które działają 24/7.
- Wykorzystanie AI w automatyzacji nie musi być skomplikowane—proste połączenie modułów ( Text Aggregator, Markdown to HTML, Gemini) pozwala tworzyć wartościowe, personalne wiadomości i podsumowania. Zachowaj ostrożność w udostępnianiu kluczy API i testuj krok po kroku.