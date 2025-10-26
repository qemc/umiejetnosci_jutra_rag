

#Tydzień 1 (Podstawy pracy z AI i produktywność osobista)

## Multimodalność, RAG i świadomy dobór modeli do zadania

### TL;DR

Notatki wyjaśniają, czym jest multimodalność (wejście i wyjście), jak działa Retrieval-Augmented Generation (RAG) oraz jak świadomie dobierać modele (przykład: Gemini Flash vs Pro). Omawiają też różnice między modelami zamkniętymi i otwartymi, rolę wektoryzacji/embeddingów w wyszukiwaniu kontekstu oraz krótkie wzmianki o pamięci podręcznej, optymalizatorze modeli i przyszłościowych agentach AI.

### Główne idee

- Multimodalność — definicja i znaczenie  
Multimodalność to zdolność modelu do przetwarzania i/lub generowania różnych typów danych (tekst, obraz, dźwięk, wideo) zamiast tylko tekstu. Może występować na wejściu (model rozumie różne media naraz) oraz na wyjściu (model generuje nie tylko tekst, lecz także obrazy, dźwięk czy wideo).

- Jak modele „widzą świat” (liczby i wektory)  
Modele ML pracują na liczbach: wszystkie dane wejściowe są automatycznie zamieniane na reprezentacje liczbową (wektory). To tłumaczenie na liczby jest niewidoczne dla użytkownika, ale kluczowe dla porównań semantycznych i dalszego przetwarzania.

- Różnica między LLM i LMM  
LLM (duże modele językowe) skupiają się na tekście; LMM (duże modele multimodalne) potrafią łączyć i rozumieć wiele modalności jednocześnie. Wybór zależy od tego, czy zadanie wymaga analizy np. obrazów + tekstu, czy wystarczy praca na tekście.

- Gemini Flash vs Gemini Pro — różne profile zastosowań  
Flash to szybki, skalowalny model do masowych i powtarzalnych zadań (chatboty, kategoryzacja, szybkie streszczenia). Pro to model nastawiony na głębię, dokładność i kreatywność — lepszy do strategicznych, złożonych zadań (strategia biznesowa, scenariusze, złożony kod).

- Kryteria wyboru modelu (4 pytania)  
Przy wyborze modelu warto odpowiedzieć: jak złożone jest zadanie; jak ważna jest szybkość odpowiedzi; czy potrzebna jest kreatywność/niuans; jaki jest budżet. Te pytania pozwalają zdecydować między Flashem a Pro lub innymi rozwiązaniami.

- Retrieval-Augmented Generation (RAG) — po co i jak działa  
RAG to dwustopniowy proces: najpierw system wyszukuje w zdefiniowanej bazie wiedzy fragmenty najbardziej pasujące do zapytania (na podstawie podobieństwa wektorów), potem dołącza te fragmenty do zapytania i dopiero wtedy model generuje odpowiedź. Dzięki temu odpowiedzi są osadzone w dostarczonych dokumentach, co redukuje halucynacje i zwiększa wiarygodność (grounding).

- Wektoryzacja i embeddingi — techniczne podstawy RAG  
Fragmenty dokumentów są przekształcane w wektory (embeddingi) i przechowywane w specjalnej bazie; zapytanie też staje się wektorem. System porównuje wektory i wybiera te o najwyższym podobieństwie semantycznym, co pozwala odnaleźć kontekst odpowiadający intencji zapytania.

- Grounding i zaufanie do odpowiedzi  
Kiedy RAG dołącza oryginalne fragmenty źródłowe, model może wskazać źródło odpowiedzi (link do dokumentu), co zwiększa wiarygodność i umożliwia weryfikację odpowiedzi.

- Modele zamknięte vs otwarte — kompromis wygody i kontroli  
Modele zamknięte (np. Gemini Pro) działają jako usługa: użytkownik wysyła zapytanie i otrzymuje odpowiedź bez wglądu w architekturę. Modele otwarte (np. Gemma, Llama, Mistral) udostępniają architekturę i wagi, co pozwala na uruchamianie lokalne, dostrajanie na własnych danych i pełną kontrolę, ale wymaga większej pracy.

- Usługi towarzyszące i kierunki rozwoju  
Pojawia się coraz więcej narzędzi ułatwiających korzystanie z modeli: context caching (pamięć podręczna kontekstu), model optimizer (dyspozytor decydujący, który model wywołać), a dłuższym horyzoncie widoczne są agenty AI — autonomiczni asystenci wykonujący wieloetapowe zadania samodzielnie.

### Przykłady

- Analiza spadku ruchu na stronie (multimodalność wejścia)  
Opis przykładu: Użytkownik przesyła do modelu zrzut ekranu z Google Analytics (obraz), raport kampanii w PDF (tekst) oraz krótką notatkę głosową (dźwięk) i prosi o analizę spadku ruchu, wskazanie przyczyn i rekomendacje. Model łączy informacje z obrazu, tekstu i dźwięku, by dostarczyć kompleksową odpowiedź.

- Promocja na Instagramie — stworzenie wideo z zdjęć (multimodalność wyjścia)  
Opis przykładu: Właściciel kawiarni ma tylko kilka zdjęć produktu i prosi model o stworzenie filmu promocyjnego. Model generuje plik wideo na podstawie dostarczonych zdjęć, eliminując potrzebę samodzielnego montażu.

- Przykłady zastosowania Flasha i Pro (dobór modelu według zadań)  
Opis przykładu: Flash stosuje się do szybkich, powtarzalnych zadań — np. krótkie maile, obsługa czatu, kategoryzacja dużej liczby dokumentów. Pro wybiera się do zadań wymagających głębszej analizy i kreatywności — np. analiza porównawcza pięciu raportów finansowych, tworzenie strategii czy pisanie scenariusza.

- RAG w praktyce i Notebook LM  
Opis przykładu: Zanim model odpowie, RAG przeszukuje wewnętrzną bazę (regulaminy, dokumentację), wybiera pasujące fragmenty (na podstawie embeddingów), dołącza je do zapytania i przekazuje do modelu. Notebook LM pokazuje zastosowanie tej koncepcji, ułatwiając przeszukiwanie dużych zbiorów dokumentów i otrzymywanie odpowiedzi osadzonych w konkretnych źródłach.

- Agent AI — wizja przyszłości (scenariusz)  
Opis przykładu: Użytkownik wydaje polecenie „zorganizuj moją podróż służbową do Londynu”; agent samodzielnie rezerwuje lot i hotel, dodaje spotkania do kalendarza i wysyła potwierdzenia. To ilustracja planowanego kierunku rozwoju: autonomiczne, wieloetapowe wykonanie zadań.
## Pierwsi asystenci AI oraz łączenie różnych narzędzi AI w pracy

### TL;DR

Notatki opisują, czym są „Gemy” (dostosowane asystenty AI), jak je szybko tworzyć, kiedy się opłaca ich używać, jak łączyć kilka Gemów w sekwencje oraz jak integrować różne narzędzia AI (Deep Research, Notebook LM, AI Studio, Gemini Live) w praktycznych scenariuszach pracy. Zawierają prosty przepis na Gem, kryteria wyboru zadań oraz przykłady gotowych workflowów (podsumowania spotkań, organizacja eventu, przygotowanie do niespodziewanego spotkania).

### Główne idee

- Czym są Gemy
  Gemy to dostosowane wersje modeli (asystenci AI) zaprojektowane do wykonywania powtarzalnych, wyspecjalizowanych zadań. Mają wbudowany kontekst i instrukcje dopasowane do konkretnego zadania, dzięki czemu dają szybsze i bardziej trafne odpowiedzi.

- Przepis na skutecznego Gema
  Idealny Gem to powtarzalne zadanie + odpowiedni kontekst + powtarzalny prompt + regularne użycie. Przy tworzeniu zwracamy uwagę na zadanie, kontekst, format odpowiedzi i rolę asystenta.

- Korzyści i zwrot z inwestycji
  Nawet drobne oszczędności czasu (np. kilka minut na zadanie powtarzane kilka razy w tygodniu) kumulują się do godzin/tygodni rocznie — zbudowanie Gema zajmuje kilkanaście minut i nie wymaga kodowania.

- Jak zacząć — praktyka w UI
  Można użyć predefiniowanych Gemów (skopiować i podejrzeć instrukcje), albo stworzyć nowego Gema w panelu „Gemy”. Gemini może automatycznie przekształcić naszą, nawet luźną instrukcję, w modelową wersję instrukcji Gema — należy ją jednak przeczytać i dopracować.

- Zasoby i testowanie
  Do każdego Gema można dołączyć do 10 załączników (dokumenty, raporty, przewodniki, wideo). Po dodaniu kontekstu testujemy Gema po prawej stronie interfejsu i wprowadzamy poprawki przed zapisaniem i udostępnieniem.

- Jak wybrać kandydatów na Gema
  Zrób audyt zadań: co daje 80% wartości vs. co zajmuje 80% czasu. Wybierz czynności powtarzalne (kilka razy w tygodniu) lub łączące się z innymi procesami. Można też poprosić AI, aby z listy zadań zaproponowało 5 pomysłów na Gemy (przykładowy prompt jest dostępny w transkrypcie).

- Łańcuchy Gemów zamiast „super-Gema”
  Zamiast jednego wielofunkcyjnego Gema lepiej tworzyć serię wyspecjalizowanych Gemów, przekazujących sobie zadania krok po kroku. To zmniejsza ryzyko „zgubienia kontekstu” przez AI i daje lepsze rezultaty dla złożonych procesów.

- Łączenie różnych narzędzi AI
  Dla skomplikowanych lub pilnych zadań warto łączyć narzędzia: Deep Research (zbieranie materiałów), Notebook LM (tworzenie interaktywnej bazy wiedzy), AI Studio (symulacje i trening konwersacji). Gemini Live i integracja z Google Workspace pozwalają na szybkie głosowe dodawanie zadań do Kalendarza i tworzenie notatek w biegu.

### Przykłady

- Mistrz podsumowywania spotkań  
  Opis przykładu: Wrzucamy transkrypcję spotkania (np. z Notebooka LM) do Gema, który ma za zadanie wyekstrahować użyteczne notatki: co jest do zrobienia, kto jest odpowiedzialny, terminy, kluczowe poruszone kwestie oraz ocena napięć/energii zespołu. Do instrukcji Gema można dodać kontekst i przykłady idealnego formatu wynikowego. Po przetestowaniu Gem można zapisać i udostępnić zespołowi.

- Łańcuch Gemów dla organizacji eventu  
  Opis przykładu: Zamiast jednego „eventowego” Gema tworzy się serię wyspecjalizowanych Gemów, np. Gem do kreatywnego brainstormingu koncepcji, Gem do researchu potencjalnych uczestników, Gem do tworzenia agendy, Gem do pisania briefu dla prelegentów, Gem do przygotowania kosztorysu i Gem do generowania treści promocyjnych. Każdy Gem ma jasno określony kontekst i przykład działania, pracują krok po kroku przy kolejnych wydarzeniach.

- Przygotowanie do niespodziewanego spotkania (łączenie narzędzi)  
  Opis przykładu: Proces w trzech krokach: 1) Deep Research — zebranie raportów i danych na dany temat; 2) Notebook LM — wrzucenie wyników do interaktywnej bazy wiedzy, umożliwiającej szybkie pytania i odsłuchanie kluczowych wniosków; 3) AI Studio — symulacja rozmowy z AI odgrywającym rolę klienta, trening odpowiedzi na trudne pytania. Dodatkowo można tworzyć persony klientów i trenować scenariusze rozmów (przydatne np. dla działu sprzedaży).

- Gemini Live — szybkie głosowe porządkowanie i integracja z Kalendarzem  
  Opis przykładu: W sytuacji „w biegu” uruchamiamy Gemini Live na telefonie (Android) i głosowo opisujemy zadania. Gemini klasyfikuje priorytety, dodaje wpisy do Kalendarza Google (np. telefon do mechanika na 8:00) i tworzy notatkę „Priorytety na jutro”. Umożliwia to szybkie przejście od natłoku myśli do uporządkowanego planu działania.

Uwaga: treść w transkryptach spójna — wybrano najbardziej uzasadnione fragmenty i scalono bez powtórzeń.
## Fundamenty pracy z generatywną AI

### TL;DR

Zestaw notatek wyjaśnia, czym jest generatywna AI (Gen AI) i duże modele językowe (LLM), jaka jest rola człowieka przy ich użyciu oraz jak konstruować skuteczne prompty. Zawiera praktyczne zasady prompt engineeringu (składniki dobrego promptu, iteracja, ocena wyników), techniki zaawansowane (zero/one/few-shot, prompt chaining, Chain of Thought) oraz wskazówki dotyczące generowania obrazów i wideo, integracji z narzędziami (Gmail, Kalendarz, Dysk) i personalizacji interfejsu. Zawiera też konkretne przykłady zastosowań i sugestie jak weryfikować odpowiedzi AI.

### Główne idee

- Czym jest Gen AI i LLM: Generatywna AI (Gen AI) to modele tworzące nowe treści (tekst, obrazy, wideo). LLM (Large Language Models) to modele trenowane na ogromnych zbiorach tekstu, które rozpoznają wzorce językowe i potrafią generować odpowiedzi w języku naturalnym.

- Rola człowieka: Człowiek konstruuje prompty, dostarcza kontekst i weryfikuje wygenerowane odpowiedzi. Weryfikacja jest niezbędna, bo modele potrafią „halucynować” — generować nieprawdziwe lub niedokładne informacje.

- Budowa dobrego promptu: Dobry prompt zawiera 1) opis zadania, 2) kontekst problemu oraz 3) przykład rozwiązania (jeśli zależy nam na konkretnym stylu/wyniku). Im zadanie bardziej złożone, tym więcej kontekstu trzeba dostarczyć.

- Iteracja i ocena wyników: Praca z AI jest procesem iteracyjnym — rzadko pierwsze zapytanie daje idealny rezultat. Przy ocenie odpowiedzi warto pytać: czy wynik jest dokładny, czy zawiera wystarczające informacje, czy jest związany z moim zadaniem i czy jest spójny przy powtórzeniach.

- Techniki promptowania: Zero-shot = bez przykładów; one-shot = z jednym przykładem; few-shot = z kilkoma przykładami. Few/one-shot poprawiają wyniki przy zadaniach wymagających specyficznego toku myślenia.

- Prompt chaining i Chain of Thought: Prompt chaining (ciąg promptów) to rozbijanie złożonego zadania na kroki, używanie wyjścia jednego promptu jako wejścia do kolejnego i wprowadzanie punktów kontrolnych. Chain of Thought to przekazanie modelowi całej sekwencji kroków w jednym rozbudowanym prompcie, zakładając, że model odtworzy podobny tok rozumowania.

- Generowanie obrazów i wideo: Przy promptach do obrazów warto uwzględnić styl (np. fotorealistyczny), kolorystykę, dodatkowe parametry (np. proporcje) i perspektywę. Generowanie wideo jest dostępne, ale wciąż niedoskonałe; wymaga precyzyjnych opisów i czasami korzystania z dedykowanych modeli (np. Veo).

- Interfejs, personalizacja i integracje: Chatboty mają pole promptu, historię czatów, opcje przypinania i organizacji konwersacji. Można wybierać różne modele (szybsze vs. bardziej analityczne) i zapisywać informacje o sobie (preferencje, styl komunikacji), by automatycznie dopasowywać odpowiedzi. Integracje z Gmail, Kalendarzem i Dyskiem umożliwiają dostarczenie modelowi kontekstu pracy (np. podsumowanie korespondencji, plan dnia, wyszukanie dokumentu). Do czatu można dodawać pliki (PDF, obrazy, wideo, z Dysku), co pozwala na zadawanie konkretnych pytań o materiały.

- Przejrzystość rozumowania modelu: W niektórych narzędziach można poprosić o pokazanie przebiegu rozumowania (Chain of Thought / „show reasoning”), co pomaga zrozumieć logikę modelu i poprawić przyszłe prompty.

- Zasada praktyczna i dostęp: Gen AI daje przewagę tym, którzy regularnie eksperymentują, iterują i potrafią przełożyć swoje potrzeby na jasne prompty. Model sam nie wykona pierwszego kroku — trzeba go zainicjować i nadzorować.

Uwaga: w transkrypcie występuje drobna niespójność liczbowo‑tekstowa dotycząca optymalnej długości promptu (pojawia się zapis „bliżej 2021 słów”). W notatkach przyjęto sens wskazania, że standardowe proste prompty bywają krótkie (~9 słów w praktyce), a do zadań złożonych potrzebny jest wyraźnie dłuższy kontekst (rzędu kilkunastu–kilkudziesięciu słów).

### Przykłady

- Poprawa / napisanie maila po angielsku  
  Opis: Wklejamy treść przygotowanego maila i prosimy o korektę gramatyki i interpunkcji lub prosimy model o napisanie profesjonalnego maila od zera (np. propozycja omówienia strategii, reklamacja telefonu).

- Analiza opinii / sentymentu  
  Opis: Wklejamy opinie (np. z Google Maps) i prosimy o analizę, wskazanie co jest chwalone, a na co narzekają klienci. Można eksportować wszystkie opinie lub nagrać ekran z przewijaniem i użyć multimodalności narzędzia.

- AI jako nauczyciel (samodzielna nauka)  
  Opis: Prośba o wytłumaczenie zagadnienia (np. jak działa uczenie sieci neuronowych), propozycje tematów do omówienia, zadawanie pytań i zachęcanie do introspekcji — model podaje wyjaśnienia i zadaje pytania, by ułatwić naukę.

- Wybór prezentu dla 10‑letniej siostrzenicy  
  Opis: Dwa podejścia: ogólny prompt „pomysły na prezent <100 zł” daje szerokie sugestie; precyzyjny prompt („dla dziesięcioletniej dziewczynki, lubiącej fiolet, konie i jednorożce, budżet 100 zł”) daje dopasowane, praktyczne propozycje, czasem z miejscami zakupu.

- Zarządzanie zadaniami i priorytetami (pokaz rozumowania)  
  Opis: Prośba o ułożenie priorytetów dnia; w modelu Pro można uruchomić opcję „pokaż przebieg rozumowania” lub poprosić model, by na końcu opisał swój tok rozumowania krok po kroku, co pomaga zrozumieć wybory priorytetów.

- Generowanie obrazów (różne style)  
  Opis: Przykłady promptów: fotorealistyczna ilustracja nowoczesnej fabryki, ikonografika w stylu komiksu, humorystyczne ujęcie (np. T‑Rex myjący ręce). Kluczowe elementy promptu: opis obiektów, styl, kolorystyka, proporcje, perspektywa.

- Generowanie krótkiego wideo / traileru  
  Opis: Przygotowanie prompta dla modelu wideo (np. 8‑sekundowy trailer kursu osadzony na Marsie), wklejenie go do narzędzia do generowania wideo (Veo/EA Studio) i wygenerowanie sekwencji; funkcja może być płatna w zależności od wersji narzędzia.

- Integracje z ekosystemem (Gmail, Kalendarz, Dysk)  
  Opis: Przykładowe działania: „streść w trzech punktach, na czym zależy klientowi z ostatniej korespondencji” (Gmail), „jak wygląda mój plan dnia i ile mam wolnego czasu do 17” (Kalendarz), „znajdź dokument na Dysku, gdzie są listy follow‑upów” (Dysk). Integracje dostarczają modelowi kontekst pracy bez ręcznego wyszukiwania.

- Praca z dokumentami / plikami  
  Opis: Dodawanie plików do czatu (PDF, obrazy, z Dysku) i prośba o podsumowanie raportu w pięciu punktach, opis zdjęcia lub wyciągnięcie tekstu ze slajdów; metoda zwiększa precyzję pytań.
## Przykład polskiego modelu językowego - Bielik.ai

### TL;DR

Notatki omawiają praktyczne aspekty pracy z polskim modelem językowym Bielik AI: czym jest prompt systemowy i jak go używać, jak działa parametr temperatura, możliwości uruchamiania modeli lokalnie (w tym przez LM Studio) oraz zalety i ograniczenia małych modeli językowych (SLM). Zawarte są wskazówki dotyczące konfiguracji, kwantyzacji modeli oraz przykłady efektów zmian ustawień i generowania opisów produktów.

### Główne idee

- Prompt systemowy: to instrukcja przekazywana modelowi przed pierwszą wiadomością użytkownika, która definiuje ton, rolę, zachowanie, reguły i zakazy. Pozwala stworzyć stały kontekst (np. persona copywritera) i odciążyć kolejny prompt użytkownika, bo reguły są już narzucone.

- Temperatura: parametr kontrolujący „odwagę” w doborze słownictwa przez model. Niskie wartości (0–0.2) skutkują przewidywalnym, standardowym językiem; wyższe wartości (np. 0.8) dają bardziej nieoczywiste, odważne frazy — czasem określane jako większa kreatywność.

- Małe modele językowe (SLM): modele o około 10–11 miliardach parametrów, które można uruchomić lokalnie na własnej infrastrukturze. Dają wystarczającą moc do wielu zadań przy relatywnie niskich kosztach tokenowych i umożliwiają dostrajanie na własnych danych.

- Ograniczenia SLM: mniejsze modele mogą mieć trudności z zadaniami wymagającymi rozległej, encyklopedycznej wiedzy; do takich zadań lepsze są większe — często zamknięte — modele o większej pamięci wiedzy.

- Sposoby uruchomienia lokalnego: trzy główne opcje to (1) przez kod (uruchomienie przez programistę), (2) jako serwer modelu/API (np. z użyciem VLLM, SGLang) oraz (3) jako aplikacja desktopowa (np. LM Studio, Jan.ai, Ollama) pozwalająca na interaktywny czat i uruchomienie lokalnego API.

- Kwantyzacja (modele skwantyzowane): modele z wagami w mniejszej precyzji zajmują mniej zasobów, co umożliwia uruchomienie bez kosztownej karty graficznej, ale zwykle kosztem części możliwości modelu. Wybór wersji (np. Q4) zależy od dostępnej pamięci RAM i oczekiwanej jakości.

- Uruchamianie Bielik w LM Studio — przebieg: pobrać i zainstalować LM Studio, wyszukać model Bielik, wybrać wersję dostosowaną do infrastruktury (LM Studio proponuje precyzję), pobrać i załadować model do pamięci, utworzyć nowy czat i testować promptowanie lokalnie (również offline).

- Zalety lokalnego użycia: zgodność z regulacjami i prywatnością, możliwość pracy offline (np. w podróży), tańsze eksperymenty bez opłat za tokeny oraz lepsze rozumienie kontekstu lokalnego, tradycji i zwyczajów kulturowych przez lokalnie trenowane modele.

- Łączenie modeli: lokalnych i chmurowych nie trzeba traktować jako konkurencji — można je łączyć w łańcuchy (pipeline’y), wybierając narzędzie najlepiej dopasowane do konkretnego zadania.

### Przykłady

- Prompt systemowy dla copywritera  
  Przykładowy prompt systemowy definiuje asystenta jako eksperta od konwersyjnych opisów produktów e-commerce, łączącego tradycyjne wartości z nowoczesnymi potrzebami konsumentów. Taki prompt pozwala później wysyłać krótkie zadania typu „wygeneruj opis produktu” bez powtarzania reguł (np. uwzględnianie lokalnych tradycji, ton przekazu, format).

- Efekt zmiany temperatury  
  Przy temperaturze 0.8 model generował bardziej „odważne” sformułowania i chwytliwe slogany. Po ustawieniu temperatury na 0 wygenerowany tekst stał się krótszy, bardziej standardowy, przypominający typową kartę produktu (nazwa, opis, składniki) — bez śródtytułów i bez kreatywnych metafor.

- Opis produktu: „ser koryciński”  
  Przykładowy wynik prompta opisującego lokalny produkt: Bielik wygenerował opis „ser koryciński z czosnkiem polskim, to wyjątkowy produkt, który łączy w sobie bogactwo lokalnych tradycji z korzyściami zdrowego stylu życia. Ręcznie wyrabiany według podlaskiej receptury.” Pokazuje to zdolność lokalnego modelu do użycia wiedzy o tradycji i dostosowania tonu zgodnie z instrukcjami (ciągły opis, bez formatowania, gotowy do użycia).
## NotebookLM - narzędzie do analizy źródeł, pozyskiwania wiedzy i rozumienia rzeczy

### TL;DR

