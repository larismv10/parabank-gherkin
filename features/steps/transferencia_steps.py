from behave import given, when, then, use_step_matcher

use_step_matcher("re")

@given("que estou na página de login do Parabank")
def validar_registro(context):
    context.transferencia_page.validar()

@when("redireciono para a tela de Transferência de Fundos")
def redirecionar_transf(context):
    context.transferencia_page.redirecionar()


@when(r'transfiro o valor de "(.*?)" entre minhas contas')
def transferir_valor(context, valor):
    context.transferencia_page.transferir(valor)


@when(r'tento transferir o valor inválido de "(.*?)" entre minhas contas')
def transferir_valor_invalido(context, valor):
    context.transferencia_page.transferir(valor)


@then("devo visualizar a confirmação da transferência")
def validar_transferencia_sucesso(context):
    context.transferencia_page.validar_sucesso()


@then("devo visualizar uma mensagem de transferência não concluída")
def validar_transferencia_nao_concluida(context):
    context.transferencia_page.validar_erro()
