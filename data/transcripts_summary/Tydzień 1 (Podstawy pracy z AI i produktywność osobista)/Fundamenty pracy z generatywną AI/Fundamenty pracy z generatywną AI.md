Fundamenty pracy z generatywną AI — zintegrowana notatka (łącząca wiedzę ze wszystkich filmów)

1) Czym jest Gen AI i rola użytkownika
- Gen AI to rodzaj sztucznej inteligencji, która generuje nowe treści (tekst, obrazy, multimedia) i wykorzystuje duże modele językowe (LLM). Definicja: GEN AI wykorzystuje LLM-y, które są trenowane na ogromnych zestawach tekstu i potrafią rozpoznawać wzorce między słowami i pojęciami, a także generować odpowiedzi.
- Rola człowieka to kluczowy element procesu: to my tworzymy pytania (prompt), dostarczamy kontekst i na końcu weryfikujemy wygenerowane odpowiedzi, aby zminimalizować ryzyko halucynacji.
- Promptowanie to ciągła rozmowa z modelem: dobry prompt zawiera opis zadania, kontekst problemu i przykład rozwiązania zbliżonego zadania; w praktyce warto iterować prompty, dodawać kontekst i przykłady, by model skupił się na istotnych aspektach.
- Halucynacje i weryfikacja: nawet jeśli model generuje odpowiedzi, nie zawsze są one prawdziwe. Każda odpowiedź powinna być sprawdzana, a prompty należy modyfikować, jeśli odpowiedź nie jest wystarczająca lub dokładna.
- Technikami podnoszącymi jakość odpowiedzi są: prompt engineering (precyzyjne formułowanie zapytań i kontekstu) oraz różne tryby promptowania (zero-shot, one-shot, few-shot) w zależności od złożoności zadania.

2) Interfejs, personalizacja i kontekst pracy z Gen AI
- Interfejs i organizacja: czat stanowi centrum pracy; dolny panel służy do wpisywania promptów, powyżej wyświetla się rozmowa, z lewej strony historia konwersacji (możliwość przypinania ważnych konwersacji na górze i edycji ich nazw). W praktyce warto używać wyszukiwarki i projektów do utrzymania porządku.
- Model i wersje: zwykle dostępny jest wybór między co najmniej dwoma modelami (Flash – szybki, do prostych zadań; Pro – analityczny, do złożonych zadań). W Gemini wersje oznacza się numerami (np. 2, 5) – im wyższa liczba, tym nowsza wersja; wersje Pro dostępne są także w wersji bezpłatnej, ale mogą mieć ograniczenia zapytań.
- Personalizacja kontekstu: można dodać zapisane informacje o sobie (stanowisko, preferencje, cele) w ustawieniach (Gemini: sekcja „zapisane informacje”; ChatGPT: sekcja „dostosuj chatbota”). Dzięki temu odpowiedzi są dopasowane do oczekiwań i stylu komunikacji (np. „zwracaj się do mnie zwięźle i profesjonalnie”; „używaj wypunktowań”).
- Dodawanie kontekstu materiałów: możliwość dołączenia plików (PDF, obrazy, filmy, dokumenty z Dysku Google) w celu zadania bardziej konkretnego pytania (np. „Podsumuj ten raport w pięciu punktach”). Kontekst z plików znacznie usprawnia zadania wymagające analizy danych.
- Techniki organizacyjne i workflow: prompt chaining (łączone prompty prowadzące przez serię kroków) oraz Chains of Thought (kroki rozumowania w jednym prompt), czyli sposób, w jaki model rozwiązuje skomplikowane zadania i uzasadnia decyzje. W praktyce umożliwiają one rozbijanie zadań na podzadania i prowadzenie modelu przez kolejne etapy.

3) Gen AI w codziennych zadaniach i techniki promptowania
- Codzienne zastosowania: autopodpisy i korekta maili (np. sprawdzenie gramatyki w angielskim mailu), analiza sentimentu opinii (Google Maps) o firmie, tworzenie krótkich treści od zera (np. mail z propozycją spotkania, reklamacja telefonu), a także krótkie instrukcje i podsumowania z plików. Multimodalność pozwala zapisać nagranie ekranu i przesłać je do analizy.
- Długość promptu a złożoność zadania: dla prostych pytań wystarczy krótki prompt; przy złożonych zadaniach zaleca się dłuższy kontekst (średnia długość promptu w badaniach bywa różna, ale praktyka wskazuje, że bardziej złożone zadania wymagają większego kontekstu).
- Iteracyjność: praca z AI to proces iteracyjny; pierwsze zapytanie rzadko daje idealny wynik, oczekuje się klarowności myślenia i dostosowywania promptu na podstawie uzyskanych odpowiedzi.
- Przeglądanie przebiegu rozumowania: w modelach Pro istnieje możliwość pokazania przebiegu rozumowania (krok po kroku); w łańcuchu myśli (Chain of Thought) podajemy kroki i tok rozumowania potrzebny do rozwiązania podobnego problemu, aby model zastosował podobny tok rozumowania w kolejnych zadaniach.
- Przykłady praktyczne: krótkie prompty dla prostych zadań (np. „Podaj pięć rzeczy na kemping nad jeziorem”); bogatsze konteksty to „podaj cztery pomysły na prezent dla dziesięcioletniej dziewczynki, która lubi kolor fioletowy i koniki”, z określonym budżetem i miejscami zakupu.
- Techniki promptowania: prompt chaining (dzielenie zadania na kroki i łączenie wyników) oraz prompt chaining z podsumowaniami kontrolnymi; Chain of Thought umożliwia jednorazowy, rozbudowany prompt, który obejmuje tok rozumowania.

