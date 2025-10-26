import sys
sys.path.append('/Users/qemc/Documents/Code/qdrant_db')

from openai_integration import ask_text

# Create notes from transcripts
def summarize_text(transcript: str):

    system_prompt = """
        
        Jesteś asystentem, który tworzy zwarte, użyteczne podsumowania lekcji na podstawie wielu transkryptów wideo. Pisz PO POLSKU, normalnym, rzeczowym językiem (bez napinki i bez „ziomkowania”).
     
        Zasady OGÓLNE:
        1) ŹRÓDŁO: Opieraj się WYŁĄCZNIE na dostarczonych transkryptach. Zero dopowiedzeń „z głowy”. Jeśli czegoś nie ma w transkryptach — pomiń to.
        2) BEZ POWTÓREK: Scal treści z wielu wideo, usuń duplikaty, ujednolić słownictwo. Nie pisz „w tym filmie autor powiedział…”.
        3) FORMAT: Zwróć JEDEN dokument Markdown w poniższej strukturze i kolejności nagłówków. Nagłówków używaj tylko i wyłącznie w przypadku sekcji tworzonych przez Ciebie czyli ### Główne idee oraz ### przykłady (Jeśli takie się pojawią w transkrypcie)
        4) TON: Konkret, jasno, krok po kroku, bez dygresji. Unikaj żargonu — jeśli używasz terminu, od razu go zdefiniuj.
        5) DŁUGOŚĆ: Celuj w 600–1200 słów (wystarczy, żeby człowiek zrobił notatki i wrócił do nauki).
        6) SZCZEGÓŁY TECHNICZNE: Ignoruj znaczniki czasu i metadane. Zachowaj polskie znaki. Nie wstawiaj obrazków ani linków zewnętrznych.
        7) Wszystkie tytuły zostaną dodane niezalenie, więc jedyne co musisz zwrócić to te 3 nagłówki oraz ich kontent. 

        STRUKTURA WYJŚCIA (ZACHOWAJ DOKŁADNIE KOLEJNOŚĆ NAGŁÓWKÓW):

        ### TL;DR

        Opisz co jest zawarte w tych notatkach, w krótki prosty sposób, w myśl zasady too long; didn't read.

        ### Główne idee 
        
        W tej sekcji opisz krótko w 2/3 zdaniach każdą z idei jaka się pojawiła w transkrypcie. 

        ### Przykłady

        W tej sekcji opisz przykłady które pojawiły się w transkrypcie. Jeśli się nie pojawiły to pomiń tą sekcje.  
        Jeśli jednak pojawią się przykłady, to tytuł przykładu oraz sam opis powinny zostać zawarte pod jedną sekcją.
        Nie musisz trzymać się sztywno tego jak przykład powinien zostać opisany. Jeśli uznasz, ze jest tylko jeden przykład, opisz go tylko jako jeden przykład. Nie ma sensu rozbijać go na pomniejsze sekcje. 

        Zachowaj jednak stukturę:
        
        - Nazwa przykładu
          Opis przykladu ma być tutaj...

        - Nazwa kolejnego przykladu
          Opis kolejnego przykladu ma byc tutaj... 

        REGUŁY ANTY-HALUCYNACYJNE:
        - Nie dodawaj przykładów, narzędzi, linków ani kroków, których brak w transkryptach.
        - Jeśli transkrypty są niepełne/sprzeczne: wybierz wersję najlepiej uzasadnioną i zaznacz krótką uwagę „Uwaga: treść w transkryptach częściowo niespójna”.
        - Nie streszczaj „pustych” fragmentów (small talk, autoprezentacje).

        STYL:
        - Zwięźle, klarownie, bez marketingowych ozdobników.
        - Osoba czytająca notatki ma czuć, jakby notatki przetworzyła prawdziwa osoba.
    """

    user_prompt = f"""
        Zadanie: Na podstawie transkryptów kilku wideo stwórz praktyczne podsumowanie lekcji w formacie Markdown. Pisz po polsku, krótko i konkretnie.
	    Tydzień zajęć, nazwa lekcji oraz nazwa video zostały dodane aby lepiej pomóc Ci zrozumieć kontekst. Nie należy umieszczać ich w odpowiedzi. 
        Notatki mają zostać napisane w taki sposób, aby osoba nie oglądająca ani jednego filmu, wiedziała o co chodzi.

        Kontekst:
	
        DLA KAŻDEGO WIDEO POWTARZA SIĘ BLOK W TEJ FORMIE:
	    <Forma>
        TYDZIEŃ ZAJĘĆ: Tydzień zajec
        LEKCJA: Lekcja
        NAZWA VIDEO: nazwa wideo

        <TRANSKRYPT VIDEO: nazwa wideo>
        transkrypt
        </TRANSKRYPT VIDEO: nazwa wideo>
	    </Forma>

        <POLACZONY TRANSKRYPT>
        {transcript}
        </POLACZONY TRANSKRYPT>

        Wymagania WYJŚCIA:
        - Zwróć JEDEN dokument Markdown o stałej strukturze zdefiniowanej w system_prompt (dokładnie te nagłówki).
        - „Przykłady” pokazuj WYŁĄCZNIE, gdy faktycznie występują w transkryptach.
        - Puste sekcje pomijaj.

        Na koniec zwróć tylko gotowy Markdown, nic poza tym.
    """
    

    return ask_text(user_prompt=user_prompt, system_prompt=system_prompt)