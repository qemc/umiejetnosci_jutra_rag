## Środowisko i zestaw narzędzi do tworzenia Agentów AI

- Główne środowisko pracy to Firebase Studio, które umożliwia tworzenie i testowanie aplikacji AI bez instalowania narzędzi na lokalnym komputerze.
- Konfiguracja środowiska w Firebase Studio:
  - NOW WORKSPACE → BACKEND → PYTHON FLASK, nadaj nazwę środowisku, wybierz PIP jako PACKAGE MANAGER, SERVER TYPE: API SERVER.
- Lokalny proces przygotowania agenta wymaga utworzenia wirtualnego środowiska, jego aktywacji oraz zdefiniowania pliku requirements.txt z bibliotekami:
  - Google ADK, Python Dotenv, Google Gen AI.
- Struktura ścieżek i plików:
  - Do folderu uj_ai_agents tworzysz podfolder basic_agent; każdy agent ma agent.py, .env, __init__.py.
- Kluczowe zasoby dostępu:
  - W pliku .env konfiguruje się źródła zasobów (Google AI Studio lub Google Cloud Platform) oraz klucz API (Get API Key z panelu Google AI Studio).
  - Jeśli używasz AI Studio, ustaw Google Gen AI Use Vertex AI na 0 i podaj Google API Key; dla GCP konfiguracja obejmuje projekt, lokalizację i billing.
- Testowanie i uruchomienie:
  - Uruchomienie back-endu i agentów odbywa się poprzez CLI ADK oraz interfejs webowy ADK WEB.

## Struktura i konfiguracja pierwszego agenta ADK

- Każdy agent składa się z trzech plików:
  - agent.py – logika agenta, jego narzędzia i zależności.
  - .env – konfiguracja zasobów, skąd agent czerpie resource’y i sztuczną inteligencję (Gemini).
  - __init__.py – eksportuje/eksponuje pakiet agenta.
- Konfiguracja resource’ów:
  - W pliku .env wskazujesz źródło zasobów: Google AI Studio albo Google Cloud Platform, a także klucze API.
  - Klucz API (Google API Key) generowany z panelu Get API Key i wprowadzony do zmiennej. Dla AI Studio parametry Google Gen AI Use Vertex AI = 0.
- Definicja Głównego Agenta (root agent):
  - Nazwa, opis, model (np. Gemini 2.5 Flash) oraz instrukcja opisująca, co agent ma robić.
  - W przykładzie używamy Gemini 2.5 Flash; instrukcja definiuje rolę agenta i kolejne kroki.
- Uruchomienie i interakcje:
  - Test podstawowy wykonywany jest przez CLI (ADK RUN BASIC_AGENT) i/lub przez interfejs ADK WEB.
  - Początkowo agent odpowiada na pytania o agentach AI i ADK; ograniczony dostęp do Internetu wynika z używanego modelu (Gemini 2.5 Flash).

## Źródła zasobów i klucze dostępu

- Dwa źródła resource’ów dla agenta:
  - Google AI Studio – prototypowanie, klucz API z Get API Key w lewym dolnym rogu panelu.
  - Google Cloud Platform (GCP) – produkcyjne środowisko, konfiguracja projektu, lokalizacji i billing.
- Konfiguracja kluczy:
  - W Google AI Studio generujesz API Key i konfigurujesz Google API Key w środowisku ADK.
  - Dla GCP konfiguracja obejmuje projekt, lokalizację (np. US Central 1) i aktywację konta billing.
- Użycie narzędzi:
  - Do uzyskania Internetu/zasobów wykorzystywane są narzędzia ADK (np. Google Search, BigQuery Tool Set).
  - Dla połączenia z zewnętrznymi danymi używasz różnych narzędzi – w zależności od scenariusza.

## Uruchamianie i testowanie agenta

- Najpierw uruchom cli: ADK RUN <nazwa_folderu_agenta> (np. BASIC AGENT) w celu sprawdzenia autoryzacji i konfiguracji zasobów.
- Następnie uruchom interfejs webowy ADK WEB, aby mieć GUI do rozmowy z agentem.
- Interakcja z agentem:
  - Możesz zadać pytanie typu „Cześć, w czym mogę pomóc?” i otrzymać odpowiedź – początkowo ograniczoną bez dostępu do Internetu.
  - Po dodaniu narzędzi (np. Google Search) agent uzyskuje dostęp do Internetu i generuje bogatsze odpowiedzi.
- Debug i obserwacja:
  - W UI można obserwować historię sesji, zdarzenia i czasy wykonania poszczególnych kroków (sesje, eventy, bottlenecks).
  - W panelu po lewej stronie widoczne są zasoby i źródła, po prawej – odpowiedzi agenta; można analizować, skąd pochodziły informacje.

