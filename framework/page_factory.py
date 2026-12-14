from framework.login_service import LoginService
from framework.registro_service import RegistroService
from pages.login_page import LoginPage
from pages.registro_page import RegistroPage
from pages.transferencia_page import TransferenciaPage
from pages.registrauserpadrao_page import RegistraUserPadraoPage
from pages.loginusuariopadrao_page import LoginUsuarioPadraoPage


class PageFactory:
    """Factory dos Page Objects.

    Padrão de teste: Factory (e não Strategy) poara *criar* objetos de página
    a partir do DSL num único sítio; adicionar uma página nova = uma linha aqui, sem mexer
    no environment.py. O nome da chave é o atributo usado pelos steps (context.<nome>).
    O LoginService é criado uma vez e partilhado pelas duas páginas de login.
    O RegistroService é criado uma vez e partilhado pelas duas páginas de registro.
    """

    @staticmethod
    def create_all(dsl):
        login = LoginService(dsl)
        registro = RegistroService(dsl)
        return {
            "login_service": login,
            "login_page": LoginPage(dsl, login),
            "login_usuario_padrao_page": LoginUsuarioPadraoPage(login),
            "registrauserpadrao_page": RegistraUserPadraoPage(dsl, registro),
            "registro_page": RegistroPage(dsl, registro),
            "transferencia_page": TransferenciaPage(dsl),
        }
