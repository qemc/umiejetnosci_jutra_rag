# Notatka edukacyjna: Zarządzanie projektami AI

## Sekcja 1: Fundamenty skutecznego projektu AI – cel, dane, infrastruktura i zespół
- Sukces projektu AI zależy od czterech kluczowych elementów: jasny cel i zakres (konkretne problemy biznesowe do rozwiązania), odpowiednie dane, odpowiednia infrastruktura techniczna oraz zespół złożony z inżynierów danych, product managerów oraz ekspertów dziedzinowych. Zasady te muszą być zbalansowane, bo brak któregokolwiek elementu prowadzi do niepowodzenia.
- W Booking.com celem nie było zautomatyzowanie obsługi, lecz znaczące ograniczenie liczby połączeń telefonicznych bez pogorszenia satysfakcji klienta. Początkowy model AI miał 60% skuteczności, co w tradycyjnym IT byłoby katastrofą, ale w świecie AI był punktem wyjścia do dalszych eksperymentów i poprawy.
- AI różni się od klasycznego ML: projekt jest bardziej badawczy niż deterministyczny. Sukces mierzymy nie tylko jednym wskaźnikiem, lecz tym, czy model przynosi realną wartość biznesową i czy potrafimy go monitorować w praktyce.
- Organizacja powinna umieć określić, kiedy model jest wystarczająco dobry i kiedy warto kontynuować eksperymenty. W praktyce, udane projekty wymagają iteracji: krok naprzód to hipotezy, testy i uczenie się na błędach, a nie jednorazowe wdrożenie.

## Sekcja 2: Zdefiniuj problem i zastosuj framework RIGC
- Zdefiniowanie problemu ma priorytet nad samym trenowaniem modelu. Jako punkt wyjścia używamy frameworku RIGC, który składa się z czterech elementów: Relewantność (istotność biznesowa), Wpływ (mierzalne korzyści), Grounded in data (oparcie w danych) oraz Compatible (możliwość integracji).
- RIGC stosowany na przykładzie chatbotów w telekomunikacji pokazuje, że projekt musi być istotny dla celów firmy, mieć realny wpływ na procesy i być oparty na istniejących danych oraz łatwe do integracji z obecnymi operacjami.
- Przykłady „czerwonych flag” w RIGC: jeśli nie mamy odpowiednich danych (np. brak metadanych lub danych historycznych), projekt może nie przejść. RIGC działa nie tylko jako ocena, ale także mapa drogowa naprawy fundamentów przed implementacją.
- Trzy praktyczne reguły kciuka pomagające ocenić, czy problem nadaje się do ML: (1) personalizacja vs customizacja – ML ma sens, gdy wzorce są złożone lub zmieniają się w czasie; (2) rozpoznawanie lub łączenie wzorów (np. filtr spamu); (3) powtarzalna sekwencja akcji – w skomplikowanych przypadkach ML może pomóc w doborze formy rekompensaty lub decyzji.

## Sekcja 3: Dane – fundament jakości AI (relewantność, opisanie, kompletność, zróżnicowanie)
- Dane muszą być relewantne (wiązać się z problemem), opisane (dobrze oznaczone), kompletne (braki niszczą naukę) i zróżnicowane (pokazują różne sytuacje). Brak któregoś z tych kryteriów prowadzi do błędnych wzorców lub decyzji.
- Jakość danych to klucz: walidacja wejścia, standaryzacja formatów, automatyczna detekcja anomalii oraz świadomość w zespole, że złe dane prowadzą do złych decyzji. Bez kompletności i jakości danych model będzie lubiący zgadywać.
- W praktyce ważna jest współpraca z ekspertami biznesowymi i ds. danych: identyfikacja, które cechy naprawdę wpływają na decyzje klienta (np. cechy wpływające na konwersję), a które są jedynie „sygnałami” bez biznesowej wartości.
- Słynne podejście do oznaczania danych ukazuje, że warto koncentrować się na kluczowych cechach i utrzymywać proces oznaczeń w pętli: zaczynaj od przypadków o wysokiej pewności, identyfikuj niepewne przypadki i zyskuj opinię ekspertów dla trudnych sytuacji. Oznaczenia budują kontekst i relacje (np. Product to Brand), które wspierają rekomendacje i wyszukiwanie.

## Sekcja 4: Spróbuj bez AI – zweryfikuj prostotę rozwiązania
- Zanim wejdziesz w koszty AI, przetestuj proste, deterministyczne metody. Amazon Just Walk Out pokazał, że za zaawansowaną technologią stoją czasem ludzie. W praktyce warto potwierdzić, czy problem da się rozwiązać prostszymi metodami.
- Cztery kluczowe pytania przed wdrożeniem ML: (1) czy dane zawierają sygnały wystarczające do rozwiązania problemu, (2) czy rozwiązanie przełoży się na realne oszczędności lub przychody, (3) czy organizacja jest gotowa na AI (dane, infrastruktura, kompetencje), (4) czy użytkownicy zaakceptują nowe rozwiązanie.
- Przykłady praktyczne: Żabka może sprawdzić, czy prosty ranking bestsellerów z lokalizacji wystarczy zamiast zaawansowanego rekomendatora; w innym przypadku testy mogą potwierdzić, że lekka automatyzacja z predefiniowanymi odpowiedziami rozwiązuje problem szybciej niż skomplikowany chat bot.
- Zasada ogólna: jeśli problem można rozwiązać prostszą metodą, to AI nie jest potrzebne. Spróbowanie bez AI to najtańszy i najszybszy sposób na weryfikację kierunku.

