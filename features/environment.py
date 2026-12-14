
from pathlib import Path

from framework.dsl import DSL
from framework.browser_session import BrowserSession
from framework.log_system import LogSystem
from framework.page_factory import PageFactory


REPORTS_DIR = Path("reports")


def before_all(context):
    # Inicializa a sessão do navegador (Singleton)
    BrowserSession.get_instance()


def after_all(context):
    # Encerra a sessão do navegador
    BrowserSession.shutdown()


def before_scenario(context, scenario):
    # Cria a pasta de relatórios
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)

    # Inicializa o sistema de logs
    context.log = LogSystem(REPORTS_DIR)
    context.log.start(scenario.name)

    # Inicializa navegador e página
    context.browser_context, context.page = (
        BrowserSession.get_instance().new_page()
    )

    # Inicializa DSL
    context.dsl = DSL(context.page, context.log)

    
    pages = PageFactory.create_all(context.dsl)

    # Disponibiliza as páginas no contexto do Behave
    for name, page in pages.items():
        setattr(context, name, page)


def after_scenario(context, scenario):
    try:
        failed = (
            getattr(scenario.status, "name", str(scenario.status)).lower()
            == "failed"
        )

        if failed:
            context.log.mark_failed()

            safe_name = "".join(
                char if char.isalnum() or char in " -_." else "_"
                for char in scenario.name
            )

            # Screenshot automático em caso de falha
            context.page.screenshot(
                path=str(REPORTS_DIR / f"{safe_name}.png"),
                full_page=True,
            )

    finally:
        try:
            context.log.generate_html()

        finally:
            if getattr(context, "browser_context", None):
                context.browser_context.close()
