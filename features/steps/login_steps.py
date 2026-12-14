from behave import given, when, then, use_step_matcher


use_step_matcher("re")

@given("que estou na tela de login")
def abrir_login(context):
    context.login_page.abrir()

@when(r'logo com "(.*?)" e "(.*?)"')
def realizar_login(context, usuario, senha):
    context.login_page.logar(usuario, senha)

@then("vejo mensagem de campos obrigatorios")
def validar_campos_obrigatorios(context):
    context.login_page.validar_dados_obrigatorios()

@then("vejo mensagem de erro de login")
def validar_login_erro(context):
    context.login_page.validar_erro()

@then("vejo minhas contas")
def validar_login_sucesso(context):
    context.login_page.validar_sucesso()