from behave import given


@given("que estou autenticado com o usuário padrão")
def autenticar_usuario_padrao(context):
    context.login_usuario_padrao_page.abrir()
    context.login_usuario_padrao_page.logar()
    context.login_usuario_padrao_page.validar_sucesso()