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
#### Registro do Ciclo 08 — 14/10
1. **Desafio do ciclo (em 1 frase):** Organizar as informações das contas recorrentes utilizando dicionários e permitir que o usuário consulte os registros cadastrados.
2. **O que implementei (commits / arquivos / links):** No arquivo main.py, utilizei dicionários para representar cada conta recorrente, armazenando nome, valor e dia de vencimento. Também implementei a opção 3 do menu, que permite visualizar todas as contas cadastradas.
3. **Objeto(s) de conhecimento mobilizado(s):** Dicionários em Python, pares de chave e valor, estruturas condicionais, listas e iteração com for.
Cada conta possui três chaves: nome, valor e vencimento. Essas informações são acessadas durante a consulta.
4. **Desvio ou erro encontrado + causa técnica:** Durante o desenvolvimento, identifiquei que a versão inicial não permitia consultar várias contas cadastradas na mesma execução. A causa era a ausência de um menu de consulta e de uma estrutura para organizar múltiplos registros.
A implementação de uma lista contendo dicionários permitiu resolver essa limitação.
5. **Decisão de ajuste + fonte:** Escolhi utilizar dicionários porque eles permitem organizar as informações por meio de chaves e valores, facilitando a identificação e o acesso aos dados de cada conta recorrente.
Também utilizei uma lista para armazenar os dicionários e um laço for para percorrer os registros cadastrados.
Fonte de referência: Python Software Foundation. The Python Tutorial, seção 5.5 — Dictionaries. Documentação oficial do Python.
6. **Feedback recebido e o que mudei:** Durante os testes, confirmei que o sistema conseguia apresentar duas contas recorrentes, Água e Energia, com seus respectivos valores e vencimentos.
O resultado demonstrou que a estrutura de lista com dicionários estava funcionando para a consulta dos registros.
7. **Próximo passo:** mplementar funcionalidades de edição e exclusão de contas, além de adicionar armazenamento permanente dos dados para que os registros não sejam perdidos ao encerrar o programa.
### 🧩 CAMPO 03 — Execução e desvios
*AV Qualis — Grupo 2 | Sábado 21/11, 23h59*

**3a. O que descobri que mudou minha compreensão do problema (mínimo 2 achados, com objeto de conhecimento associado):**
1.1. Descobri que calcular o saldo financeiro não era suficiente para atender às necessidades do usuário. O sistema também precisava permitir o cadastro e a consulta de despesas recorrentes, como água e energia.
Objeto de conhecimento: Estruturas condicionais, estruturas de repetição e entrada e saída de dados.

2. Percebi que armazenar várias contas exigia uma estrutura mais organizada. A utilização de listas com dicionários permitiu reunir diferentes registros e acessar informações específicas, como nome, valor e vencimento.
Objeto de conhecimento: Listas, dicionários e iteração com for.

**3b. Desvio em relação ao Campo 02 (ao menos 1 — causa técnica):**
- **Desvio:** O projeto inicialmente estava concentrado no cálculo do saldo financeiro, mas foi ampliado para incluir o gerenciamento de contas recorrentes.

- **Causa técnica:** A estrutura inicial executava apenas uma sequência de entradas e cálculos, sem um menu de navegação ou uma estrutura para armazenar múltiplos registros.

**3c. Decisão de ajuste (ao menos 1) com justificativa e fonte:**
- **Decisão:** Reorganizei o programa utilizando um menu com while True, uma lista para armazenar as contas e dicionários para representar cada registro.
- **Fonte:** Essa organização permite cadastrar várias contas, consultar suas informações e navegar entre as funcionalidades sem reiniciar o programa.
Fonte de referência: Python Software Foundation. The Python Tutorial, seção 5 — Data Structures. https://docs.python.org/pt-br/3/tutorial/datastructures.html
**Objeto de conhecimento mobilizado nesta decisão:** Estruturas de repetição, listas e dicionários.
### 🧩 CAMPO 04 — Interação com IA
*AV Qualis — Grupo 2 | Sábado 21/11, 23h59 | OBRIGATÓRIO*

