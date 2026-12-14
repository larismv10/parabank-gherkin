from behave import given, when, then


@given("que estou na pagina de registro para testes")
def abrir_registro(context):
    context.registrauserpadrao_page.abrir()


@when("preencho o formulario de registro com dados")
def preencher_registro_valido(context):
    context.registrauserpadrao_page.preencher_dados_padrao()

@when("confirmo registro")
def confirmar_registro(context):
    context.registrauserpadrao_page.confirmar()

@then("devo ver a mensagem de conta criada ou já existente")
def validar_registro_sucesso(context):
    context.registrauserpadrao_page.validar_sucesso()