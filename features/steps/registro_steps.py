
from behave import given, when, then


@given("que estou na pagina de registro do ParaBank")
def abrir_registro(context):
    context.registro_page.abrir()


@when("preencho o formulario de registro com dados validos")
def preencher_registro_valido(context):
    context.registro_page.preencher_dados()


@when('preencho o formulario com senha "{senha}" e confirmacao "{confirmacao}"')
def preencher_senhas_divergentes(context, senha, confirmacao):
    context.registro_page.preencher_dados(
        senha=senha,
        confirmacao_senha=confirmacao
    )


@when("preencho o formulario com nulo")
def preencher_sem_dados(context):
    context.registro_page.preencher_campos_vazios()


@when("confirmo o registro")
def confirmar_registro(context):
    context.registro_page.confirmar()


@then("devo ver a mensagem de conta criada com sucesso")
def validar_registro_sucesso(context):
    context.registro_page.validar_sucesso()


@then("devo ver a mensagem de erro de senhas diferentes")
def validar_senhas_divergentes(context):
    context.registro_page.validar_senhas_diferentes()


@then("devo ver as mensagens de erro de campo obrigatorio")
def validar_campos_obrigatorios(context):
    context.registro_page.validar_campos_obrigatorios()