## Sekcja 5: Wytrenuj model – Minimalny Wykonalny Model (MVM) i rozsądny start
- Rozpocznij od prostych modeli (np. regresja liniowa, drzewa decyzyjne, proste sieci) zamiast od razu głębokich sieci neuronowych. MVM pozwala szybko zweryfikować, czy dane mają wartości predykcyjne i które czynniki są najważniejsze.
- MVM przynosi trzy kluczowe korzyści: (1) weryfikuje wartość danych przed inwestycją w złożone modele, (2) pokazuje, które czynniki najbardziej wpływają na wynik, (3) pomaga ocenić, czy kontynuować prace nad ulepszeniem modelu czy poszukać innego podejścia.
- Przykład z kredytem: okazywało się, że historia kredytowa bywa mniej istotna niż miesięczne wydatki, co wpływa na decyzję o kontynuowaniu pracy nad modelem. W praktyce, jeśli nie ma wyraźnego wzorca, kontynuacja eskalacji do głębszych metod deep learningowych może być nieuzasadniona.
- Zasada: nie zaczynajmy od najtrudniejszych metod. Minimalny, łatwy do zrozumienia model pomaga ustalić realne możliwości i ograniczenia danych, a dopiero potem planujemy dalsze kroki.

## Sekcja 6: Feedback, monitorowanie i siatka bezpieczeństwa
- Zbiór feedbacku to nie tylko metryki (np. accuracy) — kluczowe jest, czy użytkownicy faktycznie korzystają z wyników modelu i czy te wyniki mają sens w praktyce (Netflix, TikTok). Weryfikujemy to także poprzez interfejs użytkownika („biały interfejs”) i obserwację zachowań.
- Monitorowanie na produkcji wymaga szerszego spojrzenia niż same metryki. Accuracy bywa myląca; często istotniejsza jest precyzja (precision) i czułość (recall) i to, czy model faktycznie identyfikuje przypadki wymagające działania (np. oszustwa, zwroty). W zależności od zastosowania dobieramy odpowiednie metryki.
- Siatka bezpieczeństwa (matryca ryzyka AI) określa, kiedy model działa autonomicznie, a kiedy wymaga nadzoru człowieka. Wysoka stawka i niska precyzja → sugeruje decyzje zamiast ich automatyzacji; wysoka stawka i wysokie tempo precyzji → większa autonomia, ale nadal z nadzorem; niska stawka i niska precyzja → najlepiej zignorować wyniki AI.
- Cykl monitorowania jest iteracyjny: po analizie wyników wracamy do definicji problemu, dostosowujemy dane wejściowe, hiperparametry, koszty funkcji i nawet podejście do problemu. Działanie AI to dynamiczny proces, który rośnie wraz z użytkownikami i danymi.

Praktyczne przykłady z materiałów
- Booking.com – channel recommender: od reguł if-else do modeli AI; początkowa skuteczność 60%, późniejszy wzrost do 82% dla klientów z historią kontaktów; cel biznesowy: zmniejszenie liczby połączeń telefonicznych bez pogorszenia satysfakcji.
- RIGC w praktyce: ocena projektów chatbota i wyszukiwania produktów „za pomocą obrazu” w oparciu o four wymogi i trzy reguły kciuka; przypadki sugerują, że bez danych i kompatybilności projekt nie ma sensu.
- CAPTCHA i crowdsourcing Google: przykład efektywnego oznaczania danych i trenowania modeli AI na podstawie zadań ludzi (capcha), co pokazuje wartość oznaczeń i ich jakości.
- Deterministyczne testy przed AI: Just Walk Out w Amazonie – rzeczywistość wymagała pracowników w Indiach; pokazuje, że czasem proste, ludzkie rozwiązania stoją za udanymi wdrożeniami.
- Profilowanie danych i etykietowanie: przykłady oznaczeń w kontekście kosmetyków pielęgnacyjnych – marki, produkty, relacje między produktami a markami; pokazuje, że oznaczenia tworzą kontekst i relacje, a nie tylko etykiety.
- Przykłady metryk i monitorowania: acc vs precision/recall, zastosowania w antyfraudzie (precyzja) i diagnostyce (czułość); Netflix/TikTok – interakcja użytkownika i wpływ na decyzje użytkownika to ważne elementy oceny wartości AI.

Kluczowe wnioski
- Sukces projektu AI zależy od zbalansowania celu biznesowego, jakości danych, odpowiedniej infrastruktury i kompetentnego zespołu; bez jednego z tych elementów projekt ma większe ryzyko niepowodzenia.
- Przed trenowaniem modelu konieczne jest zdefiniowanie problemu i ocena, czy AI ma sens (RIGC). Niewystarczające dane lub brak kompatybilności procesów to sygnały, że warto naprawić fundamenty lub wybrać prostsze rozwiązanie.
- Dane są fundamentem: relewantność, opisanie, kompletność i zróżnicowanie determinują skuteczność. Proces oznaczania danych to ciągły, heurystyczny wysiłek łączący ekspertów biznesowych i data science.
- Zanim zainwestujesz w AI, przetestuj proste metody bez AI i zweryfikuj, czy wpływ na biznes i akceptacja użytkowników uzasadniają inwestycję.
- Minimalny wykonalny model (MVM) pomaga natychmiast zweryfikować wartość i zrozumieć, które cechy mają największy wpływ, zanim przejdziemy do kosztownych, zaawansowanych modeli.
- Feedback, monitorowanie i siatka bezpieczeństwa to nie jednorazowe kroki, lecz cykl iteracyjny. Wysoka skuteczność techniczna nie gwarantuje wartości biznesowej; ważne są odpowiednie metryki, nadzór i decyzje o samodzielności AI w zależności od kontekstu ryzyka.