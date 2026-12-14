import os


class RegistroService:
    """Único sítio com o formulário de registro do ParaBank (URL, seletores, abrir, preencher, confirmar)."""

    URL = "https://parabank.parasoft.com/parabank/register.htm"

    FIRST_NAME = "//input[@id='customer.firstName']"
    LAST_NAME = "//input[@id='customer.lastName']"
    STREET = "//input[@id='customer.address.street']"
    CITY = "//input[@id='customer.address.city']"
    STATE = "//input[@id='customer.address.state']"
    ZIP_CODE = "//input[@id='customer.address.zipCode']"
    PHONE = "//input[@id='customer.phoneNumber']"
    SSN = "//input[@id='customer.ssn']"
    USERNAME = "//input[@id='customer.username']"
    PASSWORD = "//input[@id='customer.password']"
    REPEATED_PASSWORD = "//input[@id='repeatedPassword']"
    REGISTER_BUTTON = "//input[@value='Register']"

    CAMPOS = [
        FIRST_NAME, LAST_NAME, STREET, CITY, STATE, ZIP_CODE,
        PHONE, SSN, USERNAME, PASSWORD, REPEATED_PASSWORD,
    ]

    # Dados pessoais por env var; defaults = dados de teste atuais.
    SOBRENOME = os.getenv("PARABANK_LAST_NAME", "Teste")
    RUA = os.getenv("PARABANK_STREET", "100 Test Street")
    CIDADE = os.getenv("PARABANK_CITY", "Beverly Hills")
    ESTADO = os.getenv("PARABANK_STATE", "CA")
    SSN_PADRAO = os.getenv("PARABANK_SSN", "123456789")

    def __init__(self, dsl):
        self.dsl = dsl

    def open(self):
        self.dsl.Navegar(self.URL)

    def preencher(self, primeiro_nome, zip_code, phone, usuario, senha, confirmacao_senha):
        campos = [
            (self.FIRST_NAME, primeiro_nome),
            (self.LAST_NAME, self.SOBRENOME),
            (self.STREET, self.RUA),
            (self.CITY, self.CIDADE),
            (self.STATE, self.ESTADO),
            (self.ZIP_CODE, zip_code),
            (self.PHONE, phone),
            (self.SSN, self.SSN_PADRAO),
            (self.USERNAME, usuario),
            (self.PASSWORD, senha),
            (self.REPEATED_PASSWORD, confirmacao_senha),
        ]
        for campo, valor in campos:
            self.dsl.EscreveTexto(campo, valor)

    def preencher_vazios(self):
        for campo in self.CAMPOS:
            self.dsl.EscreveTexto(campo, "")

    def confirmar(self):
        self.dsl.ClicaElemento(self.REGISTER_BUTTON, "Botão Register")
