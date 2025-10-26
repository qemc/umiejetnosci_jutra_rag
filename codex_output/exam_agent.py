from __future__ import annotations
import sys
import json
import re
import os
import time
import random
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

from dotenv import load_dotenv
from playwright.sync_api import (
    Browser,
    Locator,
    Page,
    Playwright,
    TimeoutError,
    sync_playwright,
)
from AI_utils.openai_integration import ask_text
from codex_output.qdrant_queries import QueryEngine, RetrievedChunk, build_engine_from_env


BRAVE_EXECUTABLE = os.getenv("BRAVE_EXECUTABLE")
SYS_PATH = Path(os.getenv('SYS_PATH'))
sys.path.append(SYS_PATH)

@dataclass
class ExamConfig:
    login_url: str
    email: str
    password: str
    schedule_title: str
    lesson_label: str
    course_name: Optional[str] = None
    play_button_text: str = "Odtwórz"
    start_button_text: str = "Rozpocznij"
    next_button_text: str = "Następne"
    finish_button_text: str = "Zakończ"
    qdrant_limit: int = 5
    llm_model: str = "gpt-5-mini"
    max_questions: int = 80

    @classmethod
    def from_env(
        cls,
        *,
        schedule_title: str,
        lesson_label: str,
        course_name: Optional[str] = None,
    ) -> "ExamConfig":
        project_root = Path(__file__).resolve().parent.parent
        dotenv_path = project_root / ".env"
        if dotenv_path.exists():
            load_dotenv(dotenv_path=dotenv_path)

        login_url = os.getenv("LOGIN_URL")
        email = os.getenv("USERNAME")
        password = os.getenv("PASSWORD")

        if not all([login_url, email, password]):
            raise RuntimeError("LOGIN_URL, USERNAME, and PASSWORD must be set in .env")

        return cls(
            login_url=login_url,
            email=email,
            password=password,
            schedule_title=schedule_title,
            lesson_label=lesson_label,
            course_name=course_name,
        )


def login_and_prepare_browser(config: ExamConfig) -> Tuple[Playwright, Browser, Page]:
    playwright = sync_playwright().start()
    browser: Browser = playwright.chromium.launch(
        headless=False,
        executable_path=BRAVE_EXECUTABLE,
        args=[
            "--disable-blink-features=AutomationControlled",
            "--disable-extensions",
            "--no-sandbox",
            "--disable-dev-shm-usage",
        ],
    )

    context = browser.new_context()
    context.set_default_timeout(30000)
    context.set_default_navigation_timeout(45000)
    page = context.new_page()

    page.goto(config.login_url, wait_until="domcontentloaded", timeout=30000)
    page.wait_for_load_state("networkidle", timeout=20000)
    _accept_cookies_if_present(page)
    _perform_login(page, config.email, config.password)
    page.wait_for_load_state("networkidle", timeout=20000)
    return playwright, browser, page


def _accept_cookies_if_present(page: Page) -> None:
    selectors = [
        "#CybotCookiebotDialogBodyLevelButtonLevelOptinAllowAll",
        "#CybotCookiebotDialogBodyButtonAccept",
        "[id*='CybotCookiebot'][id*='Accept']",
        "[id*='cookie'][id*='accept']",
        "button[data-cy='accept-all']",
        "button:has-text('Accept')",
        "button:has-text('Accept all cookies')",
        "button:has-text('Zaakceptuj wszystkie')",
        "button:has-text('Akceptuję')",
    ]
    for selector in selectors:
        try:
            candidate = page.locator(selector).first
            if candidate.count() and candidate.is_visible():
                candidate.click(timeout=3000)
                page.wait_for_timeout(500)
                return
        except Exception:
            continue


def _perform_login(page: Page, email: str, password: str) -> None:
    email_locators = [
        "#login-form-user-email",
        "input[type='email']",
        "input[name='email']",
        "input[name='user-email']",
    ]
    password_locators = [
        "#login-form-user-password",
        "input[type='password']",
        "input[name='password']",
        "input[name='user-password']",
    ]
    login_button_locators = [
        "button:has-text('Zaloguj się')",
        "button[type='submit']",
        "input[type='submit']",
    ]

    _fill_first_visible(page, email_locators, email)
    _fill_first_visible(page, password_locators, password)
    time.sleep(0.5)
    _click_first_visible(page, login_button_locators)


