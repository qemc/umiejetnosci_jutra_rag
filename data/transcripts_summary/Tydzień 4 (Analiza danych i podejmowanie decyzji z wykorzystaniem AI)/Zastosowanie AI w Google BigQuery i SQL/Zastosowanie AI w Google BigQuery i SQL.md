# Zastosowanie AI w Google BigQuery i SQL — notatka łącząca wiedzę ze wszystkich filmów

- Notatka łączy informacje z całej lekcji (Wideo 1–6) w jedną spójną całość, skupiając się na praktyce pracy z Google BigQuery, SQL i narzędziami AI. W treści zachowano oryginalne nazwy narzędzi, metryki i relacje przyczynowo-skutkowe.

## 1) Co to jest Google BigQuery i SQL oraz rola AI w pracy z danymi

- Google BigQuery to narzędzie do przechowywania i analizowania danych o olbrzymich rozmiarach — „petabyte scale data warehouse”. BigQuery potrafi przechowywać i analizować bardzo duże zbiory danych, pozwalając na szybkie wyciąganie informacji z tabel danych.
- Tabele w BigQuery przypominają arkusze kalkulacyjne, ale mogą mieć setki tysięcy rekordów. Komunikujemy się z nimi za pomocą SQL (Structured Query Language): SELECT, FROM, WHERE, GROUP BY, ORDER BY to podstawowe formuły do pracy z danymi.
- SQL to sposób zadawania pytań Twoim danym — pozwala filtrować, łączyć, analizować i modyfikować dane w bazach. Dzięki SQL możemy m.in. pokazać sprzedaż z określonego okresu, znaleźć najlepiej sprzedające się produkty, czy ocenić skuteczność kampanii.
- Wynik zapytania trafia do tabeli i może być eksportowany do Looker Studio, Google Sheets czy Excel (CSV). To umożliwia szybkie przenoszenie danych do narzędzi raportowych.
- AI może pełnić rolę osobistego tłumacza: pomaga przekształcić pytania biznesowe w zapytania SQL, nawet te skomplikowane. Dzięki AI nie trzeba od razu stać się ekspertem programistą — AI wspiera tworzenie zapytań i naukę SQL poprzez wyjaśnienia i plan nauki.

## 2) Przygotowanie środowiska i źródeł danych

- Rozpoczynamy od konta Google Cloud — Start Free z 300 dolarami kredytów do wykorzystania. Na początku nie ponosimy kosztów, a kredyt umożliwia zapoznanie się z platformą i testowanie usług (pierwszy TB przetworzonych danych bywa darmowy).
- Po założeniu konta i projektu przechodzimy do konsoli Google Cloud i BigQuery. Najłatwiej znaleźć BigQuery przez wyszukiwarkę w Console.
- Warto skorzystać z BigQuery Public Data, aby testować SQL na publicznych bazach danych. Szczególnie przydatny jest dataset theLook_eCommerce, zawierający tabele Users, Orders i Order_items (dane o użytkownikach, zamówieniach i pozycjach zamówień).
- W Public Data widoczne są także inne zestawy (np. dane o przestępczości, COVID, kryptowalutach), ale do nauki SQL najczęściej pracujemy na TheLook eCommerce. Możemy przeglądać schematy, podglądać dane (preview) i eksportować wyniki.
- W BigQuery Marketplace można dodać dataset theLook_eCommerce i zobaczyć tabele: users, orders, order_items. Preview pozwala zajrzeć do pól (np. ID użytkownika, imię, e-mail, wiek w users; ID zamówienia, status, data zamówienia w orders; ID zamówienia, ID użytkownika, koszt i cena w order_items).
- Dane z BigQuery mogą być wykorzystane bezpośrednio w Looker Studio do wizualizacji oraz w AI (np. Gemini) do generowania zapytań SQL lub do nauki SQL.

## 3) AI w pisaniu zapytań SQL i nauce SQL

