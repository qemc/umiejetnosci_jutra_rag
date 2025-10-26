## Definicja i różnica między agentami AI a tradycyjną automatyzacją

- Współczesny agent AI to autonomiczny system, który realizuje złożony cel poprzez samodzielne rozbijanie go na mniejsze zadania i wykonywanie ich w elastycznej, powtarzalnej pętli działania. (03:19-03:32)
- Automatyzacja (workflow/autopilot) działa jak autopilot: wykonuje sztywno listę kroków i realizuje jedynie konkretny, zdefiniowany task; w odróżnieniu od agenta nie potrafi adaptować się do zmiennych okoliczności. (02:12-02:27, 02:34-02:41)
- Agent AI nie posiada świadomości; to zaawansowane algorytmy zaprojektowane do planowania, rozumienia kontekstu i decyzji, a nie „myślący” byt. (03:42-04:05)
- Kluczowa różnica w praktyce: agent jest proaktywny i dąży do celu samodzielnie, podczas gdy asystent (na poziomie inicjowania zadań) pozostaje bardziej reaktywny, wykonywując polecenia. (09:36-09:45)
- Wyzwania projektowe obejmują bezpieczeństwo i koszty, np. prompt injection, ryzyko halucynacji i konieczność aktualizacji wiedzy. (08:16-09:22)

## Pętla agentowa: planowanie, działanie, obserwacja, powtórz

- Etap planowania i refleksji: agent analizuje cel oraz stan otoczenia; myśli, jaki powinien być następny krok i jak podzielić problem na kawałki. (05:15-05:32)
- Etap działania: wykonuje konkretny krok z planu, często wywołując narzędzie (np. Google Analytics, zapisanie pliku). (05:38-05:43)
- Etap obserwacji: analizuje wynik działania, sprawdza, czy wszystko się udało i czego nowego się dowiedział. (05:51-05:59)
- Etap powtórzenia: wraca do planowania i kontynuuje cykl, aż cel główny zostanie osiągnięty. (06:02-06:09)
- Ta prosta pętla – myśl, działaj, obserwuj – jest silnikiem autonomii agentów. (06:18)

## Rola asystentów AI vs agentów: rola LLM, baza wiedzy i narzędzia; ryzyko i praktyki

- Asystent AI opiera się na dużym modelu językowym (LLM) i pełni rolę specjalisty z ograniczoną autonomią, korzystając z wybranej wiedzy i narzędzi. Współpraca polega na tworzeniu precyzyjnych instrukcji; jakość odpowiedzi zależy od jakości poleceń. (06:29-07:32)
- W praktyce asystent z bazy wiedzy firmowej jest skuteczny, jeśli baza jest aktualna; przestarzałe źródła prowadzą do błędów (garbage in, garbage out). (07:57-08:03)
- Kluczowy mechanizm ograniczający ryzyko to grounding odpowiedzi w konkretnych źródłach i weryfikacja krytycznych danych. (08:34-08:51)
- Bezpieczeństwo i koszty wymuszają wysokie standardy ochrony danych oraz monitorowanie kosztów operacyjnych; asystenci są podatni na prompt injection – trzeba bronić ich przed manipulacją. (08:51-09:22)
- W kontekście decyzji o krytycznym znaczeniu, warto stosować human in the loop: człowiek zatwierdza istotne decyzje, aby utrzymać kontrolę nad agentem. (16:16-16:22)

## Przegląd praktycznych przykładów i narzędzi Google (Jules, Deep Research Agent, Mariner, Astra) oraz ekosystemu agentów

