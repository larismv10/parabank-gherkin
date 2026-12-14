import os
import re

from playwright.sync_api import expect


# Padrão de teste: Strategy. A DSL delega a *forma* de esperar e de validar texto a
# estas estratégias, escolhidas por variável de ambiente (WAIT_STRATEGY / ASSERT_STRATEGY),
# sem alterar os Page Objects nem os steps. Por omissão mantém o comportamento original.

class VisibleWait:
    """Espera o elemento ficar visível (comportamento original)."""

    def wait(self, locator, timeout_ms):
        locator.wait_for(state="visible", timeout=timeout_ms)


class AttachedWait:
    """Espera apenas que o elemento exista no DOM (mais tolerante, útil com elementos ocultos)."""

    def wait(self, locator, timeout_ms):
        locator.wait_for(state="attached", timeout=timeout_ms)


class ContainsAssert:
    """O texto esperado tem de estar contido no elemento (comportamento original)."""

    def check(self, locator, expected, timeout_ms):
        expect(locator).to_contain_text(expected, timeout=timeout_ms)


class ExactAssert:
    """O texto do elemento tem de ser exatamente o esperado (ignorando espaços a mais)."""

    def check(self, locator, expected, timeout_ms):
        expect(locator).to_have_text(
            re.compile(r"^\s*" + re.escape(expected) + r"\s*$"), timeout=timeout_ms
        )


WAIT_STRATEGIES = {"visible": VisibleWait, "attached": AttachedWait}
ASSERT_STRATEGIES = {"contains": ContainsAssert, "exact": ExactAssert}


def wait_strategy_from_env():
    return WAIT_STRATEGIES[os.getenv("WAIT_STRATEGY", "visible").lower()]()


def assert_strategy_from_env():
    return ASSERT_STRATEGIES[os.getenv("ASSERT_STRATEGY", "contains").lower()]()