> **Obrigatório e avaliado. Print sem análise crítica = devolução imediata. Reproduzir a IA sem questionamento = reprovado.**

**4a. Ferramenta:** ChatGPT (OpenAI)  **Data:** 21/12/2026

**4b. Pergunta formulada (transcrita integralmente):**

> Estou desenvolvendo um sistema de controle financeiro em Python para pequenos empreendedores. Durante minha última defesa técnica, meu professor sugeriu que eu incrementasse o projeto, adicionando funcionalidades que tornassem o sistema mais completo.

Com base nessa orientação, pretendo implementar o gerenciamento de despesas recorrentes, como água, energia e internet, com vencimentos mensais definidos.
Minha proposta é utilizar contas_recorrentes = [] para armazenar os registros em dicionários com as chaves "nome", "valor" e "vencimento". Também pretendo utilizar append() para cadastrar despesas, for para consultar os registros e date.today() para verificar os vencimentos.
Quero integrar essa funcionalidade ao menu existente, estruturado com while True, mantendo as validações com if, elif, else e operadores lógicos.
Qual seria a melhor forma de implementar essa funcionalidade, garantindo organização, validação dos dados e possibilidade de futuras melhorias, como edição, exclusão e armazenamento permanente?

**4c. Resposta da IA (resumida em parágrafo):**

> A melhor abordagem é implementar o gerenciamento de despesas recorrentes utilizando listas e dicionários para armazenar informações como nome, valor e vencimento. O método append() permite cadastrar novas contas, enquanto o laço for possibilita consultar os registros.

Com date.today() e estruturas condicionais, o sistema pode identificar os vencimentos e validar os dados informados, garantindo maior organização e confiabilidade.

Recomendo integrar essas funcionalidades ao menu existente e, futuramente, implementar opções de edição, exclusão e armazenamento permanente, tornando o aplicativo mais completo e funcional.

**4d. O que aceitei — com referência ao objeto de conhecimento do componente:**

> Aceitei a sugestão de utilizar listas e dicionários para organizar as despesas recorrentes, além do método append() para cadastrar novas contas e do laço for para consultar os registros.

Também considerei adequada a utilização de date.today() e estruturas condicionais para verificar os vencimentos, integrando essas funcionalidades ao menu existente.

Objetos de conhecimento: Listas, dicionários, estruturas de repetição, operadores lógicos e estruturas condicionais.

**4e. O que questionei ou descartei — com argumento técnico ou fonte:**

> Questionei a utilização de listas como única forma de armazenamento, pois os dados são perdidos quando o programa é encerrado. Também considerei que a verificação do vencimento com date.today() não permite identificar se uma conta foi realmente paga.

Por isso, decidi manter essas funcionalidades na versão atual e deixar o armazenamento permanente e o controle de pagamentos para futuras melhorias.

