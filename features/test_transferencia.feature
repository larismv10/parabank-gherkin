# language: pt
@regressao @transferencia
Funcionalidade: Transferência de fundos no ParaBank
  Para movimentar valores entre minhas contas
  Como cliente autenticado
  Quero transferir fundos entre contas

  Contexto:
    Dado que estou autenticado com o usuário padrão

  @caso @positivo
  Cenário: Transferir fundos com sucesso
    Dado que estou na página de login do Parabank
    Quando redireciono para a tela de Transferência de Fundos
    Quando transfiro o valor de "10" entre minhas contas
    Então devo visualizar a confirmação da transferência

  @negativo
  Esquema do Cenário: Não concluir transferência com valor inválido
    Dado que estou na página de login do Parabank
    Quando redireciono para a tela de Transferência de Fundos
    Quando tento transferir o valor inválido de "<valor>" entre minhas contas
    Então devo visualizar uma mensagem de transferência não concluída

    Exemplos:
      | valor |
      |       |
