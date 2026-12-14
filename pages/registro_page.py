import os


class RegistroPage:
    NOME = os.getenv("PARABANK_FIRST_NAME", "Larissa")
    SENHA = os.getenv("PARABANK_REG_PASS", "QaTeste123")

    def __init__(self, dsl, registro_service):
        self.dsl = dsl
        self.registro_service = registro_service

    def abrir(self):
        self.registro_service.open()

    def preencher_dados(
        self,
        primeiro_nome=None,
        senha=None,
        confirmacao_senha=None
    ):
        primeiro_nome = self.NOME if primeiro_nome is None else primeiro_nome
        senha = self.SENHA if senha is None else senha
        usuario = "qa" + self.dsl.geraStringAlfanumericoAleatorio(8).lower()

        if confirmacao_senha is None:
            confirmacao_senha = senha

        self.registro_service.preencher(
            primeiro_nome,
            # ParaBank utiliza CEP/ZIP Code americano de 5 dígitos
            self.dsl.geraStringNumericaAleatoria(5),
            self.dsl.geraTelefoneFixo(),
            usuario,
            senha,
            confirmacao_senha,
        )

    def preencher_campos_vazios(self):
        self.registro_service.preencher_vazios()

    def confirmar(self):
        self.registro_service.confirmar()

    def validar_sucesso(self):
        self.dsl.ValidaTexto(
            "//p[text()='Your account was created successfully. You are now logged in.']",
            "Your account was created successfully. You are now logged in.",
            "Conta criada com sucesso"
        )

    def validar_senhas_diferentes(self):
        self.dsl.ValidaTexto(
            "//span[@id='repeatedPassword.errors']",
            "Passwords did not match.",
            "Senhas não conferem: 'Passwords did not match.'"
        )

    def validar_campos_obrigatorios(self):
        validacoes = [
            (
                "//span[@id='customer.firstName.errors']",
                "First name is required",
                "Primeiro nome requerido"
            ),
            (
                "//span[@id='customer.lastName.errors']",
                "Last name is required",
                "Sobrenome requerido"
            ),
            (
                "//span[@id='customer.address.street.errors']",
                "Address is required",
                "Endereço requerido"
            ),
            (
                "//span[@id='customer.address.city.errors']",
                "City is required",
                "Cidade requerida"
            ),
            (
                "//span[@id='customer.address.state.errors']",
                "State is required",
                "Estado requerido"
            ),
            (
                "//span[@id='customer.address.zipCode.errors']",
                "Zip Code is required",
                "CEP requerido"
            ),
            (
                "//span[@id='customer.ssn.errors']",
                "Social Security Number is required",
                "SSN requerido"
            ),
        ]

        for xpath, mensagem, descricao in validacoes:
            self.dsl.ValidaTexto(xpath, mensagem, descricao)