Fundamentação técnica: Documentação oficial do Python, especialmente os conceitos de estruturas de dados e manipulação de arquivos.
#### Registro do Ciclo 09 — 21/10
1. **Desafio do ciclo (em 1 frase):** Completar as operações do CRUD, permitindo a edição e a exclusão das contas recorrentes cadastradas.
2. **O que implementei (commits / arquivos / links):** No arquivo main.py, adicionei as opções de edição e exclusão de contas recorrentes, ampliando o menu principal para seis opções. Também implementei a validação dos registros selecionados e a confirmação antes da exclusão.
3. **Objeto(s) de conhecimento mobilizado(s):** Operações CRUD, listas, dicionários, índices, estruturas condicionais, estruturas de repetição e métodos como pop(), além das funções enumerate() e len().
4. **Desvio ou erro encontrado + causa técnica:** Durante a atualização do menu, identifiquei que o programa não encerrava corretamente ao selecionar a opção 6. Uma das causas identificadas foi a duplicação da estrutura while True, fazendo com que o comando break encerrasse apenas o laço interno.
5. **Decisão de ajuste + fonte:** Corrigi a estrutura de repetição, mantendo apenas um while True, e reiniciei a execução do programa. Também utilizei a validação dos índices para impedir a edição ou exclusão de contas inexistentes.
Fonte de referência: Python Software Foundation. Documentação oficial do Python, seções 4 e 5, sobre controle de fluxo e estruturas de dados.
https://docs.python.org/pt-br/3/tutorial/
6. **Feedback recebido e o que mudei:** Após os testes realizados no terminal, confirmei o funcionamento das operações de cadastro, consulta, edição e exclusão. Também verifiquei que a opção de saída passou a encerrar corretamente o programa.
7. **Próximo passo:** Modularizar o código utilizando funções, separando as responsabilidades de cada operação para melhorar a organização, a manutenção e a reutilização do código.
#### Registro do Ciclo 10 — 28/10
1. **Desafio do ciclo (em 1 frase):** Modularizar o sistema de controle financeiro utilizando funções para melhorar a organização, a manutenção e a reutilização do código.
2. **O que implementei (commits / arquivos / links):** Reestruturei o arquivo main.py, dividindo suas funcionalidades nas seguintes funções:
consultar_saldo()
cadastrar_conta()
visualizar_contas()
selecionar_conta()
editar_conta()
excluir_conta()
menu()
Cada função possui uma responsabilidade específica dentro do sistema.
3. **Objeto(s) de conhecimento mobilizado(s):** Modularização, definição de funções com def, chamadas de funções, retorno de valores com return, escopo de variáveis e reutilização de código.
4. **Desvio ou erro encontrado + causa técnica:** Na versão anterior, todas as funcionalidades estavam concentradas dentro da estrutura while True. Além disso, a lógica de seleção e validação de contas estava duplicada nas operações de edição e exclusão, dificultando a manutenção do código.
5. **Decisão de ajuste + fonte:** Decidi separar as funcionalidades em funções independentes e criar a função selecionar_conta() para reutilizar a lógica de seleção nas operações de edição e exclusão.
Essa alteração tornou o código mais organizado e reduziu a repetição de comandos.
Fonte de referência: Python Software Foundation. Documentação oficial do Python, seção 4.8 — Definindo funções.
https://docs.python.org/pt-br/3/tutorial/controlflow.html
6. **Feedback recebido e o que mudei:** Após os testes no terminal, confirmei que as funcionalidades anteriores continuaram funcionando mesmo após a modularização. A nova estrutura facilitou a identificação e a manutenção de cada operação.
7. **Próximo passo:** Aplicar o conceito de recursividade em uma funcionalidade do sistema, utilizando um caso base e chamadas recursivas.
#### Registro do Ciclo 11 — 04/11
1. **Desafio do ciclo (em 1 frase):** Aplicar a recursividade para calcular o valor total das despesas recorrentes cadastradas no sistema.
2. **O que implementei (commits / arquivos / links):** Adicionei ao arquivo main.py a função calcular_total_recorrente(), responsável por percorrer os registros recursivamente e somar seus valores. Integrei essa função à visualização das contas cadastradas.
3. **Objeto(s) de conhecimento mobilizado(s):** Recursividade, caso base, chamadas recursivas, pilha de execução, parâmetros, índices de listas e retorno de valores.
4. **Desvio ou erro encontrado + causa técnica:** Durante a implementação, encontrei o erro IndentationError: unexpected indent, causado pela indentação incorreta da variável total dentro da função visualizar_contas().
5. **Decisão de ajuste + fonte:** Corrigi a indentação, posicionando o cálculo do total fora do laço for, mas dentro da função de visualização. Também utilizei um caso base para encerrar as chamadas recursivas quando o índice alcança o final da lista.
Fonte de referência: Python Software Foundation. Documentação oficial do Python, seção sobre erros e exceções.
https://docs.python.org/pt-br/3/tutorial/errors.html
6. **Feedback recebido e o que mudei:** Após corrigir o erro, realizei um teste com três despesas recorrentes, nos valores de R$ 250,00, R$ 100,00 e R$ 120,00. O sistema apresentou corretamente o total de R$ 470,00, confirmando o funcionamento da implementação nesse cenário.
7. **Próximo passo:** Refatorar o código, aprimorar as validações e melhorar a qualidade e a manutenção do sistema.
#### Registro do Ciclo 12 — 11/11
1. **Desafio do ciclo (em 1 frase):** Refatorar o código para melhorar sua organização, eliminar duplicações e aprimorar a validação dos dados financeiros.
2. **O que implementei (commits / arquivos / links):** No arquivo main.py, implementei a função validar_conta(), centralizando as validações utilizadas no cadastro e na edição de contas.
Também utilizei isfinite() para impedir a entrada de valores financeiros infinitos ou indefinidos e reorganizei a inicialização do programa com if __name__ == "__main__":.
3. **Objeto(s) de conhecimento mobilizado(s):** Refatoração, modularização, reutilização de código, parâmetros, retorno de valores, operadores lógicos e validação de dados.
4. **Desvio ou erro encontrado + causa técnica:** Identifiquei que as funções de cadastro e edição possuíam regras de validação duplicadas, dificultando futuras alterações. Além disso, a validação anterior não verificava valores numéricos especiais, como NaN e inf.
5. **Decisão de ajuste + fonte:** Decidi centralizar as validações em uma única função reutilizável, reduzindo a duplicação de código e facilitando a manutenção. Também utilizei a função isfinite() da biblioteca math para verificar se os valores informados são finitos.
Fonte de referência: Python Software Foundation. Documentação oficial do Python, biblioteca math.
https://docs.python.org/pt-br/3/library/math.html
6. **Feedback recebido e o que mudei:** Após a revisão do código e os testes no terminal, aprimorei as validações e a organização das funções, buscando preservar as funcionalidades desenvolvidas nos ciclos anteriores.
7. **Próximo passo:** Implementar futuramente o armazenamento permanente dos dados, o controle de pagamentos e uma interface gráfica para melhorar a experiência do usuário.
### 🧩 CAMPO 05 — Registro de Revisão por Pares (revisão nº 2)
**Justificativa de pendência:**

