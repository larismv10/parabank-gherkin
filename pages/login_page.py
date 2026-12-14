class LoginPage:
    TITLE = "//h1[@class='title']"

    # Mensagem pra usuário e senha vazios

    TITULO_ERRO = "//h1[contains(.,'Error!')]"

    def __init__(self, dsl, login_service):
        self.dsl = dsl
        self.login_service = login_service

    def abrir(self):
        self.login_service.open()

    def logar(self, usuario, senha):
        self.login_service.login(usuario, senha)

    def validar_sucesso(self):
        self.dsl.ValidaTexto(
            self.TITLE,
            "Accounts Overview",
            "Accounts Overview"
        )

    def validar_erro(self, mensagem=None):
        self.dsl.EsperaElemento(self.TITULO_ERRO)
        self.dsl.ValidaTexto(
            self.TITULO_ERRO,
            "Error!",
            "Mensagem de erro"
        )

    def validar_dados_obrigatorios(self, mensagem=None):

        self.dsl.EsperaElemento(
            "//p[@class='error'][contains(text(),'Please enter a username and password.')]"
        )
        self.dsl.ValidaTexto(
            "//p[@class='error'][contains(text(),'Please enter a username and password.')]",
            "Please enter a username and password.",
            "Mensagem: 'Please enter a username and password.'"
        )