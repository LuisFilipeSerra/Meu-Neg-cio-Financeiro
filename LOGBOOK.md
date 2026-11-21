#### Registro do Ciclo 01 — 12/08
1. **Desafio do ciclo (em 1 frase):** Definir um projeto que atendesse a uma necessidade real e organizar sua estrutura inicial para desenvolvimento em Python.
2. **O que implementei (commits / arquivos / links):** Escolhi o projeto Meu Negócio Financeiro, voltado para pequenos empreendedores. Criei o repositório no GitHub e os arquivos `main.py` e `README.md`. Repositório: https://github.com/LuisFilipeSerra/Meu-Neg-cio-Financeiro.
3. **Objeto(s) de conhecimento mobilizado(s):** Organização de projetos de software, versionamento de código com Git e GitHub e definição inicial de requisitos.
4. **Desvio ou erro encontrado + causa técnica:**Tive dificuldade para localizar os arquivos no VS Code porque a pasta inicialmente acessada não correspondia ao diretório em que o repositório havia sido clonado.
5. **Decisão de ajuste + fonte:**Após identificar que os arquivos estavam em um diretório diferente do esperado, localizei a pasta correta do repositório e abri o projeto no VS Code. Confirmei o ajuste verificando a presença dos arquivos `main.py` e `README.md`.
6. **Feedback recebido e o que mudei:** Recebi auxílio de Enzo Figueiredo durante a organização inicial do projeto, com orientações relacionadas à estrutura dos arquivos e ao desenvolvimento no VS Code. A partir desse apoio, consegui organizar o repositório e dar continuidade ao projeto.
7. **Próximo passo:** Trabalhar com variáveis, tipos de dados e operações aritméticas para representar receitas, despesas e saldo financeiro.
**Data do registro:** 14/11/2026 — preenchimento retrospectivo.
#### Registro do Ciclo 02 — 19/08
1. **Desafio do ciclo (em 1 frase):** Desenvolver uma estrutura inicial em Python para representar receitas, despesas e calcular o saldo financeiro de um pequeno negócio.
2. **O que implementei (commits / arquivos / links):** No arquivo `main.py`, criei as variáveis `total_receitas`, `total_despesas` e `saldo`. Utilizei a função `print()` para apresentar as informações financeiras no terminal. O código está disponível no repositório: https://github.com/LuisFilipeSerra/Meu-Neg-cio-Financeiro.
3. **Objeto(s) de conhecimento mobilizado(s):**  Variáveis, atribuição de valores, tipo de dado `float`, operadores aritméticos e saída de dados com a função `print()`.
4. **Desvio ou erro encontrado + causa técnica:** Inicialmente, o comando `python` não foi reconhecido pelo terminal do Windows, impedindo a execução do programa. A causa estava relacionada à disponibilidade do interpretador Python no ambiente.
5. **Decisão de ajuste + fonte:** Após verificar o ambiente, utilizei o gerenciador de instalação do Python e confirmei o funcionamento do interpretador com `py --version`. Em seguida, executei o programa utilizando `py main.py`, verificando a saída diretamente no terminal.
6. **Feedback recebido e o que mudei:** Após executar o código, confirmei que as variáveis e o cálculo do saldo apresentavam os resultados esperados. Mantive a estrutura inicial como base para as próximas funcionalidades.
7. **Próximo passo:** Implementar a entrada de valores pelo usuário e desenvolver operações que permitam registrar receitas e despesas.
**Data do registro:** 14/11/2026 — preenchimento retrospectivo.
    #### Registro do Ciclo 03 — 26/08