Notatki opisują praktyczne użycie Notebook LM — narzędzia do gromadzenia, analizy i przekształcania własnych źródeł (dokumenty, artykuły, filmy, audio) w uporządkowaną wiedzę. Zawierają instrukcje tworzenia notatników, dodawania źródeł, korzystania z panelu czatu, funkcji Studio (podcasty, podsumowania wideo, mapy myśli), wskazówki do organizacji wiedzy oraz propozycje biznesowych zastosowań. Podane są też konkrety techniczne (limity, wymagania dla YouTube, synchronizacja z Dyskiem Google) i praktyczne workflowy (zapisywanie notatek, konwertowanie notatek na źródła, użycie gotowych podpowiedzi).

### Główne idee

- Czym jest Notebook LM i kiedy go używać  
  Notebook LM to przestrzeń robocza do analizy i rozumienia materiałów, pracująca na dostarczonych przez użytkownika źródłach. Stosować go, gdy potrzebujesz rzetelnej, opartej na konkretnych źródłach syntezy, minimalizacji halucynacji i możliwości przekształcania treści w podcasty czy wideo.

- Tworzenie notatników i dodawanie źródeł  
  Notatnik tworzysz od zera, dodając pliki (PDF, audio), dokumenty z Dysku Google, strony WWW, publiczne filmy YouTube z napisami oraz skopiowane fragmenty tekstu. Jakość wyników zależy bezpośrednio od jakości i doboru źródeł — to użytkownik decyduje, co wrzuca do narzędzia.

- Ograniczenia i wymagania techniczne  
  Jeden notatnik może zawierać do 50 źródeł; pojedyncze źródło może mieć do 500 tys. słów lub do 200 MB w przypadku plików. Notebook obsługuje tylko publiczne filmy YouTube z automatycznie wygenerowanymi lub dodanymi napisami.

- Interfejs i podstawowe elementy pracy  
  Interfejs dzieli się na listę źródeł (po lewej), panel czatu (środek) i Studio (prawa strona). W panelu czatu zadajesz pytania o zebrane materiały i otrzymujesz odpowiedzi z przypisami do konkretnych źródeł; możesz kliknąć przypis, aby przejść do fragmentu źródła.

- Studio: podcasty, podsumowania wideo, mapy myśli  
  Studio pozwala generować podcasty audio (wielogłosowe, prowadzone przez AI), podsumowania wideo oraz mapy myśli wizualizujące powiązania między tematami. Podcasty można dostosowywać (temat, długość, grupa docelowa) i wejść z nimi w interakcję w trybie interaktywnym.

- Tryb interaktywny i język generowanych treści  
  W trybie interaktywnym możesz zadawać pytania bezpośrednio prowadzącym podcastu i otrzymywać odpowiedzi głosowe. Język generowanych treści ustawiasz w preferencjach — źródła w jednym języku mogą być streszczone w innym (np. angielskie źródła → polskie odpowiedzi).

- Organizacja wiedzy i zarządzanie projektami/klientami  
  Notebook ułatwia scentralizowanie rozproszonych materiałów (notatki, maile, screenshoty, raporty) i szybkie wyszukiwanie historycznych decyzji czy wzorców. Dobrym podejściem jest tworzenie dedykowanych notatników dla kluczowych tematów, klientów lub projektów oraz dodawanie dat i kontekstu, by ułatwić późniejszą analizę.

- Synchronizacja i utrzymanie aktualności danych  
  Notebook nie śledzi automatycznie zmian w plikach Google — trzeba kliknąć „synchronizuj z Dyskiem Google”, aby załadować najnowszą wersję dokumentu. Zalecane jest posiadanie jednego dokumentu Google jako centralnego repozytorium dla danego tematu i jego odświeżanie.

- Zastosowania biznesowe i wersja premium  
  Przykładowe obszary zastosowań: sprzedaż (repozytorium materiałów produktowych i badań rynkowych), marketing (analiza trendów, drafty komunikatów), obsługa klienta (baza FAQ / centrum pomocy), HR/onboarding (materiały szkoleniowe) oraz rozwój produktu (specyfikacje, feedback użytkowników). Wersja premium rozszerza limity źródeł, liczbę generacji audio/wideo i oferuje zaawansowane ustawienia stylu odpowiedzi.

- Praktyczny workflow i dobre praktyki  
  Zapisuj przydatne odpowiedzi jako notatki, dodawaj daty, konwertuj wyjątkowo wartościowe notatki na źródła, korzystaj z szablonów do strukturyzacji (np. konspekt kursu). Jeśli nie wiesz, co zapytać, użyj generowanych przez Notebooka podpowiedzi lub ustawienia roli (np. „przewodnik”, „analityk”). Poświęć czas na oswojenie narzędzia (wspomniane podejście: kilka godzin praktyki daje lepsze rezultaty).

### Przykłady

- Trener negocjacji  
  Stworzono notatnik „trener negocjacji” poprzez dodanie rozmów z ekspertami (np. Chris Voss), materiałów z YouTube i artykułu naukowego. Notebook wygenerował podsumowanie, dostosował techniki negocjacyjne do konkretnej sytuacji (menadżer agencji negocjujący z dużym sklepem) i przygotował przykładowe pytania oraz scenariusze reakcji. Odpowiedzi można zapisać jako notatkę i konwertować na źródło.

- Podcast z CV  
  Do notatnika można dodać swoje CV i wygenerować podcast, w którym dwie osoby AI rozmawiają o ścieżce zawodowej — użyteczne jako prezentacja lub miła niespodzianka dla innej osoby.

- Pustka (co się dzieje z pustym plikiem)  
  Dodanie pustego dokumentu („Pustka”) prowadzi do wygenerowania podcastu, w którym hostowie analizują sam tytuł i formę pliku, wskazując ograniczenia wynikające z braku treści. Pozwala to zobaczyć, jakie wnioski i pytania pojawiają się przy minimalnym materiale.

- Sklep z obuwiem (odzyskiwanie wiedzy z archiwów)  
  Symulacja projektu pokazuje, jak Notebook analizuje przeszłe notatki, maile i raporty, identyfikuje przyczynę problemu z treścią (np. niedopasowanie tonu do grupy docelowej) oraz proponuje konkretne rekomendacje bazujące na historycznych danych. Podkreślone: potrzeba posiadania archiwalnych materiałów i dat, by narzędzie mogło odnajdywać wzorce.

- „Wakacje w Technologii” i podsumowania YouTube  
  Kolekcja różnych materiałów (wywiady, artykuły, newslettery) została zebrana w notatniku o tematyce AI, a Notebook wygenerował syntezę, mapę myśli i wzorce łączące źródła. Pojawia się też praktyka prowadzenia dedykowanego notatnika do zarządzania filmami z YouTube: dodawanie nowych wideo, prośba o syntezę jednego materiału i zapisywanie wniosków z datą.
## Research i wizualizacja danych z AI

### TL;DR

Notatki opisują praktyczny proces przeprowadzenia dogłębnego researchu za pomocą narzędzi AI (głównie Gemini Deep Research i modelu Gemini 2.5 Pro) oraz sposoby wizualizacji wyników (Canvas — strona HTML, infografika, asystent interaktywny, podsumowanie audio). Zawierają porównanie narzędzi, kroki pracy (tworzenie promptu, plan badania, modyfikacje, uruchomienie, weryfikacja źródeł) oraz cztery praktyczne wskazówki ułatwiające uzyskanie użytecznych raportów. Podane są przykłady zastosowań: przygotowanie planu treningowego, analiza rynków eksportowych i generowanie wewnętrznej strony/infografiki.

### Główne idee

- Cel i wartość Deep Research
  Deep Research to automatyczne przeszukiwanie i synteza dużej liczby źródeł (artykuły, raporty, YouTube, blogi, prace naukowe) w postaci strukturalnego raportu, co oszczędza godziny ręcznego zbierania informacji i ułatwia decyzje biznesowe, naukowe lub osobiste.

- Porównanie narzędzi
  Perplexity — najszybszy, dobry do szybkiego przeglądu; Gemini i ChatGPT Deep Research — lepsze do dogłębnej, sterowanej analizy; STORM (Stanford) — narzędzie o charakterze akademickim, przydatne do przeglądu literatury naukowej, lecz eksperymentalne i mniej praktyczne w zastosowaniach biznesowych.

- Przygotowanie promptu (kluczowy etap)
  Prompt powinien zawierać: przypisaną rolę dla narzędzia (np. naukowiec, trener), jasny cel analizy, kontekst zastosowania, oczekiwany format wyników oraz ograniczenia. Należy też wskazać preferowane źródła (np. literature naukowa, YouTube), by narzędzie wiedziało, które zasoby traktować priorytetowo.

- Plan badania i iteracje
  System generuje propozycję planu badania przed przeszukaniem źródeł — plan ten należy sprawdzić i zmodyfikować, aby zapewnić, że analiza obejmie wszystkie istotne obszary. Nie zatrzymywać się na pierwszej wersji raportu — zadawać kolejne pytania i dodawać wymagane elementy.

- Zakres i szczegółowość raportu
  Deep Research potrafi dostarczyć wprowadzenie, szczegółową analizę kontekstu (np. charakterystyka trasy, makroekonomia), rekomendacje praktyczne, rozpisane plany (np. 6-miesięczny plan), listy konkurentów, ocenę ryzyka oraz źródła i przypisy do weryfikacji.

- Wizualizacja i dystrybucja wyników
  Wyniki można eksportować do Dokumentów Google, wygenerować podsumowanie audio do odsłuchu oraz stworzyć infografikę lub wewnętrzną stronę HTML przy użyciu Canvas. Canvas automatycznie projektuje strukturę, koduje HTML i pozwala na dalszą edycję poleceniami tekstowymi; stronę można pobrać i hostować na wewnętrznym serwerze.

- Interaktywność na stronie (asystent)
  Na wygenerowanej stronie można dodać interaktywnego asystenta (np. Gemini), który odpowiada na pytania o treści raportu bezpośrednio z poziomu strony, co ułatwia dostęp pracownikom.

- Weryfikacja źródeł i ograniczenia modeli
  Zawsze sprawdzać linkowane źródła i weryfikować kluczowe informacje. Jakość raportu zależy od modelu — wersje płatne (bardziej zaawansowane modele) dają głębszą analizę niż wersje darmowe.

- Praktyczne wskazówki końcowe
  1) Dobrze sformułowany prompt: nadaj rolę, określ cel i kontekst.  
  2) Dostosuj badanie do potrzeb: poproś o dodatkowe źródła lub dołącz własne dane.  
  3) Iteruj: nie poprzestawaj na pierwszym wyniku, zadawaj kolejne polecenia.  
  4) Weryfikuj źródła: zawsze sprawdź przypisy i linki.

### Przykłady

- Strona/infografika w Canvas  
  Opis przykładu: Z gotowego raportu AI wygenerowano stronę internetową i infografikę w Canvas. Canvas automatycznie zaprojektował strukturę, rozmieścił treści i wygenerował kod HTML. Strona była podglądana na żywo, możliwe było pobranie pliku HTML i umieszczenie go na wewnętrznym serwerze. Dodatkowo dodano interaktywnego asystenta Gemini na stronie, który odpowiada na pytania dotyczące zawartości (przykład: zapytanie o najbardziej stabilny rynek). Infografika powstała jako zwięzłe podsumowanie kluczowych wniosków przydatne do maili i prezentacji.

- Plan treningowy — Supermaratona des Dolomites  
  Opis przykładu: Przygotowano kompletny, 6-miesięczny plan treningowy dla średnio zaawansowanego kolarza, przeznaczony do przygotowania się do wyścigu z dużym przewyższeniem. Prompt zawierał rolę (naukowiec i trener), cel (przegląd literatury anglojęzycznej), kontekst (przygotowanie do Supermaratona), format i ograniczenia (uwzględnienie najnowszych rekomendacji z ostatnich 2 lat, materiały YouTube i blogi). Przebieg: wygenerowanie planu badania, zatwierdzenie i modyfikacja (dodanie strategii żywieniowej na cały okres treningu), przeszukanie źródeł, otrzymanie dogłębnego raportu z analizą trasy, metodami treningowymi, uzasadnieniem naukowym, szczegółowym planem oraz możliwością wygenerowania podsumowania audio.

- Analiza rynków eksportowych (rusztowania)  
  Opis przykładu: Raport dla polskiego producenta rusztowań dotyczący atrakcyjności rynków Niemiec, Hiszpanii i Włoch. Prompt zawierał zakres analizy: wielkość i prognozy rynku, sytuacja makroekonomiczna, zachowania konsumentów, e‑commerce, logistyka oraz prośbę o top 10 konkurentów w każdym kraju. Wynik: plan badania, szczegółowe podsumowania i rekomendacje strategiczne, tabela porównawcza kluczowych czynników, analiza kanałów wejścia, aspekty logistyczne, ocena ryzyka, sugerowane modele wejścia oraz źródła użyte w raporcie. Na końcu wygenerowano infografikę syntezującą najważniejsze wnioski do udostępnienia zespołowi.
## Szersze spojrzenie na AI

### TL;DR

Notatki wyjaśniają, że AI to szersze pole niż chatboty — to technologia obecna w narzędziach codziennego użytku i w zastosowaniach naukowych, medycznych oraz związanych z ochroną klimatu. Opisano kluczowe architektury (Transformer), konkretne zastosowania (np. AlphaFold, diagnostyka obrazowa, prognozy pogodowe) oraz zasady bezpieczeństwa i prywatności przy pracy z narzędziami AI: udostępniaj tylko niezbędne dane, czytaj polityki prywatności, oddziel konta prywatne od firmowych, stosuj ustawienia prywatności, aktualizuj hasła i włącz 2FA.

### Główne idee

- AI jest integralną częścią wielu codziennych produktów: narzędzia takie jak wyszukiwarka, Gmail, Mapy czy aplikacje do tłumaczeń wykorzystują uczenie maszynowe do poprawy użyteczności (np. filtrowania spamu, analizy ruchu). Dzięki temu usługi stają się bardziej intuicyjne i skuteczne dla dużej liczby użytkowników.

- Podstawą współczesnych modeli językowych jest architektura Transformer — to ona umożliwiła rozwój zaawansowanych modeli rozwiązujących złożone zadania językowe i tłumaczeniowe. (Uwagi terminologiczne: Transformer — typ architektury sieci neuronowej zaprojektowanej do przetwarzania sekwencji danych.)

- AI ma realny wpływ na naukę: przykładem jest AlphaFold, który przewidział strukturę białek, umożliwiając szybsze badania biologiczne i przyspieszając prace nad lekami oraz szczepionkami. To zastosowanie ilustruje, jak AI przyspiesza rozwiązywanie problemów badawczych, które wcześniej zajmowały lata.

- W medycynie AI zwiększa wykrywalność i przyspiesza diagnozę: algorytmy potrafią rozpoznawać zmiany w obrazach medycznych z wysoką dokładnością, co ma bezpośrednie znaczenie dla ratowania zdrowia i życia, szczególnie tam, gdzie brakuje specjalistów.

- AI pomaga w przewidywaniu zagrożeń klimatycznych i katastrof: modele potrafią prognozować powodzie, lokalizować ryzyko pożarów i przewidywać pogodę z wysoką trafnością, co umożliwia lepszą ochronę społeczności i planowanie działań zapobiegawczych.

- Prywatność i bezpieczeństwo danych przy korzystaniu z narzędzi AI są kluczowe. Prywatność to kontrola nad tym, jak dane są zbierane i wykorzystywane; bezpieczeństwo to ochrona przed nieautoryzowanym dostępem i nadmiernym ujawnieniem. Należy ograniczać wprowadzanie danych do niezbędnego minimum i stosować się do polityk prywatności dostawców.

- Różnica między użyciem konsumenckim a biznesowym: dane biznesowe mogą podlegać innym regulacjom i wymaganiom suwerenności danych, dlatego nie należy używać kont prywatnych do przetwarzania danych firmowych. Systemy biznesowe często oferują dodatkowe mechanizmy kontroli nad danymi.

- Praktyczne kroki ochrony danych: czytanie polityk prywatności, korzystanie z ustawień prywatności, unikanie wprowadzania danych wrażliwych, regularne usuwanie historii i danych zbędnych, stosowanie silnych haseł i weryfikacji dwuetapowej.

### Przykłady

- Obiektyw (Google Lens) i Tłumacz Google  
  Przykłady produktów wykorzystujących AI do rozpoznawania obrazów i tłumaczeń językowych; ilustrują integrację systemów uczących się w codziennych narzędziach.

- Wyszukiwarka Google, Gmail, Mapy  
  Wyszukiwarka i Gmail zawierają elementy AI poprawiające jakość wyników i bezpieczeństwo (np. filtry antyspamowe w Gmailu wychwytujące około 99% niechcianych lub niebezpiecznych maili). Mapy wykorzystują analizę danych do oceny bieżącego natężenia ruchu i sugerowania tras bardziej przyjaznych środowisku.

- Transformer  
  Architektura będąca podstawą rozwoju zaawansowanych modeli językowych; umożliwiła m.in. tworzenie modeli potrafiących tłumaczyć, odpowiadać na pytania i wyjaśniać swoje rozwiązania krok po kroku. Transformer to też źródło litery "T" w skrócie GPT (w treści wspomniane powiązanie).

- AlphaFold (Google DeepMind)  
  Model rozwiązujący problem przewidywania zwijania się białek. W ciągu miesięcy powstała biblioteka ~200 milionów białek obejmująca większość znanych organizmom struktur; baza ta została wykorzystana przez ponad milion badaczy. Zastosowania obejmują przyspieszenie prac nad szczepionką na malarię i odkrywaniem leków przeciwnowotworowych. Zespół AlphaFold otrzymał Nagrodę Nobla w dziedzinie chemii (jesień 2024, zgodnie z transkryptem).

- Wykrywanie retinopatii cukrzycowej  
  Algorytmy AI identyfikują zmiany wskazujące na retinopatię z dokładnością przekraczającą 90%, co pozwala na wczesną diagnozę w regionach o ograniczonym dostępie do specjalistów (przykłady wdrożeń: Indie, Tajlandia) i daje realną szansę na uratowanie wzroku.

- Diagnostyka raka piersi (analiza mammografii)  
  AI osiąga około 94% dokładności w analizie mammografii i zmniejszyła o 9% odsetek wyników fałszywie ujemnych, co w skali globalnej może przekładać się na wykrycie tysięcy dodatkowych przypadków nowotworu rocznie (transkrypt podaje ekstrapolację do około 200 000 osób rocznie).

- Flood Hub i Wildfire.AI  
  Narzędzia wykorzystujące AI do prognozowania powodzi i lokalizowania zagrożeń pożarowych z wyprzedzeniem, co umożliwia zapobiegawcze działania chroniące społeczności.

- Gencast  
  Model prognozujący pogodę z ocenioną trafnością 97%, potencjalnie przydatny przy przewidywaniu huraganów i cyklonów tropikalnych.

- Gemini (przykład polityki prywatności)  
  W transkrypcie wskazano, że w aplikacjach takich jak Gemini Google wyjaśnia, iż dane są przechowywane przez określony czas i umożliwiona jest ich usuwalność — przykład transparentności wobec użytkownika.

- Vertex AI (Google Cloud)  
  Rozwiązanie biznesowe z zaawansowanymi metodami kontroli suwerenności danych — przykład różnicy w zasadach przetwarzania i kontroli danych między narzędziami konsumenckimi a biznesowymi.

- Google Workspace — zasada nieużywania danych do trenowania generatywnej AI  
  W Workspace (Gmail, Dokumenty, Arkusze, Dysk, Kalendarz) treści użytkownika nie są wykorzystywane do trenowania ani ulepszania generatywnej AI bez zgody; przykład założenia ochrony danych użytkowników w produktach biznesowych i osobistych.

Uwaga: treść oparta wyłącznie na transkryptach dostarczonych w lekcji.

#Tydzień 2 (Rozwój biznesu z wykorzystaniem AI)

## AI w sprzedaży

### TL;DR

Notatki podsumowują praktyczne zastosowania AI (głównie dużych modeli językowych i narzędzi wspierających) w procesie sprzedaży: przyspieszanie obsługi leadów, wzbogacanie CRM, przygotowanie do rozmów, tworzenie follow-upów i ofert, analiza rozmów oraz generowanie list i materiałów (e‑maili, wideo, slajdów). Pokazano konkretne narzędzia i wzorce pracy: upload transkrypcji/plików do modelu, tworzenie „Gemów” (szablonów/automatyzacji), tryb głosowy oraz wykorzystanie Loom/Gamma/Tactiq/Hubspot. Kluczowe zastrzeżenia: AI oszczędza czas, ale może halucynować — zawsze sprawdzać treści krytyczne (np. prawne) przez człowieka.

### Główne idee

- Cel użycia AI w sprzedaży: uwolnić czas handlowców od zadań administracyjnych i przygotowawczych, aby mogli spędzać więcej czasu z klientami. Efekt to krótsze cykle sprzedaży, wyższa konwersja i niższe koszty sprzedaży.

- Przegląd dokumentów (np. NDA) przez model językowy: można szybko wykryć „czerwone flagi”, niezrozumiałe lub nietypowe klauzule i wygenerować proste wyjaśnienie oraz propozycję e‑maila do prawnika albo klienta. Jednak modele mogą się mylić lub halucynować — dokumenty ważne prawnie trzeba weryfikować u prawnika.

- Wzbogacanie danych w CRM: integracje (przykładowo Hubspot + źródła publiczne) potrafią automatycznie uzupełniać dane firmy (NIP, KRS, PKD, data rejestracji), co redukuje ręczne wpisy i przyspiesza reakcję na leady. Formularz → landing page → automatyczne zaciągnięcie rekordu oszczędza dużo czasu przy dużej liczbie zapytań.

- Przygotowanie do spotkań z użyciem LLM: model może wygenerować krótki raport na temat branży, wyzwań klienta i listę pytań do rozmowy. Im więcej publicznych danych o osobie/firnie, tym trafniej model przygotuje sugestie i pytania; rezultatem jest szybsze i lepsze przygotowanie handlowca.

- Tworzenie follow-upów i obsługa leadów: można stworzyć „Gema” (szablon/automatyzację) generującego wiele wariantów follow-upów dopasowanych do firmy i kontekstu (ton, długość, cel). Tryb głosowy i przykłady tonu/użytych fraz zwiększają szybkość i spójność komunikacji.

- Transkrypcje rozmów i ich analiza: narzędzia do transkrypcji (np. Tactiq) zapisują rozmowy, które następnie można analizować przez AI — generować podsumowania, listę zadań, sprawdzać, czy padły kluczowe pytania (proces decyzyjny, budżet, obiekcje). Daje to skalowalny wgląd w jakość rozmów i pozwala szybciej tworzyć spersonalizowane oferty.

- Tworzenie ofert i materiałów sprzedażowych: z transkryptu rozmowy można wygenerować ofertę e‑mailową, nagranie Loom albo slajdy. Narzędzia typu Gamma potrafią zamienić tekst w gotowe slajdy; warto jednak przygotować firmowy szablon graficzny, bo automatyczne obrazy bywają nierówne jakościowo.

- Generowanie list i cold mailing: LLM (np. Gemini) może szybko przygotować listę firm (np. 50 organizacji) z adresami stron i przykładami realizacji, co przyspiesza przygotowanie kampanii. Zawsze warto losowo weryfikować próbkę wyników i zaczynać od mniejszych partii.

- Zasady bezpieczeństwa i wdrożeniowe: nie automatyzuj jeszcze całkowicie interakcji z klientami (chyba że masz dużą dojrzałość AI). Automatyzuj zadania wewnętrzne, a wygenerowane przez AI treści krytyczne zawsze sprawdzaj ręcznie.

### Przykłady

- Review NDA z pomocą Gemini  
  Proces: wrzucenie PDF NDA do modelu → szybkie zidentyfikowanie „czerwonych flag” (w przykładzie model wykrył humorystyczne klauzule typu obowiązek publikowania memów, chór krasnoludów itp.) → prośba o prostsze wyjaśnienie („jak dla dwunastolatka”) → wygenerowanie e‑maila do prawnika oraz e‑maila do klienta z propozycją usunięcia żartobliwych zapisów. Uwaga: autor przypomina, że modele mogą halucynować i wskazuje potrzebę weryfikacji prawnej.

- Wzbogacanie danych w CRM (Hubspot)  
  Demonstracja: ręczne dodanie firmy przez domenę (google.pl) → automatyczne uzupełnienie nazwy spółki, NIP, REGON, KRS, PKD dzięki integracjom/publicznym źródłom; test formularza/landing page → lead zaciąga się do CRM z pełnymi danymi. Efekt: mniej ręcznej pracy, szybsza reakcja na zapytania.

