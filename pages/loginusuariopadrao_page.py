import os


class LoginUsuarioPadraoPage:

    USUARIO = os.getenv("PARABANK_USER", "parabanktestesquinze")
    SENHA = os.getenv("PARABANK_PASS", "testesquinze123")

    def __init__(self, login_service):
        self.login_service = login_service

    def abrir(self):
        self.login_service.open()

    def logar(self):
        self.login_service.login(self.USUARIO, self.SENHA)

    def validar_sucesso(self):
        self.login_service.validar_sucesso()