def _fill_first_visible(page: Page, selectors: Sequence[str], value: str) -> None:
    for selector in selectors:
        try:
            locator = page.locator(selector).first
            if locator.count() and locator.is_visible():
                locator.fill(value)
                return
        except Exception:
            continue
    raise RuntimeError(f"Unable to fill field for selectors: {selectors}")


def _click_first_visible(page: Page, selectors: Sequence[str]) -> None:
    for selector in selectors:
        try:
            locator = page.locator(selector).first
            if locator.count() and locator.is_visible():
                locator.click()
                return
        except Exception:
            continue
    raise RuntimeError(f"Unable to click element for selectors: {selectors}")


class ExamAgent:
    def __init__(self, config: ExamConfig, query_engine: Optional[QueryEngine] = None) -> None:
        self.config = config
        self.query_engine = query_engine or build_engine_from_env(llm_model=config.llm_model)

    def run(self) -> None:
        playwright: Optional[Playwright] = None
        browser: Optional[Browser] = None
        try:
            playwright, browser, page = login_and_prepare_browser(self.config)
            self._navigate_to_exam(page)
            self._launch_exam(page)
            self._solve_exam(page)
        finally:
            if browser:
                try:
                    browser.close()
                except Exception:
                    pass
            if playwright:
                playwright.stop()

    def _navigate_to_exam(self, page: Page) -> None:
        self._wait_for_schedule_container(page)
        section = self._find_section(page, self.config.schedule_title)
        self._ensure_section_expanded(page, section)
        try:
            page.wait_for_selector(
                ".single-period__course-item",
                state="visible",
                timeout=15000,
            )
        except TimeoutError:
            print("⚠️ Nie znaleziono elementów kursu w tej sekcji po 15 s.")
        if self.config.course_name:
            course = (
                section.locator(".single-period__course-item")
                .filter(has_text=self.config.course_name)
                .first
            )
        else:
            course = section.locator(".single-period__course-item").first
        if not course.count():
            available = section.locator(".single-period__course-item")
            titles: List[str] = []
            for idx in range(min(available.count(), 10)):
                try:
                    text = available.nth(idx).inner_text().strip()
                except Exception:
                    text = "<błąd odczytu>"
                titles.append(text)
            print("❗ Nie znaleziono kursu w sekcji.")
            if titles:
                print("Dostępne kursy w sekcji to:")
                for entry in titles:
                    print(f"  - {entry}")
            else:
                print("Brak widocznych elementów kursów.")
            raise RuntimeError("Nie znaleziono kursu w wybranej sekcji.")
        course.scroll_into_view_if_needed()

        start_button = course.locator(f"button:has-text('{self.config.start_button_text}')").first
        if not start_button.count():
            raise RuntimeError("Nie znaleziono przycisku rozpoczynającego kurs.")
        start_button.scroll_into_view_if_needed()
        link_wrapper = start_button.locator("xpath=ancestor::a[1]").first
        click_target = link_wrapper if link_wrapper.count() else start_button
        try:
            with page.expect_navigation(wait_until="domcontentloaded", timeout=30000):
                click_target.click()
        except TimeoutError:
            click_target.click()
        page.wait_for_timeout(750)
        page.wait_for_load_state("networkidle", timeout=20000)
        page.wait_for_timeout(750)

    def _launch_exam(self, page: Page) -> None:
        lesson_card = self._find_lesson_card(page)
        play_button = lesson_card.locator(f"button:has-text('{self.config.play_button_text}')").first
        play_button.scroll_into_view_if_needed()
        try:
            with page.expect_navigation(wait_until="domcontentloaded", timeout=30000):
                play_button.click()
        except TimeoutError:
            play_button.click()
        page.wait_for_timeout(1000)
        try:
            page.wait_for_selector(".client-exam-start", timeout=20000)
        except TimeoutError:
            page.wait_for_timeout(1000)
        page.wait_for_load_state("networkidle", timeout=20000)

        start_button_locator = page.locator(
            f"button:has-text('{self.config.start_button_text}')"
        ).locator(":visible")
        if not start_button_locator.count():
            page.wait_for_timeout(1000)
            start_button_locator = page.locator(
                f"button.wit-button--primary:has-text('{self.config.start_button_text}')"
            ).locator(":visible")
        start_button = start_button_locator.first
        if start_button.count():
            start_button.scroll_into_view_if_needed()
            start_button.click()
            page.wait_for_timeout(500)
            try:
                page.wait_for_selector(".client-exam-question__title", timeout=15000)
            except TimeoutError:
                if not page.locator(".client-exam-question__title").count():
                    raise RuntimeError(
                        "Nie znaleziono aktywnego egzaminu ani przycisku startowego; "
                        "sprawdź, czy egzamin został uruchomiony."
                    )
        else:
            page.wait_for_timeout(1000)
            if not page.locator(".client-exam-question__title").count():
                raise RuntimeError("Nie znaleziono przycisku startowego egzaminu.")

    def _solve_exam(self, page: Page) -> None:
        previous_question = ""
        for question_index in range(self.config.max_questions):
            print(f"\n=== Rozpoczynam obsługę pytania #{question_index + 1} ===")
            question_data = self._wait_for_question_block(page, timeout_ms=25000)
            if question_data is None:
                print("❗ Nie odnaleziono kolejnego pytania – prawdopodobnie egzamin zakończony.")
                return
            question_locator, question_text = question_data
            question_locator.scroll_into_view_if_needed()
            current_step = self._get_progress_step(page)
            print(f"\n--- Pytanie {question_index + 1} --- (krok {current_step})")
            print(question_text)
            if question_text == previous_question:
                print("⚠️ Pytanie odpowiada poprzedniemu – oczekiwanie na zmianę.")
                if self._wait_for_question_change(page, question_text, current_step):
                    question_data = self._wait_for_question_block(page, timeout_ms=20000)
                    if question_data is None:
                        print("❗ Nie znaleziono nowego pytania po odświeżeniu – kończę.")
                        return
                    question_locator, question_text = question_data
                    question_locator.scroll_into_view_if_needed()
                    current_step = self._get_progress_step(page)
                    print(f"Nowe pytanie: {question_text} (krok {current_step})")
                else:
                    print("⚠️ Brak zmiany pytania – kontynuuję próbę.")

            answer_nodes = question_locator.locator(".client-exam-question__answer:visible")
            answer_count = answer_nodes.count()
            wait_deadline = time.monotonic() + 5
            while answer_count == 0 and time.monotonic() < wait_deadline:
                time.sleep(0.2)
                answer_count = answer_nodes.count()
            if not answer_count:
                print("❗ Brak odpowiedzi do wyboru mimo odczekania 5 s – przerywam.")
                break
            answers = [
                answer_nodes.nth(idx).locator(".client-exam-question__answer-text").inner_text().strip()
                for idx in range(answer_count)
            ]

            type_locator = question_locator.locator(".client-exam-question__type span:visible")
            type_text = type_locator.inner_text().strip() if type_locator.count() else ""
            is_multi = "wielokrotny" in type_text.lower()

            retrieved: Sequence[RetrievedChunk]
            try:
                retrieved = self.query_engine.search(question_text)[: self.config.qdrant_limit]
            except Exception as exc:
                print(f"⚠️ Błąd podczas pobierania kontekstu z Qdrant: {exc}")
                retrieved = []
            chosen = self._choose_answers(question_text, answers, retrieved, is_multi)

            self._apply_answers(answer_nodes, chosen)
            page.wait_for_timeout(300)

            if not self._advance_to_next_question(page, question_text, current_step):
                print("❗ Nie udało się przejść do kolejnego pytania – kończę.")
                return
            previous_question = question_text

    def _choose_answers(
        self,
        question: str,
        answers: Sequence[str],
        context_chunks: Sequence[RetrievedChunk],
        is_multi: bool,
    ) -> List[int]:
        context_text = self._format_context(context_chunks)
        answer_block = "\n".join(f"{idx + 1}. {text}" for idx, text in enumerate(answers))
        print("\n=== Dane wejściowe dla LLM ===")
        print(f"Pytanie: {question}")
        print("Odpowiedzi:")
        for idx, text in enumerate(answers, start=1):
            print(f"  {idx}. {text}")
        print(f"Czy wybór wielokrotny: {'tak' if is_multi else 'nie'}")
        print("Kontekst:")
        print(context_text if context_text else "(brak)")
        system_prompt = (
            "Jesteś ekspertem rozwiązującym test jednokrotnego lub wielokrotnego wyboru. "
            "Analizuj pytanie i możliwe odpowiedzi korzystając z dostarczonego kontekstu. "
            "Zwróć wyłącznie JSON w formacie "
            '{"selected_indexes": [<lista indeksów>], "explanation": "krótkie uzasadnienie po polsku"}. '
            "Indeksy odpowiedzi są numerowane od 1. Jeśli nie masz pewności, wskaż najbardziej prawdopodobną opcję."
        )
        user_prompt = (
            f"Pytanie: {question}\n"
            f"Czy wybór jest wielokrotny: {'tak' if is_multi else 'nie'}\n"
            f"Odpowiedzi:\n{answer_block}\n\n"
            f"Kontekst:\n{context_text}"
        )
        try:
            response = ask_text(
                user_prompt=user_prompt,
                system_prompt=system_prompt,
                model=self.config.llm_model,
            ).strip()
        except Exception:
            response = ""

        try:
            payload = json.loads(response)
            indexes = payload.get("selected_indexes", [])
            explanation = payload.get("explanation")
            print("Odpowiedź LLM:", response)
            if isinstance(indexes, list) and indexes:
                zero_based = [max(0, min(len(answers) - 1, int(idx) - 1)) for idx in indexes]
                one_based = [idx + 1 for idx in zero_based]
                print(f"Wybrane odpowiedzi (1-based): {one_based}")
                if explanation:
                    print(f"Uzasadnienie: {explanation}")
                return sorted(set(zero_based))
            else:
                print("LLM nie zwrócił poprawnych indeksów, używam wartości domyślnej.")
        except Exception:
            print("Nie udało się sparsować odpowiedzi LLM, używam wartości domyślnej.")

        return [0] if answers else []

    def _apply_answers(self, answers_locator: Locator, indexes: Sequence[int]) -> None:
        for idx in indexes:
            candidate = answers_locator.nth(idx)
            if candidate.count():
                candidate.click()
                time.sleep(random.uniform(0.2, 0.6))

    def _format_context(self, chunks: Sequence[RetrievedChunk]) -> str:
        parts: List[str] = []
        for idx, chunk in enumerate(chunks, start=1):
            payload = chunk.payload or {}
            header = (
                f"[{idx}] tydzień={payload.get('week')} lekcja={payload.get('lesson')} "
                f"wideo={payload.get('video_name')} fragment={payload.get('chunk_index')} "
                f"score={chunk.score if chunk.score is not None else 'n/a'}"
            )
            parts.append(f"{header}\n{chunk.text.strip()}")
        return "\n\n".join(parts) if parts else "Brak dodatkowego kontekstu."

    def _click_button_if_visible(self, page: Page, label: str) -> bool:
        locator = page.locator(f"button:has-text('{label}')")
        candidate = locator.locator(":visible").first
        if candidate.count():
            candidate.scroll_into_view_if_needed()
            candidate.click()
            page.wait_for_timeout(random.randint(150, 350))
            return True
        return False

    def _advance_to_next_question(
        self,
        page: Page,
        current_question: str,
        current_step: Optional[int],
    ) -> bool:
        for attempt in range(3):
            if self._click_button_if_visible(page, self.config.next_button_text):
                print(f"👉 Kliknięto 'Następne' (próba {attempt + 1}).")
                if self._wait_for_question_change(page, current_question, current_step):
                    print("✅ Wykryto zmianę pytania.")
                    return True
                print("⚠️ Nie wykryto zmiany pytania – czekam chwilę i próbuję ponownie.")
                page.wait_for_timeout(600 + attempt * 400)
                continue
            break
        if self._click_button_if_visible(page, self.config.finish_button_text):
            print("👉 Kliknięto 'Zakończ' – kończę egzamin.")
            return False
        if self._wait_for_question_change(page, current_question, current_step):
            print("✅ Pytanie zmieniło się bezpośrednio po oczekiwaniu.")
            return True
        print("🚫 Nie udało się wymusić przejścia do kolejnego pytania.")
        return False

    def _wait_for_question_change(
        self,
        page: Page,
        previous_question: str,
        previous_step: Optional[int],
    ) -> bool:
        deadline = time.monotonic() + 12
        last_log = 0.0
        while time.monotonic() < deadline:
            new_step = self._get_progress_step(page)
            if (
                previous_step is not None
                and new_step is not None
                and new_step != previous_step
            ):
                return True
            current_text = self._extract_question_text(page)
            if current_text is None:
                return True
            if current_text != previous_question:
                return True
            now = time.monotonic()
            if now - last_log > 2:
                print(f"... oczekiwanie na zmianę pytania (step={new_step}, tekst='{current_text[:50]}...')")
                last_log = now
            time.sleep(0.3)
        print("Timeout podczas oczekiwania na zmianę pytania.")
        return False

    def _extract_question_text(self, page: Page) -> Optional[str]:
        locator = page.locator(".client-exam-question__title:visible").first
        if not locator.count():
            return None
        try:
            return locator.inner_text().strip()
        except Exception:
            return None

    def _wait_for_question_block(
        self,
        page: Page,
        *,
        timeout_ms: int,
    ) -> Optional[Tuple[Locator, str]]:
        deadline = time.monotonic() + timeout_ms / 1000.0
        while time.monotonic() < deadline:
            question_container = page.locator(".client-exam-question:visible").first
            if question_container.count():
                title_locator = question_container.locator(".client-exam-question__title:visible").first
                if title_locator.count():
                    try:
                        question_text = title_locator.inner_text().strip()
                        if question_text:
                            return question_container, question_text
                    except Exception:
                        pass
            if page.locator(".client-exam-result, .client-exam-summary").count():
                print("Otrzymano ekran podsumowania egzaminu.")
                return None
            time.sleep(0.3)
        print("Timeout podczas oczekiwania na kontener pytania.")
        return None

    def _get_progress_step(self, page: Page) -> Optional[int]:
        label = page.locator(".client-exam-full__step-labels:visible").first
        if not label.count():
            return None
        try:
            text = label.inner_text().strip()
        except Exception:
            return None
        match = re.match(r"(\d+)", text)
        if not match:
            return None
        try:
            return int(match.group(1))
        except ValueError:
            return None

    def _find_section(self, page: Page, title: str) -> Locator:
        page.wait_for_selector("div.single-period", timeout=20000)
        for _ in range(6):
            section = page.locator("div.single-period").filter(
                has=page.locator("h2.single-period__title").filter(has_text=title)
            )
            if section.count():
                target = section.first
                target.scroll_into_view_if_needed()
                return target
            page.mouse.wheel(0, 600)
            page.wait_for_timeout(500)
        raise RuntimeError(f"Nie znaleziono sekcji planu o tytule: {title}")

    def _find_lesson_card(self, page: Page) -> Locator:
        try:
            page.wait_for_selector(".client-course-thumbnail__text", timeout=20000)
        except TimeoutError:
            pass
        for _ in range(8):
            card = (
                page.locator(".client-course-thumbnail__text")
                .filter(has_text=self.config.lesson_label)
                .first
            )
            if card.count():
                card.scroll_into_view_if_needed()
                page.wait_for_timeout(300)
                return card
            page.mouse.wheel(0, 600)
            page.wait_for_timeout(500)
        raise RuntimeError("Nie znaleziono karty egzaminu odpowiadającej wskazanej lekcji.")

    def _ensure_section_expanded(self, page: Page, section: Locator) -> None:
        try:
            arrow = section.locator(".single-period__arrow").first
            classes = arrow.get_attribute("class") or ""
            if "single-period__arrow--up" in classes.split():
                return
        except Exception:
            pass
        header = section.locator(".single-period__header").first
        header.scroll_into_view_if_needed()
        header.click()
        try:
            section.locator(".single-period__content").wait_for(state="visible", timeout=5000)
        except TimeoutError:
            page.wait_for_timeout(500)

    def _wait_for_schedule_container(self, page: Page) -> None:
        try:
            page.wait_for_selector(".client-study-schedules", timeout=20000)
        except TimeoutError:
            page.wait_for_timeout(1000)


def run_exam_agent(
    *,
    schedule_title: str,
    lesson_label: str,
    course_name: Optional[str] = None,
) -> None:
    config = ExamConfig.from_env(
        schedule_title=schedule_title,
        lesson_label=lesson_label,
        course_name=course_name,
    )
    agent = ExamAgent(config)
    agent.run()


__all__ = ["ExamConfig", "ExamAgent", "run_exam_agent"]


if __name__ == "__main__":
    run_exam_agent(
        schedule_title="Egzamin końcowy",
        lesson_label="Egzamin końcowy",
        course_name=None,
    )