1. **Desafio do ciclo (em 1 frase):** Aplicar operadores aritméticos para calcular o saldo financeiro de um pequeno negócio a partir das receitas e despesas informadas pelo usuário.
2. **O que implementei (commits / arquivos / links):** Atualizei o arquivo `main.py` para receber os valores de receitas e despesas com a função `input()`, converter os dados para `float` e calcular o saldo por meio da subtração. Executei um teste com R$ 3.000,00 de receitas e R$ 1.200,00 de despesas, obtendo o saldo correto de R$ 1.800,00.
3. **Objeto(s) de conhecimento mobilizado(s):** Operador aritmético de subtração (`-`), operador de atribuição (`=`), variáveis do tipo `float`, entrada e saída de dados e conversão de tipos. Os operadores relacionais e lógicos ainda não foram implementados.
4. **Desvio ou erro encontrado + causa técnica:** Não foram identificados erros durante o teste realizado. O programa executou corretamente o cálculo com os valores informados.
5. **Decisão de ajuste + fonte:**  Substituí os valores fixos pela entrada de dados com `input()` e utilizei `float()` para permitir cálculos com valores decimais. Confirmei o funcionamento por meio da execução no terminal do VS Code.
6. **Feedback recebido e o que mudei:** O teste confirmou que o cálculo do saldo estava correto. A principal melhoria foi permitir que o usuário informasse suas próprias receitas e despesas.
7. **Próximo passo:** Implementar estruturas condicionais para identificar se o saldo financeiro é positivo, negativo ou igual a zero.
**Data do registro:** 15/11/2026 — preenchimento retrospectivo.
#### Registro do Ciclo 04 — 02/09
1. **Desafio do ciclo (em 1 frase):** Implementar estruturas condicionais para identificar a situação financeira de um pequeno negócio com base no saldo calculado.
2. **O que implementei (commits / arquivos / links):** Atualizei o arquivo `main.py` utilizando as estruturas `if`, `elif` e `else` para classificar o saldo financeiro como positivo, negativo ou zerado. Realizei testes das três condições e confirmei que todas funcionaram corretamente  Repositório: https://github.com/LuisFilipeSerra/Meu-Neg-cio-Financeiro.
3. **Objeto(s) de conhecimento mobilizado(s):**  Estruturas condicionais `if`, `elif` e `else`, operadores relacionais (`>` e `<`), comparação de valores numéricos, variáveis e lógica de decisão.
4. **Desvio ou erro encontrado + causa técnica:**  Não foram identificados erros nos testes realizados. As três condições apresentaram os resultados esperados.
5. **Decisão de ajuste + fonte:** Acrescentei condições para comparar o saldo com zero e apresentar uma mensagem correspondente à situação financeira. Verifiquei o resultado por meio de testes executados no terminal do VS Code.
6. **Feedback recebido e o que mudei:** Os testes confirmaram o funcionamento das três condições. A implementação permitiu que o sistema apresentasse a situação financeira do negócio de acordo com o saldo calculado.
7. **Próximo passo:**  Desenvolver funcionalidades para registrar e consultar movimentações financeiras, ampliando os recursos do sistema.
**Data do registro:** 15/11/2026 — preenchimento retrospectivo.
### 🧩 CAMPO 01 — Instrumento de entrada
**1a. Objetos de conhecimento identificados (mínimo 3, com vocabulário técnico):**
1. Variáveis e tipos de dados: compreender como armazenar valores financeiros utilizando variáveis do tipo float.
2. Operadores aritméticos: realizar cálculos de receitas, despesas e saldo.
3. Estruturas condicionais: utilizar if, elif e else para identificar diferentes situações financeiras.


**1b. Lacunas — o que não sei e preciso descobrir (mínimo 3, com precisão técnica):**
1. Como impedir que o programa encerre quando alguém digitar letras em vez de números.
2. Como permitir que o usuário registre várias movimentações sem reiniciar o programa.
3. Como armazenar receitas e despesas para que não desapareçam ao fechar o sistema.
**1c. Hipótese inicial em até 5 linhas — com lógica da área de formação:**

> Acho que o sistema ainda precisa de algumas melhorias, porque, por enquanto, ele só calcula o saldo e mostra se está positivo,negativo ou zerado. Para funcionar melhor, seria necessário permitir que o usuário registre seus gastos e ganhos, consiga consultar essas informações e fazer alterações quando precisar.
### 🧩 CAMPO 02 — Aprofundamento pós-aula

**2a. Aprofundamento dos objetos de conhecimento (mínimo 2 referências com síntese da contribuição para a solução):**

- **Referência 1:** Documentação oficial do Python — Erros e exceções.
  https://docs.python.org/pt-br/3/tutorial/errors.html — **Contribuição:**  Explica como utilizar `try` e `except` para tratar erros. Isso pode ajudar a impedir que o sistema seja encerrado quando o usuário digitar letras no lugar de números.
- **Referência 2:** Documentação oficial do Python — Módulo JSON.
  **Contribuição:** Apresenta formas de salvar e carregar informações em arquivos JSON. Esse recurso pode ser utilizado para armazenar as movimentações financeiras e recuperá-las quando o programa for aberto novamente

**2b. Hipótese revisada — o que mudou em relação ao Campo 01 e por quê:**

> Depois de pesquisar, percebi que o sistema precisa de mais do que apenas cadastrar e consultar informações. Também é importante evitar erros quando o usuário digita valores inválidos e garantir que os dados fiquem salvos. Por isso, pretendo utilizar tratamento de exceções e armazenamento em arquivos JSON para deixar o programa mais completo e confiável.

**2c. Dimensionamento inicial de recursos (recurso, quantidade estimada, justificativa técnica — mínimo 3 itens):**

