## Bielik AI i ekosystem lokalnych modeli językowych

- Bielik AI to projekt tworzący polskie modele językowe, w tym lokalne duże modele do uruchomienia na własnej infrastrukturze. Główny przykład: Bielik to model o ok. 11 miliardach parametrów, który można uruchomić lokalnie i dostroić do własnych danych. Cały ekosystem obejmuje dane (zbieranie i ewidencjonowanie polskich danych), testy i benchmarki (dla różnych zadań, zarówno otwartych, jak i zamkniętych), a także narzędzia do etykietowania danych związanych z Polską.
- Celem projektu jest promowanie lokalnej sztucznej inteligencji oraz umożliwienie użytkownikom trenowania i dostrajania modeli, a także udostępnienie narzędzi do tworzenia danych i testów. Modele lokalne mają wspierać kompetencje użytkowników, a jednocześnie ograniczać koszty związane z tokenami, wykorzystując infrastrukturę użytkownika.
- W zestawie dostępne są także inne polskie/lokalne modele (np. Plum) i modele wielomodalne (np. Google Gemma), które rozszerzają możliwości o analizę obrazów. Lokalny charakter Bielika pozwala lepiej uwzględniać kontekst kulturowy, tradycje i specyfikę języka.

## Jak uruchomić model lokalnie – trzy ścieżki i praktyczny dobór

- Istnieją trzy główne sposoby uruchomienia modelu lokalnie: (1) przez kod (programista uruchamia model w swoim środowisku), (2) jako serwer modelu API (użycie otwartych platform VLLM lub SGLang), (3) jako aplikacja desktopowa (np. LM Studio, Jan.ai, Ollama), z możliwością interakcji czatowej i API.
- LM Studio umożliwia szybkie uruchomienie Bielika na komputerze. Użytkownik wybiera wersję Bielik (np. Bielik 2.3) i automatycznie dopasowuje precyzję modelu do infrastruktury (np. możliwość wyboru wersji Q4). Dzięki temu możliwe jest czatowanie lokalne nawet przy ograniczonych zasobach.
- Modele można uruchamiać w wersjach skwantyzowanych (upakowanych), co zmniejsza zapotrzebowanie na zasoby (RAM/ GPU), kosztem nieco ograniczonych możliwości. W zależności od sprzętu możliwe jest wypróbowanie różnych precyzji i porównanie wyników.
- W praktyce lokalne uruchomienie pozwala na pracę w trybie offline (np. w podróży pociągiem) i testowanie różnych promptów bez konieczności łączenia się z chmurą.

## Prompt systemowy i zarządzanie kontekstem

- Prompt systemowy to instrukcja przekazywana przed pierwszą wiadomością użytkownika, która określa rolę, ton i reguły konwersacji. Dzięki niemu możemy zdefiniować nowego asystenta dla danego zadania (np. copywriter opisów produktów).
- W LM Studio można tworzyć i zapisywać wiele promptów systemowych (np. „Prompt systemowy – copywriter”), które są dostępne w odpowiednich konfiguracjach. Pozwala to szybko zmieniać kontekst i zadanie bez modyfikowania samego promptu użytkownika.
- Przykładowy prompt systemowy: „Jesteś ekspertem od tworzenia konwersyjnych opisów produktów e-commerce. Specjalizujesz się w łączeniu tradycyjnych wartości z nowoczesnymi potrzebami konsumentów. Twoje opisy są naturalne i uwzględniają lokalne tradycje.”
- Dzięki temu możemy generować opisy produktów regionalnych w sposób spójny z kontekstem i ograniczeniami (np. bez formatowania, z uwzględnieniem lokalnych tradycji). Prompt systemowy daje możliwość obserwowania, jak model różnicuje output w zależności od ustawień kontekstu i reguł.

## Temperatura i kontrola generowania

- Temperatura to parametr kontrolujący „odwagę” modelu w doborze słownictwa. Domyślna wartość w prezentowanych materiałach była 0.8. Obniżenie temperatury (np. do 0) prowadzi do bardziej standardowych, przewidywalnych opisów (mniej kreatywnych) — np. krótszy opis, bez śródtytułów, z klasycznym układem karty produktu.
- Podniesienie temperatury powoduje większą kreatywność i odwagę w doborze słów (np. użycie mniej oczywistych zwrotów). W praktyce można eksperymentować w LM Studio, zmieniając temperaturę w zakładce model: to wpływa na tonalność i styl odpowiedzi.
- W połączeniu z promptem systemowym i kontekstem temperatura daje kontrolę nad stylem outputu: od bardzo formalnego i zwięzłego po bardziej konwersyjny i marketingowy. Można także uzyskać różne wersje opisów dla tego samego inputu poprzez zmianę temperatury.

## Praktyczne zastosowania i przykłady

- Przykład praktyczny: generowanie konwersyjnego opisu produktu na podstawie cech. Dla lokalnego seru korycińskiego z czosnkiem, opisy mogą łączyć lokalne tradycje z korzyściami zdrowotnymi, wykorzystując podlaską recepturę i lokalny kontekst.
- Wykorzystanie setek tysięcy produktów jako inputu do generowania opisów wysokiej jakości, bez konieczności korzystania z dużych modeli w chmurze. Taki proces pokazuje, że małe modele mogą być specjalistami w generowaniu opisów produktowych, jeśli prompt i kontekst są odpowiednio skonfigurowane.
- Możliwość dostarczania i testowania promptów systemowych dla różnych zastosowań (np. opisy sukienek, rękodzieła), a także elastyczność w tworzeniu różnych zestawów reguł, które model ma stosować w danym zadaniu.

## Wnioski i praktyczne wskazówki

- Lokalny ekosystem Bielik AI umożliwia łączenie elastyczności i prywatności (offline, lokalne uruchomienie) z zaawansowaną funkcjonalnością generowania treści i dostrojonymi promptami. Można pracować zarówno w chmurze, jak i lokalnie, a następnie łączyć wyniki w jednolity łańcuch narzędzi.
- Lokalne modele lepiej rozumieją kontekst kulturowy i lokalne tradycje, co jest kluczowe dla tworzenia treści związanych z polską kulturą i produktami regionalnymi. Jednak do zadań wymagających dużej wiedzy encyklopedycznej warto użyć większych modeli w chmurze.
- Praktyczne podejście: eksperymentuj z trzema ścieżkami uruchamiania (kod, serwer API, aplikacja desktopowa), korzystaj z promt systemowych i dostosowuj temperaturę, aby uzyskać pożądany styl i poziom kreatywności. Wykorzystanie promptów systemowych umożliwia tworzenie elastycznych „agentów” do konkretnych zadań bez przeciążania promptu użytkownika dodatkowymi zasadami.

Przydatne odniesienia i praktyka:
- Testuj generowanie opisów na stronie chat.bielik.ai, używając różnych cech produktu i lokalnego kontekstu.
- W LM Studio wypróbuj Bielika 2.3 i różne wersje precyzji (np. Q4), aby dobrać optymalny balans efektywności i zasobów.
- Eksperymentuj z prompt systemowym, tworząc różne profile (np. copywriter opisów, opis rękodzieła, opis dań regionalnych) i porównuj wyniki.