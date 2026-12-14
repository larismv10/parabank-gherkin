from decimal import Decimal, InvalidOperation
from playwright.sync_api import expect


class TransferenciaPage:
    AMOUNT = "//input[@id='amount']"
    TRANSFER_BUTTON = "//input[@value='Transfer']"
    ACCOUNT_LINK = "//a[contains(@href, 'activity.htm?id=')]"
    TRANSFER_TITLE = "//h1[contains(normalize-space(.), 'Transfer Funds')]"
    SUCCESS_TEXT = "//p[contains(., 'has been transferred from account')]"
    ERROR_TEXT = (
        "//span[contains(@class, 'error')] | "
        "//p[contains(@class, 'error')] | "
        "//div[contains(@class, 'error')]"
    )

    def __init__(self, dsl):
        self.dsl = dsl
        self.id_conta = None
        self.valor = None

    def validar(self):
        """Confirma que o login levou ao Account Overview e captura uma conta."""
        self.dsl.EsperaElemento(self.ACCOUNT_LINK, seconds=20)
        href = self.dsl.page.locator(self.ACCOUNT_LINK).first.get_attribute("href")
        if not href or "id=" not in href:
            raise AssertionError("Não foi possível identificar o número da conta.")
        self.id_conta = href.split("id=", 1)[1].split("&", 1)[0]
        self.dsl._log(f"ID da conta identificado: {self.id_conta}")
        return self.id_conta

    def redirecionar(self):
        self.dsl.ClicaElemento(
            "//a[contains(normalize-space(.), 'Transfer Funds')]",
            "Transferir Fundos"
        )
        self.dsl.EsperaElemento(self.AMOUNT, seconds=20)

    def transferir(self, valor):
        self.valor = "" if valor is None else str(valor)
        self.dsl.EscreveTexto(self.AMOUNT, self.valor)
        self.dsl.ClicaElemento(self.TRANSFER_BUTTON, "Botão Transfer")

    def validar_sucesso(self):
        try:
            valor = Decimal(self.valor.strip().replace(",", "."))
        except (InvalidOperation, AttributeError):
            raise AssertionError(f"Valor transferido inválido: {self.valor!r}")

        if valor <= 0:
            raise AssertionError(f"Valor de transferência deve ser positivo: {valor}")

        mensagem_esperada = f"${valor:.2f} has been transferred from account"
        self.dsl.EsperaElemento(self.SUCCESS_TEXT, seconds=20)
        self.dsl.ValidaTexto(
            self.SUCCESS_TEXT,
            mensagem_esperada,
            f"Transferência de ${valor:.2f} concluída"
        )

    def validar_erro(self):
        self.dsl.ValidaTexto(
            "//h1[contains(.,'Error!')]",
            "Error!",
            "Mensagem de erro ao tentar transferir com dados vazios"
        )