- Przygotowanie do rozmowy z klientem (Gemini)  
  Prompt: „przygotuj półstronicowy raport o wyzwaniach w logistyce, perspektywa właściciela 50–100 ciężarówek” → model generuje problemy, trendy, szanse i pytania. Dalsza personalizacja: prośba o pytania do konkretnego CEO (Michał Budniak) i analiza, że przygotowania działają lepiej dla osób z większą widocznością publiczną.

- Tworzenie follow-upów i follow-upy do leadów generowane przez AI  
  Gem: ustawiony, by tworzyć 10 propozycji follow-upów dopasowanych do firmy i sytuacji (przykład: fikcyjna „SEO Przyszłości”, sezon targowy). Możliwości: dostosowanie tonu, długości, wersji serdecznej/profesjonalnej; użycie trybu głosowego do dyktowania maila; nagranie Loom jako alternatywny follow-up.

- Analiza rozmów handlowych i praca z transkryptami (Tactiq + Gem)  
  Workflow: nagranie spotkania → automatyczna transkrypcja → wrzucenie transkryptu do Gema → wygenerowanie tabeli/podsumowania zawierającego: czy padły pytania o proces decyzyjny, budżet, obiekcje; ocena zachowań handlowca; lista kolejnych kroków. Zastosowanie: kontrola jakości rozmów i szybsze tworzenie ofert.

- Tworzenie personalizowanych ofert i slajdów (Gem + Gamma + Loom)  
  Z transkryptu: Gem generuje mail ofertowy z oczekiwanym formatem i załącznikami. Alternatywy: nagranie wideo Loom, nagranie w trybie głosowym lub wygenerowanie slajdów w Gammie z opcją edycji i eksportu (PDF/Google Slides). Uwaga: automatyczne grafiki bywają nierówne; zalecane przygotowanie firmowego szablonu graficznego.

- Praca z bazami klientów i generowanie leadów  
  Gemini może wygenerować listę firm z branży (adresy stron, przykłady realizacji) w kilkanaście sekund; autor rekomenduje weryfikację losowej próbki i skalowanie etapami (zaczynać od małych partii). Dzięki temu staje się wykonalnych więcej pomysłów kampanii cold mailingowych.

- Błędy do uniknięcia (podsumowanie praktyczne)  
  Najważniejsze wskazówki: nie automatyzuj interakcji z klientami zbyt agresywnie; najpierw automatyzuj prace nieklienckie; zawsze manualnie weryfikuj treści generowane przez AI przed wysłaniem do klienta.
## Od pomysłu do MVP_ tworzenie produktów z AI

### TL;DR

Materiały pokazują praktyczny proces od pomysłu do działającego MVP z użyciem AI, zorganizowany wokół pięcioetapowego frameworku FRAME: Formulate (plan), Render (zbuduj frontend), Attach (podłącz bazę danych), Mock (testuj) i Enable (opublikuj). Główne narzędzia to Miro (analiza i prototypowanie), Lovable/Loveable (no‑code builder — uwaga: w transkryptach występują obie wersje nazwy; treść częściowo niespójna) do generowania strony i backendu oraz Supabase jako profesjonalna baza danych; chatbot używa modelu Gemini przez klucz API. Z materiałów wynika schemat pracy: wygenerować specyfikację, stworzyć stronę i komponenty, podłączyć bazę i API, przetestować scenariusze, opublikować na subdomenie lub własnej domenie.

### Główne idee

- FRAME — pięć kroków do szybkiego MVP: Formulate (sformułuj specyfikację), Render (wygeneruj stronę przez Lovable), Attach (podłącz Supabase jako bazę danych), Mock (wygeneruj i uruchom testy) oraz Enable (publikacja i domena). Każdy krok ma konkretne zadania i narzędzia przypisane do wykonania.

- Miro jako narzędzie procesowe: Miro automatyzuje przetwarzanie materiałów warsztatowych (OCR zdjęć z karteczkami), analizuje transkrypty rozmów z użytkownikami i generuje prototypy ekranów na podstawie promptów lub screenshotów. Pozwala szybko przerobić feedback w hipotezy produktowe i klikalne prototypy do testów z użytkownikami.

- Generowanie hipotez produktowych: na podstawie transkryptów i zdefiniowanego promptu („Bezwzględny Product Lead”) można automatycznie wygenerować wielaukładowe pomysły na userflowy i konkretne ekranów aplikacji, co skraca czas analizy z godzin/dni do minut.

- Lovable jako no‑code „CTO”: Lovable przekształca brief (prompt) w kompletny frontend i backend — generuje UI, tworzy natywne komponenty (formularze, kalkulatory), generuje kod SQL i strukturę bazy, automatycznie wykonuje zmiany po zatwierdzeniu. Umożliwia iteracje przez naturalny język.

- Supabase jako baza danych: stosowany jako skalowalny backend (odpowiednik arkusza na sterydach). Lovable tworzy tabele (np. beta_signups, Calculator Leads), zapisuje do nich maile i przechowuje bezpiecznie klucze API. Supabase ma darmowy plan wystarczający na początek.

- Integracja modeli językowych (Gemini): chatbot łączy się z modelem Gemini przez klucz API pobrany z Google AI Studio. Klucz należy traktować jak wrażliwą informację; Lovable tworzy bezpieczne pole do jego wprowadzenia, następnie zapisuje go w Supabase.

- Testy i walidacja (Mock): model może sam wygenerować przypadki testowe na podstawie aplikacji (happy path i warunki brzegowe). Przykładowo sprawdzenie duplikatów zapisu e‑maili wykazało, że Supabase rozpoznaje powtórzenia; testy to kluczowy etap przed publikacją.

- Publikacja (Enable): Lovable pozwala publikować na darmowej subdomenie lub podpiąć własną domenę (automatycznie przez integracje z rejestratorami lub ręczną konfigurację DNS: A i CNAME). Propagacja DNS może zająć do 48 godzin.

- Lead magnets i zwiększanie konwersji: zamiast prostego newslettera warto dodać interaktywny lead magnet (np. kalkulator), który daje natychmiastową wartość i generuje oddzielne, segmentowane leady.

- Ograniczenia i dalsze prace: zbudowany prototyp/MVP nie zawiera jeszcze wszystkich produkcyjnych funkcji (np. automatycznych maili potwierdzających, pamięci długoterminowej chatbota, logowania użytkowników, zaawansowanej analityki czy płatności). Narzędzia przyspieszają start, ale dopracowanie detali i testy pozostają istotne.

### Przykłady

- Profesjonalna baza danych (Supabase + Lovable)  
  Opis przykładu ma być tutaj...  
  Lovable łączy się z Supabase jednym poleceniem: tworzy projekt lub podłącza istniejący, a następnie automatycznie generuje w bazie tabele (np. beta_signups) i zapisuje w nich dane z formularzy. Demonstracja pokazuje, że po wypełnieniu natywnego formularza na stronie testowy adres e‑mail trafia bezpośrednio do tabeli w Supabase — bez konieczności pisania SQL czy backendu ręcznie.

- Zbieranie maili — Google Forms vs natywny formularz  
  Opis przykładu ma być tutaj...  
  Szybkie rozwiązanie: osadzenie Formularza Google na stronie (kopiujesz embed i prosisz Lovable o wstawienie). Lepsze rozwiązanie: natywny komponent zapisujący do Supabase, wygenerowany przez Lovable, estetyczny i zarządzalny wewnętrznie.

- Budowa chatbota z Gemini API  
  Opis przykładu ma być tutaj...  
  Tworzenie podstrony bot‑beta z interfejsem chatbota, później podłączenie modelu Gemini przez klucz API pobrany z Google AI Studio. Lovable tworzy bezpieczne pole do wprowadzenia klucza, zapisuje go w Supabase i buduje backend łączący interfejs z modelem (wybrano model 2.5 Flash Lite). Otrzymana odpowiedź modelu można iteracyjnie formatować przez Lovable.

- Interaktywny kalkulator jako lead magnet  
  Opis przykładu ma być tutaj...  
  Lovable tworzy kalkulator inwestycji w przebranżowienie z polami wejściowymi (obecna pensja, koszt kursu, czas, oczekiwana pensja), oblicza break‑even i projekcje, dodaje wykresy i osobną podstronę /kalkulator. Pod kalkulatorem można umieścić formularz do zbierania leadów; Lovable utworzył dedykowaną tabelę Calculator Leads w Supabase.

- Prototypowanie w Miro (prompt + screenshot)  
  Opis przykładu ma być tutaj...  
  Z transkryptów: Miro przetwarza zdjęcia tablicy z karteczkami (OCR) na edytowalne karteczki, generuje mapy myśli i prototypy aplikacji z promptu tekstowego lub zrzutów ekranu. Przykładowo wygenerowano aplikację fitness z wieloma ekranami (mapa listy, szczegóły zajęć, profil trenera, płatności) oraz serię pięciu hipotez produktowych stworzonych automatycznie z transkryptów.

Uwaga: transkrypty częściowo niespójne (występuje Lovable i Loveable) — wybrano spójne opisy funkcji zgodnie z zawartością materiałów.
## Strategia SEO z AI (Nieobowiązkowa)

### TL;DR

Notatki wyjaśniają, jak wykorzystać AI (szczególnie Gemini i Notebook LM) do tworzenia i optymalizowania treści SEO: od generowania sekcji FAQ przez dobór pytań i słów kluczowych (Keyword Tool IO, Contadu, Planer Google Ads) po masową poprawę tytułów, opisów i nagłówków za pomocą skanów crawlera (Sitebulb). Zawierają też zalecenia dotyczące dopasowania treści do persony, technicznych kwestii indeksowania i końcowej analizy efektywności (GA4, sprawdzanie konwersji).

### Główne idee

- Rola treści i AI w SEO  
  AI to narzędzie do szybkiego tworzenia i rozbudowy treści, ale wartość strony rośnie, gdy treść rzeczywiście rozwiązuje problemy użytkownika. Generowane materiały trzeba weryfikować i dopasowywać do biznesowego celu (sprzedaż/konwersja).

- Sekcja FAQ jako element sprzedażowy i SEO  
  FAQ ma dwa cele: odpowiadać na realne pytania użytkowników (ułatwia decyzję zakupową) oraz rozszerzać zasięg słów kluczowych (długi ogon, wyszukiwania głosowe). Dobrze przygotowane FAQ może podnosić konwersję i odciążać obsługę sprzedaży.

- Skąd brać pytania do FAQ i treści  
  Źródła to wyniki wyszukiwania Google (People Also Ask), narzędzia typu Keyword Tool IO, analiza konkurencji (Contadu) oraz pytania od zespołu sprzedaży — łącząc te źródła uzyskuje się wartościową bazę pytań.

- Wykorzystanie Gemini i Notebook LM  
  AI generuje pytania i pełne odpowiedzi, tworzy poradniki i może przeredagować treści pod konkretną personę. Zawsze jednak trzeba weryfikować fakty i uzupełniać kontekst (np. USP, ograniczenia, konkretne dane).

- Dobór słów kluczowych i intencja wyszukiwania  
  Najpierw znajdź słowa z realnym potencjałem (Planer Google Ads), potem twórz treści odpowiadające intencjom użytkowników (poradnik vs. opis produktu). Trendy sezonowe i prognozy warto eksportować i analizować razem z AI.

- Optymalizacja title, description, H1 z użyciem crawlera + AI  
  Masowa analiza Sitebulb (export CSV) pozwala wykryć krótkie/duplikowane tytuły, brak H1 czy zbyt długie nagłówki; AI (Gemini) sugeruje poprawki kontekstowe (dodanie kategorii, cechy, persony) oraz opisów przyciągających kliknięcia. Description ma służyć CTR-owi; title i H1 sygnalizują temat stron Google’owi.

- Content recycling i dopasowanie do persony  
  Nie zawsze trzeba pisać od zera — istniejące artykuły można przepuścić przez AI (krytyka, rozszerzenia, aktualizacje). Treść powinna być napisana pod konkretną personę (np. rodzice wybierający kurs dla 7–12 lat) i adresować ich obawy oraz korzyści.

- Aspekty techniczne i indeksacja  
  Sprawdź, czy treści FAQ i inne elementy (np. rozwiń/zwinięcie JS) są indeksowalne przez Google. Monitoruj zmiany widoczności i współczynnik konwersji — nadmiar treści może obniżyć UX i sprzedaż.

- Analiza wyników i iteracja  
  Po wdrożeniu mierzymy: indeksację, wzrost widoczności, ruch i konwersje. Jeśli negatywny wpływ — cofnij zmiany lub dostosuj; proces wymaga krytyki i testów.

- Wielokanałowe wykorzystanie treści  
  FAQ i krótkie odpowiedzi można też przerobić na filmy (YouTube) by zdobyć dodatkowy zasięg poza Google Search.

### Przykłady

- Generowanie FAQ dla konkretnego produktu (laptop)  
  Opis: Użycie Gemini do wygenerowania 10 pytań i odpowiedzi zoptymalizowanych pod SEO, z uwzględnieniem cech (np. gwarancja, filtr HEPA w innym kontekście), oraz Notebook LM do automatycznego wygenerowania „najczęściej zadawanych pytań” na podstawie pliku z opisem produktu/usługi.

- FAQ dla kursu programowania dla dzieci (persona: rodzice)  
  Opis: Poproszono AI o tworzenie pytań/odpowiedzi skierowanych do rodziców dzieci 7–12 lat (np. obawy: pierwsza lekcja za darmo, możliwość odrobienia zajęć, korzyści i USP). AI pomaga znaleźć braki w opisie oferty i zasugerować elementy do treści głównej lub FAQ.

- Pobieranie słów kluczowych: „prezent dla sześciolatka”  
  Opis: Planer Google Ads pokazuje miesięczne wyszukiwania i trendy; takie frazy pozwalają od razu celować w intencję zakupową i skalować treści (różne przedziały wiekowe).

- Narzędzia do pytań i konkurencji: Keyword Tool IO i Contadu  
  Opis: Keyword Tool IO generuje pytania z People Also Ask i sugestii Google; Contadu analizuje top 10 wyników i wyciąga pytania pojawiające się u konkurencji, co umożliwia wybór najważniejszych zagadnień do zaadresowania.

- Optymalizacja title/H1/description na przykładzie „Era Innowacji” i „Osadnicy z Katanu”  
  Opis: Gemini sugeruje dopisanie kontekstu (np. „gra planszowa”, „gra strategiczna dla 3–4 graczy”) do title/H1, dzięki czemu wynik lepiej trafia w zapytania wieloznaczne i zwiększa widoczność. Przykład „Era Innowacji” pokazuje dopisanie opisu typu produktu, a „Osadnicy z Katanu” — doprecyzowanie przeznaczenia i liczby graczy.

- Analiza przekierowań i poprawki (302 vs 301)  
  Opis: Eksport z Sitebulb + analiza w Gemini wykryła przekierowania tymczasowe (302), które dla stron z linkami powinny być trwałe (301). AI pomogło zidentyfikować nieoptymalne przekierowania (np. kategoria przekierowująca do strony głównej) i zasugerować lepsze cele przekierowań.

- Wykorzystanie danych GA4 do persony i optymalizacji treści  
  Opis: Raporty demograficzne i segmenty konwersji w GA4 pomagają określić, która persona najlepiej kupuje, co umożliwia przepisanie poradników pod tę grupę z użyciem Gemini.

- Publikacja FAQ wideo na YouTube  
  Opis: FAQ może być przekształcone w krótkie filmy odpowiadające na pytania użytkowników, co daje dodatkowy kanał pozyskiwania ruchu (YouTube jako wyszukiwarka).

Uwaga: treści i przykłady opierają się wyłącznie na dostarczonych transkryptach i wymagają zawsze ręcznej weryfikacji faktów oraz dopasowania do konkretnego biznesu.
## Nowoczesne narzędzia dla biznesu (Nieobowiązkowa)

### TL;DR

Notatki opisują praktyczne funkcje generatywnej AI (Gemini i narzędzia Google) dostępne w Google Workspace: jak wykorzystać side panel i Gemy do tworzenia dokumentów, maili, slajdów, analiz w Arkuszach, edycji wideo (Vids), zarządzania plikami na Dysku, automatyzacji workflowów, prowadzenia spotkań (Meet) oraz pracy z Notebook LM (analiza dokumentów, podcasty, transkrypcje). Zawarte są konkretne przykłady użycia (porównania umów, generowanie wideo, automatyzacje faktur, tworzenie przewodników na bazie podcastu) i wskazówki techniczne (np. uruchamianie kodu Python/Pandas w Arkuszach, formuła =AI()).

### Główne idee

- Centralny interfejs AI (side panel / Gemini App): Wiele aplikacji Workspace (Docs, Drive, Gmail, Sheets, Slides, Meet, Vids, Chat) udostępnia ten sam panel boczny, który pozwala odwoływać się do Gemów, plików na Dysku i Internetu oraz wykonywać analizy i generowanie treści bez opuszczania aplikacji.

- Generowanie dokumentów i pomoc w pisaniu: W Dokumentach i Gmailu dostępne są funkcje „Generate Document” i „Help me write” — AI generuje szkice, mailingi, podsumowania i pozwala iterować (refine — np. skrócić, rozszerzyć, zmienić ton).

- Integracja z plikami i kontekstem: AI może odwoływać się do konkretnych plików (małpka @), używać materiałów jako źródeł wiedzy i tworzyć spersonalizowane Gemy (konfiguracje eksperckie), które wykonują zadania powtarzalne.

- Analiza i praca z plikami na Dysku: Drive pozwala podsumowywać foldery, porównywać dokumenty (również PDF-y ze zdjęć), wykrywać zmiany i generować rekomendacje/wiadomości na ich podstawie oraz eksportować wyniki do Arkuszy.

- Arkusze: side panel umożliwia generowanie tabel, wykresów i analiz; zamiast polegać na bezpośrednich odpowiedziach modelu, Gemini generuje kod (Python/Pandas), który jest uruchamiany na danych, co zmniejsza ryzyko halucynacji. Dostępna jest też formuła =AI() do generowania tekstu/analiz bezpośrednio w komórkach.

- Prezentacje i obrazy: Slides integruje generowanie slajdów i obrazów (w tym zastępowanie obrazów, usuwanie tła) oraz możliwość odwołania się do treści z dokumentów czy arkuszy.

- Wideo (Vids) i multimedialne generowanie: Vids tworzy całe „video stories” z prompta, generuje skrypty, voice-over, awatary oraz dogenerowane klipy (Veo) i stockowe wideo/muzykę; pozwala na edycję i eksport.

- Spotkania (Meet): AI potrafi poprawić obraz (tła, oświetlenie, wycentrowanie), generować notatki/transkrypcje w wybranych językach oraz umożliwia zadawanie pytań do treści spotkania; jeśli język nie jest obsługiwany, można nagrać spotkanie i później analizować nagranie.

- Notebook LM jako centrum wiedzy: Notebook LM pozwala ładować duże zbiory dokumentów, zadawać pytania w języku naturalnym, otrzymywać odpowiedzi z cytatami źródłowymi, generować podcasty i tworzyć gotowe materiały edukacyjne. Stanowi bezpieczne, kontrolowane źródło wiedzy (wykorzystuje tylko dodane źródła).

- Automatyzacje i bezpieczeństwo: Workspace oferuje klasyfikację dokumentów (etykiety DLP), możliwość tworzenia workflowów AI (trigger: mail, edycja pliku itp.), oraz w wyższych planach funkcje Ultra (Flow, Whisk, Project Mariner) dla zaawansowanego generowania wideo i automatyzacji przeglądarkowych.

- Integracje no-code i analiza obrazów: AppSheet zawiera moduły GenAI — np. analiza zdjęć zgłoszeń awarii, automatyczne uzupełnianie pól formularza (marka/model) i wykrywanie zagrożeń (np. ryzyko porażenia prądem).

### Przykłady

- Generowanie dokumentu dla marketingu (Docs)
  Opis: Utworzenie dokumentu za pomocą „Generate Document” na podstawie prompta i podlinkowanego materiału (małpka do Prompting Guide). Wynik zawiera tytuł, wprowadzenie, wskazówki do pisania promptów, use case’y i przykładowe tabele — służy jako pierwszy wzór do edycji.

- Odpowiedź na mail i planowanie spotkania (Gmail)
  Opis: Z maila AI wygeneruje propozycje odpowiedzi; z poziomu side panel można odwołać się do Kalendarza i automatycznie umieścić termin (np. „jutro o 13”), lub wstawić fragmenty z dokumentów na Dysku do treści odpowiedzi.

- Porównanie umów i przygotowanie maila negocjacyjnego (Drive)
  Opis: Przeciągnięcie oryginalnej umowy i zmodyfikowanej wersji (PDF ze zdjęć) na side panel; Gemini porównał wersje, wypisał ~15 zmian, przeanalizował ryzyka i wygenerował mail z sugestiami negocjacyjnymi.

- Workflow dla faktury (Automatyzacje / Inne funkcje)
  Opis: Przykładowy workflow: otrzymanie maila z fakturą → Gemini weryfikuje poprawność → jeśli OK, plik przenoszony na Dysk → dodanie wpisu do Arkusza z informacją o fakturze → dalsza weryfikacja w procesie. Możliwe także automatyczne wysyłanie odpowiedzi i etykietowanie.

- Notatki i transkrypcja ze spotkania (Meet / Drive)
  Opis: Funkcja „Take Notes with Gemini” może nasłuchiwać spotkania i tworzyć transkrypcję oraz podsumowanie z wypisanymi zadaniami (dostępna w określonych językach). Jako obejście: nagraj spotkanie, zapisz plik na Dysku i użyj side panelu do analizy nagrania.

- Tworzenie video story o rasach psów (Vids)
  Opis: Z prompta „topowe rasy psów w Europie” Gemini tworzy plan scen (jak slajdy), skrypty, narrację, dobiera stockowe klipy i muzykę; można generować dodatkowe klipy Veo (np. pudel w cyberpunkowym mieście) i awatary, które mówią przygotowany skrypt.

- Tabela i analiza w Arkuszach (Sheets)
  Opis: Wygenerowanie tabeli „rasy psów w krajach europejskich”, stworzenie wykresu oraz pokazanie kroków analizy (Analysis Steps). Gemini generuje i uruchamia kod Python/Pandas na danych, a także formułę =AI() do masowego tworzenia tekstów (np. krótkich wierszyków) dla wierszy.

- Notebook LM — od researchu do materiału edukacyjnego
  Opis: Zbiór ~100 dokumentów dotyczących kampanii App Campaigns for Installs załadowany do Notebooka; zadawanie pytań w naturalnym języku, uzyskiwanie cytatów źródłowych; generowanie podcastu (rozmowy dwóch gospodarzy) i transkrypcji; użycie Google Cloud Speech-to-Text do przekształcenia podcastu w tekst, a następnie Gemini do wygenerowania artykułu/przewodnika dla klienta, zachowując kontrolę nad źródłami.

- AppSheet — analiza zdjęć awarii
  Opis: W aplikacji no-code można wrzucić zdjęcie awarii; Gemini rozpozna elementy (np. rozlany płyn), uzupełni pola formularza (wpisać ryzyko porażenia), a także rozpozna markę/model maszyny i wypełni pola marka/model.
## Pisanie tekstów z pomocą AI

### TL;DR

Notatki streszczają praktyczne techniki pisania marketingowych tekstów z pomocą AI: trzyetapowy proces tworzenia (inspiracja, pisanie, redakcja), sprawdzone struktury copywriterskie (AIDA, PAS, FAB, BAB), frameworki promptowania (DELTA, SPICE), metody tworzenia person i insightów (5 razy „dlaczego”, 5W+H), oraz narzędzia do planowania treści (SCAMPER, kwiat lotosu, macierz treści). Zawierają też wytyczne do tworzenia „O nas”, testimoniali, opisów produktów, reklam i strategii rytualizacji marki oraz gotowe pomysły i meta-prompty do użycia z LLM.

### Główne idee

- Trzy etapy pisania: inspiracja (generowanie pomysłów, mapowanie myśli), pisanie (tworzenie tekstu przy użyciu modeli i struktur copywriterskich) oraz redakcja (dostosowanie tonu, spójności marki, poprawki). Każdy etap wymaga innych narzędzi — edytor jest odpowiedni dopiero na etapie trzecim.

- DELTA i meta-promptowanie: DELTA to struktura promptu (Describe, Example, Limitations, Tone, Audience). Meta-promptowanie polega na poproszeniu AI o stworzenie gotowego promptu (prompt tworzący prompt), co przyspiesza i ułatwia pracę z dłuższymi instrukcjami.

