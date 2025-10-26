Praktyczna budowa Agentów AI w n8n – spójna notatka z całej lekcji

## Wprowadzenie i architektura platformy N8N
- N8N to elastyczne narzędzie do automatyzacji, które łączy różne aplikacje i usługi, tworząc przepływy prac (workflows) realizujące powtarzalne czynności bez ingerencji człowieka, także z wykorzystaniem agentów AI.
- Możesz pracować w dwóch trybach: w chmurze (N8N Cloud) lub lokalnie na komputerze/serwerze; N8N jest open source i obsługuje ponad 1000 aplikacji, w tym narzędzia AI.
- Przepływy to sekwencje kroków realizujących procesy, które po razie zbudowane, można wielokrotnie wykorzystywać. Przykład: po otrzymaniu e-maila z fakturą automatycznie pobrać załącznik, zapisać go w Google Drive, odczytać dane z dokumentu i zaktualizować arkusz kalkulacyjny.
- W edytorze N8N (canvas) łączysz węzły (nodes) w kolejności, definiując, co ma się dziać krok po kroku. Węzły to cztery główne grupy, w tym cluster nodes używane przy przepływach związanych z agentami AI.

## Budowa przepływów i ich interfejs
- Edytor N8N składa się z pulpitu nawigacyjnego, canvasa (centralnej części) i panelu węzłów po prawej: to tutaj dodajesz, konfigurowasz i łączysz węzły.
- Węzły mają różne role: Trigger (uruchamia przepływ w reakcji na zdarzenie), Action (komunikacja z zewnętrznymi aplikacjami), Core (uniwersalne funkcje, logika, API), Cluster (grupy węzłów współpracujące ze sobą, kluczowe przy agentach AI).
- Aby dodać węzeł, otwierasz panel węzłów, wybierasz interesujący typ (np. AI, Gmail, Google Sheets) i przeciągasz na canvas, następnie łączysz strzałkami. Każdy węzeł ma mini pulpit do uruchamiania pojedynczych kroków (execute step), włączania/wyłączania (activate/deactivate) i usuwania (delete).
- Połączenia i testy: możesz testować poszczególne fragmenty przepływu, bez uruchamiania całego workflow, co znacznie przyspiesza debugowanie.

## Poświadczenia i integracje z usługami zewnętrznymi
- Aby wykonywać operacje w zewnętrznych usługach, N8N wymaga poświadczeń (credentials). Tworzysz je w zakładce Credentials, wybierasz usługę (np. Google Drive) i autoryzujesz połączenie.
- W przypadku Google konieczna jest konfiguracja OAuth2: utworzenie projektu w Google Cloud Console, włączenie odpowiednich API (np. Google Drive API, Google Sheets API), skonfigurowanie ekranu zgody OAuth, a następnie uzyskanie Client ID i Client Secret.
- Kluczowe kroki: w Google Cloud Console wygeneruj OAuth client, skopiuj Client ID i Client Secret, wklej do N8N w odpowiednie pola. Dla niektórych integracji może być wymagane dodanie adresu e-mail do grupy testowej.
- Ogólna zasada: poświadczenia pozwalają N8N wykonywać operacje w Twoim imieniu bez ponownego logowania, a dokumentacja API danego serwisu (np. Google) pomaga w konfiguracji (OAuth2, API Keys, itp.).

## Przykład 1: Przepływ automatyzujący obsługę faktur (Google Sheets, Drive, OCR, kalkulacje VAT)
- Cel: stworzyć pełny przepływ dla faktur obejmujący read-from-GDrive, ekstrakcję danych, zapis do Google Sheets i podsumowanie VAT dla określonego okresu.
- Kroki:
  - Uruchom nowy przepływ (workflow) i zastosuj ręczny trigger z polami start date i end date (określającymi zakres dat).
  - Utwórz arkusz Google Sheets: CREATE SPREADSHEET i dodaj trzy zakładki: SPRZEDAŻ, ZAKUPY, PODSUMOWANIE; przenieś plik do docelowego folderu (MOVE FILE).
  - Uzupełnij arkusz nagłówkami: EDIT FILES (tworzenie pól: numer faktury, data, sprzedawca, nabywca, kwoty). Dodaj nagłówki do każdej zakładki (ADD SHEET), a jeśli pierwszy wiersz z danymi zostanie dodany automatycznie przez APPEND ROW, usuń go (DELETE ROWS/COLUMNS).
  - Pobierz faktury z Google Drive (Search Files and Folders) i pobierz je (download file). Ekstrakt z plików (EXTRACT FROM FILE) konwertuje PDF na tekst.
  - Z użyciem kodu JavaScript (CODE node) wyciągnij kluczowe dane z faktur (INVOICE NUMBER, DATE, SELLER, BUYER, INVOICE TYPE, TOTAL NETTO, TOTAL BRUTTO, TOTAL VAT).
  - Filtruj według dat (IF) – tylko faktury mieszczące się w zadanym zakresie trafiają dalej.
  - Rozdziel faktury na SPRZEDAŻ i ZAKUPY; dla każdej kategorii zapisuj dane do odpowiedniej zakładki arkusza (APPEND ROW) i sumuj wartości (SUMMARIZE).
  - Użyj MERGE, aby połączyć sumy sprzedaży i zakupów, a następnie wprowadź wynik do zakładki PODSUMOWANIE (APPEND ROW). Oblicz różnicę VAT między sprzedażą a zakupami (CODE) i zapisz w PODSUMOWANIU.
  - Powtórz te same kroki dla faktur zakupowych i połącz dane w jedną spójną sekcję podsumowania.
  - Dzięki temu przepływ staje się gotowy do ponownego użycia w kolejnych okresach rozliczeniowych, wystarczy zmienić zakres dat w triggerze.
