# language: pt
@regressao @registro
Funcionalidade: Registro de Usuario no ParaBank

  Contexto:
    Dado que estou na pagina de registro do ParaBank

  @caso @positivo
  Cenario: Registrar novo usuario com sucesso
    Quando preencho o formulario de registro com dados validos
    E confirmo o registro
    Então devo ver a mensagem de conta criada com sucesso

  @negativo
  Cenario: Registrar usuario com senhas divergentes
    Quando preencho o formulario com senha "123456" e confirmacao "654321"
    E confirmo o registro
    Então devo ver a mensagem de erro de senhas diferentes

  @negativo
  Cenario: Registrar usuario sem preencher todos campos obrigatorios, preenche campos com vazio
    Quando preencho o formulario com nulo
    E confirmo o registro
    Então devo ver as mensagens de erro de campo obrigatorio
