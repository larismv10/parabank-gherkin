
import re
import random
import string
import time
from playwright.sync_api import expect

from framework.strategies import assert_strategy_from_env, wait_strategy_from_env

# DSL reutilizável no projeto inteiro, com ações para Clicar Elementos, Escrever Elementos, gerar CPF, CNPJ, CEP, gerar números aleatórios, esperas, aguardarloadings
# gerar telefones, emails, gerar strings e várias outras ações

class DSL:

    def __init__(self, page, log_system=None, wait_strategy=None, assert_strategy=None):
        self.page = page
        self.log_system = log_system
        self.wait_strategy = wait_strategy or wait_strategy_from_env()
        self.assert_strategy = assert_strategy or assert_strategy_from_env()

    # ===== LogSystem =====
    def setLogSystem(self, log_system):
        self.log_system = log_system

    def _log(self, msg):
        if self.log_system:
            self.log_system.log(msg)
        else:
            print(msg)

    def _fail(self):
        if self.log_system:
            self.log_system.mark_failed()

    def run_step(self, description, action):
        return self.runWithLogging(description, action)

    def runWithLogging(self, commandDescription, commandFunc):
        try:
            result = commandFunc()
            self._log(f"Sucesso no passo \"{commandDescription}\"")
            return result

        except Exception as exc:
            self._fail()
            self._log(f"Erro no passo \"{commandDescription}\": {exc}")

            # Screenshot automatico em caso de falha
            try:
                safe = "".join(
                    c if c.isalnum() or c in " -_." else "_"
                    for c in commandDescription
                )

                self.page.screenshot(
                    path=f"reports/Erro_{safe}.png",
                    full_page=True
                )

            except Exception:
                pass

            raise

    @property
    def elements(self):
        return {
            "loginBtn": "//input[@value='Log In']",
            "logOffBtn": "//a[normalize-space()='Log Out']",
        }

    def clickOnSignin(self):
        self.ClicaElemento(self.elements["loginBtn"], "Botao Log In")

    def clickOnLogOff(self):
        self.ClicaElemento(self.elements["logOffBtn"], "Botao Log Out")

    # ===== Navegacao / base =====
    def Navegar(self, url):
        return self.run_step(
            f"Navegar para {url}",
            lambda: self.page.goto(url, wait_until="domcontentloaded")
        )

    def ValidaTituloContem(self, expected):
        return self.run_step(
            f"Validar titulo contem '{expected}'",
            lambda: expect(self.page).to_have_title(re.compile(expected, re.I))
        )

    def ValidaTextoPagina(self, expected):
        return self.ValidaTexto("//body", expected)

    # ===== Acoes principais =====
    def ClicaElemento(self, xpath, description=None, timer=0):
        label = description or xpath

        def _act():
            self.page.locator(xpath).first.click()

            if timer:
                self.wait(timer)

        return self.run_step(f"Clicou no elemento {label}", _act)

    def clicaElemento(self, xpath, description=None, timer=1000):
        return self.ClicaElemento(xpath, description, timer)

    def EscreveTexto(self, xpath, value, description=None):
        label = description or f'Escreveu texto "{value}"'

        def _act():
            loc = self.page.locator(xpath).first
            loc.fill("")
            loc.fill(str(value if value is not None else ""))

        return self.run_step(label, _act)

    def EsperaElemento(self, xpath, seconds=120):
        return self.run_step(
            f"Aguardar elemento {xpath}",
            lambda: self.wait_strategy.wait(
                self.page.locator(xpath).first, int(seconds * 1000)
            )
        )

    def EsperaNavegacao(self):
        return self.run_step(
            "Aguardar carregamento da nova página",
            lambda: self.page.wait_for_load_state("domcontentloaded")
        )

    def ValidaTexto(self, xpath, expected, description=None):
        label = description or xpath

        def _act():
            self.assert_strategy.check(
                self.page.locator(xpath).first, str(expected), 10000
            )

        return self.run_step(f"Validar texto em {label}", _act)

    def elementExists(self, xpath):
        return self.run_step(
            f"Validar que existe {xpath}",
            lambda: expect(
                self.page.locator(xpath).first
            ).to_be_visible(timeout=10000)
        )

    def elementNotExists(self, xpath, description=None):
        def _act():
            expect(
                self.page.locator(xpath)
            ).to_have_count(0, timeout=10000)

            if description:
                self._log(f"Elemento {description} nao esta presente.")

        return self.run_step(
            f"Validar que NAO existe {xpath}",
            _act
        )

    def clear(self, elementXpath):
        return self.run_step(
            f"Limpar {elementXpath}",
            lambda: self.page.locator(elementXpath).first.fill("")
        )

    def wait(self, ms):
        self.page.wait_for_timeout(int(ms))

    def clickOut(self):
        def _act():
            self.page.locator("//body").first.click()
            self.wait(1000)

        return self.run_step("Clicar fora (body)", _act)

    def changeTab(self, tabIndex):
        self._log("Trocar aba")
        return None

    def AguardaLoading(self):
        return self.run_step(
            "Aguardar loading sumir",
            lambda: expect(
                self.page.locator("//mat-spinner[@role='progressbar']")
            ).to_have_count(0, timeout=200000)
        )

    def aguardaLoading(self):
        return self.AguardaLoading()

    def uploadFile(self, xpathInput, filePath, description=None):
        def _act():
            self.page.locator(xpathInput).first.set_input_files(filePath)

            if description:
                self._log(f"Fez upload de {description}")

        return self.run_step(f"Upload de {filePath}", _act)

    def getText(self, xpath):
        return self.page.locator(xpath).first.inner_text()

    def getValue(self, xpath):
        return self.page.locator(xpath).first.input_value()

    def validateMaxLength(self, xpath, expected):
        def _act():
            val = self.page.locator(xpath).first.get_attribute("maxlength")

            assert str(val) == str(expected), (
                f"maxlength esperado {expected}, achado {val}"
            )

        return self.run_step(
            f"Validar maxlength {expected} em {xpath}",
            _act
        )

    def pressKey(self, key):
        def _act():
            self.page.locator("//body").first.press(key)
            self.wait(500)

        return self.run_step(f"Pressionar tecla {key}", _act)

    def SelecionaOpcao(self, xpath, value, description=None):
        label = description or xpath

        return self.run_step(
            f"Selecionar {label} = {value}",
            lambda: self.page.locator(xpath).first.select_option(str(value))
        )

    def ObterTexto(self, xpath):
        return self.getText(xpath)

    def ObterValorPrimeiraOpcao(self, xpath):
        return self.ObterValorOpcao(xpath, 1)

    def ObterValorOpcao(self, xpath, indice):
        return self.run_step(
            f"Obter valor da opção {indice} em {xpath}",
            lambda: self.page.locator(
                f"{xpath}/option"
            ).nth(indice).get_attribute("value")
        )

    def ObterQuantidadeOpcoes(self, xpath):
        return self.run_step(
            f"Contar opções em {xpath}",
            lambda: self.page.locator(f"{xpath}/option").count()
        )

    @staticmethod
    def geraStringPorTamanho(times, value):
        return value * times

    @staticmethod
    def geraStringAlfanumericoAleatorio(tamanho):
        chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"
        return "".join(random.choice(chars) for _ in range(tamanho))

    @staticmethod
    def geraStringNumericaAleatoria(tamanho):
        chars = "123456789"
        return "".join(random.choice(chars) for _ in range(tamanho))

    @staticmethod
    def geraNomeAleatorio():
        nomes = ["Ana", "Carlos", "Beatriz"]
        sobrenomes = ["Silva", "Oliveira", "Souza"]

        return f"{random.choice(nomes)} {random.choice(sobrenomes)}"

    @staticmethod
    def geraEmailAleatorio():
        nomes = ["Ana", "Carlos", "Beatriz"]
        sobrenomes = ["Silva", "Oliveira", "Souza"]
        dominios = ["@gmail.com", "@hotmail.com", "@yahoo.com"]

        nome = random.choice(nomes)
        sobrenome = random.choice(sobrenomes)
        num = random.randint(1, 9999)

        return f"{nome}{sobrenome}{num}{random.choice(dominios)}".lower()

    @staticmethod
    def geraDataNascimento():
        dia = f"{random.randint(1, 28):02d}"
        mes = f"{random.randint(1, 12):02d}"
        ano = random.randint(1930, 2000)

        return f"{dia}{mes}{ano}"

    @staticmethod
    def geraTelefoneFixo():
        return "".join(str(random.randint(0, 9)) for _ in range(10))

    @staticmethod
    def geraCelular():
        return "".join(str(random.randint(0, 9)) for _ in range(11))

    @staticmethod
    def geraCEP():
        return random.choice(["01001000", "20040002", "30120010"])

    @staticmethod
    def geraCPF():
        cpf = "".join(str(random.randint(0, 9)) for _ in range(9))

        def calc(cpf_parcial, fator):
            soma = sum(
                int(cpf_parcial[i]) * (fator - i)
                for i in range(len(cpf_parcial))
            )

            resto = soma % 11

            return 0 if resto < 2 else 11 - resto

        cpf += str(calc(cpf, 10))
        cpf += str(calc(cpf, 11))

        return cpf

    @staticmethod
    def geraCNPJ():
        peso1 = [5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]
        peso2 = [6, 5, 4, 3, 2, 9, 8, 7, 6, 5, 4, 3, 2]

        cnpj = "".join(
            str(random.randint(0, 9)) for _ in range(8)
        ) + "0001"

        def calc(cnpj_parcial, peso):
            soma = sum(
                int(cnpj_parcial[i]) * peso[i]
                for i in range(len(peso))
            )

            resto = soma % 11

            return 0 if resto < 2 else 11 - resto

        cnpj += str(calc(cnpj, peso1))
        cnpj += str(calc(cnpj, peso2))

        return cnpj