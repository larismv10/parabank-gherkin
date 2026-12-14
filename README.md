# Automação de testes web — ParaBank

Projeto de automação de testes funcionais para a aplicação de demonstração [ParaBank](https://parabank.parasoft.com/parabank/index.htm), utilizando **Python, Behave, Gherkin e Playwright**. A estrutura segue o padrão Page Object Model e utiliza uma DSL própria para centralizar as ações de navegador e um LogSystem para gerar relatórios HTML por cenário.

## 0\. Vídeo demonstração

O vídeo demonstração está localizado em: https://jumpshare.com/share/5vGWqUUbY6fDuXd6ezFh
Vídeo tem volume.
De preferência ouvir em um computador, se for em celular, sugestão pra ouvir em volume máximo.

## 1\. Tecnologias utilizadas

|Tecnologia|Finalidade|
|-|-|
|Python|Linguagem utilizada na automação|
|Behave 1.2.6|Execução dos testes BDD|
|Gherkin|Escrita dos cenários em linguagem legível|
|Playwright 1.66.0|Automação do navegador Chromium|
|Page Object Model (POM)|Organização dos elementos e ações por página|
|DSL própria|Centralização de ações, esperas, validações e logs|
|LogSystem|Geração de relatórios HTML e registro dos eventos|
|Factory pra reutilização do Login|Reutilização do Login|
|Singleton - environment.py|Inicialização e sessões|

As dependências estão fixadas em `requirements.txt`.

## 2\. Pré-requisitos

Antes de instalar o projeto, tenha:

* Windows 10 ou 11;
* Python instalado (recomendado: Python 3.12 ou 3.13 para uma instalação previsível);
* acesso à internet para instalar as dependências e o navegador do Playwright;
* PowerShell ou Prompt de Comando (CMD).

### 2.1. Verificar se o Python está instalado

Abra o PowerShell e execute:

```powershell
python --version
```

Se o comando `python` não for reconhecido, tente:

```powershell
py --version
```

Para listar as versões do Python instaladas pelo Python Launcher:

```powershell
py -0p
```

Se nenhum comando funcionar, instale o Python pelo site oficial:

https://www.python.org/downloads/windows/

Durante a instalação, marque **Add Python to PATH**. Depois, feche e abra novamente o terminal e repita a verificação.

> Importante: o ambiente virtual (`.venv`) não deve ser copiado de outro computador. Ele contém caminhos absolutos da máquina em que foi criado. Cada pessoa deve criar seu próprio ambiente local seguindo este README.

## 3\. Baixar e abrir o projeto

1. Baixe ou clone o repositório.
2. Extraia o projeto, caso tenha baixado um arquivo ZIP.
3. Abra o PowerShell.
4. Entre na pasta do projeto, isto é, na pasta que contém `requirements.txt`, `features`, `framework` e `pages`.

Exemplo — ajuste o caminho para o local em que você extraiu o projeto:

```powershell
cd "C:\\caminho\\para\\Parabank-Gherkin"
```

Confirme que está na pasta correta:

```powershell
Get-ChildItem
```

Para alterar no poweshell para a pasta correta, use o change directory cd:



cd "C:\\caminhoparapasta"



A listagem deve mostrar, entre outros itens, `requirements.txt`, `features`, `framework` e `pages`.

**Todos os comandos de instalação e execução abaixo devem ser executados nessa pasta.**

## 4\. Criar o ambiente virtual Python (.venv)

O ambiente virtual isola as bibliotecas deste projeto das bibliotecas instaladas globalmente no computador. Ele é necessário para instalar e executar as versões de Behave e Playwright definidas pelo projeto.

### 4.1. Criar o ambiente pela primeira vez

No PowerShell, execute:

```powershell
py -m venv .venv
```

Se o comando `py` não estiver disponível, use:

```powershell
python -m venv .venv
```

O comando cria a pasta `.venv` dentro do projeto. **Não é necessário recriar o ambiente toda vez que abrir o projeto.** Crie-o uma vez por cópia/clone do projeto. Depois, em cada nova janela de terminal, basta ativá-lo novamente.

### 4.2. Ativar o ambiente no PowerShell

```powershell
.\\.venv\\Scripts\\Activate.ps1
```

Quando estiver ativo, normalmente aparecerá `(.venv)` no início da linha do terminal.

Para confirmar que o Python utilizado é o do ambiente virtual:

```powershell
python -c "import sys; print(sys.executable)"
```

O caminho exibido deve terminar em algo semelhante a:

```text
Parabank-Gherkin\\.venv\\Scripts\\python.exe
```

### 4.3. Ativar o ambiente no Prompt de Comando (CMD)

Se estiver usando CMD, e não PowerShell, execute:

```cmd
.venv\\Scripts\\activate.bat
```

Para sair do ambiente virtual em qualquer um dos terminais:

```text
deactivate
```

### 4.4. Erro: a execução de scripts foi desabilitada neste sistema

No PowerShell, pode aparecer uma mensagem semelhante a:

```text
Não foi possível carregar o Activate.ps1 porque a execução de scripts foi desabilitada neste sistema.
```

Isso é uma restrição da política de execução do PowerShell. Há três alternativas.

**Alternativa A — liberar somente para a janela atual (recomendado):**

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

Se aparecer uma confirmação, responda `S` ou `Y`, conforme o idioma do Windows. Em seguida, tente ativar novamente:

```powershell
.\\.venv\\Scripts\\Activate.ps1
```

Essa alteração vale somente para a sessão atual do PowerShell. Ao fechar a janela, a política anterior volta a valer.

**Alternativa B — ativar pelo CMD:**

Abra o Prompt de Comando e execute:

```cmd
.venv\\Scripts\\activate.bat
```

**Alternativa C — executar sem ativar:**

Não é obrigatório ativar o ambiente se você chamar diretamente o executável que está dentro dele. No PowerShell:

```powershell
.\\.venv\\Scripts\\python.exe -m pip install -r requirements.txt
.\\.venv\\Scripts\\python.exe -m playwright install chromium
.\\.venv\\Scripts\\python.exe -m behave --no-capture
```

Essa alternativa também evita que o terminal utilize, por engano, outro Python instalado na máquina.

> Se o computador for gerenciado por uma empresa e a política estiver bloqueada por administrador, não tente alterar uma política corporativa permanente. Use a alternativa do CMD ou execute os comandos pelo caminho completo da `.venv`.

### 4.5. Erro: `No module named venv` ou falha ao criar o ambiente

1. Confirme que o Python está instalado corretamente:

```powershell
   python --version
   py -0p
   ```

2. Tente criar o ambiente com o Python Launcher:

```powershell
   py -m venv .venv
   ```

3. Se houver uma pasta `.venv` incompleta, feche os terminais que a estejam usando e remova **somente a pasta `.venv` deste projeto**. Depois, crie novamente:

```powershell
   Remove-Item -Recurse -Force .venv
   py -m venv .venv
   ```

## 5\. Instalar Behave e Playwright

Com o ambiente virtual ativado, atualize o instalador `pip`:

```powershell
python -m pip install --upgrade pip
```

Instale as dependências do projeto:

```powershell
python -m pip install -r requirements.txt
```

O arquivo `requirements.txt` instala as versões definidas pelo projeto:

```text
behave==1.2.6
playwright==1.66.0
```

### 5.1. Se o comando `pip` não funcionar

Em algumas máquinas, o comando isolado `pip` não é reconhecido, aponta para outra instalação do Python ou não está disponível no PATH. **Use `python -m pip`**, que executa o pip associado ao Python chamado.

Com o ambiente ativado:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Se o comando `python` não funcionar, mas `py` funcionar:

```powershell
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
```

A opção mais segura, inclusive quando não foi possível ativar a `.venv`, é chamar o Python do próprio ambiente:

```powershell
.\\.venv\\Scripts\\python.exe -m pip install --upgrade pip
.\\.venv\\Scripts\\python.exe -m pip install -r requirements.txt
```

## 6\. Instalar o navegador do Playwright

Instalar o pacote Python `playwright` não é suficiente. O Playwright também precisa baixar o navegador que será controlado pelos testes.

Este projeto inicializa o **Chromium**, portanto execute:

```powershell
python -m playwright install chromium
```

Se estiver usando o caminho direto da `.venv`:

```powershell
.\\.venv\\Scripts\\python.exe -m playwright install chromium
```

Aguarde o download terminar. Essa instalação é necessária em cada máquina/ambiente novo. Não precisa ser repetida a cada execução dos testes; repita quando recriar o ambiente, atualizar a versão do Playwright ou quando o navegador instalado não corresponder à versão exigida.

### 6.1. Erro: executável do Chromium não encontrado

Mensagens como `Executable doesn't exist` ou `Please run the following command to download new browsers` indicam que o navegador ainda não foi instalado para a versão atual do Playwright.

Execute novamente:

```powershell
python -m playwright install chromium
```

Se persistir, confirme que está usando o mesmo Python para instalar as dependências e o navegador:

```powershell
python -c "import sys, playwright; print(sys.executable); print(playwright.\_\_file\_\_)"
python -m playwright install chromium
```

## 7\. Conferir a instalação

Com a `.venv` ativa, execute:

```powershell
python -m pip show behave
python -m pip show playwright
python -m playwright --version
python -m behave --version
```

Também é possível conferir se o Chromium está disponível:

```powershell
python -m playwright install --list
```

Se os comandos identificarem Behave e Playwright e o Chromium estiver instalado, o ambiente está pronto.

## 8\. Executar os testes

Execute os comandos a partir da pasta que contém `requirements.txt`.

### 8.1. Executar todos os cenários

```powershell
python -m behave --no-capture
```

O parâmetro `--no-capture` permite visualizar no terminal as mensagens impressas pelo LogSystem.

Também é possível executar com:

```powershell
python -m behave
```

### 8.2. Executar uma funcionalidade específica

Login:

```powershell
python -m behave features/test\_login.feature --no-capture
```

Cadastro:

```powershell
python -m behave features/test\_registro.feature --no-capture
```

Transferência:

```powershell
python -m behave features/test\_transferencia.feature --no-capture
```

### 8.3. Executar por tags

Exemplos:

```powershell
python -m behave --tags=@login --no-capture
python -m behave --tags=@registro --no-capture
python -m behave --tags=@transferencia --no-capture
python -m behave --tags=@negativo --no-capture
python -m behave --tags=@positivo --no-capture
```

A execução por tag depende das tags que estão declaradas nos arquivos `.feature`.

## 9\. Configurações de execução

O arquivo `features/environment.py` inicia o Playwright e o Chromium antes de cada cenário e encerra os recursos ao final. O navegador é aberto com interface visível por padrão e utiliza `slow\_mo` de 150 milissegundos.

É possível alterar esses comportamentos por variáveis de ambiente no PowerShell.

### 9.1. Executar em modo headless (sem abrir janela)

```powershell
$env:HEADLESS="true"
python -m behave --no-capture
```

### 9.2. Executar com navegador visível

```powershell
$env:HEADLESS="false"
python -m behave --no-capture
```

### 9.3. Alterar a velocidade das ações

O valor é informado em milissegundos:

```powershell
$env:SLOW\_MO="500"
python -m behave --no-capture
```

Para voltar ao padrão de 150 ms:

```powershell
$env:SLOW\_MO="150"
```

As variáveis definidas com `$env:` permanecem somente na sessão atual do PowerShell.

### 9.4. Dados de teste e estratégias (variáveis de ambiente)

Os dados usados nos testes e as estratégias de espera e validação podem ser alterados por variáveis de ambiente, sem mudar o código. Se a variável não for definida, é usado o valor padrão indicado.

|Variável|Padrão|Finalidade|
|-|-|-|
|`PARABANK_USER`|`parabanktestesquinze`|Usuário padrão (login e registro do usuário padrão)|
|`PARABANK_PASS`|`testesquinze123`|Senha do usuário padrão|

Exemplo:

```powershell
$env:PARABANK_USER="outrousuario"
python -m behave --no-capture
```



### 9.5. Considerações



O projeto faz uso de regex em algumas situações para acatar valores vazios, a exemplo do teste em:

login_steps.py:

use\_step\_matcher("re")



@when(r'logo com "(.\*?)" e "(.\*?)"')

def realizar\_login(context, usuario, senha):

&#x20;   context.login\_page.logar(usuario, senha)



O uso está em "(.\*?)" que acata valores vazios e reais.

&#x20;

## 10\. Estrutura do projeto

```text
Parabank-Gherkin/
│
├── features/
│   ├── steps/
│   │   ├── login\_steps.py
│   │   ├── registro\_steps.py
│   │   ├── transferencia\_steps.py
│   │   └── ...
│   ├── environment.py
│   ├── test\_login.feature
│   ├── test\_registro.feature
│   └── test\_transferencia.feature
│
├── framework/
│   ├── dsl.py
│   └── log\_system.py
│
├── pages/
│   ├── login\_page.py
│   ├── registro\_page.py
│   ├── transferencia\_page.py
│   └── ...
│
├── reports/
├── requirements.txt
└── README.md
```

### Responsabilidade dos testes

* **test_login.feature**: Contempla cenários de login negativos, incorretos

* **loginusuariopadrao.feature**: Realiza login e validação com usuário padrão, que será necessário pra logar no teste - test_transferencia.feature:

    USUARIO_PADRAO = "parabanktestesquinze"
    SENHA_PADRAO = "testesquinze123"

* **1_test_registrauserpadrao.feature**: Registra o usuário padrão. Verifica se o usuário padrão já está criado, com mensagem de validação de usuário já criado. Se não, valida mensagem de criação de novo usuário, através de condicional:

Registra o usuário padrão:

    USUARIO_PADRAO = "parabanktestesquinze"
    SENHA_PADRAO = "testesquinze123"

* **test_registro.feature**: Valida cenários possíveis para o registro por exemplo: incluindo dados válidos, de dados obrigatórios, senhas não correspondentes

* **test_transferencia.feature**: Testes relacionados a transferência


### Responsabilidade das pastas e arquivos

* **`features/`**: contém as funcionalidades e os cenários escritos em Gherkin.
* **`features/steps/`**: implementa os passos Python que conectam as frases Gherkin às ações das páginas.
* **`features/environment.py`**: contém os hooks do Behave responsáveis pela inicialização do navegador, criação dos objetos compartilhados e encerramento dos recursos.
* **`pages/`**: contém os Page Objects, com seletores e ações específicas de cada página do ParaBank.
* **`framework/dsl.py`**: centraliza as operações de interação com o Playwright, como navegação, clique, preenchimento, espera e validação, além da integração com o LogSystem.
* **`framework/log\_system.py`**: registra os eventos e gera os relatórios HTML.
* **`reports/`**: recebe os relatórios HTML dos cenários e screenshots gerados em caso de falha.
* **`requirements.txt`**: lista as dependências Python e suas versões.

## 11\. Relatórios e evidências

Ao final de cada cenário, o hook `after\_scenario` chama o LogSystem para gerar um relatório HTML em `reports/`, com o nome do cenário.

Apenas é necessário abrir o arquivo html do relatório em algum navegador de preferência.



Quando um cenário falha, o projeto também tenta salvar uma captura de tela PNG em `reports/`.

Exemplo de saída:

```text
reports/
├── Login realizado com sucesso.html
├── Registrar novo usuario com sucesso.html
├── Transferir fundos com sucesso.html
└── Transferir fundos com sucesso.png
```

Os arquivos são gerados durante a execução. Se a pasta não existir, o projeto a cria automaticamente.

## 12\. Problemas comuns durante a execução

### `No module named behave`

O Behave não está instalado no Python que está executando o comando, ou o ambiente virtual não está ativo. Execute:

```powershell
.\\.venv\\Scripts\\python.exe -m pip install -r requirements.txt
.\\.venv\\Scripts\\python.exe -m behave --no-capture
```

### `No module named playwright`

Instale as dependências no ambiente correto:

```powershell
.\\.venv\\Scripts\\python.exe -m pip install -r requirements.txt
```

### `behave` não é reconhecido como comando

Use o módulo pelo Python, sem depender do executável `behave` no PATH:

```powershell
python -m behave --no-capture
```

Ou:

```powershell
.\\.venv\\Scripts\\python.exe -m behave --no-capture
```

## 13\. Boas práticas para entregar ou clonar o projeto

* Não inclua a pasta `.venv` no repositório ou no ZIP de entrega. Cada máquina deve recriá-la localmente.
* Mantenha `requirements.txt` atualizado quando adicionar ou alterar dependências.
* Não inclua arquivos temporários como `\_\_pycache\_\_` e `\*.pyc`.
* Os relatórios em `reports/` são resultados de execução e podem ser regenerados.
* Execute os testes após configurar o ambiente para confirmar a instalação.
* Faça alterações nos seletores quando a aplicação ParaBank mudar sua interface.

## 14\. Fluxo rápido de instalação (resumo)

Depois de instalar o Python e abrir o terminal na pasta do projeto, execute no PowerShell:

```powershell
# 1. Criar o ambiente virtual (uma vez por cópia do projeto)
py -m venv .venv

# 2. Ativar o ambiente (repetir em cada nova janela de terminal)
.\\.venv\\Scripts\\Activate.ps1

# 3. Atualizar o pip usando o Python do ambiente


# 4. Instalar Behave e Playwright
python -m pip install -r requirements.txt

# 5. Baixar o Chromium usado pelos testes
python -m playwright install chromium

# 6. Executar os cenários
python -m behave --no-capture
```

Se a ativação for bloqueada pela política do PowerShell, use `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass` na sessão atual, ative pelo CMD com `.venv\\Scripts\\activate.bat` ou execute diretamente `.\\.venv\\Scripts\\python.exe -m ...`, conforme explicado na seção 4.

\---

**Aplicação sob teste:** ParaBank — https://parabank.parasoft.com/parabank/index.htm


## Correções da versão refatorada

- O `PageFactory` registra o Page Object de login padrão como
  `context.login_usuario_padrao_page`, com o mesmo nome utilizado pelo step.
- A validação da tela inicial da transferência aguarda a existência do link de
  conta e captura o ID sem depender de um texto auxiliar específico.
- A confirmação da transferência valida o valor e a mensagem de conclusão,
  sem presumir que as contas de origem e destino tenham o mesmo ID.
- O cenário de valor vazio valida que não houve confirmação de transferência
  e aceita a mensagem de validação inline ou a permanência no formulário.

