# Notatka edukacyjna: Multimodalność, RAG i świadomy dobór modeli do zadania

Cel notatki: zintegrowanie kluczowych koncepcji przedstawionych w materiałach o multimodalności, technologii RAG oraz świadomym doborze modeli (Gemini Flash vs Pro) w kontekście codziennej pracy z AI. Notatka łączy wiedzę ze wszystkich filmów lekcji w jedną spójną całość.

## 1) Multimodalność: co to jest i dlaczego ma znaczenie w praktyce
- Multimodalność to zdolność modelu do przetwarzania wielu kanałów danych na wejściu (np. obraz, tekst, dźwięk) oraz do generowania wielokanałowych odpowiedzi na wyjściu (tekst, wykresy, kod, prezentacje wideo). Dzięki temu model może łączyć kontekst z różnych źródeł i dostarczać kompleksowe odpowiedzi.
- Wejście: model potrafi pracować z obrazem, tekstem, dźwiękiem, a nawet wideo. Przykład z lekcji: analityk marketingu wprowadza zrzut ekranu (obraz), raport w PDF (tekst) i nagranie głosu (dźwięk); model analizuje wszystkie trzy źródła naraz.
- Wyjście: po przetworzeniu zapytania model może generować nie tylko tekst, ale także wykresy, kod, a nawet prezentacje wideo. Praktyczne zastosowanie: wygenerowanie filmiku na Instagram na podstawie kilku zdjęć bez konieczności samodzielnego montażu.
- Popularne przykłady modeli multimodalnych to Gemini (Google), GPT (OpenAI) i Claude (Anthropic). Dzięki multimodalności użytkownik może wysłać różne typy danych (np. wykres sprzedaży + opis + notatka głosowa) i otrzymać spójne odpowiedzi dopasowane do kontekstu.

## 2) RAG i grounding: łączenie dużych modeli z wewnętrznymi danymi
- RAG (Retrieval-Augmented Generation) to dwuetapowy proces: najpierw system błyskawicznie przeszukuje wskazaną bazę wiedzy (np. wewnętrzne regulaminy, dokumentacja), a następnie dołącza znalezione fragmenty do zapytania i przekazuje do modelu do wygenerowania odpowiedzi.
- Kluczowe techniki: wektoryzacja treści i embeddingi. Fragmenty dokumentów są konwertowane na wektory i trafiają do zoptymalizowanej bazy danych; zapytanie również jest konwertowane na wektor, co umożliwia wyszukianie semantyczne pod kątem podobieństwa.
- Grounding (uzasadnienie źródłem) polega na podaniu źródeł odpowiedzi (np. link do dokumentu), co zwiększa wiarygodność i ogranicza halucynacje modelu.
- Przykład z lekcji: Notebook LM wykorzystuje RAG do poruszania się po ogromnych wolumenach dokumentów firmowej biblioteki; proces zapewnia kontekst i możliwość odniesienia do konkretnych źródeł.
- Dla przykładu, dzięki RAG model może wygenerować odpowiedź osadzoną w faktycznych danych organizacji, unikając wykrzywiania informacji przez generator sieciowy.

## 3) Świadomy dobór modeli do zadania: kiedy wybrać Flash, a kiedy Pro
- Gemini Flash to zestaw “energetycznych, zwinnych ogrodników sezonowych” — mistrzów szybkich, masowych, powtarzalnych zadań, takich jak obsługa chatbota, kategoryzacja dużych zbiorów maili czy szybkie podsumowania artykułów.
- Gemini Pro to “doświadczony architekt krajobrazu” — lepiej sprawdza się w zadaniach wymagających głębokiej wiedzy, kreatywności i strategicznego planowania (np. rozbudowana strategia biznesowa, scenariusz filmu, złożony kod do aplikacji).
- Cztery pytania prowadzące do decyzji:
  1) Jak złożone jest zadanie? Pro dla złożonych analiz, Flash dla krótkich, szybkich zadań.
  2) Jak ważna jest szybkość odpowiedzi? Flash w czasie rzeczywistym; pro, gdy drobne opóźnienie nie szkodzi.
  3) Czy potrzebna jest kreatywność i niuanse? Pro dla kreatywnych, niuansowanych wyjść; Flash dla prostych, szybkich list i haseł.
  4) Jaki jest budżet? Koszty API i zapytań wpływają na decyzję o użyciu tańszych, szybszych Flash w dużych wolumenach.
- Dodatkowe wskazówki: jeśli korzystasz z API z dużą liczbą zapytań, Flash może być tańszą opcją; platforma LM Arena służy do porównywania mocnych stron modeli (kreatywność, matematyka, długie zapytania).
- W praktyce oznacza to: wybierasz Flash do zadań masowych i szybkich odpowiedzi, Pro do projektów wymagających głębszej analizy, długotrwałej pracy i złożonych wyników.

