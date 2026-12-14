class LoginService:
    """Único lugar com o fluxo de autenticação do ParaBank (URL, seletores, abrir, login)."""

    URL = "https://parabank.parasoft.com/parabank/index.htm"

    USERNAME = "//input[@name='username']"
    PASSWORD = "//input[@name='password']"
    LOGIN_BUTTON = "//input[@value='Log In']"

    def __init__(self, dsl):
        self.dsl = dsl

    def open(self):
        self.dsl.Navegar(self.URL)

    def login(self, usuario, senha):
        if usuario != "":
            self.dsl.EscreveTexto(self.USERNAME, usuario)

        if senha != "":
            self.dsl.EscreveTexto(self.PASSWORD, senha)

        self.dsl.ClicaElemento(
            self.LOGIN_BUTTON,
            "Botao Log In"
        )

    def validar_sucesso(self):
        self.dsl.ValidaTexto(
            "//h1[contains(., 'Accounts Overview')]",
            "Accounts Overview",
            "Validar acesso à conta do usuário padrão"
        )