A revisão por pares não foi realizada devido à ausência de uma dupla para a atividade. Aguardo orientação do professor sobre a possibilidade de realizar uma avaliação técnica alternativa de forma individual.
### 🧩 CAMPO 06 — Próximos passos para a defesa
*AV Qualis — Grupo 3 | Individual | Quinta 26/11, 23h59*

**6a. Decisão técnica que defendo com plena autonomia — o que aprendi que é exclusivamente meu e não consigo transferir para nenhum colega:**

> A utilização de listas e dicionários para organizar as despesas recorrentes foi uma decisão importante para o desenvolvimento do sistema. Compreendi como armazenar, consultar, atualizar e excluir registros, utilizando índices e estruturas de repetição. Essa organização permitiu implementar as quatro operações do CRUD de maneira funcional.

**6b. Lacuna técnica e plano de ação para saná-la:**

- **Lacuna:** Armazenamento permanente dos dados. Atualmente, as contas cadastradas são perdidas quando o programa é encerrado.
- **Plano de ação (passos e datas):** 
28/11: Estudar a manipulação de arquivos JSON em Python.
29/11: Desenvolver funções para salvar e recuperar os registros.
30/11: Realizar testes de persistência dos dados e corrigir possíveis erros

**6c. Pergunta que a banca pode fazer — com resposta fundamentada (mínimo 5 linhas):**

- **Pergunta:** Como você adaptaria seu sistema para garantir que as informações financeiras não fossem perdidas após o encerramento do programa?
- **Resposta:**

> Utilizaria arquivos JSON para implementar a persistência dos dados financeiros.