- SPICE dla stron: SPICE (Sections, Prompt variables, Instructions, Context, Examples) to szablon do generowania struktury i tekstów na stronę internetową — uwzględnia funkcje witryny: identyfikacja, przypisanie do kategorii, transfer autorytetu, unikalność oferty i CTA.

- Modele copywriterskie: AIDA (Attract, Interest, Desire, Action) do struktury treści perswazyjnych; PAS (Problem, Agitate, Solution) świetny do reklam (zwłaszcza Google Ads) — skupia się na identyfikacji bólu, jego pogłębieniu i wiarygodnym rozwiązaniu; FAB (Features, Advantages, Benefits) do opisów produktów — przekształca cechy w przewagi i korzyści.

- BAB dla social i testimoniali: BAB (Before, After, Bridge) to struktura case studies i opinii pokazująca transformację. Nagłówki „od-do-w” (From X to Y in Z) ułatwiają chwytliwe haki.

- Persona i insight konsumencki: tworzyć persony nie zaczynając od demografii, lecz od głębokiej potrzeby (5 razy „dlaczego”) i uzupełnić pytaniami 5W+H (kto, co, kiedy, gdzie, dlaczego, jak). Persona powinna zawierać tożsamość, kluczowe potrzeby, momenty decyzyjne, kontekst i oczekiwane doświadczenie.

- Narzędzia kreatywne i planowanie treści: SCAMPER do generowania wariantów produktu/marketingu (substitute, combine, adapt, modify, put to other use, eliminate, reverse); kwiat lotosu do rozgałęziania problemów/pomysłów i iteracyjnego rozwijania; macierz treści łącząca cele lejka (rozrywka, inspiracja, edukacja, sprzedaż, interakcja) z osiami FAB, by generować spójne pomysły.

- Redakcja i archetypy: redakcja to więcej niż korekta — to dostosowanie do archetypu marki. 12 archetypów (np. Bohater — zwycięstwo, Opiekun — troska, Twórca — kreatywność) używać jako wytycznych redakcyjnych; warto mieć „Gemy” — powtarzalne, zapisane prompt’y do redakcji i transformacji tekstów.

- Pozycjonowanie przez rytuały: przywiązywać markę do istniejących rytuałów konsumenckich (np. przygotowanie do bitwy — poranny rytuał; ucztowanie; sexing up; powrót do obozowiska; zabezpieczanie się) oraz do miejsca (dom, praca, trzecie miejsce). To pomaga znaleźć precyzyjną niszę i generować treści powiązane z rituałem+miejscom.

- Praktyka z promptami: unikać „czystego” zero-shot — im więcej kontekstu (persona, USP, przykłady, model copywriterski) w promptcie, tym lepsze, mniej „AI-owe” wyniki. Korzystać z meta-promptów i iteracyjnej edycji promptu podczas generowania.

### Przykłady

- DELTA prompt dla posta na Facebooka (trenerka personalna, młode mamy)
  Przykładowy DELTA prompt opisuje: Describe — post zachęcający młode mamy do darmowej konsultacji, struktura (hook, problem, rozwiązanie, CTA); Example — styl anglojęzycznych influencerek fitness (autentyczność, motywacja); Limitations — max 500 znaków, brak medycznego żargonu, unikać ogólników; Tone — empatyczny, motywujący, język bliski codzienności mam; Audience — szczegółowa persona (Ania, 32 lata, matka półtorarocznego synka). Z takiego promptu wygenerowano gotowy post (w transkrypcie jest pełny tekst zachęcający do konsultacji).

- PAS i reklamy Google Ads
  Meta-prompt tworzy prompt DELTA wykorzystujący model PAS (Problem, Agitate, Solution) dla trenerki personalnej. Wskazówki: nazwać problem językiem klientki, „rozdrapać ranę” emocjonalnie, zaproponować wiarygodne rozwiązanie i jasne CTA. Generowane reklamy można szybko testować w Google Ads metodą A/B.

- Persona „Ania” (przykład persony)
  Persona z transkryptu: Ania, 32 lata, grafik, matka półtorarocznego synka, mieszka w mieście; potrzeby: zwiększenie siły i sprawności, odzyskanie pewności siebie; momenty decyzyjne: zmęczenie po aktywnościach codziennych; kontekst: social media i fora dla mam; oczekiwane doświadczenie: osobiste wsparcie i treningi do zrobienia w domu.

- BAB — testimonial / case study „Wonder Woman”
  Testimonial zbudowany według BAB: Before — poczucie obcości w ciele po ciąży; After — odzyskanie siły i pewności, brak zadyszki, energia; Bridge — treningi w domu bez presji. Nagłówek „Od frustracji formą do siły Wonder Woman w sześć tygodni” (format od-do-w). Przykład pokazuje też, jak przekształcić testimonial w case study w trzeciej osobie dla trenera.

- FAB i opisy produktów / macierz treści (drewniane klocki)
  Tabula rasa + SPICE: zaczyna się od pytania „jakie sekcje powinien mieć opis produktu?”, AI proponuje nagłówek, lead, korzyści, storytelling, dowód społeczny, specyfikację. FAB stosuje się do drewnianych, ekologicznych klocków — cecha: drewno; przewaga: trwałość, brak farby; korzyść dla persony: bezpieczna zabawa, rozwój wyobraźni dziecka. Macierz treści łączy cele lejka i FAB — przykłady pomysłów: karuzela „5 nietypowych zastosowań klocków”, artykuł „Dlaczego certyfikat FSC ma znaczenie?”, poradnik PDF o strefie wyciszenia w pokoju dziecka, klimatyczne zdjęcia budowli z klocków, filmik zza kulis o rzemiośle.

- SCAMPER i kwiat lotosu (przykłady zastosowań)
  SCAMPER dla klocków: substitute — częściowo tkanina; combine — klocki z puzzlami; modify — większe klocki podłogowe; put to other use — element dekoracyjny; eliminate — brak farby. Dla trenera: substitute — grywalizacja treningu; combine — trening + gotowanie; modify — trening 15-minutowy; reverse — trener idzie do klienta. Kwiat lotosu: prompt do AI generuje 8 obszarów i pozwala iteracyjnie rozwijać wybraną gałąź (np. e-mail marketing).


## Performance Marketing z AI (Nieobowiązkowa)

### TL;DR

Notatki opisują, jak wykorzystać AI (w tym model Gemini w Google Ads) do szybkiego tworzenia i testowania kreacji wizualnych oraz tekstów reklamowych. Zawierają praktyczny proces generowania grafik z jednego zdjęcia produktowego, strukturę promptu, wskazówki dotyczące testowania (CTR, CPA, konwersje) oraz pomysły na personalizację kampanii opartą na danych (np. z GA4).

### Główne idee

- Rola warstwy wizualnej  
  Obraz/grafika przyciąga wzrok i znacząco wpływa na CTR (współczynnik klikalności) i konwersje — dobra kreacja często decyduje o skuteczności kampanii.

- Oszczędność czasu i kosztów dzięki AI  
  AI pozwala generować wysokiej jakości tła, sceny i warianty produktu z jednego zdjęcia, zmniejszając potrzebę sesji zdjęciowych i pracy grafika.

- Struktura promptu (polecenia dla AI)  
  Skuteczny prompt opisuje: produkt, miejsce (scena), styl/klimat oraz dodatkowe elementy. Im bardziej precyzyjny prompt, tym lepszy efekt.

- Proces w Google Ads i alternatywa  
  W Google Ads: Narzędzia → Biblioteka zasobów → Nowy → „Wygeneruj przez AI”. Jeśli opcja niedostępna — użyć Gemini lub innego narzędzia do generowania grafiki, a następnie dodać pliki do zasobów.

- Szybkie testowanie wariantów  
  Dzięki generowaniu wielu wersji w krótkim czasie można szybko testować, które obrazy i komunikaty działają najlepiej.

- Metryki decyzji reklamowych  
  Najważniejsze wskaźniki do oceny: CTR (przyciąganie uwagi), CPA (koszt pozyskania klienta) i konwersje (sprzedaż). Decyzje budżetowe podejmuje się na podstawie wyników sprzedażowych, nie tylko liczby kliknięć.

- Personalizacja w skali  
  AI umożliwia dopasowanie wizualizacji i tekstów do różnych segmentów odbiorców (buyer personas). Dane z Google Analytics 4 (demografia, zainteresowania, zachowania) warto wykorzystać do tworzenia wariantów.

- AI jako wsparcie, nie zastępstwo  
  Narzędzia generują materiały i pomysły; ostateczna selekcja, edycja i strategia pozostają w gestii człowieka.

### Przykłady

- Konteksty dla butelki wody  
  Opis: Z jednego zdjęcia produktowego AI może wygenerować różne konteksty, np. butelka na siłowni, w plecaku, podczas górskiej wycieczki, na pikniku czy w lodówce. Cel: testować, które scenerie lepiej przyciągają uwagę wybranych grup odbiorców.

- Promocja krzesła — krok po kroku  
  Opis:  
  1) Problem: tylko jedno zdjęcie krzesła na białym tle.  
  2) Generowanie grafiki: w Google Ads przejść do Narzędzia → Biblioteka zasobów → Nowy → „Wygeneruj przez AI”. Jeśli brak opcji — wygenerować w Gemini/innej usłudze i załadować do zasobów.  
  3) Struktura promptu użyta w przykładzie: „Nowoczesne krzesło ustawione w minimalistycznym salonie z dużymi oknami. W dziennym świetle. Zielone rośliny w tle.” AI wygeneruje kilka wariantów; można dopisywać kolejne prompty (np. zmiana tła na biuro, kolor ścian, dodanie elementów jak kot).  
  4) Testowanie i metryki: porównywać CTR, CPA i konwersje między wariantami. Przykład z transkryptu: wersja z kotem miała wyższy CTR, ale niższe konwersje — w praktyce warto alokować większy budżet na warianty, które realnie sprzedają (najniższe CPA i najwyższe konwersje).  
  5) Personalizacja: na podstawie danych (np. kupującymi są kobiety 25–35 lat z dużych miast zainteresowane zdrowym stylem życia) zastosowano prompt: „Nowoczesne krzesło w kąciku do relaksu w minimalistycznym mieszkaniu. Styl magazynowy, dzienne światło, atmosfera spokoju. Obok mata do jogi, filiżanka herbaty, zielone rośliny.” Taki obraz skierowany do tej grupy lepiej pokazuje produkt jako element życia, nie tylko przedmiot.  
  6) Generowanie tekstów: w polach nagłówków i opisów w kampaniach (np. Performance Max lub kampanii w sieci wyszukiwania) można użyć opcji „Wygeneruj” z Gemini, które tworzy propozycje dopasowane do produktu, grupy docelowej i celu — materiały można edytować i testować warianty.  

Uwaga: treść transkryptów jest spójna w przedstawionych przykładach i instrukcjach.
## Tworzenie treści wizualnych i audio z AI

### TL;DR

Notatki opisują praktyczne możliwości tworzenia treści wizualnych i audio przy użyciu narzędzi AI (głównie Eleven Labs i pokrewne): jak generować i moduluować głosy (TTS, klonowanie, Voice Changer), tworzyć długie projekty audio (Studio, Audio Native), automatyzować konwersję mowy na tekst i odwrotnie (STT, dubbing), komponować muzykę i efekty (Eleven Music, Lyria, SFX) oraz generować obrazy i wideo (prompty, VEO, image-to-video). Zawarto też praktyczny workflow (przykład reklamy restauracji) oraz wskazówki dotyczące bezpieczeństwa i etyki użycia głosów.

### Główne idee

- Bezpieczeństwo i etyka
  Firma stosuje politykę zero tolerancji wobec nadużyć: zakaz generacji treści służących dezinformacji, nienawiści, przemocy, oszustw oraz naruszania praw autorskich i wizerunku. Klonowanie głosu wymaga zgody właściciela, publiczne użycie wygenerowanego głosu powinno być oznaczone, a platforma używa narzędzi wykrywających syntetyczne głosy i mechanizmów moderacji.

- Text-to-Speech (TTS) i biblioteka głosów
  TTS zamienia tekst w naturalnie brzmiący głos z kontrolą intonacji, emocji i tempa; dostępna jest biblioteka gotowych głosów oraz kreatory (Voice Design) do projektowania własnego brzmienia. Funkcje obejmują klonowanie (instant i professional) z wymaganiami weryfikacyjnymi (voice captcha) i ograniczeniem użycia tylko przy zgodzie.

- Modele i ich dobór (V2, V3, Turbo, Flash)
  Różne modele są przeznaczone do różnych zastosowań: Multilingual V2 — stabilna, dobra do narracji; V3 — najwyższy realizm i kontrola emocji (więcej języków, mniejsza próbka treningowa); Turbo/Flash — priorytet szybkości (aplikacje interaktywne, rozmowy w czasie rzeczywistym). Wybieramy model zgodnie z celem: jakość i emocje vs. opóźnienie.

- Studio i Audio Native — produkcja długich i wielogłosowych projektów
  Eleven Labs Studio pozwala tworzyć wielogodzinne projekty, przypisywać różne głosy do segmentów, dodawać muzykę, efekty i eksportować gotowe produkcje (audiobooki, podcasty, lektury). Audio Native to proste wdrożenie odsłuchu artykułów na stronie przez script tag — generacja na żądanie, zwiększa dostępność i zaangażowanie.

- Speech-to-Text (STT) i integracja z Gemini
  System transkrybuje nagrania (różna jakość), rozpoznaje mówców i emocje, a w połączeniu z Gemini automatyzuje streszczenia, podział na tematy i tworzenie briefów czy postów. STT ułatwia przekształcanie rozmów, webinarów czy notatek głosowych w gotowe treści i workflowy.

- Conversational AI / Agents
  Głosowe agenty (dawniej Conversational AI) łączą rozumienie mowy z integracją systemów (CRM, kalendarze, telefonia) i mogą obsługiwać wielojęzycznie setki rozmów jednocześnie. System pozwala ustawić progi bezpieczeństwa, human-in-the-loop i logowanie rozmów.

- Generowanie muzyki i efektów dźwiękowych
  Eleven Music / Lyria umożliwiają generowanie podkładów i dżingli na podstawie promptów (tempo, instrumenty, nastrój) z komercyjną licencją. Sound Effects (text-to-sound) tworzy unikalne, royalty-free efekty do filmów i podcastów.

- Tworzenie grafiki i wideo z AI
  Modele dyfuzyjne i narzędzia (Imagen, VEO3, Midjourney, Freepik, Runway, Luma, Higgsfield, HeyGen) pozwalają generować obrazy, animacje i wideo. Kluczowe elementy promptu: podmiot, akcja, scena, ujęcie/kamera, styl, oświetlenie i (dla wideo) ruch kamery i dźwięk. Praktyczny przebieg to: storyboard → obrazy testowe → image-to-video / text-to-video → iteracje.

- Praktyczny workflow przy tworzeniu reklamy wideo (skrócony)
  Używamy Gemini do wygenerowania scenariusza i promptów, testujemy statyczne obrazy (tańsze) zanim wygenerujemy wideo (droższe), generujemy muzykę i narrację w oddzielnych modelach, składamy w edytorze (montaż). Iteracja i zapis promptów są kluczowe; koszty można ograniczyć planując storyboard i najpierw generując obrazy.

- Iteracja, dokumentacja i eksperymenty
  Dokumentacja modeli i narzędzia (Gemini) ułatwiają tworzenie dobrych promptów; praktyka polega na testowaniu wariantów, zapisywaniu promptów i poprawianiu wyników. Autor zachęca do eksperymentu — szybkie pilotaże i testy dają najlepsze rezultaty.

Uwaga: transkrypty sygnalizują, że nazwy i wersje narzędzi mogą ulegać zmianom (np. Conversational AI → Eleven Labs Agents); przed wdrożeniem sprawdź aktualną dokumentację.

### Przykłady

- Reklama nadmorskiej restauracji — case study
  Opis: Kompletny proces stworzenia 30‑sekundowego spotu: Gemini wygenerował scenariusz i prompty per scena; autor najpierw wygenerował statyczne obrazy, potem wideo w VEO; osobno wygenerowano muzykę (Lyria i Eleven Music) i narrację (Chirp, Eleven Labs). Finalne ujęcia złożono w programie do montażu (Final Cut Pro), uwzględniono wielokrotne iteracje promptów i kontrolę kosztów przez wcześniejsze testy obrazów i storyboard.

- Impact Program — przywracanie głosów
  Opis: Program przywraca głos osobom, które straciły zdolność mówienia, rekonstruując ich oryginalne brzmienie z wcześniejszych nagrań; pokazuje zastosowanie technologii do realnej pomocy i etycznego wykorzystania.

- Audio Native — przykłady biznesowe i metryki
  Opis: Wdrożenie odsłuchu artykułów przyniosło konkretne wyniki: portal informacyjny zwiększył średni czas na stronie o 38%, sklep online odnotował 17% wzrost współczynnika konwersji przy odsłuchu opisów, bloger przekształcił treści w podcast i pozyskał nowych słuchaczy.

- Dubbing — zastosowania i realne przykłady
  Opis: Dubbing AI pozwala przetłumaczyć i zlokalizować nagrania z zachowaniem stylu i intonacji oryginalnego głosu; używany do lokalizacji kampanii i materiałów edukacyjnych oraz przy większych projektach (przykłady: przemówienia na konferencjach, twórcy treści korzystający z dubbingu dla zasięgu międzynarodowego).

#Tydzień 3 (Automatyzacja pracy z asystentami i agentami AI)

## Wprowadzenie do Agentów AI (część 2.) (nieobowiązkowa)

### TL;DR

Notatki opisują praktyczny proces tworzenia agentów AI z użyciem Agent Development Kit (ADK) w środowisku Firebase Studio: konfiguracja środowiska, instalacja bibliotek, struktura plików agenta, konfiguracja źródeł zasobów (.env), dodawanie narzędzi (np. Google Search, BigQuery), uruchamianie (ADK RUN, ADK WEB) oraz budowa multiagentowego systemu (różne typy agentów: LLM, narzędziowe, paralelne, sekwencyjne) kończącego się generowaniem raportu biznesowego.

### Główne idee

- Środowisko pracy: Firebase Studio jako chmurowe IDE, pozwala tworzyć backend w Pythonie (Flask) bez instalacji lokalnej. Tworzy się workspace typu BACKEND z Python Flask i API Server, używając PIP jako package managera.

- Wirtualne środowisko i zależności: na początku tworzymy i aktywujemy virtualenv, a w pliku requirements.txt deklarujemy biblioteki niezbędne do działania agentów: Google ADK, python-dotenv (zarządzanie zmiennymi środowiskowymi) oraz google-genai (konfiguracja Gemini).

- Struktura agenta: każdy agent to folder z trzema plikami: agent.py (logika, narzędzia, definicja agenta), .env (konfiguracja źródeł zasobów i kluczy) oraz __init__.py (oznaczenie pakietu). agent.py definiuje obiekt AGENT z parametrami: name, description, model, instruction (rola i cel) i ewentualnie tools.

- Źródła zasobów i klucze: zasoby mogą pochodzić z Google AI Studio lub Google Cloud Platform (Vertex AI). Dla AI Studio generuje się API Key (zmienna Google API Key) i ustawia Google Gen AI Use Vertex AI=0. Dla GCP wskazuje się projekt i lokalizację (np. US Central 1) oraz ustawia odpowiednie zmienne.

- Model i instrukcja: wybór modelu (np. Gemini 2.5 Flash) oraz dobrze sformułowana instrukcja (instruction) są kluczowe — określają rolę agenta, kroki działania i ograniczenia. Instrukcja wpływa bezpośrednio na jakość wyników.

- Narzędzia (tools): agent samodzielny (LLM) ma ograniczony dostęp — brak internetu domyślnie. Aby dać dostęp do Internetu lub baz danych, dodajemy narzędzia, np. Google Search (do przeszukiwania sieci) oraz BigQuery Toolset (do zapytań SQL w BigQuery).

- Uruchamianie i testowanie: najpierw test CLI (ADK RUN <nazwa_folderu>) w celu wykrycia problemów/autoryzacji, potem interfejs graficzny lokalnie przez ADK WEB. Interfejs pokazuje czat, historię, logi i metryki sesji.

- Monitorowanie i debugowanie: UI ADK pozwala śledzić co agent wykonał „pod maską” — źródła, domeny, czasy wykonania, eventy i sesje. To ważne przy multiagentowych systemach ze względu na możliwe wąskie gardła.

- Budowa multiagentowego systemu: komponuje się agentów LLM-owych (np. BigQuery Agent, Insights Finder), narzędziowych i workflowowych. Typy workflowowe: Parallel Agent (uruchamia subagentów jednocześnie) oraz Sequential Agent (uruchamia subagentów po kolei). Root agent (zawsze o nazwie root agent) orkiestruje cały system.

- Przechowywanie i przekazywanie wyników między agentami: używa się output key — zmiennej sesyjnej, w której zapisuje się wynik działania agenta (np. BigQueryOutput, InsightOutput). Inny agent odwołuje się do tych kluczy, żeby skompilować końcowy rezultat.

- Zastosowanie biznesowe i produkcja: przykład — generowanie raportu marki na podstawie danych wewnętrznych (BigQuery) i zewnętrznych (Google Search). Przy wdrożeniu produkcyjnym rozważa się hostowanie (Agent Engine, Cloud Run) i integracje z różnymi protokołami/bazami.

### Przykłady

- Basic Agent (LLM-only)
  Krótki agent zdefiniowany w folderze basic_agent. Pliki: agent.py, .env, __init__.py. Parametry: name, description, model (np. Gemini 2.5 Flash), instruction. Uruchomiony przez ADK RUN i ADK WEB odpowiadał na pytania o agentach AI i ADK, ale bez narzędzia nie miał dostępu do internetu — nie mógł podać linków.

- Basic Agent + Google Search
  Rozszerzenie Basic Agent o narzędzie Google Search (dodane w parametrze tools). Po ponownym uruchomieniu agent potrafił wyszukać i cytować źródła internetowe, a odpowiedzi były bardziej rozbudowane i zawierały informację, z jakich domen korzystano.

- BigQuery Agent
  Agent łączący się z BigQuery (fikcyjnym datasetem e‑commerce w publicznym projekcie). Ma narzędzie BigQuery Toolset, instrukcję: tworzyć zapytania SQL na podstawie pytań użytkownika, wykonać je i zanalizować wyniki. Pokazywał proces: listowanie tabel, wybór istotnych tabel (products, order_items), sprawdzenie kolumn (product_id, sales_price), konstrukcja i wykonanie zapytania SQL oraz przedstawienie wyników w czytelnym opisie (np. top 5 produktów 2025 z ich wartością sprzedaży).

- Multiagentowy Asystent Danych (final agent / root agent)
  Kompleksowy system składający się z:
  - BigQuery Agent (wewnętrzne dane),
  - Insights Finder (agent wyszukujący insighty w Google Search — dane zewnętrzne),
  - Data Harvester (Parallel Agent uruchamia równolegle BigQuery Agent i Insights Finder),
  - Report Builder (agreguje i strukturyzuje dane wewnętrzne i zewnętrzne w raport),
  - Report Generator (Sequential Agent, uruchamia najpierw Data Harvester, a gdy zakończy, uruchamia Report Builder),
  - Root agent (nazywany root agent / asystent danych) — orkiestrator, wywołuje Report Generator jako subagenta.
  System używa output key (np. BigQueryOutput, InsightOutput) do przekazywania wyników między agentami. Po uruchomieniu agent wygenerował kompleksowy raport marki Carhartt za 2025: całkowita sprzedaż, liczba sprzedanych produktów, całkowity zysk, średni zysk, analiza trendów, dane zewnętrzne, wnioski i rekomendacje. UI pozwalało śledzić kolejność i szczegóły wykonania każdego kroku.
## Wprowadzenie do Agentów AI (część 1.)

### TL;DR

Notatki wyjaśniają, czym są agenty AI, jak różnią się od tradycyjnej automatyzacji i asystentów, oraz przedstawiają praktyczne wzorce budowy i zagrożenia. Opisano pętlę agentową (planowanie → działanie → obserwacja → powtórz), rolę dużych modeli językowych (LLM), zestaw narzędzi i architektur (ADK, A2A, MCP) oraz przykładowe wdrożenia (Jules, Deep Research, Mariner, Astra). Zawarto konkretne wskazówki bezpieczeństwa i praktyczne uwagi dotyczące tworzenia asystentów i agentów.

### Główne idee

- Definicja i różnica konceptualna  
  Agenty AI to autonomiczne systemy zorientowane na cel: otrzymujesz cel, a agent sam dzieli go na zadania i realizuje. Automatyzacja to „autopilot” wykonujący sztywną listę kroków; agent to „kapitan”, który planuje i adaptuje się do zmiany warunków.