- Wynik: kompletne zestawienie faktur (SPRZEDAŻ, ZAKUPY) i podsumowanie VAT dla wybranego okresu, z możliwością łatwej ponownej rekonstrukcji dla innych okresów.

## Przykład 2: Agent AI obsługujący skrzynkę e-mail w czasie rzeczywistym
- Cel: zbudować agenta AI, który reaguje na nowe wiadomości e-mail, decyduje o odpowiedzi lub eskalacji, i wykonuje działania w zależności od typu zapytania (z wykorzystaniem Gemini i kluczy API).
- Architektura przepływu:
  - Trigger Gmail – odbieranie wiadomości z trybem Every Minute, co zapewnia praktycznie czas reakcji.
  - Węzeł AI Agent (Cluster Node) z promptem ręcznym. Model językowy to Google Gemini Chat Model (wybrana wersja odpowiednia do analizy tekstu i planowania działań).
  - credentials dla Gemini API (API Key z Google AI Studio) w sekcji Credentials.
  - Pamięć agenta: dodanie Simple Memory z kluczem pamięci np. „wątek mailowy”, aby utrzymywać kontekst rozmowy.
  - Prompt: dwa etapy – klasyfikacja wiadomości (zapytanie, zamówienie, spam) oraz działanie zależne od klasyfikacji (np. generowanie maila do klienta lub pracownika, wywołanie odpowiednich danych z bibliotek produktowych i pracowników).
  - Zasoby (tools): Gmail – WYŚLIJ WIADOMOŚĆ oraz Google Sheets Tool i informacje o pracownikach/produktach, aby agent mógł generować i wysyłać odpowiedzi.
- Działanie w praktyce:
  - Nadchodzi wiadomość „Zamówienie na tonery” – trigger Gmail wywołuje agenta AI.
  - Agent weryfikuje dostępność produktu, informuje klienta i odpowiedniego pracownika; jeśli zapytanie, wyciąga kategorię produktu i generuje podsumowanie dla pracownika; jeśli spam, kończy działanie.
  - Agent samodzielnie decyduje, do kogo wysłać maila, temat i treść, wykorzystując węzeł Gmail – WYŚLIJ WIADOMOŚĆ.
  - Wsparcie zasobami: węzeł Google Sheets Tool służy do pobierania danych o produktach i pracownikach potrzebnych do odpowiedzi.
- Kluczowe elementy: węzeł memory zapewnia utrzymanie kontekstu, prompt definiuje dwustopniowy sposób działania (klasyfikacja → działanie), a wtyczki narzędzi umożliwiają interakcję z zewnętrznym światem (wysyłka e-maili, odczyt danych).
- Wynik: pełny przepływ, w którym Gmail wywołuje agenta AI, agent analizuje treść wiadomości, podejmuje decyzję i wykonuje odpowiednie działania (np. kontakt z klientem, powiadomienie pracownika, wysłanie odpowiedzi).

## Praktyczne wskazówki i dobre praktyki
- Testuj fragmenty przepływów w trybie “execute step” i wykorzystuj kontekstowe menu (trzy kropki) do duplikowania, edycji ustawień czy podglądu danych przepływu bez uruchamiania całego procesu.
- Korzystaj z dokumentacji API dla każdej integracji (np. OAuth2 dla Google) i trzymaj się kroków opisanych w materiałach: skonfiguruj projekt w Google Cloud Console, włącz API, ustaw ekran zgody, zdobądź Client ID/Secret i dodaj redirect URL z N8N.
- Buduj przepływy modułowo i z myślą o ponownym wykorzystaniu: raz zbudowany proces (np. faktury) można użyć w kolejnych okresach po zmianie dat w triggerze.
- Eksperymentuj w środowisku testowym przed podłączeniem do środowiska produkcyjnego (np. nie łącz list mailingowych w pierwszej wersji agenta AI).
- W razie problemów z integracją, odwołuj się do dokumentacji N8N i przykładowych workflow dostępnych w zakładce Workflows na oficjalnej stronie.

Kluczowe wnioski
- N8N umożliwia szybkie prototypowanie i uruchamianie złożonych przepływów, łącząc liczne źródła danych i usługi bez konieczności programowania.
- Poświadczenia (credentials) i konfiguracja OAuth są krytyczne dla bezpiecznej i skutecznej integracji z zewnętrznymi API.
- Przykłady praktyczne z fakturami i agentem AI pokazują elastyczność platformy: od operacyjnych automatyzacji (tworzenie arkuszy, agregacja danych) po interakcję z klientami w czasie rzeczywistym za pomocą AI.
- Dzięki możliwościom węzłów klastrów i pamięci (memory) w agentach AI, N8N pozwala tworzyć zaawansowane scenariusze, które łączą przetwarzanie języka naturalnego z operacjami w chmurze i lokalnymi zasobami.
- Eksperymentowanie, testowanie i stopniowe rozszerzanie funkcjonalności to klucz do skutecznego wykorzystania automatyzacji w codziennej pracy.