| RECURSO / MATERIAL / INSUMO | QUANTIDADE ESTIMADA | JUSTIFICATIVA TÉCNICA |
|---|---|---|
|Horas de desenvolvimento e estudo | 12 horas | Tempo estimado para implementar o cadastro de movimentações, tratamento de erros e armazenamento de dados. |
|Arquivos do projeto | 3 arquivos | `main.py` para o programa, `dados.json` para armazenar movimentações e `README.md` para documentar o projeto. |
|Casos de teste | 6 testes | Verificar saldos positivos, negativos e zerados, entradas inválidas, salvamento e recuperação dos dados.
#### Registro do Ciclo 05 — 09/09
1. **Desafio do ciclo (em 1 frase):** Implementar validações no sistema Meu Negócio Financeiro para impedir o registro de valores financeiros inválidos.
2. **O que implementei (commits / arquivos / links):** No arquivo main.py, implementei a validação de receitas e despesas negativas e, posteriormente, a validação do valor e do vencimento das contas recorrentes. Realizei um teste com receita de -500 e despesa de 200, obtendo a mensagem de erro esperada.
3. **Objeto(s) de conhecimento mobilizado(s):** Estruturas condicionais (if, elif, else), operadores lógicos (or, not), operadores relacionais e validação de dados.
4. **Desvio ou erro encontrado + causa técnica:** Na versão inicial, o programa aceitava valores negativos sem verificar se eram válidos para os campos de receitas e despesas. A causa técnica era a ausência de uma condição de validação antes do cálculo.
5. **Decisão de ajuste + fonte:** Adicionei uma condição com o operador or para verificar se a receita ou a despesa era negativa. Assim, basta um dos valores ser inválido para que o programa apresente uma mensagem de erro. Posteriormente, utilizei continue para retornar ao menu sem realizar o cálculo.
6. **Feedback recebido e o que mudei:** Durante os testes, confirmei que o programa identificava corretamente uma receita negativa. A partir desse resultado, mantive a validação e adaptei o código para funcionar com o menu interativo.
7. **Próximo passo:** Implementar estruturas de repetição para permitir que o usuário utilize diferentes funcionalidades sem precisar reiniciar o programa.
#### Registro do Ciclo 06 — 30/09
1. **Desafio do ciclo (em 1 frase):** Criar um menu interativo que permita ao usuário acessar diferentes funcionalidades do sistema sem precisar reiniciar o programa.
2. **O que implementei (commits / arquivos / links):** Reorganizei o arquivo main.py e implementei um menu com quatro opções: consultar saldo financeiro, cadastrar conta recorrente, visualizar contas cadastradas e sair do programa.
3. **Objeto(s) de conhecimento mobilizado(s):** Estruturas de repetição (while e for), controle de fluxo (break e continue) e estruturas condicionais.
Utilizei while True para manter o menu funcionando, break para encerrar o programa, continue para retornar ao menu em situações de entrada inválida e for para percorrer as contas cadastradas.
4. **Desvio ou erro encontrado + causa técnica:** Durante a implementação, o programa continuou executando diretamente o cálculo financeiro e o cadastro de contas, sem apresentar o menu.
A causa foi a permanência do código anterior no arquivo main.py, que ainda não havia sido substituído pela versão reorganizada.
5. **Decisão de ajuste + fonte:** Substituí o código anterior pela versão com menu interativo, organizando as funcionalidades dentro de uma estrutura while True.
Essa escolha permite repetir o menu até que o usuário selecione a opção de saída.
Fonte: Orientações sobre estruturas de repetição em Python discutidas com o ChatGPT e verificadas por testes no terminal do VS Code.
6. **Feedback recebido (inclui devolutiva da P1) e o que mudei:** Durante os testes, identifiquei que a primeira execução ainda utilizava a versão anterior do programa. Após reorganizar o código, consegui cadastrar e consultar duas contas recorrentes na mesma execução.
#### Registro do Ciclo 07 — 07/10
1. **Desafio do ciclo (em 1 frase):** Implementar uma estrutura capaz de armazenar várias contas recorrentes e permitir sua consulta durante a execução do programa.
2. **O que implementei (commits / arquivos / links):** No arquivo main.py, utilizei uma lista chamada contas_recorrentes para armazenar os registros cadastrados pelo usuário. Também implementei a opção de visualizar todas as contas registradas.
3. **Objeto(s) de conhecimento mobilizado(s):** Listas em Python, método append(), estruturas de repetição e iteração com for.
Utilizei append() para adicionar novas contas à lista e for para percorrer os registros e apresentar suas informações no terminal.
4. **Desvio ou erro encontrado + causa técnica:** Na primeira versão, o programa permitia cadastrar apenas uma conta por execução. Isso acontecia porque não existia um menu que possibilitasse repetir o cadastro.
Após a implementação do menu interativo, foi possível adicionar várias contas à mesma lista.
5. **Decisão de ajuste + fonte:** Utilizei uma lista porque ela permite armazenar vários registros e percorrê-los de maneira organizada. Cada conta é adicionada com append() e consultada por meio de um laço for.
Fonte: Documentação de Python sobre listas e orientações discutidas com o ChatGPT, verificadas por testes no terminal.
6. **Feedback recebido e o que mudei:** Realizei um teste cadastrando duas contas recorrentes, Água e Energia. O programa apresentou ambas corretamente na opção de consulta, confirmando o funcionamento da lista.
7. **Próximo passo:** Aprimorar a organização dos registros utilizando dicionários, permitindo acessar informações específicas de cada conta, como nome, valor e dia de vencimento.