- Pętla agentowa (system operacyjny agenta)  
  Podstawowy cykl działania agenta składa się z planowania i refleksji, działania (wywoływanie narzędzi), obserwacji wyników oraz powtórzenia cyklu aż do osiągnięcia celu. To dzięki tej pętli agent potrafi rozbijać złożone problemy na mniejsze, wykonalne kroki.

- Rola LLM (dużych modeli językowych)  
  LLM dostarczyły agentom zdolności rozumienia języka, planowania i rozumowania, dzięki czemu proste boty stały się elastycznymi systemami. LLM jest też podstawą asystentów i wielu komponentów decyzyjnych agentów.

- Asystent vs agent  
  Asystent to reaktywny komponent: LLM + przypisana rola + dostęp do bazy wiedzy + narzędzia; wykonuje polecenia zgodnie z instrukcjami. Agent z kolei dostaje cel, deleguje zadania (np. do asystentów) i samodzielnie koryguje działania.

- Praktyczne zasady pracy z asystentami  
  Formułuj precyzyjne instrukcje — jakość polecenia bezpośrednio wpływa na wynik. Utrzymuj aktualność bazy wiedzy i stosuj techniki „groundingu” (oparcie odpowiedzi na źródłach) by ograniczyć halucynacje.

- Główne ryzyka i wymagania bezpieczeństwa  
  Ryzyka to nadmierna agencja (działania niezgodne z wartościami), przejęcie kontroli przez atak typu prompt injection, odpowiedzialność prawna oraz ataki typu denial of wallet (kosztowne, nieskończone pętle). Rozwiązania to twarde ograniczenia, monitorowanie kosztów i mechanizmy human-in-the-loop (zatwierdzanie krytycznych decyzji).

- Architektury i narzędzia do budowy agentów  
  ADK (Agent Development Kit) dostarcza gotowe komponenty (pamięć, planowanie itp.). Architektura A2A definiuje komunikację agent ↔ agent, a MCP (Model Context Protocol) stanowi standard wymiany kontekstu i integracji z zewnętrznymi narzędziami i bazami danych.

- Systemy wieloagentowe i koordynacja zadań  
  Skalę autonomii zwiększa podział ról: osobny agent-researcher, agent-piszący, agent-krytyk. Koordynacja odbywa się przez dedykowane narzędzia i protokoły, tworząc cyfrowe zespoły rozwiązujące złożone problemy.

- Platformy uruchomieniowe i środowisko pracy  
  Agenty uruchamia się i monitoruje w zintegrowanych środowiskach (przykład: Agentspace / Firebase Studio), które zapewniają infrastrukturę, zarządzanie, monitoring i bezpieczeństwo.

- Praktyczne podejście do wdrożenia  
  Najpierw zdefiniuj cel końcowy procesu, potem określ jakie narzędzia, bazy wiedzy i role agentów są potrzebne. Stosuj limity kosztowe, testuj scenariusze ataków (np. prompt injection) i projektuj ścieżki eskalacji do człowieka.

### Przykłady

- Jules  
  Autonomiczny agent-inżynier do wsparcia programistów. Po otrzymaniu celu (np. dodać logowanie przez Google albo zbudować logikę aplikacji) Jules planuje, generuje kod, uruchamia testy, naprawia błędy i korzysta z wewnętrznego „krytyka”, który ocenia jakość kodu przed przekazaniem do człowieka.

- Deep Research Agent  
  Agent specjalizujący się w badaniach: rozbija złożony problem na mniejsze pytania, przeszukuje setki źródeł, syntezuje informacje, wykrywa wzorce i generuje spójny raport naukowy z bibliografią. Przeznaczony do analiz strategicznych i decyzji biznesowych.

- Mariner  
  Agent działający w przeglądarce, automatyzujący złożone zadania online. Działa w trybie zobacz–zaplanuj–działaj, widzi strony jak człowiek i potrafi nagrać proces wykonywania zadania (funkcja „naucz i powtórz”), aby potem samodzielnie odtwarzać te czynności (np. wyszukiwanie ofert pracy, zbieranie cen konkurencji).

- Astra  
  Wizja uniwersalnego partnera AI łączącego wiele funkcji w czasie rzeczywistym. Kluczowe cechy: świadomość kontekstu (równoczesne rozumienie obrazu i kodu), proaktywna pamięć (podpowiada na podstawie wcześniejszych obserwacji) oraz interakcja bez opóźnień, co daje efekt naturalnego partnerowania użytkownikowi.

- Zwiększenie ruchu na blogu (przykład zadania agenta)  
  Agent dostaje cel: zwiększyć ruch o 20% kwartalnie. Przykładowy przebieg: planuje analizę obecnej sytuacji → wywołuje asystenta do pobrania danych z Google Analytics → analizuje wyniki → identyfikuje, że najpopularniejsze są tematy o trendach w AI → wyszukuje nowe tematy i newsy → tworzy treść i publikuje, powtarzając cykl aż do osiągnięcia celu.
## Agentspace_ Jak bezpiecznie połączyć nasze dane z AI bez pisania kodu (Nieobowiązkowa)

### TL;DR

Notatki pokazują, czym jest agentowe AI i jak bez kodowania podłączyć prywatne dane do aplikacji Agentspace w Google Cloud. Zawierają kroki konfiguracji projektu i aplikacji, tworzenia konektorów do źródeł danych (Google Drive, Cloud Storage, OneDrive, poczta itp.), dodawania ich do aplikacji oraz przykładowe użycie na przykładzie małej nadmorskiej restauracji: semantyczne przeszukiwanie danych, analiza opinii klientów i pomysły marketingowe. Zwrócono uwagę na koszty i podstawowe zasady bezpieczeństwa danych.

### Główne idee

1. Różnica między LLM a agentowym AI  
Agentowe AI łączy model językowy z naszymi prywatnymi źródłami danych, dzięki czemu może odpowiadać na pytania bazując na firmowych dokumentach, a nie tylko na wiedzy z otwartego Internetu. To pozwala wydobyć wartość ukrytą w wewnętrznych plikach i raportach.

2. Cel i użyteczność Agentspace (no-code)  
Agentspace to aplikacja typu no-code umożliwiająca szybkie uruchomienie agenta AI i podłączenie danych bez programowania. Umożliwia semantyczne przeszukiwanie plików, generowanie treści i łączenie wewnętrznych danych z informacjami z Internetu.

3. Podstawowe kroki konfiguracji w Google Cloud  
Proces obejmuje utworzenie projektu w Google Cloud, wyszukanie i uruchomienie Agentspace, aktywację subskrypcji (jest darmowy trial 30 dni) oraz stworzenie nowej aplikacji i połączenie jej z tożsamością Google (Use Google Identity). Po uruchomieniu otrzymuje się link do aplikacji.

4. Tworzenie konektorów i data stores  
Należy utworzyć konektory (data stores) do źródeł danych: Google Drive (można wskazać wszystkie foldery lub wybrane), Cloud Storage, OneDrive, Gmail/Outlook, Jira itp. Każdy konektor trzeba potem dodać (CONNECT) do konkretnej aplikacji Agentspace, aby agent mógł je przeszukiwać.

5. Przeszukiwanie semantyczne i proces odpowiadania  
Agentspace analizuje intencję zapytania, uruchamia proces „deep research”, przeszukuje podłączone dane i zwraca syntetyczne odpowiedzi z odwołaniami do konkretnych plików. Można wyłączyć Internet, by przeszukiwać tylko dane wewnętrzne, albo włączyć go, by połączyć własne dane z zewnętrznym researchiem.

6. Praktyczne zastosowania i automatyzacja  
Agent może: analizować sprzedaż i opinie klientów, wskazywać najlepsze produkty, sugerować działania marketingowe, pomagać w ideacji (np. generować obrazy/filmiki testowe) i wspierać automatyzację procesów biznesowych. Technologia jest dostępna i nadaje się dla małych firm, które chcą zwiększyć produktywność i kreatywność.

7. Koszty i alternatywy techniczne  
Agentspace działa w modelu subskrypcyjnym (najtańsza licencja ~25 USD za użytkownika), z opcją 30-dniowego trialu. Alternatywą jest zbudowanie własnej aplikacji z użyciem Agent Development Kit (ADK) i API modeli, co wymaga umiejętności programistycznych i rozliczania za zapytania (tokeny).

8. Bezpieczeństwo danych i ograniczenia  
Nie należy wklejać wrażliwych danych do darmowych publicznych serwisów AI. W przypadku korzystania z Agentspace na Google Cloud dane klientów biznesowych są zgodnie z regulaminem zaszyfrowane i nie są używane do trenowania modeli. Przy budowaniu własnych rozwiązań przez API trzeba zadbać o właściwe zabezpieczenia i szyfrowanie.

### Przykłady

- Nadmorska restauracja — analiza sprzedaży i opinii  
  Opis przykładu: Do Agentspace podłączono dane przykładowej nadmorskiej restauracji (pliki TXT/CSV) przechowywane na Google Drive i Cloud Storage: sprzedaż z POS, opinie klientów, kampanie marketingowe, dane o dostawcach i produktach. Agent przeanalizował dane i wskazał, że najczęściej sprzedawaną rybą jest dorsz — potwierdzono to danymi ilościowymi i pozytywnymi opiniami klientów. Agent zlokalizował źródła informacji (pliki customer feedback) i wypunktował główne zalety wymieniane przez klientów (świeżość, jakość, smak).

  Kolejne użycie: Po włączeniu przeszukiwania Internetu agent przeprowadził „deep research” łącząc wewnętrzne dane z zewnętrznymi przykładami i zaproponował niskokosztowe działania promocyjne dla słabiej sprzedającego się pstrąga: intensyfikację działań w social media, profesjonalne zdjęcia/wideo, serie postów opartych na opowieści o produkcie, promocje w menu (np. tydzień Pstrąga), darmowe próbki i wykorzystanie lokalnej społeczności. Agent może też generować testowe obrazy/wideo do ideacji przed zleceniem profesjonalnej produkcji.

  Praktyczny wniosek: Dzięki semantycznemu przeszukiwaniu i połączeniu własnych danych z Internetem restauracja uzyskała konkretne insighty (najlepiej sprzedające się dania, opinie, dostawcy) oraz gotowe pomysły marketingowe do szybkiego wdrożenia.
## Automatyzacja jako umiejętność jutra

### TL;DR

Zestaw notatek opisuje praktyczne scenariusze automatyzacji w Make.com: 1) automatyczne wysyłanie potwierdzeń z Google Forms, 2) hurtowe tworzenie spersonalizowanych maili z Google Sheets, 3) integracja z modelem językowym (Google Gemini) do codziennego podsumowania kalendarza. Zawiera kluczowe kroki: wybór triggera, mapowanie zmiennych, testy modułów, bezpieczeństwo (drafty, klucz API) oraz konwersję Markdown→HTML i harmonogramowanie zadań.

### Główne idee

- Make.com jako „cyfrowe klocki”: platforma do wizualnego łączenia aplikacji (Gmail, Google Sheets, Google Calendar, LLM) bez kodowania; scenariusze to sekwencje trigger→akcja.
- Trigger i akcja: trigger to zdarzenie uruchamiające (np. nowa odpowiedź w Google Forms lub harmonogram), akcja to zadanie wykonane po triggerze (np. wysłanie maila, pobranie wierszy).
- Mapowanie danych (variables): zamiast wpisywać statyczne wartości, w polach (odbiorca, temat, treść) wstawia się zmienne pobrane z poprzednich modułów, co umożliwia personalizację i iterację po rekordach.
- Iteracja po rekordach: Make automatycznie przechodzi przez wiersze arkusza (pętla), wykonując działanie osobno dla każdego rekordu (np. tworząc osobny mail dla każdego wiersza).
- Testowanie i bezpieczeństwo: testuj pojedyncze moduły (Run this module only / Run once). Przy masowych mailach korzystaj najpierw z CREATE A DRAFT zamiast bezpośredniego SEND, by uniknąć pomyłek.
- Formatowanie treści: Gmail akceptuje HTML; jeśli treść jest tworzoną liniowo, trzeba wstawić znaczniki HTML (enter → <br> lub paragrafy). Można też konwertować markdown na HTML w Make, by otrzymać czytelny mail.
- Integracja z LLM: moduł modelu językowego (np. Google Gemini, OpenAI) można użyć do parsowania i formatowania danych (prompt + przekazanie zaggregowanych eventów) — wybór modelu i parametrów zależy od zadania (np. Flash‑Lite dla szybkiego przetwarzania tekstu).
- Przetwarzanie danych przed LLM: użycie modułu TEXT AGGREGATOR (scalanie/pogodzenie pól wydarzeń) poprawia czytelność wejścia dla modelu językowego.
- Harmonogramowanie: scenariusze można uruchamiać według planu (Everyday + godzina). Make działa w interwałach — minimalny polling to 15 minut, co wpływa na natychmiastowość reakcji.
- Bezpieczeństwo kluczy API: klucze do modeli/trzecich usług traktować jak sekret (podobnie jak numer karty) — nie ujawniać publicznie; można testować na darmowych kluczach.
- Rozszerzalność: Make pozwala dodawać warunki logiczne (routery), webhooki i zapisywać dane do baz, więc proste workflowy można rozwijać w bardziej złożone systemy.

### Przykłady

- Automatyczna obsługa formularzy kontaktowych  
  Opis przykładu: Flow zaczyna się od triggera Watch Responses (Google Forms). Make pobiera dane nowej odpowiedzi, następnie moduł Gmail wysyła spersonalizowanego maila (odbiorca i elementy treści mapowane z pól formularza). Testowanie: wypełnienie formularza powoduje wykonanie scenariusza; podgląd modułów pozwala sprawdzić, które wartości zostały użyte. Uwaga dotycząca interwału: Make sprawdza formularze co 15 minut, więc wysyłka nie jest natychmiastowa.

- Automatyczne wysyłanie zbiorczych maili (z Google Sheets)  
  Opis przykładu: Pierwszy moduł to Google Sheets → Search Rows, który pobiera wszystkie wiersze z określonego arkusza i zakładki. Make automatycznie iteruje po rekordach. Kolejny moduł Gmail tworzy dla każdego rekordu draft maila (CREATE A DRAFT) z mapowaniem kolumn (np. imię, zadanie, deadline) do treści. Ważne praktyczne wskazówki: użycie draftów dla bezpieczeństwa, konieczność dodania znaczników HTML w treści, żeby zachować formatowanie (linie, pogrubienia, linki). Po poprawieniu szablonu można ponownie uruchomić scenariusz i otrzymać poprawnie sformatowane drafty.

- Dodaj AI do swoich automatyzacji (podsumowanie kalendarza przez LLM)  
  Opis przykładu: Flow uruchamiany harmonicznie (scheduler) pobiera wydarzenia z Google Calendar (SEARCH EVENTS) z filtrem na następny dzień — filtr dat tworzony przy pomocy wygenerowanej formuły (autor skorzystał z modelu językowego, by przygotować poprawne wyrażenie daty). Pobranie surowych eventów przechodzi przez TEXT AGGREGATOR (wybór pól: organizator, nazwa, miejsce, opis, start, koniec) by uzyskać czytelny tekst wejściowy. Ten tekst przekazywany jest do modułu Gemini (Create a Completion) wraz z promptem (ROLE USER: prośba o podsumowanie punktowe). Wybrano model Flash‑Lite jako wystarczający do zadania. Otrzymany wynik (w markdown) konwertowany jest modułem Markdown to HTML i użyty jako treść maila wysyłanego przez Gmail do siebie. Scenariusz ustawiony jest na harmonogram (np. codziennie o wybranej godzinie). Dodatkowe uwagi: nie podawać klucza API publicznie; konwersja markdown→HTML ułatwia estetyczny e‑mail; mechanizm można skalować do zespołów i wielu kalendarzy.

Uwaga: treść transkryptów spójna — brak sprzeczności wymagających specjalnego zaznaczenia.
## Praca z asystentami AI

### TL;DR

Notatki pokazują praktyczne zastosowania asystentów AI (tzw. Gemów) w obsłudze klienta, sprzedaży, marketingu, zarządzaniu i pracy osobistej. Kluczowe zasady: inżynieria kontekstu (dostarczanie precyzyjnych, aktualnych danych), projektowanie AI-workflowów (podział procesu na etapy obsługiwane przez dedykowane asystenty), świadomy wybór modeli (szybkie vs głębokie) oraz integracje z narzędziami (CRM, ClickUp, notatki ze spotkań). AI przyspiesza i ustandaryzuje pracę, ale nie zastąpi ludzkiej inteligencji — potrzeba dobrze zaprojektowanych promptów i nadzoru.

### Główne idee

- Inżynieria kontekstu: jakość odpowiedzi AI zależy przede wszystkim od dostarczonego kontekstu (pliki, notatki, karta projektu). Zamiast polegać na uniwersalnych promptach, należy wgrać dokumenty firmowe, pitch decki, notatki ze spotkań i szablony procesu, aby AI dawało spersonalizowane, trafne rekomendacje.

- AI-workflowy i modularność: rozbijać powtarzalne procesy (np. sprzedaż, marketing, obsługa klienta) na etapy i przypisywać każdemu etapowi dedykowanego Gema. Dzięki temu łatwiej mierzyć, poprawiać i współdzielić standardy między członkami zespołu.

- Koszty i okna kontekstowe: wysyłanie dużej ilości danych do modelu jest kosztowne i zwiększa ryzyko halucynacji; warto filtrować i selekcjonować informacje oraz wykorzystać mechanizm „find relevant summary then fetch full transcript” dla konkretów ze spotkań.

- Wybór modelu wg zadania: stosować szybkie modele (np. Flash) do błyskawicznych porad i tryby „chain-of-thought”/DeepThink (np. Gemini Pro) do złożonych analiz i długich kontekstów. Większa moc obliczeniowa = dłuższe przetwarzanie, lepsza jakość, wyższy koszt.

- AI jako narzędzie pomocnicze, nie zastępca: AI wykonuje mechaniczne operacje i wykrywa wzorce, ale wymaga ludzkiego nadzoru, interpretacji i etycznego osądu. Pytania i instrukcje powinny zostawiać przestrzeń (otwarte zakończenia) i unikać prowadzenia AI do automatycznej krytyki lub pochwały bez kontekstu.

- Standaryzacja komunikacji i procedur: dla obsługi kryzysów stosować dwutorową komunikację — natychmiastowe, empatyczne potwierdzenie priorytetu na zewnątrz oraz wewnętrzny, agresywny plan naprawczy z jasno przypisanymi rolami i terminami.

- Osobiste wykorzystanie AI (journaling): regularne, strukturalne dzienniki z AI umożliwiają samoświadomość, identyfikację wzorców, testowanie różnych stylów feedbacku (np. „tough love”) oraz generowanie konkretnych akcji na dziś/tydzień/miesiąc.

### Przykłady

- Analiza performance’u Marty  
  Opis: Asystent przeszukał podsumowania spotkań Marty ze stycznia 2025 i ocenił jej efektywność w kontaktach z klientami. Wynik: wysoki poziom efektywności, wskazane kluczowe aspekty (przygotowanie, organizacja, zaangażowanie, budowanie relacji, komunikacja). Mechanika: najpierw filtr po firmie/typie spotkań/dacie, potem pobranie pełnego transcriptu tylko dla relewantnych spotkań.

- Kryzysowa odpowiedź dla „Anny Kowalskiej” (fikcyjny mail od klienta)  
  Opis: Przykład użycia dwóch asystentów CX — jednego do napisania odpowiedzi klientowi, drugiego do analizy profilu psychologicznego (DISC) i adaptacji tonu. Zalecany schemat odpowiedzi zewnętrznej: podziękowanie i przeprosiny, deklaracja priorytetu, konkretne kroki (plan naprawczy w 48 godzin), dedykowany zespół, codzienne stand-upy, propozycja rozmowy. Wewnątrz: przypisanie osób, celów spotkania, agresywny realistyczny harmonogram, analiza przyczyn i wdrożenie zabezpieczeń. Uwaga praktyczna: AI może nadmiernie „trzymać się instrukcji” — wymaga ludzkiego przeglądu tonu i treści.

- Analiza rozmowy sprzedażowej z „CEO Google” (fikcyjny case)  
  Opis: Asystent sprzedażowy z wgranymi frameworkami (SPIN, GAP, Challenger, Sandler) analizuje call i wskazuje braki: brak budżetu, nieokreślony proces decyzyjny, brak metryk sukcesu, brak narzędzi. Kluczowe insighty: klient preferuje mały, testowy projekt (minimalizacja ryzyka) => zmiana strategii sprzedaży na mały pilot. Rekomendacje: gotowe pytania follow-up, scoring leadów, integracja analiz do CRM.

- Marketing — karta projektu i harmonogram treści  
  Opis: Proces tworzenia karty projektu (cele biznesowe, propozycja wartości, grupa docelowa, KPI, zasoby, ryzyka) przez asystenta, uzupełniany surowym kontekstem (tekst strony, pitch deck). Na tej podstawie AI generuje miesięczny harmonogram treści, tabelę micro-content, rekomendacje kanałów, CTA i propozycje hooków. Technika: zamiast „od razu napisz post”, prosić AI o zadanie wielu pytań pogłębiających, iterować i dopracowywać hooki/zakończenia.

- Zarządzanie — forecasting i delegowanie (przykład z Ewą)  
  Opis: W kryzysie finansowym asystent doradca biznesowy wskazuje priorytety (przychody, koszty, cashflow), przypisuje odpowiedzialności (Ewa jako Head of Operations), formułuje definition of done. Drugi asystent tworzy zadanie do ClickUp z jasnym tytułem, kontekstem, deadline’em i instrukcjami; dołączana jest wizualizacja procesu (Mermaid). Uwaga: notacja Mermaid może mieć problem z polskimi znakami — trzeba uwzględnić składnię.

- AI journaling — poranna refleksja i „Mamba Mentality” prompt  
  Opis: Nagranie głosowe jako input do asystenta, który zadaje pogłębiające pytania, stosuje wybrane style feedbacku (np. twardy ton inspirowany „Mamba Mentality” z elementami klasycznej mądrości), generuje finalną refleksję, 2–3 drążące pytania i konkretne akcje na dziś. Zastosowanie: codzienna/ cotygodniowa/ comiesięczna analiza wzorców zachowań i tworzenie planu Start/Stop/Continue.

Uwaga: opisane procedury i konfiguracje opierają się wyłącznie na treści transkryptów — wymagają praktycznej adaptacji i testów w konkretnych środowiskach firmy.
## Praktyczna budowa Agentów AI w n8n

### TL;DR

Notatki opisują praktyczne użycie platformy n8n do automatyzacji procesów biznesowych — od budowy workflow łączącego Google Drive i Google Sheets (przykład przetwarzania faktur) po tworzenie agenta AI obsługującego skrzynkę e‑mail. Zawierają przegląd interfejsu, typów węzłów (nodes), sposób konfiguracji poświadczeń (credentials) — w tym krok po kroku konfigurację OAuth w Google Cloud — oraz omówienie kluczowych technik: pobieranie plików, ekstrakcja tekstu, przetwarzanie danych za pomocą kodu JS i wykorzystanie modelu językowego z pamięcią i narzędziami.

### Główne idee

- Czym jest n8n: to elastyczna platforma do automatyzacji (workflow = sekwencja kroków wykonujących zadania automatycznie). Można używać chmury n8n Cloud lub zainstalować lokalnie; projekt jest open source.
- Interfejs i budowa workflow: centralne „płótno” (canvas) służy do układania węzłów (nodes) połączonych strzałkami; każdy węzeł to moduł wykonujący konkretną funkcję. Można uruchamiać pojedyncze kroki, aktywować/dezaktywować węzły i edytować ustawienia.
- Typy węzłów: trigger nodes (uruchamiają workflow na zdarzenie), action nodes (wykonują operacje w zewnętrznych aplikacjach), core nodes (logika, harmonogram, uniwersalne wywołania API) oraz cluster nodes (grupy współpracujących węzłów, używane m.in. dla agentów AI).
- Poświadczenia (credentials): wymagane, by n8n miało autoryzowany dostęp do zewnętrznych usług (np. Google Drive, Gmail). Poświadczenia dodaje się w zakładce Credentials — mogą to być API Key, OAuth itp.
- Integracje: n8n ma gotowe integracje (>1000), a gdy brak dedykowanego węzła, można użyć HTTP Request. Przykłady integracji: Gmail, Google Drive, Google Sheets, OpenAI/Gemini, CRM, bazy danych.
- Przetwarzanie dokumentów: workflow może pobierać pliki z Dysku Google, konwertować PDF na tekst i ekstraktować dane. Do wyciągania pól używa się kodu JS z wyrażeniami regularnymi; kod można wygenerować automatycznie (w przykładzie użyto Gemini).
- Logika filtrowania i agregacji: po wydobyciu danych stosuje się filtry (np. zakres dat), rozdzielenie na typy (sprzedaż/zakup), zapisywanie do odpowiednich arkuszy Google Sheets, sumowanie i obliczenia (można użyć węzła CODE do prostych obliczeń, np. różnicy VAT).
- Agent AI w n8n: tworzy się go jako cluster node „AI Agent” z promptem definiującym zachowanie; podpinany jest model językowy (np. Gemini Chat) oraz pamięć (Simple Memory) i narzędzia (np. Google Sheets, Gmail send). Agent klasyfikuje wiadomości (zapytanie, zamówienie, spam) i podejmuje działania adekwatne do klasy.
- Bezpieczeństwo i testowanie: zalecane eksperymentowanie na środowisku testowym; w przypadku OAuth Google konieczne może być dodanie adresu e‑mail do grupy testowej; dane klienta (Client ID/Secret) traktować jako poufne.