Como o sistema já utiliza listas e dicionários, essa estrutura facilita a conversão dos registros para o formato JSON.
Criaria uma função responsável por salvar os dados após cada operação de cadastro, edição ou exclusão.
Também implementaria uma função para recuperar os registros durante a inicialização do programa.
Dessa forma, seria possível preservar as informações entre diferentes execuções, mantendo a organização e a modularização do código.
**Objeto de conhecimento mobilizado:** Listas, dicionários, funções, modularização e manipulação de arquivos.
**Fonte:** Python Software Foundation. Documentação oficial do Python — JSON encoder and decoder.
### 🧩 CAMPO 07 — Evolução conceitual
*AV Qualis — Grupo 3 | Individual | Quinta 26/11, 23h59*

*Evidência rastreável de aprendizagem entre o início e o encerramento do ciclo AFP.*

**7a. O que eu pensava no início do ciclo (com base no Campo 01 — registrar a hipótese inicial e os objetos de conhecimento que achava conhecer):**

> Inicialmente, minha proposta era desenvolver um sistema simples de controle financeiro para pequenos empreendedores,tendo em vista a realidade proxima do empreendedorismo da minha familia. Acreditava que os conhecimentos básicos de variáveis, operadores matemáticos e estruturas condicionais seriam suficientes para desenvolver o projeto. Ao longo do desenvolvimento, percebi a importância de outros conceitos, como estruturas de dados, modularização e validação de informações. 

**7b. O que aprendi — conceitos, princípios ou relações técnicas que não dominava no início e que agora consigo explicar com precisão (mínimo 3 objetos de conhecimento):**

| OBJETO DE CONHECIMENTO | O QUE EU NÃO DOMINAVA | O QUE APRENDI E CONSIGO DEMONSTRAR | EVIDÊNCIA (campo do Logbook onde aparece) |
|---|---|---|---|
| Listas e dicionários | Organização de múltiplos registros | Armazenar e manipular contas recorrentes | Ciclo 09 |
| Modularização | Divisão das responsabilidades do código | Criar funções específicas para cada operação | Ciclo 10 |
| Recursividade | Funcionamento de chamadas recursivas | Calcular o total das despesas utilizando uma função recursiva | Ciclo 11 |
| Refatoração | Reutilização de código e redução de duplicações |Centralizar as regras de validação em uma única função | Ciclo 12 |
**7c. Conceitos que precisei corrigir ao longo do ciclo — onde eu estava equivocado e o que o corrigiu (Fechamento Teórico, pesquisa, Peer Review, arguição):**

1. **Equívoco:** Considerava faturamento e saldo financeiro como conceitos equivalentes. — **Correção:** Compreendi que o saldo financeiro corresponde à diferença entre receitas e despesas, enquanto o faturamento representa o valor obtido pelas vendas de produtos ou serviços.
   **O que corrigiu:**  Os exercícios iniciais e a implementação da consulta de saldo financeiro.
2. **Equívoco:** Considerava suficiente verificar apenas se um valor financeiro era negativo. — **Correção:**  Compreendi que também é necessário verificar se o valor é finito, evitando entradas inválidas como NaN e inf.
   **O que corrigiu:** A revisão técnica do código e o processo de refatoração realizado no Ciclo 12.

**7d. Transferência — como este aprendizado se aplica a um contexto diferente do problema trabalhado (ao menos 1 exemplo concreto da área de formação):**

> Os conhecimentos adquiridos podem ser aplicados no desenvolvimento de um sistema de cálculo de médias escolares. Utilizando funções, estruturas condicionais e validação de dados, seria possível verificar as notas informadas, calcular a média dos estudantes e determinar sua situação acadêmica, evitando entradas inválidas e mantendo o código organizado.

**7e. Avaliação honesta do próprio percurso — o que ainda não domino e preciso aprofundar após este ciclo:**

> Durante o desenvolvimento do projeto, ampliei meus conhecimentos em lógica de programação e Python. Entretanto, ainda preciso aprofundar meus estudos sobre persistência de dados, bancos de dados, testes automatizados e desenvolvimento de interfaces gráficas. Pretendo continuar praticando esses conceitos para desenvolver sistemas mais completos, seguros e eficientes.
