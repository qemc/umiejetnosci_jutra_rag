## Agentspace: bezpieczne łączenie danych z AI bez pisania kodu (Wprowadzenie)

- Agentowe AI (no-code) różni się od standardowych aplikacji AI tym, że łączy się z naszymi danymi i pomaga odblokować wartość ukrytą w nich, podczas gdy duże modele językowe są trenowane na danych z otwartego Internetu i nie mają domyślnego dostępu do naszych unikalnych danych.
- Dzięki Agentspace można przeszukiwać wewnętrzne źródła danych (np. Google Drive, Cloud Storage, OneDrive, Gmail) oraz prowadzić deep research w oparciu o własne pliki i dane operacyjne, bez konieczności pisania kodu.
- W praktyce no-code przyspiesza tworzenie zautomatyzowanych procesów i analiz, pozwalając generować wideo, obrazy, a także uzyskiwać odpowiedzi na zapytania wyciągnięte z własnych danych.
- W lekcji pokazano, jak uruchomić Agentspace w Google Cloud, z darmowym trialem 30 dni i kosztem najtańszej licencji 25 USD za użytkownika.

## Architektura danych i źródeł: konektory, dane wewnętrzne vs Internet

- Kluczowe źródła danych to konektory/Data Stores: Google Drive, Cloud Storage, OneDrive, Gmail/Outlook, które indeksujemy i udostępniamy Agentspace do przeszukiwania.
- Dane mogą być przechowywane jako dokumenty TXT/CSV i unstructured documents; połączenie z danymi pozwala na semantyczne przeszukiwanie oraz generowanie odpowiedzi w oparciu o kontekst.
- Domyślnie Internet (Google Search) jest wyłączany na rzecz przeszukiwania wyłącznie własnych danych, co zwiększa prywatność i kontrolę nad treściami biznesowymi.
- Bezpieczeństwo i prywatność: dane klientów biznesowych nie są wykorzystywane do trenowania modeli w chmurze Google i są zaszyfrowane; należy pamiętać o zabezpieczeniu danych przy tworzeniu własnych aplikacji.

## Konfiguracja no-code: procedura krok po kroku (Krok po kroku)

- Stwórz projekt w Google Cloud Console (console.cloud.google.com), nazwij projekt i uruchom API Agentspace.
- W Settings wybierz ADD SUBSCRIPTION i uruchom darmowy trial (YES) na 30 dni.
- Stwórz nową aplikację, nazwij ją i połącz tożsamością Google (Use Google Identity), aby uzyskać link do aplikacji Agentspace.
- W API Applications i Data Stores dodaj nowe źródła danych (konektory): Google Drive, Cloud Storage, OneDrive; wybierz foldery/zasoby, które mają być indeksowane, kontynuuj i nazwij data store.
- Wróć do aplikacji i w Connected Data Stores dodaj istniejące data stores (ADD EXISTING DATA STORES) i połącz je z aplikacją.
- Po odświeżeniu w aplikacji możesz przeszukiwać wewnętrzne dane; na tym etapie Internet wyłączamy, aby koncentrować się na własnych danych.

## Jak działa i jakie możliwości oferuje (Mechanizmy pracy)

- Agentspace najpierw rozumie intencje prompta, uruchamia „głęboko myślący” proces, przeszukuje podłączone dane i wykonuje deep research, aby odpowiedzieć w edukowany sposób.
- Wewnętrzne dane (np. dane sprzedaży, opinie klientów, dane z kampanii marketingowych) mogą być źródłem odpowiedzi, a także potwierdzane źródłami opartymi o Cloud Storage (np. pliki z opiniami klientów).
- Opcja deep research obejmuje również możliwość analizy danych z Internetu, gdy użytkownik włączy wyszukiwanie w Sieci; Agentspace potrafi zaproponować kampanie marketingowe, treści, zdjęcia/wideo i oferty specjalne oparte o analizę danych.
- Wyniki mogą łączyć dane wewnętrzne z informacjami z Internetu, co umożliwia tworzenie strategii marketingowych, ideacji i przygotowywanie materiałów wizualnych.

## Praktyczne przykłady: co można uzyskać w rzeczywistości

- Przykład restauracji Nadmorskiej: na podstawie danych sprzedażowych i opinii klientów AI stwierdza, że dorsz jest najczęściej sprzedawaną rybą, a krem z pieczonego dorsza, sielawa i flądra cieszą się popularnością; klientom zależy na wysokiej jakości dorsza.
- Dane z Cloud Storage (opinie klientów) pozwalają AI wskazać, że dorsz ma pozytywny odbiór, a Pstrąg nie radzi sobie tak dobrze; AI sugeruje, jak poprawić sprzedaż Pstrąga.
- deep research w Internecie generuje pomysły na promocje: intensyfikacja działań w social media, przykłady kampanii z 31 restauracji z Internetu, propozycje profesjonalnych zdjęć/wideo, historie i posty, oferty specjalne (np. tydzień Pstrąga, darmowe próbki) i wykorzystanie lokalnej społeczności.
- Możliwość ideacji: Agentspace pomaga najpierw wygenerować pomysły na materiały (np. serie postów), a następnie generować obrazy w aplikacji, aby ułatwić realizację kampanii bez dużych kosztów.

## Koszty, bezpieczeństwo i alternatywy

- Koszty: najtańsza licencja to 25 USD za użytkownika; opcja darmowego triala na 30 dni.
- Bezpieczeństwo danych: dane klientów biznesowych nie są używane do trenowania modeli; dane są zaszyfrowane i zabezpieczone. W przypadku budowy własnych aplikacji z użyciem innych rozwiązań warto pamiętać o odpowiednim zabezpieczeniu danych.
- Alternatywy: można zbudować podobną aplikację samodzielnie, używając Agent Development Kit (Python lub Java) i rozliczać się za tokeny per pytanie, zamiast subskrypcji, z uwzględnieniem kosztów i bezpieczeństwa.
- Ostrzeżenie: wklejanie danych do darmowych aplikacji AI z Internetu nie zawsze jest bezpieczne; kluczowe jest zabezpieczenie danych i świadome zarządzanie źródłami.

## Kluczowe wnioski

- Agentowe AI no-code, takie jak Agentspace, umożliwia szybkie łączenie wewnętrznych danych z AI i prowadzenie semantycznego przeszukiwania bez programowania, otwierając możliwość deep research i generowania treści opartych na własnych danych.
- Dzięki konektorom do Google Drive, Cloud Storage, OneDrive i innych źródeł, firmy mogą centralnie przeszukiwać i analizować dane sprzedaży, opinie klientów i kampanie marketingowe, jednocześnie ograniczając zakres wyszukiwania do własnych zasobów.
- Wspomaganie decyzji, marketingu i ideacji jest możliwe zarówno w oparciu o dane wewnętrzne, jak i zewnętrzny Internet, co pozwala tworzyć trafne strategie (np. promocje dla Pstrąga) bez dużych kosztów.
- Koszt wejścia (licencja, trial) oraz możliwość zbudowania własnych rozwiązań za pomocą Kitu i tokenów umożliwia dopasowanie rozwiązania do potrzeb i budżetu firmy.
- Bezpieczeństwo i prywatność danych biznesowych są kluczowe: należy unikać przesyłania wrażliwych danych do darmowych narzędzi i dbać o szyfrowanie oraz zgodność z politykami chmury.