### Przykłady

- Automatyzacja faktur — opis działania
  Pełny workflow pobiera faktury (np. 200 dokumentów) z określonego folderu Google Drive, pobiera pliki do pamięci, konwertuje PDF do tekstu i dla każdego pliku uruchamia kod JS z wyrażeniami regularnymi, który zwraca obiekt zawierający pola: INVOICE NUMBER (numer faktury), DATE (data), SELLER (sprzedawca), BUYER (nabywca), INVOICE TYPE (rodzaj faktury: zakupowa/sprzedażowa), TOTAL NETTO, TOTAL BRUTTO, TOTAL VAT. Następnie:
  - Trigger ręczny przyjmuje parametry start date i end date; workflow przetwarza tylko faktury z tego zakresu.
  - Tworzony jest arkusz Google Sheets z trzema zakładkami: Sprzedaż, Zakupy, Podsumowanie. Nagłówki dodawane są przez węzeł EDIT FILES i APPEND ROW; uwaga na specyfikę APPEND ROW — na pustym arkuszu n8n tworzy kolumny i dołącza pierwszy wiersz danych, co daje duplikat nagłówków; w takim przypadku usuwa się sztucznie wygenerowany pierwszy wiersz za pomocą DELETE ROWS OR COLUMNS FROM SHEET.
  - Faktury są filtrowane po dacie; rozdzielane na sprzedażowe i zakupowe; dane zapisywane są odpowiednio do zakładek przez APPEND ROW. Dla sprzedaży i zakupów wyliczane są sumy za pomocą węzła SUMMARIZE, a następnie sumy łączone MERGE i wprowadzane do zakładki Podsumowanie.
  - Różnicę między VAT sprzedażowym i zakupowym oblicza prosty fragment kodu (węzeł CODE), a wynik wpisywany do Podsumowania. Workflow można ponownie uruchamiać z innym zakresem dat.

- Agent AI obsługujący skrzynkę e‑mail — opis działania
  Workflow nasłuchuje skrzynki Gmail co minutę (trigger Every Minute) i przekazuje nowe wiadomości do węzła AI Agent (cluster node). Konfiguracja agenta:
  - Prompt definiuje dwustopniowy proces: (1) klasyfikacja wiadomości (zapytanie, zamówienie, spam), (2) działanie zależne od klasy.
  - Podłączony model językowy: Google Gemini Chat (wybrana wersja odporna na analizę i planowanie).
  - Pamięć Simple Memory z kluczem „wątek mailowy”, aby agent rozróżniał konteksty konwersacji.
  - Narzędzia (tools): Google Sheets z listą produktów i pracowników oraz węzeł Gmail send do wysyłania e‑maili.
  - Zachowanie agenta: dla zapytań — rozpoznaje kategorię produktu, znajduje przypisanego pracownika i wysyła do niego e‑mail z podsumowaniem; dla zamówień — sprawdza dostępność produktu i odpowiada klientowi (przeprosiny jeśli brak lub informacja o cenie i czasie dostawy jeśli dostępny); spam kończy workflow. Agent podejmuje decyzję, kto otrzyma wiadomość, jaki będzie temat i treść.

Uwaga: treść w transkryptach spójna; wszystkie opisane kroki i węzły pochodzą wyłącznie z dostarczonego materiału.

#Tydzień 4 (Analiza danych i podejmowanie decyzji z wykorzystaniem AI)

## Analityka w GA4 z wykorzystaniem AI (Nieobowiązkowa)

### TL;DR

Notatki opisują, jak wykorzystać model AI (Gemini) do praktycznej analizy danych z Google Analytics 4 (GA4). Zawierają uniwersalny sposób pracy: przygotowanie promptu (kontekst + opis danych + konkretne zadania), przekazanie danych (zrzut ekranu lub plik CSV), prośbę o konkretny format odpowiedzi i otrzymanie analizy wraz z rekomendacjami i listą zadań do wdrożenia. Pokazane przypadki użycia obejmują analizę treści (blog), źródeł ruchu oraz danych e-commerce.

### Główne idee

- AI jako przewodnik po GA4: model może krok po kroku wskazać, gdzie w interfejsie znaleźć konkretne raporty, jak ustawić filtry i jakie metryki sprawdzić. To pozwala osobom niebiegłym w GA4 szybko odnaleźć potrzebne dane i zrozumieć ich znaczenie.

- Dwa sposoby przekazywania danych: można wkleić CSV z eksportu lub wgrać zrzut ekranu (jeżeli raport mieści się na ekranie). Oba podejścia pozwalają modelowi wykonać analizę bez konieczności ręcznego tworzenia kolumn w arkuszach.

- Konstrukcja promptu: zawsze podawać kontekst (rola modelu), krótki opis przesyłanych danych oraz precyzyjne zadania / oczekiwane formaty odpowiedzi. Im konkretniej sformułowany prompt (wymienione metryki, priorytety, format wyjścia), tym bardziej praktyczna i użyteczna odpowiedź AI.

- Prywatność danych: przed przekazaniem firmowych danych warto sprawdzić, czy używany model będzie ich używał do dalszego uczenia. W prezentowanym przykładzie Gemini Pro w Google Workspace nie uczy się na przekazanych danych i traktuje je jako prywatne.

- Z analizy do działań: oprócz interpretacji AI może wygenerować rekomendacje i listę zadań („to do”), posortowaną według priorytetu, co ułatwia wdrożenie zmian i późniejsze sprawdzanie efektów (np. w Asanie/Trello).

- Przykładowe zastosowania analityczne: dla treści — identyfikacja luk w strategii i reguł tworzenia tytułów; dla źródeł ruchu — identyfikacja najlepiej i najsłabiej działających kanałów z propozycjami optymalizacji; dla e-commerce — wyliczanie współczynników (views→add-to-cart→purchases), analiza korelacji wyświetleń vs sprzedaż oraz rekomendacje produktowe dla kampanii.

### Przykłady

- Analiza luk w treściach i generowanie tytułów
  Wysyłany jest raport GA4 z tytułami artykułów i wskaźnikami skuteczności (zrzut ekranu lub CSV). Prompt prosi AI o identyfikację luk w strategii treści i wygenerowanie 20 nowych tytułów: 10 nastawionych na zwiększenie ruchu i 10 na zwiększenie zaangażowania, na podstawie własnych danych. Otrzymana odpowiedź zawiera analizę trendów w istniejących treściach, listę luk oraz gotowe propozycje tytułów.

- Korelacja zaangażowania ze współczynnikiem konwersji (strony docelowe)
  Przesyłany jest raport „strony docelowe” z metrykami: średni czas zaangażowania i współczynnik kluczowych zdarzeń (konwersji). Prompt prosi o ocenę istnienia korelacji, opis tendencji i rekomendacje, które strony warto optymalizować. Wynik: AI stwierdza, czy istnieje obserwowalna zależność (w omawianym przykładzie brak systematycznej korelacji), wskazuje strony do optymalizacji i proponuje konkretne działania.

- Zasady tworzenia tytułów artykułów
  Na podstawie listy tytułów i liczby wyświetleń AI identyfikuje wspólne cechy najlepiej działających tytułów i proponuje pięć praktycznych wskazówek (np. obiecywać konkretną wartość, używać liczb, odpowiadać na pytania). Odpowiedź zawiera przykłady „dobrze / źle” oraz instrukcje stosowania reguł.

- Analiza źródeł ruchu (sesja źródło/medium)
  Przesyłany jest raport sesji ze źródeł ruchu z metrykami: sesje, współczynnik kluczowych zdarzeń, przychody. Prompt żąda identyfikacji najlepiej i najsłabiej działających źródeł, rekomendacji optymalizacyjnych i priorytetyzacji działań pod kątem potencjalnego ROI. AI zwraca: kluczowe wnioski, listę źródeł (z uzasadnieniem), rekomendacje (np. naprawa śledzenia, optymalizacja kampanii Google Ads, uporządkowanie e-mail marketingu) oraz konwertuje analizę do listy zadań do wdrożenia.

- E-commerce — obliczanie współczynników i identyfikacja problematycznych produktów
  Z raportu zakupów (wyświetlenia, dodania do koszyka, zakupy) AI wylicza współczynniki (np. add-to-cart / views, purchases / add-to-cart), identyfikuje produkty o wysokich wyświetleniach lecz niskiej liczbie zakupów i przedstawia tabelę z wynikami oraz rekomendacje działań (np. sprawdzić opis/CTA/cenę, promować inne produkty). Wynik zawiera też gotowe wnioski i instrukcje priorytetowe.

- Korelacja wyświetleń produktów z ich sprzedażą
  AI oblicza korelacje dla produktów (views vs sold) i klasyfikuje produkty: silna korelacja (warto napędzać ruch), zgodne z trendem, oraz odstające (duże wyświetlenia — niska sprzedaż). Do każdego przypadku podane są rekomendacje (np. zbadać przyczyny niskiej konwersji).

- Analiza skuteczności produktów w kampaniach Google Ads
  Przesłany raport z wymiarem sesja źródło/medium przefiltrowany do Google CPC. Prompt prosi o dwie grupy produktów: te do intensyfikacji reklamy (wysoki współczynnik zakupów do wyświetleń i wysoki przychód) oraz te do ograniczenia promocji. AI dostarcza listę produktów, uzasadnienie i działania optymalizacyjne dla każdej grupy.


## Zastosowanie AI w Google BigQuery i SQL

### TL;DR

Notatki wyjaśniają, czym jest Google BigQuery i dlaczego warto znać SQL; jak przygotować środowisko (konto Google Cloud, projekt, publiczne zbiory danych) oraz jak używać AI (zewnętrzny czat, wbudowany Gemini, Data Canvas, Conversational Analytics w Looker Studio) do generowania, wyjaśniania i optymalizowania zapytań SQL. Zawierają praktyczne uwagi dotyczące interfejsu BigQuery, łączenia tabel, eksportu wyników i ryzyka kosztów wynikających z przetwarzania danych.

### Główne idee

- Co to jest Google BigQuery
  BigQuery to chmurowa hurtownia danych Google przeznaczona do przechowywania i szybkiej analizy bardzo dużych zbiorów (petabajtów). Tabele wyglądają jak arkusze (kolumny, wiersze), ale służy się do nich za pomocą zapytań SQL, nie ręcznych edycji komórek.

- Rola SQL
  SQL (Structured Query Language) to język zapytań do wyszukiwania, filtrowania, agregowania i modyfikowania danych w bazach; wyniki zapytań zwracane są w formie tabeli, którą można eksportować lub zapisać. Podstawowe konstrukcje to SELECT, FROM, WHERE, GROUP BY, ORDER BY i LIMIT.

- Przygotowanie środowiska
  Aby pracować w BigQuery, trzeba założyć konto Google Cloud, utworzyć projekt rozliczeniowy i podpiąć kartę (Start Free daje kredyty początkowe, np. 300 USD). Do nauki można użyć publicznych datasetów (np. theLook eCommerce) bez konieczności wgrywania własnych danych.

- UI BigQuery i praca z tabelami
  W eksploratorze widać projekty, datasety i tabele; każda tabela ma schemat (nazwy pól), podgląd danych (preview) i szczegóły (rozmiar, ID, data utworzenia). Zapytania wykonuje się w panelu Query; wynik można zapisać jako nową tabelę, eksportować do CSV, Google Sheets lub podłączyć do Looker Studio.

- Wsparcie AI w pisaniu i nauce SQL
  AI (np. Gemini) może generować zapytania SQL na podstawie opisu tabeli i instrukcji w języku naturalnym, tłumaczyć działanie zapytań oraz tworzyć spersonalizowane plany nauki SQL. Proces: dostarczysz schemat tabeli + zadanie → AI wygeneruje SQL → wklejasz do BigQuery i uruchamiasz.

- Wbudowany Gemini w BigQuery
  W edytorze zapytań BigQuery jest przycisk (ikona rysika/gwiazdeczki) uruchamiający wbudowanego Gemini — pozwala generować, poprawiać i wyjaśniać zapytania bez wychodzenia z konsoli. Aby mieć tę funkcję, projekt musi mieć aktywny projekt rozliczeniowy (billing).

- Data Canvas — łączenie i analiza z pomocą AI
  Data Canvas to graficzny panel do dodawania tabel i łączenia ich (join) opisem w języku naturalnym; AI na jego podstawie generuje SQL łączący tabele i może wykonać analizy, wizualizacje i wnioski. Trzeba włączyć Data Canvas, a tabele muszą być dostępne w BigQuery.

- Conversational Analytics w Looker Studio (wersja Pro)
  Looker Studio Pro oferuje tworzenie agenta (jedno źródło danych na agenta) i prowadzenie konwersacji z danymi; każde pytanie wywołuje generowanie i wykonanie zapytania SQL w BigQuery. Funkcja wymaga płatnej wersji i działa obecnie głównie z danymi z BigQuery; należy uważać na koszty, bo agent nie pokazuje wprost ile danych przetworzył.

- Uwaga kosztowa i przygotowanie danych
  Zapytania wykonane z pomocą AI uruchamiają BigQuery i przetwarzają dane rozliczane według ilości danych. Warto monitorować przetwarzane ilości, tworzyć „lekkie” tabele do interakcji AI i korzystać z darmowych kredytów; w transkrypcie wspomniano też, że pierwszy terabajt może być bezpłatny (warto to zweryfikować w koncie).

### Przykłady

- Wyświetlenie unikalnych wartości pola status
  Cel: poznać wszystkie możliwe wartości statusu zamówienia w tabeli orders. AI (Gemini) otrzymuje schemat i nazwę tabeli, generuje zapytanie typu:
  Select distinct status from <nazwa_tabeli>
  Wynik pozwala dalej zaplanować raporty i agregacje.

- Liczba zamówień według statusu
  Cel: policzyć ile zamówień ma każdy status (anulowane, dostarczone, zwrócone itd.). AI generuje agregację typu:
  Select status, count(*) as count from <nazwa_tabeli> group by status
  Wynik wyświetlany jest w panelu BigQuery i można go eksportować.

- Liczba klientów wg liczby zamówień (1, 2, 3, 4+)
  Cel: policzyć ilu użytkowników złożyło dokładnie 1, 2, 3 oraz 4 i więcej zamówień. Wbudowany Gemini w BigQuery generuje zapytanie grupujące po user_id i kategoryzujące liczbę zamówień, zwracając x użytkowników dla każdej kategorii. Wynik można zapisać lub wizualizować.

- Obliczenie marży na produkcie (profit per product)
  Cel: dodać kolumnę z marżą dla każdego produktu, różnicę między retail_price a cost. AI generuje zapytanie SELECT z dodatkową kolumną profit_per_product = retail_price - cost i zwraca tabelę z tą kolumną; użyteczne do planowania budżetu marketingowego.

- Data Canvas — adresy e-mail klientów z jednym zamówieniem
  Cel: połączyć tabelę orders (z user_id) z tabelą users (z adresem e-mail), znaleźć userów, którzy mają tylko jedno zamówienie. W Data Canvas dodajesz obie tabele, opisujesz jak je połączyć (user ID ↔ ID) i prosisz o SQL, który zwróci e-maile klientów z tylko jednym zamówieniem. Wynik służy np. do działań e-mail marketingowych.

- Nauka SQL z użyciem AI — plan i wyjaśnienia
  Cel: zrozumieć i nauczyć się elementów SQL na podstawie konkretnego schematu. AI przygotowuje plan nauki (etapy: SELECT *, wybór kolumn, WHERE, LIMIT, sortowanie, agregacje, typy danych), generuje gotowe fragmenty do kopiowania i tłumaczy działanie zapytań, co przyspiesza samodzielną naukę.

Uwaga: jeśli jakaś funkcja (wbudowany Gemini, Data Canvas, Conversational Analytics) nie jest widoczna, może wymagać włączenia (enable) albo aktywnego projektu rozliczeniowego; Conversational Analytics jest dostępne w Looker Studio Pro i działa tylko z danymi z BigQuery.
## Myślenie analityczne w erze AI

### TL;DR

Notatki opisują, jak myślenie analityczne i dane współpracują z AI: czym jest systemowe wykorzystanie AI, dlaczego dane są kluczowe, jakie są etapy procesu analitycznego oraz jak AI może wspierać każdy z tych etapów. Zawierają też ostrzeżenia przed pułapkami (halucynacje, uprzedzenia, luki w rozumowaniu) oraz listę ludzkich kompetencji, które pozostaną przewagą (kontekst, kreatywność, etyka, empatia, tolerancja niepewności). Na końcu są przykłady praktyczne pojawiające się w transkryptach, w tym case study kawiarni.

### Główne idee

- AI jako narzędzie, nie magia: AI to potężne, wszechstronne narzędzie, które samo w sobie nie rozwiąże wszystkich problemów — wymaga odpowiednich umiejętności i nadzoru ludzkiego.

- Systemowe wykorzystanie AI: korzystanie z AI powinno być ustrukturyzowane — logiczna sekwencja działań, gdzie AI jest stosowane w konkretnych miejscach procesu, by przyspieszać i poprawiać realizację jasno określonych celów.

- Rola myślenia analitycznego: umiejętność rozkładania problemu, zadawania właściwych pytań, krytycznej oceny wyników i podejmowania decyzji jest kluczowa w erze AI — AI nie zastąpi zdrowego osądu.

- Dane jako paliwo: jakość i precyzja danych decyduje o jakości wyników AI (zasada „garbage in, garbage out”). Dane są podstawą wiedzy, przewagi konkurencyjnej, napędzają innowacje i są niezbędne do działania AI.

- Rodzaje i źródła danych: wyróżnienie danych ilościowych vs jakościowych oraz ustrukturyzowanych (np. bazy SQL, arkusze) vs nieustrukturyzowanych (tekst, obrazy, audio). Źródła: wewnętrzne (CRM, ERP, systemy sprzedaży, Google Analytics) i zewnętrzne (badania rynku, media społecznościowe).

- Proces analityczny (cykl): zbieranie danych → łączenie w jedno źródło prawdy → czyszczenie i przygotowanie → analiza → wizualizacja raportów → wdrożenie i testowanie zmian. Proces kończy się działaniem; bez wdrożenia analiza jest bezużyteczna.

- Gdzie AI pomaga w procesie: automatyzacja zbierania (API, web scraping), przetwarzanie tekstu (NLP), wykrywanie anomalii, imputacja braków, kategoryzacja i tagowanie, uczenie maszynowe do prognoz/segmentacji, automatyczne raporty i interaktywne dashboardy, optymalizacja testów A/B i personalizacja w czasie rzeczywistym.

- Ograniczenia i pułapki AI: modele mogą halucynować (generować fałsz), być stronnicze (uprzedzenia wynikające z danych), mieć luki w rozumowaniu i słabość w ocenie etycznej i niuansów. Konieczny jest nadzór ludzki i podejrzliwość wobec wyników.

- Kompetencje ludzkie jako przewaga: kontekstualne rozumienie, kreatywność, etyczne rozumowanie, empatia, elastyczność i komfort w obliczu niepewności — to obszary, w których ludzie przewyższają AI i które należy rozwijać.

- Zmiana w marketingu i biznesie: automatyzacja technicznych aspektów (np. kampanie automatyczne) przesuwa przewagę konkurencyjną na kreatywność, lepsze dane i myślenie analityczne — dostęp do technologii staje się powszechny, więc kluczowe są umiejętności i wartość dodana.

### Przykłady

- PathAI, Taranis, AlphaFold  
  Opis: Przykłady firm/rozwiązań wykorzystujących AI w praktyce: PathAI — uczenie maszynowe do poprawy diagnozowania raka i wsparcia terapii; Taranis — identyfikacja chorób i szkodników roślin na podstawie zdjęć z dronów; AlphaFold (DeepMind) — przewidywanie struktur białek. Pokazują realne zastosowania AI w medycynie i rolnictwie.

- Wykorzystanie AI w Google  
  Opis: AI stosowane do ulepszania produktów (wyszukiwarka, Mapy, Google Ads) i optymalizacji operacji — m.in. oszczędności energii na serwerach rzędu 40% dzięki uczeniu maszynowemu.

- Automatyzacja kampanii reklamowych (Performance Max, kampanie aplikacji mobilnych)  
  Opis: Nowe typy kampanii redukują konieczność manualnego zarządzania — wystarczy określić budżet, cel i dostarczyć kreacje; AI dopasowuje odbiorców i optymalizuje emisję. W rezultacie przewagę dają kreatywność, analiza danych i myślenie analityczne, a nie tylko umiejętność obsługi interfejsu.

- Case study: Poranna Kawa (kawiarnia)  
  Opis: Scenariusz praktyczny do ćwiczenia myślenia analitycznego. Kawiarnia zauważa zmiany sprzedaży po wprowadzeniu nowej, droższej sałatki i organizacji lokalnego festiwalu. Zadania: zidentyfikować potencjalne problemy/szanse, zaproponować konkretne działania, zadać kluczowe pytania (np. czy dane są kompletne, jaki wpływ miał festiwal, czy występuje kanibalizacja produktów). Ćwiczenie podkreśla znaczenie kontekstu, weryfikacji założeń i konsekwencji decyzji.

- Prognoza AI dotycząca zimowych kurtek (ilustracja ograniczeń)  
  Opis: System AI zasugerował zwiększenie zamówień na zimowe kurtki w lipcu na podstawie trendów z poprzednich lat. Właściciel, stosując myślenie analityczne i uwzględniając nietypowo upalne lato, odroczył zamówienia i miał rację — sprzedaż ruszyła dopiero w grudniu. Przykład pokazuje konieczność łączenia analiz danych z kontekstem i intuicją.

- Decyzja oparta na niezweryfikowanej opinii (czerwony baner)  
  Opis: Przykład błędu poznawczego — firma przez lata reklamowała się czerwonym banerem tylko dlatego, że ktoś stwierdził, że „czerwony jest lepszy niż zielony”, bez weryfikacji danych. Ilustruje konieczność kwestionowania utartych twierdzeń i weryfikowania założeń przed podejmowaniem decyzji.
## Analizy RFM z wykorzystaniem AI (Nieobowiązkowa)

### TL;DR

Notatki wyjaśniają metodę RFM (Recency, Frequency, Monetary), dlaczego każdy z elementów jest ważny dla biznesu oraz jak praktycznie przeprowadzić analizę i segmentację klientów korzystając z AI (Gemini) i Google Colab. Zawierają konkretne kroki: przygotowanie pliku CSV z transakcjami, wygenerowanie kodu Pythona przez AI, utworzenie osobnych plików z ocenami R, F i M, połączenie ich w pełną tabelę RFM oraz przypisanie segmentów w celu zaplanowania działań marketingowych. Omówione są też zasady podziału na kwantyle (oceny 1–5) i przykładowe segmenty klientów.

### Główne idee

- Czym jest RFM  
  RFM to metoda oceny klientów oparta na trzech wymiarach: Recency (kiedy ostatnio kupił), Frequency (ile razy kupił) i Monetary (ile pieniędzy zostawił). Pozwala klasyfikować klientów według zachowań zakupowych, co ułatwia podejmowanie celowanych działań marketingowych.

- Recency — świeżość klienta  
  Recency mierzy liczbę dni od ostatniej transakcji klienta; mniejsza wartość oznacza „świeższego” klienta i zwykle wyższe prawdopodobieństwo ponownego zakupu. W praktyce oblicza się datę ostatniej transakcji dla każdego ID klienta i liczbę dni od tej daty do dnia analizy, a następnie przypisuje się oceny 1–5 według kwantyli.