## 4) Otwarte vs zamknięte modele: konsekwencje wyboru architektury i hostingu
- Modele zamknięte (np. Gemini Pro) działają jako usługa: użytkownik wysyła zapytanie do serwera dostawcy i otrzymuje gotową odpowiedź; nie wgląd w wewnętrzną recepturę modelu, co zapewnia wygodę i bezpieczeństwo.
- Modele otwarte (np. Gemma, Lama, Mistral) udostępniają architekturę i wagi, co pozwala uruchamiać model lokalnie, dostosowywać go do własnych danych (fine-tuning) i wprowadzać modyfikacje w architekturze.
- Otwarte modele dają większą elastyczność i personalizację, kosztem większego nakładu pracy i odpowiedzialności za trenowanie, testy i utrzymanie infrastruktury.
- W praktyce: zarówno podejścia są wartościowe. Zamknięte napędzają innowacje i wygodę, otwarte demokratyzują dostęp do narzędzi i umożliwiają głębszą personalizację. Dodatkowo, wiele firm korzysta z połączeń obu podejść (hybrydy) w zależności od zadania.
- Przykłady: Gemma (Google) jest dostępna jako otwarty kod na repozytorium Hugging Face, co umożliwia lokalne uruchomienie i tuning; Gemini Pro to usługa zapewniająca wysoki poziom jakości i wygodę.

## 5) Praktyczne patterny i przyszłościowe kierunki
- Kontekstowa pamięć i inteligentny dyspozytor: context caching i model optimizer to narzędzia, które mają zadecydować, czy zadanie idzie dalej do Flasha czy Pro, oraz czy korzystać z kontekstu z przeszłych interakcji.
- Agenty AI: autonomiczni asystenci, którzy potrafią zaplanować i wykonać wieloetapowe zadania (np. zorganizować podróż służbową), samodzielnie rezerwować loty, hotele, dodawać spotkania do kalendarza i wysyłać potwierdzenia. To kierunek, który pojawia się w kolejnych tygodniach programu.
- Rozwój samych modeli: nowsze generacje Gemini mają ulepszenia w kodowaniu i wnioskowaniu na bardzo dużej ilości informacji; benchmarking (LM Arena) pomaga zrozumieć, które modele lepiej radzą sobie w konkretnych zadaniach (twórczość, matematyka, obsługa długich zapytań).
- RAG jako standard integracji danych firmowych: wektoryzacja i embeddingi umożliwiają szybkie odnalezienie kontekstu z dokumentów wewnętrznych, co ogranicza halucynacje i wzmacnia trust (grounding).
- Praktyczny pattern: łączenie wątków multimodalnych z RAG pozwala na tworzenie rozwiązań, które odnoszą się do konkretnych źródeł (np. analizy wykresów sprzedaży, raportów, dokumentów technicznych) i generowanie spójnych wyników, które są łatwe do weryfikacji.

## 6) Praktyczne przykłady ilustrujące podejście w działaniu
- Marketing i social media: użycie multimodalności do stworzenia materiału wideo na podstawie kilku zdjęć, bez konieczności samodzielnego montażu.
- Analiza danych biznesowych: łączenie obrazów (np. z ekranu analitycznego), tekstów (raporty) i dźwięku (nagrania) w jednym zapytaniu, aby wygenerować kompleksową analizę trendów i rekomendacje.
- Obsługa klienta i dokumentacja: użycie Flasha do szybkich odpowiedzi i kategoryzacji, Pro do tworzenia długich, jakościowych materiałów (np. strategii, scenariuszy, kodu) w oparciu o wewnętrzne zasoby i dokumenty (RAG + grounding).
- Przykład operacyjny: decyzje budżetowe i planowanie zasobów w oparciu o dane z wielu źródeł oraz generowanie raportów z odpowiednimi źródłami.

## 7) Kluczowe wnioski
- Świadomy dobór modelu zależy od zadania: Flash dla szybkich, masowych, prostych zadań; Pro dla złożonych, kreatywnych i strategicznych projektów.
- Multimodalność znacząco rozszerza zakres zastosowań AI, umożliwiając przetwarzanie i generowanie danych w kilku formatach jednocześnie.
- RAG z groundingiem i embeddingami łączy potężne możliwości LLM z wewnętrznymi źródłami wiedzy, redukując halucynacje i zwiększając wiarygodność odpowiedzi.
- Otwarte vs zamknięte modele dają różne korzyści: wygodę i bezpieczeństwo vs elastyczność i personalizację. Często warto łączyć oba podejścia w zależności od kontekstu.
- Przyszłość to kontekstowe mechanizmy (context caching), inteligentni dyspozytorzy (model optimizer) i agenty AI, które mogą samodzielnie wykonywać wieloetapowe zadania na podstawie jednego polecenia.