4) Generowanie obrazów i wideo
- Generowanie obrazów: kluczowe jest precyzyjne opisanie oczekiwanego efektu (styl, motyw, kolory, kompozycja). Przykłady: fotorealistyczna ilustracja nowoczesnej fabryki; ikonografika w stylu komiksu. Czasem w grafice pojawia się tekst, co bywa błędne; należy to uwzględnić w promptach.
- Generowanie wideo: to jeszcze nowość, ale już możliwe tworzenie krótkich sekwencji na podstawie opisu (np. trailer kursu o AI na Marsie). Proces zwykle obejmuje przygotowanie prompta dla narzędzia Veo (model do generowania wideo), a następnie generowanie wideo — na ten moment dostępne w wersji płatnej Gemini, z możliwością testów w EA Studio (VeO bezpłatnie). Generacja wideo nie jest jeszcze doskonała, ale wskazuje kierunek rozwoju.
- Wskazówki projektowe: dobry prompt do obrazu powinien zawierać styl, obiekty, kolory oraz nastrój i kompozycję; dodatkowo cztery parametry: styl obrazu, preferowana kolorystyka, dodatkowe parametry (np. proporcje), perspektywa (np. lot z góry).

5) Integracje Gemini z ekosystemem Google (Kalendarz, Dysk, Gmail)
- Kontekst w jednym miejscu: w ustawieniach Gemini w sekcji Aplikacje można włączyć integrację z ekosystemem Google (Gmail, Kalendarz, Dokumenty). Dzięki temu kontekst może być bezpośrednio wprowadzany z narzędzi używanych na co dzień.
- Gmail: Gemini potrafi streścić w trzech punktach najważniejsze kwestie z ostatniej korespondencji; możliwe jest także podsumowanie maili z całego dnia i wyciągnięcie rekomendacji co dalej zrobić.
- Kalendarz: Gemini odpowiada na pytanie „jak wygląda mój plan dnia” i ile mam dziś wolnego czasu na spotkania przed 17:00; funkcja wyszukiwania w Dysku Google pozwala odnaleźć kluczowe dokumenty (np. CRM) bez koniecznego przypominania przez użytkownika. Gemini może analizować Dysk Google i odnajdywać konkretne informacje, nawet jeśli nie zostały one wyraźnie podane w promptcie.
- Dodatkowe konteksty: podobne integracje dostępne są również w innych narzędziach (np. Claude z kalendarzem Google). Dzięki integracjom chatbot zyskuje dostęp do kontekstu pracy i staje się osobistym asystentem do organizowania zadań i dokumentów.

6) Kluczowe wnioski
- Użytkownik jako kluczowy motor działania: proces korzystania z Gen AI wymaga aktywnego formułowania promptów, dodawania kontekstu i krytycznej weryfikacji otrzymanych odpowiedzi; AI nie zrobi pierwszego kroku samodzielnie.
- Kontekst i konwersacja to podstawa: długie i dobrze dopracowane prompty, wraz z dodatkowymi informacjami (styl, ton, cele), znacznie podnoszą jakość odpowiedzi; prompt chaining oraz Chain of Thought umożliwiają skomplikowane zadania.
- Personalizacja i organizacja: zapisywanie informacji o sobie, ustawianie tonu, dołączanie plików i kontekstowych materiałów skraca czas pracy i poprawia trafność odpowiedzi; możliwość przypinania konwersacji i korzystanie z projektów pomaga utrzymać porządek.
- Multimodalność otwiera nowe zastosowania: generowanie obrazów i wideo wymaga precyzyjnych promptów, uwzględnienia stylu, kolorystyki, proporcji i perspektywy; wideo generowane jest wciąż na wczesnym etapie, ale wskazuje kierunek rozwoju.
- Integracje z narzędziami codziennego użytku: Gemini z Google ekosystem pomaga w praktycznych taskach — streszczenia maili, planowanie dnia, wyszukiwanie plików i dokumentów, co nadaje AI rolę osobistego asystenta i narzędzia do produktywności.

Praktyczne przykłady (kiełkujące z materiałów)
- Krótki prompt z kontekstem: „Podaj mi cztery pomysły na prezent urodzinowy dla dziesięcioletniej dziewczynki, która lubi kolor fioletowy i jest fanką koni i jednorożców. Mój budżet to 100 zł.” (Gemini – demonstracja kontekstu i konkretu).
- Złożone zadanie z podziałem na kroki: „Podziel zadanie na kroki, a następnie wygeneruj prompt dla każdego kroku i użyj wyników jako wejść do następnego kroku” (prompt chaining).
- Weryfikacja i przebieg rozumowania: „poproś Gemini o pokazanie przebiegu rozumowania krok po kroku” (Chain of Thought) i „zobacz, jak model doszedł do odpowiedzi, a następnie dostosuj prompt”.
- Analiza opinii: wklej opinie o firmie z Google Maps i poproś o analizę, co chwalą, a co narzekają (analiza sentimentu).
- Podsumowanie maili w Gmailu: w ustawieniach integracji poproś o streszczenie maili w trzech punktach i rekomendacje działań (podsumowanie kontekstu korespondencji).

Jeśli chcesz, mogę przekształcić powyższą notatkę w format bardziej dopasowany do Twojej platformy (np. prezentacja, skrót dla zajęć, czy materiał do samodzielnej nauki) lub dodać dodatkowe, konkretne przykłady promptów dopasowane do Twojego kontekstu.