- Frequency — częstotliwość zakupów  
  Frequency to liczba transakcji wykonanych przez klienta; im większa, tym większe prawdopodobieństwo lojalności i przyszłych zakupów. W analizie sumuje się transakcje per ID klienta, przypisuje liczbę zakupów i segmentuje po kwantylach na oceny 1–5.

- Monetary — wartość pieniężna klienta  
  Monetary (lifetime value) to suma wydatków klienta w czasie; ważne jest rozróżnienie przychodu od zysku (różne marże produktów mogą zniekształcać ocenę wartości). W analizie sumuje się kolumnę „kwota całkowita” per klient i przypisuje oceny 1–5, przy czym segmentacja często służy do planowania działań, a nie do dosłownej interpretacji każdej kwoty.

- Jak segmentować i interpretować wyniki  
  Dla każdego wymiaru klient otrzymuje ocenę 1–5 wg kwantyli (1 = najsłabszy, 5 = najlepszy). Po nadaniu ocen łączymy je w kod RFM (np. 5-5-5 = najlepsi klienci), a następnie przypisujemy klientów do zdefiniowanych grup (np. champion, new, at-risk) według reguł biznesowych, by dobrać odpowiednie akcje marketingowe.

- Praktyczne narzędzia i workflow z AI  
  Przy dużych plikach warto użyć Google Colab + Python; workflow: załaduj plik CSV z transakcjami, poproś model AI (Gemini) o kod Pythona, uruchom go w Colabie, wygeneruj osobne pliki CSV z ocenami recency, frequency i monetary. Następnie poproś AI o kod, który połączy te pliki po ID klienta i stworzy finalny plik RFM oraz wykresy i podsumowania.

- Zastosowanie wyników w marketingu  
  Po uzyskaniu segmentów można prosić AI o analizę rozkładu klientów, wizualizacje i konkretne rekomendacje działań (np. kampanie reaktywacyjne dla „zagrożonych”, programy lojalnościowe dla „lojalnych” czy nagrody dla VIP). Celem jest przełożenie danych na działania zwiększające zysk.

- Alternatywne podejście: SQL / BigQuery  
  Jeśli dane są przechowywane w hurtowni (np. Google BigQuery), analogiczne analizy można wykonać bezpośrednio w SQL za pomocą AI generującego zapytania — przydatne przy bardzo dużych zbiorach, bez konieczności korzystania z Colaba.

### Przykłady

- Fryzjer — przykład użycia recency  
  Dla usług takich jak strzyżenie „recency” pokazuje, kiedy klient ostatnio skorzystał z usługi. Nie ma sensu wysyłać reklamy zaraz po wizycie — lepiej zaplanować przypomnienie za np. 30–45 dni, kiedy klient rzeczywiście będzie potrzebował kolejnego terminu.

- Podział na kwantyle — przykład techniczny  
  Przykład z 20 klientami: uporządkować klientów według recency i podzielić na pięć równych grup po 5 osób; najdawniejsi otrzymują ocenę 1, najświeżsi 5. Tę samą metodę stosuje się dla frequency i monetary.

- RFM-kody jako wskazówka segmentacyjna (555, 511, 155)  
  Przykładowe interpretacje kodów: 555 (najlepsi/Champion — niedawno kupili, często kupują, wydają najwięcej), 511 (nowi klienci — niedawno zrobili duży zakup, ale nie są jeszcze częstymi kupującymi), 155 (klienci ryzyka — kiedyś wydawali dużo, ale od dawna nie kupowali).

- Przykład techniczny: Colab + Gemini  
  Gdy model AI nie generuje bezpośrednio pliku wynikowego, rozwiązanie to: przesłać plik transakcji do Gemini, poprosić o kod Pythona do Colaba, wkleić i uruchomić kod w Google Colab, co wygeneruje pliki CSV z recency/frequency/monetary i finalny plik RFM do dalszej analizy.
## Jak przygotować dane Twojej firmy na erę AI_ Hurtownia danych (Nieobowiązkowa)

### TL;DR

Notatki opisują, czym jest hurtownia danych, kiedy ją wdrożyć oraz praktyczną ścieżkę budowy: wybór chmury i BigQuery jako fundamentu, podłączenie źródeł danych (w tym GA4), automatyzację integracji (przykład WitCloud) oraz transformację danych do gotowych tabel (data mart). Zawierają też praktyczny przykład (historia marketing managera) pokazujący typowe problemy (braki w GA, rozbieżne agregacje) i sposób ich rozwiązania (łączenie po Order ID, grupowanie, metryka revenue_paid, obliczenie ERS). Końcowy efekt: automatyczne, odświeżane hurtownie umożliwiają raportowanie, skalowanie i zastosowania AI.

### Główne idee

- Czym jest hurtownia danych
  Hurtownia danych to centralne repozytorium w chmurze, które cyklicznie zbiera i integruje dane z wielu źródeł, tworząc „jedno źródło prawdy”. Ułatwia analizę historyczną, raportowanie i dalsze przetwarzanie (np. AI).

- Kiedy warto ją wdrożyć
  Nie każda firma musi jej od razu potrzebować. Sygnały, że czas ją rozważyć: rosnące wydatki marketingowe, wiele kanałów/kont (wielu rynków), długi czas potrzebny na ręczne raportowanie lub konieczność szybkiego podejmowania decyzji.

- Trzystopniowa mapa drogowa (jak stworzyć hurtownię)
  1) Fundamenty — wybór chmury i miejsca przechowywania (np. Google Cloud + BigQuery).  
  2) Infrastruktura — zbudowanie zautomatyzowanych mostów (connectorów) od źródeł do hurtowni, z regularnym odświeżaniem danych.  
  3) Porządek i logika — transformacja/modelowanie danych (oczyszczanie, ujednolicanie nazw kanałów, agregacje) tak, by surowe dane stały się gotowymi tabelami do raportów.

- Budować samodzielnie czy użyć narzędzi SaaS
  Można zatrudnić zespół inżynierów danych i budować wszystko od zera (drogo i czasochłonnie) albo skorzystać z gotowych narzędzi (SaaS), które automatyzują integracje i transformacje za ułamek kosztu.

- Praktyczne kroki na Google Cloud i BigQuery
  Założenie konta cloud.google.com (START FREE) wymaga podpięcia karty — Google daje kredyty (np. 300 USD). Należy stworzyć projekt i przypisać do niego konto rozliczeniowe (Payments → Twoje konta rozliczeniowe → powiąż projekt). GA4 łączy się z BigQuery przez konfigurację połączenia w panelu administracyjnym GA4, włączając eksport codzienny i strumieniowanie (hourly).

- Automatyzacja integracji — przykład procesu
  Narzędzia typu WitCloud prowadzą onboarding: wybór projektu, zaznaczenie źródeł, autoryzacja, nadanie uprawnień (utworzenie service account w Google Cloud -> przypisanie ról BigQuery Admin i Storage Admin), ustawienie lokalizacji i waluty, konfiguracja konektorów oraz automatyczne utworzenie zestawu gotowych tabel (data martów).

- Problemy z jakością i łączeniem danych (i jak ich unikać)
  Typowe wyzwania: brak transakcji w GA (adblock, błędna implementacja), brak kolumn występujących w drugim źródle (np. order status w CRM), różne poziomy agregacji (koszty dzienne vs transakcje per order). Rozwiązania: traktować CRM jako źródło pierwotne dla transakcji, łączyć po Order ID, oznaczać niepołączone transakcje (np. „Adblock”), grupować dane po dacie i kanale przed dołączeniem kosztów, tworzyć pośrednie metryki (np. revenue_paid).

- Metryka ERS i jej rola
  ERS (effective revenue share) = koszt reklam / przychód (przekształcone na %). To kluczowy wskaźnik efektywności w przykładzie sklepu: niższy ERS oznacza lepszą efektywność marketingu; kanały z wysokim ERS wymagają optymalizacji.

- Korzyści po uruchomieniu hurtowni
  Automatyczne, częste odświeżanie danych (np. hourly), gotowe data marty ułatwiające raportowanie, łatwe podłączanie narzędzi wizualizacyjnych (Looker Studio), możliwość stosowania AI bezpośrednio na danych (prognozy, segmentacje, analityka konwersacyjna) oraz skalowalność przy dodawaniu nowych źródeł.

### Przykłady

- Historia Marketing Managera (sklep X)
  Sklep X: e‑commerce na platformie Shopper; źródła danych: panel sklepowy (CRM), Google Analytics (GA4), Google Ads, Facebook Ads, afiliacja (np. Ceneo). Marketing manager zdefiniował wymagania: opłacone przychody, analiza w czasie, przypisanie transakcji do kanałów GA, koszty reklam ze wszystkich systemów, obliczenie ERS. Etapy pracy: 1) pobranie transakcji z CRM (date, order ID, revenue, order status) — filtracja tylko opłaconych; 2) pobranie danych z GA4 (date, order ID, revenue, channel) — ujawniono rozbieżności (brak zamówienia w GA z powodu adblocków lub błędów implementacji); 3) połączenie źródeł po Order ID, oznaczenie brakujących jako „Adblock”; 4) pobranie kosztów z systemów reklamowych i dopisanie źródła; 5) przed dodaniem kosztów — grupowanie transakcji po dacie i kanale i stworzenie metryki revenue_paid (sumowanie opłaconych przychodów) aby uniknąć multiplikacji kosztów; 6) obliczenie ERS = koszty / revenue_paid (w %). Wynik: raport gotowy, ale ręczne przygotowywanie codziennego raportu jest pracochłonne — rozwiązaniem jest hurtownia danych z automatycznymi zasileniami i raportami w Looker Studio.

- WitCloud — automatyzacja tworzenia hurtowni danych
  Proces: rejestracja (14‑dniowy trial), onboarding (nazwa projektu, wybór narzędzi), połączenie z Google Cloud przez service account (przypisanie ról BigQuery Admin i Storage Admin), wybór lokalizacji danych i waluty, konfiguracja konektorów do poszczególnych źródeł (autoryzacja), automatyczne przetworzenie danych do kilku gotowych tabel (opisanych jako 9 nowych tabel/data martów). Dane pojawiają się w datasetcie BigQuery (OPEN DATASET) i są odświeżane (pierwsze zebranie wymaga chwili), umożliwiając natychmiastowe raportowanie i dalsze użycie (Looker Studio, systemy marketingowe, AI).

- Założenie konta Google Cloud i podpięcie GA4 do BigQuery
  Krok po kroku: wejście na cloud.google.com → START FREE (konieczne podanie danych rozliczeniowych i karty; Google udostępnia kredyty np. 300 USD) → utworzenie projektu → przypisanie konta rozliczeniowego do projektu przez Payments → Twoje konta rozliczeniowe → Twoje projekty → Zmień ustawienia płatności → wybór konta rozliczeniowego. W GA4: Administracja → Połączenia usług → Połączenie z BigQuery → wybór projektu → włączenie eksportu codziennego i strumieniowania (hourly) → zapis. Po tych krokach surowe dane z GA4 zaczynają spływać do BigQuery.

#Tydzień 5 (Zarządzanie zmianą i wdrożeniem AI na poziomie organizacyjnym)

## Tworzenie wartości w firmie

### TL;DR

Notatki wyjaśniają, jak myśleć systemowo o tworzeniu wartości w firmie i jak wykorzystać AI nie tylko do obniżania kosztów, ale przede wszystkim do podniesienia jakości i zdobycia nowych kompetencji strategicznych. Zawierają praktyczny sposób analizy procesu tworzenia wartości: mapowanie etapów, wyznaczenie domeny kompetencyjnej, identyfikacja miejsc, gdzie AI przyniesie największe korzyści, oraz formułowanie celów (koszty, jakość, nowe kompetencje).

### Główne idee

- Myślenie systemowe o wartości: Firma to system etapów (projektowanie, produkcja, zaopatrzenie, marketing, sprzedaż, logistyka, obsługa klienta, podtrzymywanie relacji). Aby osiągnąć strategiczny skok, trzeba patrzeć na cały proces, a nie tylko na pojedyncze zadania w swojej domenie kompetencyjnej (czyli na obszary, w których firma ma realne kompetencje i przewagi).

- Trzy typy korzyści z AI: AI może dać (1) szybkie obniżenie kosztów w zadaniach domenowych, (2) poprawę jakości wyników (trudniejsza do skopiowania przewaga), (3) umożliwić wejście w nowe obszary kompetencyjne poza dotychczasową domeną — to ostatnie daje trwałą, strategiczną przewagę.

- Pułapka redukcji kosztów: Obniżka kosztów jest łatwa do osiągnięcia, ale również łatwa do skopiowania przez konkurencję, więc nie daje długotrwałej przewagi. Wartość strategiczna pojawia się dopiero wtedy, gdy AI pozwala robić coś lepiej albo wprowadza nowe możliwości działania.

- Wymóg redefinicji celów i wdrożenia: Aby AI podnosiło jakość, trzeba na nowo określić oczekiwane rezultaty i przygotować ludzi oraz procesy do pracy z nową technologią. Wdrożenie (org. zmiany) jest kluczowe — bez niego efekty będą ograniczone do krótkotrwałego obniżenia kosztów.

- Analiza etapów procesu jako punkt wyjścia: Należy zmapować proces tworzenia wartości w swoich kluczowych produktach/usługach, zaznaczyć etapy będące domeną kompetencyjną, a następnie wybrać etapy, w których AI może przynieść realne korzyści (wysokie koszty, istotny wkład w decyzję klienta, potencjał nowych kompetencji).

- Trzy cele do przypisania etapom: Do każdego zidentyfikowanego etapu należy dopisać konkretny cel wdrożenia AI: obniżenie kosztów, wyższa jakość (np. niezawodność, unikalna wartość, lepsza usługa) lub zdobycie nowych kompetencji/obszarów działania. Obniżenie kosztów powinno być traktowane jako najmniej ambitne z celów.

### Przykłady

- Sport Plus  
  Opis: Firma e‑commerce sprzedająca specjalistyczną odzież sportową, która w 3 lata osiągnęła obroty ok. 15 mln zł, opierając rozwój na efektywnej sprzedaży online, angażujących treściach w mediach społecznościowych, sprawnej logistyce i obsłudze klienta. Produkty są sprowadzane od zewnętrznych producentów — firma nie projektuje ani nie kontroluje produkcji.  
  Wnioski: AI może znacząco obniżyć koszty i przyspieszyć produkcję materiałów marketingowych (edycja zdjęć, redakcja tekstów, tworzenie grafik), ale takie usprawnienia są łatwe do skopiowania przez konkurencję. Aby zdobyć trwałą przewagę, konieczne jest wejście w obszary poza domeną (np. projektowanie własnych produktów, kontraktowanie dostaw na wyłączność), co wymaga nowych kompetencji i zmiany procesu tworzenia wartości.

- Code for all  
  Opis: Software house skupiony na doskonałości programistycznej, rozwijający się głównie dzięki rekomendacjom klientów; nie prowadzi aktywnego marketingu ani sprzedaży. Skupia się na projektowaniu i produkcji oprogramowania oraz w mniejszym stopniu na obsłudze klienta; zaopatrzenie/licencje pozyskuje ad hoc.  
  Wnioski: Gdy AI obniży koszty prostych zadań programistycznych, istnieje ryzyko, że konkurenci zaoferują podobne usługi znacznie taniej, co naruszy obecną przewagę. Brak aktywnej sprzedaży i relacji z klientami to słabe punkty — firma musi zmapować cały proces tworzenia wartości i rozważyć rozszerzenie kompetencji (np. sprzedaż, podtrzymywanie relacji, modelowanie produktu/usługi), by nie zostać wypchnięta przez zmiany technologiczne.

- Praktyczne zastosowanie AI wymienione w przykładach: w marketingu i mediach społecznościowych — obróbka materiałów, przygotowywanie zdjęć, redagowanie tekstów, tworzenie grafik; w programowaniu — wykonywanie prostych zadań programistycznych przez AI. Te zastosowania dają szybkie oszczędności, ale same w sobie nie gwarantują strategicznej przewagi.

Instrukcja praktyczna (krok po kroku, do zastosowania zaraz):
1. Zrób schemat procesu tworzenia wartości dla kluczowych produktów/usług (etapy: projektowanie → produkcja → zaopatrzenie → marketing → sprzedaż → logistyka → obsługa → relacje).  
2. Zaznacz etapy, które są domeną kompetencyjną twojej firmy.  
3. Wypisz etapy, które (a) wykonujecie sami i są kosztowne, (b) decydują o wyborze klienta, (c) mogłyby tworzyć wartość, ale obecnie brakuje wam kompetencji.  
4. Do każdego takiego etapu przypisz cel wdrożenia AI: obniżenie kosztów / poprawa jakości / zdobycie nowych kompetencji — zapisz, co konkretnie chcecie osiągnąć.  
5. Przygotuj notatkę i schemat do dalszej pracy: po zapoznaniu się z narzędziami AI wróć do tego planu i doprecyzuj działania wdrożeniowe i szkoleniowe (kto, jakie rezultaty, jak mierzyć).

Uwaga: dokument bazuje wyłącznie na przekazanych treściach i nie zawiera dodatkowych źródeł ani narzędzi.
## Wdrażanie zmian w perspektywie indywidualnej

### TL;DR

Notatki opisują, jak indywidualnie przygotować się do zmian związanych z rozwojem AI: zidentyfikować kompetencje (model ASK), przeprowadzić analizę SWAT (mocne/słabe strony, szanse/zagrożenia), rozpoznać i zarządzać emocjami za pomocą kapitału psychologicznego (skuteczność, optymizm, nadzieja, odporność) oraz przyjąć podejście rozwojowe (growth mindset). Zawierają praktyczne narzędzia: fotografia dnia pracy do wyboru zadań do automatyzacji, sposoby wdrożenia i utrwalenia zmian oraz komunikacji w zespole.

### Główne idee

- Zmiana jest nieuchronna i wymaga przygotowania: lepsze funkcjonowanie osiąga się przez świadome przygotowanie kompetencji i postaw wobec AI.
- Kompetencje rozumiane są w modelu ASK: A = postawa, S = umiejętności, K = wiedza; kursy rozwijają wiedzę i umiejętności, teraz pracujemy nad postawą.
- Analiza SWAT (w transkryptach pojawia się też zapis „SWO”/„słot” — Uwaga: treść w transkryptach częściowo niespójna) służy do samoanalizy: mocne/słabe strony oceniamy wewnętrznie; szanse/zagrożenia zewnętrznie; rozważamy poziomy mikro (zadania), makro (rynek) i relacje (zespół/konkurencja).
- Kapitał psychologiczny to zasób emocjonalny wspierający zmianę: poczucie skuteczności (wiara we własne umiejętności), optymizm (pozytywne postrzeganie przyszłości), nadzieja na sukces (planowanie i wytrwałość) oraz odporność psychiczna (zdolność powrotu do równowagi).
- Podejście rozwojowe (growth mindset) polega na traktowaniu nauki jako procesu: wyzwania i błędy jako źródło informacji, nie dowód porażki; zmiana wewnętrznego dialogu pomaga utrzymać motywację.
- Model zmiany Lewina: trzy etapy — rozmrożenie (uzyskanie akceptacji i samoświadomości), zmiana (wdrożenie nowych procesów, uczenie przez obserwowanie i naśladowanie), zamrożenie (stabilizacja nowych praktyk). Skupienie na drugim i trzecim etapie wymaga konkretnych działań operacyjnych.
- Fotografia dnia pracy — narzędzie praktyczne do identyfikacji zadań, które można usprawnić lub zautomatyzować przy pomocy AI: spis zadań co godzinę (lub co 15/30 min), analiza i wybór obszarów do zmian.
- Wdrażanie wymaga pokazywania korzyści i normalizowania porażek: dzielenie się wynikami (np. „raport powstał w połowie krótszym czasie”), szkolenia wewnętrzne, spotkania wymiany (kawa z AI), kanały komunikacji, transparentność wobec obaw współpracowników.
- Utrwalanie zmian: włączenie AI w rutynę (strona startowa, domyślny notatnik, przypomnienia), regularne informowanie zespołu, nagrody i konkursy za innowacje, wpisanie korzystania z AI do agendy spotkań lub kryteriów oceny.

### Przykłady

- Analiza SWAT dla specjalisty ds. marketingu w sklepie internetowym  
  Opis: Mocne strony — umiejętność tworzenia kreatywnych kampanii (umiejętność), znajomość grupy docelowej i lokalnego rynku (wiedza), doświadczenie w zarządzaniu reklamami w mediach społecznościowych (doświadczenie), certyfikat z Google Analytics/Metaads (kwalifikacje). Słabe strony — brak zaawansowanej wiedzy technicznej o narzędziach AI (wiedza), zależność od tradycyjnych metod i opór przed automatyzacją (postawa), brak umiejętności zarządzania czasem lub brak czasu na naukę (umiejętności). Szanse — automatyzacja rutynowych zadań (generowanie treści, analiza danych), personalizacja komunikacji (chatboty, rekomendacje), przewaga konkurencyjna na lokalnym rynku poprzez rozwój kompetencji AI. Zagrożenia — utrata klientów na rzecz większych graczy szybciej wdrażających AI (poziom makro), ograniczone zasoby (czas, pieniądze) na wdrożenie (poziom mikro), opór pracowników (relacje).

- Fotografia dnia pracy właścicielki średniego zakładu kosmetycznego  
  Opis: Szczegółowy rozkład zadań godzinowych: 8:00 — kontrola stanu i punktualności pracowników; 9:00 — analiza grafiku i układ zastępstw; później tworzenie oferty promocyjnej (treść, uzgodnienia, kontakt z grafikami), przerwa obiadowa (z możliwymi telefonami i mailami), negocjacje z dostawcami, sprawy finansowe (faktury, ZUS), spotkanie w sprawie programu lojalnościowego, podsumowanie dnia. Po spisaniu dnia wybór zadań do wsparcia AI: tworzenie treści i grafiki promocyjnej, układanie grafiku z dedykowanymi programami, porównanie programów lojalnościowych przez AI.

- Przykłady komunikatów wewnętrznych / samo-dialogu (growth mindset)  
  Opis: Zamiast „nie znam zaawansowanych narzędzi AI” — „nie muszę być od razu ekspertem; wdrażanie AI to proces, który poszerzy moje umiejętności”. Zamiast „nie mam czasu na naukę” — „każde 15 minut dziennie poświęcone na naukę AI to inwestycja w moją przyszłość”. Praktyczny plan (element nadziei na sukces): szukanie darmowych kursów o AI, rozmowa z zespołem o możliwościach, wyznaczenie małego projektu pilotażowego z AI.

- Sposoby promowania i stabilizowania zmian w zespole  
  Opis: Pokazywanie konkretnych korzyści (raport wykonany w połowie krótszym czasie), organizacja wewnętrznych szkoleń i luźnych sesji Q&A („kawa z AI”), tworzenie kanałów wymiany wiedzy (Slack/Teams), publikowanie case studies, zachęcanie do dzielenia się błędami i wnioskami, wprowadzenie nagród/konkursów za najlepsze pomysły na wykorzystanie AI, systematyczne przypomnienia i wpisanie AI do agendy spotkań.

Uwaga: w transkryptach występują drobne niespójności w zapisie nazwy analizy (SWAT / SWO / „słot”); powyższe opisy bazują na kontekście przedstawionym w materiałach.
## AI Case Study _ Jak onboardować zespół i sprawić, by technologia stała się realnym wsparciem w codziennej pracy_

### TL;DR

Notatki zawierają praktyczny plan wdrożenia AI w organizacji: od wykrywania sensownych miejsc do automatyzacji (zacznij od pojedynczych zadań), przez projekt pilotażu (zbilansowana grupa, szkolenia narzędziowe, przypadki domenowe), po rzetelny pomiar efektów (ankiety + logi) i komunikację zmian (podkreślanie augmentacji — rozszerzania możliwości pracowników). Zawarte są konkretne wskazówki jak dobierać zadania, organizować pilotaż, szkolić uczestników i mierzyć wpływ.

### Główne idee

- Największe wyzwanie wdrożenia AI to zmiana nawyków ludzi, nie wybór technologii. Sama integracja narzędzi jest stosunkowo prosta — trudniejsze jest przekonanie pracowników, by zaczęli używać AI i zmienili sposób pracy.

- Zacznij od zadań, nie od procesów. Zadania są prostsze do zidentyfikowania i uniwersalne (tworzenie dokumentów, analiza danych, ekstrakcja wiedzy, komunikacja, programowanie), podczas gdy mapowanie procesów może wymagać dużych kompetencji i współpracy z IT.