- AI (w tym Gemini) w BigQuery może generować zapytania SQL na podstawie opisu danych i celu analitycznego. Przykład: chcesz zobaczyć unikalne wartości pola status w tabeli orders — AI potrafi wygenerować odpowiednie zapytanie, uwzględniając schemat danych.
- Proces z Gemini: podaj schemat tabeli (np. orders), nazwę tabeli i kolumny, a AI wygeneruje zapytanie (np. SELECT DISTINCT status FROM orders). Następnie wklejamy zapytanie do BigQuery i uruchamiamy. Koszty zależą od przetworzonej ilości danych; pierwsze kilobajty są darmowe, a startowe 300 USD kredytów pokryją większą część kosztów testów.
- Po uzyskaniu wyników AI potrafi także wyjaśnić działanie zapytania krok po kroku, co umożliwia naukę SQL i zrozumienie jego składni.
- AI może także zaproponować plan edukacyjny: etapy nauki SQL (podstawy SELECT, FROM, WHERE, LIMIT; sortowanie; agregacje; operacje na danych geograficznych) — plan można kopiować i kontynuować w kolejnych czatach z AI.
- Przykładowe praktyczne zastosowania AI w zapytaniach: obliczenie udziału różnych statusów zamówień (np. anulowane, dostarczone, w trakcie realizacji) oraz liczby zamówień per status. Kohdaty i koszty ostrożnie monitorujemy, zwłaszcza przy większych zapytaniach.

- Przykładowy przypadek z marżą: aby dodać kolumnę „profit per product” (marża na produkcie), AI może zaproponować zapytanie łączące dane z tabeli products (retail price) i koszt (cost). Czasami trzeba poprawić źródło danych (np. retail price z tabeli products, a nie orders), co zostało pokazane w praktyce.

- Wnioski praktyczne: AI pomaga szybciej tworzyć zapytania i uczyć się SQL, ale warto rozumieć, skąd pochodzi generowany kod i jak interpretować poszczególne elementy zapytania.

## 4) Gemini w Google BigQuery i Data Canvas

- W BigQuery istnieje wbudowany asystent Gemini: klikamy ikonę czatu (gwiazdka) obok pola Query i prosimy o wygenerowanie zapytania SQL. Aby mieć dostęp do pełnych funkcji, potrzebny jest podłączony projekt rozliczeniowy (billing project).
- Przykład 1: obliczanie liczby użytkowników, którzy zrobili tylko jedno zamówienie. Gemini generuje SQL na podstawie schematu (orders) i kluczy (user_id, order_id). Po uzyskaniu zapytania wklejamy do BigQuery, uruchamiamy, a wynik pokazuje liczbę użytkowników dla poszczególnych wartości (np. jedno zamówienie, dwa, trzy, cztery i więcej).
- Przykład 2: obliczanie marży na produkcie — najpierw AI pomaga dopisać kolumnę profit per product (różnica retail price i kosztu). Czasem konieczne jest wskazanie właściwej tabeli (products) zamiast orders, aby pobrać retail price. Po poprawce zapytanie zwraca marżę dla każdego produktu.
- Data Canvas to odrębne narzędzie w BigQuery, które ułatwia łączenie danych z różnych tabel z wykorzystaniem AI. Dodajemy tabele (np. ORDERS i USERS) i łączymy je poprzez odpowiednie pola (np. user_id z ID). AI generuje zapytanie SQL łączące te tabele na potrzeby uzyskania pożądanych danych (np. adres e-mail użytkowników, którzy zrobili tylko jedno zamówienie).
- W Data Canvas możemy także uzyskać dodatkowe analizy i wizualizacje na podstawie połączonych danych, a także wygenerować konkretne raporty (np. adresy email klientów z jednym zamówieniem) do kampanii marketingowych.

- Koszty i ostrożność: zapytania wykonywane w Data Canvas również generują operacje w BigQuery, więc warto monitorować ilość przetworzonych danych. Aby uniknąć nieprzewidzianych kosztów, operujemy na lekkich tabelach i monitorujemy zużycie.

## 5) Looker Studio i Conversational Analytics

- Looker Studio Pro wprowadza Conversational Analytics (analitykę konwersacyjną): możliwość tworzenia agenta, który „rozmawia” z naszymi danymi. W Looker Studio Pro dodajemy agenta, nadajemy mu nazwę i opis (opis nie jest promptem AI, tylko wskazówką dla użytkownika).
- Agent może być połączony z danymi z Google BigQuery (jest to jeden źródło danych na agenta). Po połączeniu agent zaczyna odpowiadać na pytania dotyczące danych (np. okresu 2024, kosztów Google Ads, wyświetleń, kliknięć, konwersji i wartości konwersji).
- Przykładowe zapytania i odpowiedzi: agent może podać listę kampanii, które miały najwięcej konwersji, a także wygenerować wizualizacje (np. wykres słupkowy z konwersjami kampanii).
- Uwaga o ograniczeniach: aby dobrze wykorzystać analitykę konwersacyjną, pola danych powinny być opisane (description) i z przykładami, aby AI wiedział, co interpretuje. Każde zapytanie generuje SQL na poziomie BigQuery, co oznacza, że koszty zależą od przetworzonych danych — warto monitorować to w BigQuery, zwłaszcza przy większych zestawach danych.
- Obecnie Conversational Analytics to funkcja w Looker Studio Pro (Płatna). Wersja darmowa Looker Studio nie obejmuje tych zaawansowanych możliwości AI. Rozwiązanie to łączy dane z BigQuery z możliwością interaktywnego pytania o wyniki i tworzenie wizualizacji bezpośrednio w Looker Studio.