- Jules (autonomiczny inżynier): po zdefiniowaniu celu agent planuje, pisze kod, uruchamia testy i sam naprawia błędy; wewnętrzny mechanizm oceny to „krytyk” oceniający pracę przed człowiekiem. Przykład celu: dodaj funkcjonalność logowania przez konto Google; cele mogą obejmować migrację baz danych użytkowników lub optymalizację zapytań w celu przyspieszenia działania panelu. (01:02-01:32, 01:32-01:37, 01:17)
- Deep Research Agent: potrafi podzielić złożony problem na mniejsze pytania, przeszukiwać setki źródeł, syntezować informacje i generować spójny raport. (01:34-02:04)
- Mariner: agent do zadań online; działa w trzech krokach: zaplanuj, działaj, ucz. Posiada funkcję naucz i powtórz – agent może zapamiętać proces i powtórzyć go w przyszłości. Przykłady zastosowań: znajdź oferty pracy dla analityka danych w Warszawie; zbierz dane o cenach pięciu produktów u trzech największych konkurentów. (02:12-02:54, 02:39-02:47)
- Astra: „partner AI” łączący funkcje w czasie rzeczywistym, bez opóźnień; proaktywna pamięć – podpowiada kontekst na podstawie wcześniejszych obserwacji; demonstruje naturalność i brak opóźnienia w interakcji. (02:56-03:50)
- ADK (Agent Development Kit), A2A (Agent to Agent) i MCP (Model Context Protocol): ADK to zestaw gotowych modułów i narzędzi przyspieszających budowę agentów; A2A to architektura współpracy wielu agentów; MCP to otwarty standard łączący agenty z narzędziami, bazami danych i aplikacjami – tworzy wspólny język komunikacji zamiast indywidualnych integracji. (12:36-12:51, 12:51-13:33, 13:33-13:51)
- Agentspace i Firebase Studio: Agenciespace to zintegrowane środowisko do budowy, zarządzania i uruchamiania wielu agentów; Firebase Studio to środowisko praktyczne, w którym zbudujemy i uruchomimy pierwszego agenta. (14:05-14:15, 14:41-14:52)
- Ogólna idea: w Google widzimy flotę agentów o różnych specjalizacjach – od Julesa i Deep Research, poprzez Marinera, aż po Astra – z fundamentem w ADK, A2A i MCP, a całość operuje w ramach platformy Agentspace, z praktyką uruchamianą w Firebase Studio. (03:52-04:01, 04:01-04:17)

## Ryzyko, ograniczenia i praktyki bezpiecznego używania agentów

- Centralnym wyzwaniem jest paradoks autonomii i kontroli: im więcej swobody, tym potężniejszy agent, ale rośnie ryzyko nieprzewidzianych działań etycznych lub szkodliwych. Konieczne są twarde ograniczenia i człowiek w pętli dla decyzji krytycznych. (15:25-16:16)
- Bezpieczeństwo i prompt injection: atakujący może próbować przejąć agenta złośliwym poleceniem; trzeba chronić agentów przed manipulacją i stosować mechanizmy obronne. (16:21-16:35)
- Odpowiedzialność i ataki denial of wallet: kto ponosi winę za kosztowny błąd; rośnie potrzeba limitów budżetowych i mechanizmów wykrywających nietypową aktywność. (16:53-17:32)
- Halucynacje i weryfikacja danych: LLM-y mogą generować błędne informacje; grounding i weryfikacja krytycznych danych są niezbędne. (08:30-08:51)
- Złożone systemy wieloma agentami wymagają odpowiedniego zarządzania, monitorowania i bezpiecznej infrastruktury, aby nie dopuścić do utraty kontroli nad procesem. (12:04-14:15)

## Kluczowe wnioski

- Agent AI to nie tylko narzędzie wykonawcze, to autonomiczny „kapitan” realizujący złożone cele poprzez samodzielne planowanie i iteracyjną pętlę działania. Autopilot to sztywna lista kroków; agent dąży do celu samodzielnie. (02:41-03:32, 18:55-19:03)
- Kluczowy mechanizm działania agenta to pętla: planowanie i refleksja, działanie, obserwacja i powtórzenie – pozwalają mu adaptować się do zmian i samodzielnie prowadzić proces w kierunku celu. (05:15-06:09)
- Skuteczne wykorzystanie agentów wymaga precyzyjnych poleceń (dla asystentów) oraz odpowiedniego zarządzania wiedzą, narzędziami i kontekstem (dla agentów); to wpływa na jakość wyników i redukcję ryzyka. (07:21-07:32, 08:34-08:51)
- Ekosystem narzędzi i standardów (ADK, A2A, MCP, Agentspace) umożliwia budowanie, integrację i koordynację wielu agentów, a jednocześnie podkreśla, że praktyka wymaga zarządzania bezpieczeństwem, kosztami i odpowiedzialnością. (12:36-13:51, 14:05-14:15)
- W praktyce firmy implementują różne specjalizacje agentów (Jules, Deep Research Agent, Mariner, Astra), które pokazują potencjał do rozwiązywania złożonych problemów biznesowych, od deweloperskich po analityczne i operacyjne. (01:02-04:01)

Jeśli chcesz, mogę rozwinąć któryś z tematów (np. dodać krótkie schematy kroków dla własnego procesu budowy agenta w ADK) lub doprecyzować sekcje pod konkretną organizację/zespoły.