- Klasyfikacja zadań i badanie potencjału automatyzacji powinny opierać się na sygnałach od pracowników: czy zadanie jest powtarzalne, da się je jasno zdefiniować oraz czy wymaga kreatywności. Ankieta anonimowa z jasnym celem (wsparcie, nie zwolnienia) pomaga określić realistyczny potencjał.

- Pilotaż to kluczowy etap — zaplanuj dobór grupy, przygotowanie uczestników i wsparcie w trakcie testu. Grupa powinna być zbilansowana (entuzjaści, sceptycy, początkujący, eksperci domenowi), aby uzyskać reprezentatywne wyniki.

- Szkolenia narzędziowe na żywo są skuteczniejsze od samych slajdów. Praca „na żywo” pokazuje błędy AI, pozwala demonstrować poprawianie promptów i buduje poczucie wspólnoty; dołącz ściągawki z przetestowanymi promptami oraz przypadki użycia osadzone w realiach pracy.

- Przypadki domenowe i uniwersalne przykłady (łatwe do adaptacji) są bardziej przekonujące niż abstrakcyjne demonstracje. Jeśli uczestnik zobaczy prompt rozwiązujący jego codzienne zadanie, traktuje narzędzie jako realne wsparcie, a nie gadżet.

- Mierz efekt solidnie, łącząc dane subiektywne i obiektywne. Używaj ankiet przed i po pilotażu (pytania opisowe + liczbowe, np. ile godzin tygodniowo zaoszczędzono) oraz logów systemowych (ilość interakcji, kontekst użycia), aby porównać deklaracje z rzeczywistością.

- Definiuj produktywność lokalnie i globalnie. Lokalne wskaźniki (np. krótszy czas odpowiedzi, więcej przygotowanych ofert) powinny być ustalone przez zespoły; dopiero potem oceniaj wpływ na poziomie całej organizacji (czy podobny efekt osiągnęlibyśmy większym zatrudnieniem bez AI).

- Komunikuj zmianę z myślą o budowaniu poczucia bezpieczeństwa i sensu pracy. Nie narracja o zastępowaniu, lecz o augmentacji — AI rozszerza możliwości pracowników, zmienia sposób definiowania ról (bez odbierania specjalizacji), i wymaga wsparcia liderów w pokazaniu nowej roli pracownika.

- Społeczność i wsparcie są kluczowe dla adopcji. Kanały komunikacji (np. Slack) i regularne sesje Q&A/spotkania pozwalają uczestnikom uczyć się na cudzych przykładach, normalizować błędy i szybciej adaptować rozwiązania.

### Przykłady

- Uniwersalny prompt — rola CEO  
  Przykład praktycznego promptu używanego na szkoleniach: uczestnik ma wcielić się w rolę CEO firmy i na podstawie dołączonego dokumentu wygenerować pięć realistycznych, surowych pytań C-level dotyczących pomysłu, które zmuszają do obrony wartości biznesowej. Celem jest dostarczenie feedbacku, który łatwo przenieść na różne konteksty pracy (prezentacje, obrona projektu przed klientem czy zarządem). Ten przykład ilustruje, jak zadać prompt tak, by uczestnik otrzymał użyteczne, kontekstowe narzędzie do codziennej pracy.

- Porównanie dwóch grup w pilotażu (pełne wsparcie vs brak przygotowania)  
  W eksperymencie uczestników podzielono na dwie grupy: jedna otrzymała szkolenia, materiały i wsparcie, druga tylko dostęp do narzędzia bez przygotowania. Grupa z pełnym wsparciem osiągnęła dwukrotnie lepsze wyniki produktywności, co pokazuje, że samo udostępnienie narzędzia bez systemowego wsparcia ma ograniczoną wartość. Ten przykład podkreśla konieczność inwestowania w szkolenia i pomoc podczas wdrożenia.
## Strategia AI w firmach

### TL;DR

Notatki opisują praktyczne podejście do wdrażania AI w firmie: model pięciu poziomów dojrzałości (od prostych eksperymentów do AI‑First), konkretne kroki wdrożeniowe na poziomach 1–2, typowe architektury produktowe (rekomendacje, asystenci dla agentów, aplikacje LLM, RAG), krytyczne pytania prawne (dostawca, dane, własność treści, zasady zespołowe) oraz sposób mierzenia opłacalności. Zawierają też listę obszarów, gdzie szukać okazji (zadania powtarzalne, personalizacja, treści, analityka) i praktyczne przykłady zastosowań.

### Główne idee

- Pięć poziomów dojrzałości AI: od Poziomu 1 (pierwsze kroki — pojedyncze prompt’y i proste automatyzacje) przez Poziom 2 (podstawowa automatyzacja procesów), Poziom 3 (integracja AI w produktach i end‑to‑end procesach), Poziom 4 (zaawansowane wdrożenia, AI jako kluczowy element strategii) do Poziomu 5 (AI‑First — cały model biznesowy oparty na AI). Każdy poziom wymaga innych zasobów, skali danych i inwestycji.

- Zaczynaj praktycznie i lokalnie: dla większości organizacji największy szybki zwrot daje Poziom 1 i 2 — automatyzacja powtarzalnych zadań i prostych interakcji. Próba „przeskoczenia” wielu poziomów naraz to duże ryzyko.

- Poziom 1 — prostota i krok po kroku: zbudowanie prompta z kontekstem i listą FAQ pozwala szybko osiągnąć oszczędności czasu (przykłady pokazują 30–60% redukcji czasu pracy). Nie wymaga programistów ani dużych inwestycji, ale systematycznego podejścia i testów.

- Poziom 2 — automatyzacja z integracją: użycie API do automatycznego tagowania, kategoryzacji czy skalowalnej obsługi (redukcja czasu o 70–80% w przykładzie e‑commerce). Wymaga dokumentacji technicznej, rozbicia problemu na kroki, testowania i monitoringu.

- Architektury produktowe: większość rozwiązań AI składa się z tych samych elementów: zbieranie danych, baza danych, model AI, warstwa pośrednia (prompt engineering, formatowanie), oraz integracja do UI/flow. Typowe przypadki: system rekomendacji, asystent wspierający agentów obsługi klienta, aplikacje generujące treści z kontrolowanym promptem oraz RAG (Retrieval Augmented Generation — system, który przed generowaniem odwołuje się do zewnętrznej bazy wiedzy).

- Bezpieczeństwo i wybór narzędzi: istnieje rozróżnienie między narzędziami konsumenckimi a biznesowymi — różnice w bezpieczeństwie, kontroli danych i integracjach. Przejście na wersje firmowe uzasadnione przy wrażliwych danych, potrzebie integracji lub współpracy zespołowej.

- Prawne i operacyjne pytania: przed użyciem narzędzia należy zweryfikować dostawcę, lokalizację przetwarzania danych, możliwość usuwania/odzyskania danych, czy dane są używane do trenowania modelu oraz kto ma do nich dostęp; sprawdzić własność i licencję do treści generowanych przez AI; wprowadzić proste zasady operacyjne i human‑in‑the‑loop.

- Mierzenie opłacalności: proces decyzyjny obejmuje zidentyfikowanie strat czasu/pieniędzy, precyzyjne określenie celu, oraz zdefiniowanie mierzalnych KPI (oszczędność czasu, ROI, wzrost konwersji, poprawa CSAT). Mały efekt × duża skala powinien przewyższać koszt wdrożenia.

- Gdzie szukać okazji: priorytet dla zadań powtarzalnych, tam gdzie personalizacja ma duże znaczenie, przy generowaniu/optimizacji treści oraz tam, gdzie lepsza analiza danych poprawi decyzje biznesowe. Podejście: mapowanie procesu, identyfikacja punktów bólu, dobór AI do problemu i pilotaż.

- Governance i kultura: konieczność przypisania odpowiedzialności za projekt, szkolenia zespołu, prostych zasad (co nie jest wkładane do publicznych narzędzi, weryfikacja wygenerowanych treści, oznaczanie materiałów tworzonych z pomocą AI).

### Przykłady

- Mały sklep meblowy (Poznań)
  Opis: Weekendowe wdrożenie prostego prompta w Gemini, koszt ~20 USD/mies., redukcja czasu obsługi maili o ~60%. Przykład ilustruje Poziom 1 — szybkie, niskokosztowe korzyści.

- Urban Vibes / Street Vibes — asystent obsługi klienta
  Opis: Konkretna struktura prompta: nagłówek (rola asystenta), opis zachowania i tonu (przyjazny, profesjonalny), polityki sklepu (zwroty, dostawa, promocje), ostrzeżenia (czego nie robić), format odpowiedzi (powitanie, jasna odpowiedź, informacje dodatkowe). Demo: automatyczna odpowiedź na mail klientki o wymianie rozmiaru — poprawna zgodność z polityką i oczekiwanym tonem.

- Asystent CEO / gem (head of product)
  Opis: Konfigurowalny „gem” (asystent) z kontekstem roli, wartościami i zadaniami, używany do generowania dokumentów HR/ocen (lista umiejętności PM → tabela samooceny). Pokazuje użycie LLM jako personalnego partnera produktowego.

- Integracja Shopify + Vertex AI (Poziom 2)
  Opis: Proces: zebranie dokumentacji (Shopify, Vertex), wklejenie do LLM, wygenerowanie instrukcji integracji (webhooki, format danych), rozbicie na kroki, testowanie, ewentualne użycie no‑code (Replit) lub programisty. Pokazuje „AI do wdrażania AI”.

- Automatyczne tagowanie produktów
  Opis: Zmiana z 20 min na 30 s na produkt; dokładność tagów wzrosła z 60% do 90%; koszt API 500–1000 zł/mies.; oszczędność dwóch etatów → szybki ROI.

- Personalizacja newsletterów (sklep meblowy)
  Opis: AI generuje wersje newsletterów dopasowane do historii zakupów; czas przygotowania spadł do ~15 minut; konwersja wzrosła z 1% do 4%.

- Tłumaczenia dla klientów z Chin
  Opis: Automatyczne tłumaczenie zapytań i odpowiedzi skróciło czas odpowiedzi z ~24h do kilku minut; rezygnacje klientów spadły z 30% do 5%; satysfakcja wzrosła o 60%.

- Poziomy zaawansowania: Allegro, Netflix, Cleo AI
  Opis: Allegro — poziom 4: rekomendacje, moderacja treści, dynamiczne sortowanie, reklamy w czasie rzeczywistym. Netflix — poziom 5/AI‑First: personalizacja miniatur, automatyczne atrybutowanie scen, przetwarzanie miliardów interakcji. Cleo — AI‑First w finansach: konwersacyjny doradca, prognostyka wydatków, roast mode — wymagał duży zespół data science i infrastruktury.

- Przykład rynkowy / strategia
  Opis: Booking.com — ponowny sukces planera AI w odpowiednim momencie; Revolut — skalowanie obsługi dzięki AI (wysoka liczba klientów na pracownika). Pokazują wpływ czasu wejścia na rynek i presję konkurencyjną.

(Uwaga: wszystkie przykłady i liczby pochodzą wyłącznie z dostarczonych transkryptów.)
## Zarządzanie projektami AI

### TL;DR

Notatki opisują praktyczny cykl życia projektu AI: od zdefiniowania problemu, przez ocenę sensowności rozwiązania (framework RIGC), przygotowanie i oznaczanie danych, próby rozwiązania bez AI, budowę Minimum Viable Model (MVM), tworzenie siatki bezpieczeństwa, monitorowanie po wdrożeniu oraz zbieranie feedbacku i iteracje. Podkreślone są kluczowe zasady: zaczynać od biznesowego celu i danych, najpierw proste rozwiązania i modele, angażować ekspertów biznesowych oraz mierzyć rzeczywisty wpływ na użytkowników, nie tylko metryki techniczne.

### Główne idee

1. Cykl życia projektu AI i kolejność kroków
   - Projekty AI to proces iteracyjny, w którym kolejność działań jest krytyczna: najpierw zdefiniować problem biznesowy, potem sprawdzić dane, spróbować rozwiązania bez AI, a dopiero potem trenować model, wdrażać zabezpieczenia, monitorować i zbierać feedback.  
   - Traktuj projekt jak eksperyment: stawiaj hipotezy, testuj je, ucz się i dopasowuj zamiast obiecywać konkretne procenty skuteczności z góry.

2. Zaczynaj od jasno zdefiniowanego celu i zakresu
   - Cel musi być mierzalny i powiązany z biznesem (np. zmniejszyć zwroty o 30% albo skrócić czas obsługi o 50%).  
   - Bez jasnego celu pozostałe elementy (dane, zespół, infrastruktura) tracą sens.

3. RIGC — prosty framework oceny sensowności projektu
   - R = Relevant (istotność dla celów biznesowych), I = Impactful (mierzalny wpływ), G = Grounded in data (dane pozwalają rozwiązać problem), C = Compatible (możliwość integracji z operacjami).  
   - Użyj RIGC, by szybko odrzucić lub przygotować projekty wymagające pracy nad danymi lub zmian procesowych.

4. Spróbuj rozwiązać problem bez AI
   - Najpierw zbuduj rozwiązanie deterministyczne (reguły, monitoring, proste boty) — to szybkie i tanie weryfikowanie hipotez i sygnałów w danych.  
   - Jeśli prostsze podejście wystarcza, AI nie jest konieczne; to oszczędza zasoby i czas.

5. Dane jako fundament — kryteria jakości
   - Dane muszą być relewantne, opisane (labelowane), kompletne i zróżnicowane. Braki, niespójności lub stronniczość prowadzą do błędnych lub dyskryminujących modeli.  
   - Oznaczanie danych to proces iteracyjny: skupiaj się na przypadkach o wysokiej niepewności i na trudnych „edge case’ach”.

6. Minimum Viable Model (MVM)
   - Zamiast od razu trenować skomplikowane sieci, zacznij od prostych, interpretowalnych modeli (regresja, drzewa), żeby szybko sprawdzić wartość predykcyjną danych.  
   - MVM ujawnia istotne cechy, jakość danych i pozwala zdecydować, czy warto inwestować dalej.

7. Zespół i infrastruktura
   - Potrzebujesz zbalansowanego zestawu: jasny cel, dane, infrastruktura umożliwiająca szybkie eksperymenty oraz zespół (data scientist, inżynier danych, product manager, eksperci dziedzinowi).  
   - Nie zaczynaj od poszukiwania talentów bez sprawdzenia danych i celu.

8. Siatka bezpieczeństwa i poziom nadzoru
   - Dostosuj poziom ludzkiego nadzoru do ryzyka i dokładności modelu — matryca ryzyka pomaga zdecydować, kiedy model może działać autonomicznie, a kiedy konieczne jest zatwierdzenie człowieka.  
   - W aplikacjach o wysokiej stawce (medycyna, terapie) człowiek powinien być ostatecznym decydentem; w niskostawkowych rekomendacjach można zautomatyzować więcej.

9. Monitorowanie i właściwe metryki
   - Po wdrożeniu monitoruj nie tylko accuracy, ale przede wszystkim precision i recall oraz rzeczywisty wpływ biznesowy (np. zmiana zwrotów, obciążenia zespołu).  
   - Modele mogą mieć wysokie accuracy, a jednocześnie nie wychwytywać istotnych przypadków — dlatego wybór metryk zależy od zastosowania.

10. Feedback i adopcja użytkowników
    - Sukces AI mierzy się interakcją użytkowników: czy korzystają z rekomendacji i czy rozwiązanie realnie ułatwia pracę/życie.  
    - Dane ilościowe (kliknięcia, retencja) i jakościowa ocena wyników przez ludzi (przegląd predykcji) są obie istotne.

### Przykłady

- Netflix / TikTok — pomiar angażowania użytkownika  
  Opis: Modele rekomendacji mierzy się przez zachowanie użytkownika: kliknięcia lub szybkie przewinięcie (TikTok). Jeśli użytkownicy ignorują rekomendacje lub opuszczają aplikację, model nie dostarcza wartości.

- Telekom — chatbot oceniany przez RIGC  
  Opis: Chatbot był relevant i impactful (może skrócić czas odpowiedzi i odciążyć zespół). Miał też historyczne dane z czatów (grounded), a system obsługi klienta był możliwy do integracji (compatible), więc projekt przeszedł pozytywnie przez RIGC.

- Wyszukiwanie produktów po obrazie — brak metadanych blokuje projekt  
  Opis: Projekt wyglądał obiecująco (relevant), ale brak kluczowych metadanych uniemożliwiał skuteczne wytrenowanie modelu. Obejścia (automatyczne tagowanie zewnętrznym API) zwiększały złożoność i koszty, więc lepiej było najpierw uporządkować dane.

- Amazon Just Walk Out vs realna praca ludzi  
  Opis: Technologia miała być w pełni zautomatyzowana, lecz w praktyce wymagała tysięcy pracowników do ręcznej weryfikacji transakcji — przykład, że zanim postawimy na AI, warto sprawdzić działanie w praktyce.

- Booking.com — channel recommender (doświadczenie iteracyjne)  
  Opis: Początkowy model miał niską skuteczność (~60%), potem poprzez iteracje i dane osiągnięto ~82% dla klientów z historią. Pokazuje różnicę między projektami IT a eksperymentami AI i konieczność cyklicznego dopracowywania.

- CAPTCHA jako crowdsourcing do labelowania danych  
  Opis: CAPTCHA wykorzystano do masowego oznaczania danych (np. digitalizacja tekstów), przykład efektywnego crowdsourcingu oznaczeń.

- Koty vs psy — różne strategie oznaczania danych  
  Opis: Proste etykiety ("kot"/"pies") często są mało użyteczne biznesowo; lepsze jest oznaczanie konkretnych cech lub relacji (rozmiar, typ produktu), co daje praktyczne korzyści.

- Uber — gdy decyzje są złożone, ML może pomóc  
  Opis: Proste reguły wystarczą przy powtarzalnych, jednoznacznych przypadkach; gdy potrzeba uwzględnić historię klienta, warunki i kontekst, ML potrafi lepiej dobrać rekompensatę na podstawie wielu podobnych przypadków.

Uwaga: treść w transkryptach jest spójna — wszystkie powyższe przykłady i wnioski pochodzą wyłącznie z dostarczonych transkryptów.
## Wdrażanie AI w organizacji (Nieobowiązkowa)

### TL;DR

Zestaw praktycznych wskazówek do planowania i prowadzenia wdrożeń AI w małych firmach. Zawiera: uproszczony proces oparty na modelu ADKAR (świadomość, chęć, wiedza, umiejętności, utrwalenie), trzy fazy wdrożenia (przygotowanie, wdrożenie, utrzymanie/rozwój), listę typowych wyzwań i ryzyk oraz konkretne działania komunikacyjne, szkoleniowe i monitorujące. Ilustrowane studium przypadku firmy eBlink — błędy i poprawny przebieg wdrożenia chatbota.

### Główne idee

- Model ADKAR jako mapa zmian: ADKAR to kolejność kroków, przez które przechodzą ludzie przy zmianie — Awareness (świadomość potrzeby), Desire (chęć), Knowledge (wiedza), Ability (umiejętności) i Reinforcement (utrwalenie). Każdy krok warto zdiagnozować pytaniami pomocniczymi i skalą 1–5; próg 4/5 oznacza gotowość do przejścia dalej.

- Trzy fazy wdrożenia AI: przygotowanie (definiowanie celów, analiza potrzeb, wybór narzędzia, ocena gotowości zespołu), wdrożenie (szkolenia, warsztaty praktyczne, pilot, wsparcie techniczne, mentorzy) oraz utrzymanie i rozwój (monitoring wskaźników, poprawki, cykliczne szkolenia, relacje z dostawcą).

- Cele i metryki muszą być jasne: przed wdrożeniem określić mierzalne cele (np. skrócenie średniego czasu odpowiedzi o x%, odciążenie konsultantów o y%) oraz wskaźniki monitoringu (satysfakcja klientów, czas odpowiedzi, skuteczność rozwiązywania problemów, wpływ na sprzedaż czy koszty).

- Komunikacja i zaangażowanie są krytyczne: wdrożenia nie odbywają się bez ludzi — konieczne są transparentne komunikaty, prezentacja wizji, dwukierunkowe kanały pytań/odpowiedzi, ankiety i spotkania, aby rozpoznać i adresować obawy pracowników.

- Rola lidera AI: lider (właściciel, menedżer, project manager lub agent zmiany) kreuje wizję, buduje poczucie pilności, odpowiada za zasoby i wsparcie, słucha obaw, organizuje szkolenia, monitoruje postęp i nagradza zaangażowanie. Sponsor (osoba z realną władzę) usuwa przeszkody i zapewnia finansowanie.

- Typowe wyzwania i ryzyka: techniczne (brak specjalistycznego IT, integracja z systemami, jakość danych, ograniczone zasoby finansowe), organizacyjne (opór pracowników, brak czasu na szkolenia, komunikacja w małym zespole, ograniczone możliwości przekwalifikowania) oraz biznesowe (wpływ na relacje z klientami, trudność w mierzeniu efektów, kwestie etyczne i prawne związane z danymi).

- Konkretny proces minimalizowania ryzyka: wybieraj proste i kompatybilne narzędzia, korzystaj z darmowych okresów próbnych, wyznacz lokalnych ekspertów, wdrażaj stopniowo, planuj piloty, mierz efekty i przygotuj plany awaryjne dla istotnych zagrożeń.

### Przykłady

- eBlink — wdrożenie chatbota (studium przypadku)
  Opis przykładu: eBlink to mała firma e‑commerce (~20 pracowników), która zbudowała przewagę na szybkiej, spersonalizowanej obsłudze klienta. Właściciele wdrożyli chatbota autorytarnie i nagle, bez zdefiniowanych celów, bez analizy procesów i bez komunikacji z zespołem. Pracownicy nie zostali przeszkoleni ani włączeni w proces, nie ustalono procedur przejmowania rozmów i nie zdefiniowano wskaźników sukcesu. Konsekwencje: dezorientacja pracowników (role niejasne), błędne przekierowania zapytań (proste zapytania trafiały do ludzi, a złożone były źle obsługiwane przez chatbota), spadek motywacji zespołu i pogorszenie jakości obsługi klienta, mimo że technologia działała.

  Poprawny przebieg (zalecane działania wynikające z modelu ADKAR i faz wdrożenia):
  - Faza przygotowawcza: zidentyfikować konkretne problemy (np. długi czas odpowiedzi w sprawie statusu zamówienia, powtarzające się pytania o rozmiary), ustalić mierzalne cele (skrót czasu odpowiedzi o x%, odciążenie konsultantów o y%), przeanalizować które procesy automatyzować, przygotować budżet i wybrać chatbota pod kątem funkcjonalności i integracji, zaplanować testy.
  - Budowanie świadomości i chęci (ADKAR A i D): zorganizować spotkania dla całego zespołu, materiały informacyjne, ankiety i warsztaty, wyjaśnić wpływ na pracę i korzyści dla pracowników, zidentyfikować agentów zmiany.
  - Wdrożenie (Knowledge i Ability): kompleksowe szkolenia obejmujące konfigurację, dodawanie scenariuszy, monitorowanie i przejmowanie rozmów; warsztaty praktyczne i system mentorów; pilotaż na wybranej grupie klientów/produktów; wsparcie techniczne i kanały zgłaszania uwag.
  - Utrwalenie (Reinforcement): regularne informowanie o postępach, forum/zapaska na uwagi, system nagród i wyróżnień za zaangażowanie, świętowanie małych sukcesów, aktualizacja procedur i regulaminów, cykliczne szkolenia, monitorowanie danych i korekty.

  Przykładowa struktura 5‑slajdowej prezentacji dla zespołu (narzucona w ćwiczeniu):
  1. Tytuł: „Wdrożenie chatbota — analiza wpływu na pracowników i ocena ryzyka” (podtytuł: studium dla zespołu obsługi).
  2. Wpływ na obowiązki: co zmieni chatbot; podkreślenie, że chatbot wspomaga, nie zastępuje; przykład zadań przejmowanych i zadań pozostających ludziom.
  3. Zakres zmiany: kogo dotyczy bezpośrednio i pośrednio (liczba osób, działy).
  4. Bariery kompetencyjne: brak doświadczenia z AI, potrzeba umiejętności analitycznych i miękkich, opór.
  5. Ryzyko niepowodzenia i podsumowanie: identyfikacja ryzyk (brak celów, brak komunikacji, brak szkoleń, nastroje klientów) oraz rekomendacje redukujące ryzyko (komunikacja, szkolenia, wsparcie, otwartość na opinie).

