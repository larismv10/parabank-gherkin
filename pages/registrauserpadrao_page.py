import os


class RegistraUserPadraoPage:
    
    USUARIO_PADRAO = os.getenv("PARABANK_USER", "parabanktestesquinze")
    SENHA_PADRAO = os.getenv("PARABANK_PASS", "testesquinze123")
    NOME = os.getenv("PARABANK_FIRST_NAME", "Larissa")
    ZIP_CODE_PADRAO = os.getenv("PARABANK_ZIP", "90210")
    PHONE_PADRAO = os.getenv("PARABANK_PHONE", "3105551234")

    def __init__(self, dsl, registro_service):
        self.dsl = dsl
        self.registro_service = registro_service

    def abrir(self):
        self.registro_service.open()

    def preencher_dados_padrao(self):
        self.registro_service.preencher(
            self.NOME,
            self.ZIP_CODE_PADRAO,
            self.PHONE_PADRAO,
            self.USUARIO_PADRAO,
            self.SENHA_PADRAO,
            self.SENHA_PADRAO,
        )

    def confirmar(self):
        self.registro_service.confirmar()

    def validar_sucesso(self):
        mensagem_criada = (
            "//p[text()='Your account was created successfully. You are now logged in.']"
        )

        mensagem_existente = (
            "//td[contains(normalize-space(.), 'This username already exists.')]"
        )

        if self.dsl.page.locator(mensagem_criada).count() > 0:
            self.dsl.ValidaTexto(
                mensagem_criada,
                "Your account was created successfully. You are now logged in.",
                "Conta Criada: Your account was created"
            )

            self.dsl._log("RESULTADO: Conta criada com sucesso.")

        elif self.dsl.page.locator(mensagem_existente).count() > 0:
            self.dsl.ValidaTexto(
                mensagem_existente,
                "This username already exists.",
                "Usuário já existente: This username already exists"
            )

            self.dsl._log(
                "RESULTADO: Usuário já existente. Cadastro não realizado."
            )

        else:
            raise AssertionError(
                "Não foi encontrada nenhuma mensagem de sucesso ou de usuário já cadastrado."
            )
