# language: pt
@login
Funcionalidade: Login no ParaBank

  Contexto:
    Dado que estou na tela de login


  @negativo
  Esquema do Cenario: Login com credenciais incorretas
    Quando logo com "<usuario>" e "<senhaerrada>"
    Então vejo mensagem de erro de login

    Exemplos:
      | usuario     | senhaerrada |
      | topazz      | senhaerrada |
      | CAPSATIVADO | ERRADO      |

  @negativo
  Esquema do Cenario: Login com campos obrigatorios vazios
    Quando logo com "<user>" e "<senhaerrado>"
    Então vejo mensagem de campos obrigatorios

    Exemplos:
      | user   | senhaerrado |
      | topazz |             |
      |        |             |