## 6) Praktyczne przykłady z zestawu TheLook eCommerce

- Przykład A — unikalne wartości statusów i liczba zamówień na każdy status:
  - Tabela orders zawiera kolumnę status; dzięki AI można wygenerować zapytanie pokazujące, ile zamówień jest w każdym statusie (np. anulowane, dostarczone, w trakcie realizacji) oraz łączny podgląd dla każdej grupy.
- Przykład B — identyfikacja klientów z jednym zamówieniem i uzyskanie ich adresów email:
  - Z danych orders i users łączymy po user_id; Data Canvas umożliwia wygenerowanie SQL łącząjącego tabele i wyświetlenie adresów email dla użytkowników, którzy zrobili tylko jedno zamówienie.
- Przykład C — marża na produkcie:
  - Wykorzystujemy tabelę products ( retail price ) i łączymy z danymi z innej tabeli, aby dodać kolumnę profit per product = retail price - cost. Umożliwia to planowanie wydatków na kampanie marketingowe i ustalenie maksymalnych stawek promocyjnych na produkty.
- Przykład D — plan nauki SQL z Gemini:
  - AI generuje krok po kroku plan nauki (etap 1: wybieranie danych; etap 2: sortowanie i filtrowanie; etap 3: agregacje; etap 4: operacje na danych geograficznych), który można kopiować do kolejnych konwersacji i kontynuować naukę w odrębnych sesjach.

- Ogólne wnioski z praktycznych przypadków: TheLook eCommerce stanowi intuicyjny zestaw danych do nauki SQL i testowania AI w BigQuery; Data Canvas i Gemini umożliwiają łączenie danych z różnych tabel oraz tworzenie zapytań bez konieczności pisania kodu od podstaw, a Looker Studio z Conversational Analytics dodaje warstwę interaktywnego pytania o wyniki i wizualizacje.

## 7) Kluczowe wnioski

- BigQuery + SQL + AI tworzą skuteczny ekosystem do analizy danych: BigQuery to miejsce przechowywania i analizy danych; SQL to sposób zadawania pytań; AI (Gemini) upraszcza pisanie zapytań i naukę SQL, a także pomaga w planowaniu i zrozumieniu zapytań.
- AI w BigQuery działa w kilku warstwach: zewnętrzne chaty (Gemini) do pisania zapytań, wbudowany Gemini w BigQuery do szybkiego generowania SQL, Data Canvas do łączenia danych z różnych tabel, oraz Looker Studio Pro z analityką konwersacyjną do konwersacyjnego odpytywania danych i tworzenia wizualizacji.
- Koszty i ostrożność: przetwarzanie danych w BigQuery generuje koszty; pierwszego terabajtu przetworzonego danych może nie generować kosztów (zależnie od umowy), a 300 dolarów kredytów startowych pomaga w nauce. W przypadku analityki konwersacyjnej w Looker Studio Pro warto monitorować zużycie danych, gdyż SQL generowany przez AI wykonuje zapytania w BigQuery.
- Źródła danych do nauki: TheLook eCommerce to praktyczny, bogaty zestaw danych zawierający tabele users, orders, order_items, a public Data Sety (np. BigQuery Public Data) umożliwiają bezpieczne eksperymenty bez konieczności posiadania własnych danych.
- Zastosowania biznesowe: integracja danych z różnych źródeł (dane klientów, zamówienia, koszty, kampanie) w jednym miejscu (BigQuery) umożliwia budowę hurtowni danych i tworzenie spójnych raportów w Looker Studio; AI wspiera zarówno operacyjne pisanie zapytań, jak i strategiczne analizy, w tym planowanie kampanii marketingowych, optymalizację kosztów i personalizację komunikacji (np. kampanie e-mailowe dla klientów z jednym zamówieniem).

Jeśli chcesz, mogę przekształcić tę notatkę w krótszy skrót (np. 3 sekcje) lub rozbudować wybrane sekcje o dodatkowe przykłady zapytań SQL, których używaliście w materiałach.