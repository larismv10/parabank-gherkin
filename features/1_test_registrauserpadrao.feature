# language: pt
@regressao @registro
Funcionalidade: Registro de Usuario no ParaBank

  Contexto:
    Dado que estou na pagina de registro para testes

  @caso @positivo
  Cenario: Registrar novo usuario padrão com sucesso
    Quando preencho o formulario de registro com dados
    E confirmo registro
    Entao devo ver a mensagem de conta criada ou já existente