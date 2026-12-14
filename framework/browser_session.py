import os

from playwright.sync_api import sync_playwright


class BrowserSession:
    """Singleton da sessão de teste: um único Playwright + browser por execução do Behave.

    Padrão de teste: Singleton evita abrir/fechar o Chromium a cada cenário (mais rápido,
    estado único e controlado). O isolamento continua por cenário via new_page(), que cria
    um browser context novo.
    """

    _instance = None

    @classmethod
    def get_instance(cls):
        # Lazy: só arranca o browser no primeiro uso.
        if cls._instance is None:
            cls._instance = cls()
        return cls._instance

    def __init__(self):
        headless = os.getenv("HEADLESS", "false").lower() in {"1", "true", "yes"}
        self._playwright = sync_playwright().start()
        self._browser = self._playwright.chromium.launch(
            headless=headless,
            slow_mo=int(os.getenv("SLOW_MO", "150")),
        )

    def new_page(self):
        """Devolve (browser_context, page) novos, para isolar cada cenário."""
        browser_context = self._browser.new_context()
        page = browser_context.new_page()
        page.set_default_timeout(15000)
        return browser_context, page

    @classmethod
    def shutdown(cls):
        if cls._instance is not None:
            cls._instance._browser.close()
            cls._instance._playwright.stop()
            cls._instance = None