## Architektura multi-agenta: orkiestracja danych

- Rola podstawowych agentów:
  - BigQuery Agent – łączy się z wewnętrzną bazą BigQuery (dane sprzedaży) i formułuje zapytania SQL do wyciągnięcia kluczowych wskaźników.
  - Insights Finder – uruchamiany w Google Search (źródła zewnętrzne) w celu znajdowania insightów na temat marek, produktów i trendów.
  - Data Harvester – agent równoległy (Parallel Agent), który uruchamia BigQuery i Insights Findera jednocześnie.
  - Report Builder – łączy wyniki z wewnętrznych i zewnętrznych źródeł i tworzy czytelny raport z danymi biznesowymi.
  - Report Generator – agent workflow/sekwencyjny, który określa kolejność uruchamiania subagentów.
- How it works:
  - Data Harvester uruchamia równolegle BigQuery i Insights Finder; po zakończeniu dane trafiają do Report Builder.
  - Report Generator rozpoczyna pracę po zakończeniu Data Harvester, uruchamiając kolejno podagentów i generując finalny raport.
  - Root agent (asystent danych) zarządza całością, definiuje subagenty i ich kolejność (Data Harvester → Report Builder, z użyciem Output Keys).
- Wspólne punkty danych:
  - Output keys (np. BigQuery Output, Insight Output) to mechanizm przekazywania wyników między agentami w jednej sesji.
  - Raport biznesowy łączy dane wewnętrzne (BigQuery) i zewnętrzne (Insights Finder) w jeden spójny dokument raportowy.

## Praktyczne przykłady: od danych po kompleksowy raport

- Przykład 1: agent BigQuery
  - Zadanie: top 5 najlepiej sprzedających się produktów w 2025 roku.
  - Działa:  listuje tabele w datasetcie, wybiera relevantne tabele (np. products, order_items), tworzy SQL, wykonuje zapytanie i zwraca wyniki jako czytelny raport (zamiast surowej tabeli).
  - Wnioski: im lepiej opisane dane (dane wejściowe) – tym skuteczniej agent formułuje zapytania i prezentuje wyniki.
- Przykład 2: agent Insights Finder
  - Zadanie: wyszukiwanie insightów w Google Search na temat marek, produktów i trendów; dostarcza kontekst zewnętrzny do raportu.
- Przykład 3: Data Harvester i Report Builder
  - Data Harvester łączy wewnętrzne dane z BigQuery i dane z wyszukiwania z Insights Finder w jednym kroku równoległym.
  - Report Generator (workflow) scala dane wewnętrzne i zewnętrzne, używając Output Keys, i generuje finalny raport z analityką, wnioskami i rekomendacjami.
- Przykład końcowy: raport Carhartt 2025
  - Scenariusz: raport zawiera dane wewnętrzne (sprzedaż, liczba sprzedanych produktów) oraz dane zewnętrzne (analizy insightów o marce). Raport obejmuje top produkty, całkowity zysk, średni zysk na produkcie, analizę trendów i rekomendacje.
  - Kluczowe wnioski: wraz z lepiej posprzątanymi danymi i dobrze zdefiniowaną instrukcją, multi-agentowy system dostarcza kompleksowy i czytelny raport.

## Kluczowe wnioski

- ADK umożliwia szybkie tworzenie złożonych systemów agentów o strukturze modułowej: agenci LLM-owi (myślący) i agenci workflow (końcowy orkiestrator) mogą pracować razem.
- Narzędzia kluczowe dla integracji danych: Google Search (zewnętrzne źródła), BigQuery Tool Set (źródła wewnętrzne), a także mechanizmy połączeń (Output Keys) do przekazywania wyników między agentami.
- Architektura multi-agentowa (Data Harvester, Insights Finder, BigQuery Agent, Report Builder, Report Generator) umożliwia równoległe pozyskiwanie danych i sekwencyjne generowanie raportu.
- Praktyczne best practices: zadbanie o jakość danych wejściowych (opisane schematy tabel, jednostki, kolumny) i jasna instrukcja dla agenta znacząco wpływają na skuteczność i użyteczność raportów.
- Wersje i hosting: na produkcję rozważaj domek hostingowy dla agentów (Agent Engine, Cloud Run) i odpowiednie podejście do hostingu w organizacji.

Jeśli będziesz chciał rozwijać ten materiał dalej, mogę skrócić lub rozszerzyć poszczególne sekcje, dodać diagram architektury lub krótkie checklisty implementacyjne na poszczególne kroki.