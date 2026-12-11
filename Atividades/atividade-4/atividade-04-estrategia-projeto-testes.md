# Atividade 3: Estratégia e Projeto de Testes do LocalEats

## 1. Identificação

**Unidade Curricular:** Qualidade de Software  
**Modalidade:** Individual  
**Data:** 11/12/2026

| Nome | Usuário no GitHub |
|---|---|
| Daniel Luis Bortolin da Silva | @ddahnn |

**Elemento de Competência:** EC4 – Planejar e projetar testes selecionando técnicas adequadas.

## 2. Tarefa 1: Planejamento dos testes

### 2.1 Objetivo dos testes

Verificar se o LocalEats calcula o valor do pedido corretamente quando adicionamos produtos ou alteramos suas quantidades, e se o sistema impede que seja realizado um pedido sem nenhum produto.

### 2.2 Escopo

| Integrante | Funcionalidade incluída | O que será verificado |
|---|---|---|
| Daniel | Fazer pedido | O cálculo do valor do pedido e o bloqueio de pedidos vazios. |

| Funcionalidade não incluída | Justificativa |
|---|---|
| Favoritar restaurantes | Não faz parte do fluxo de realização do pedido que escolhi testar. |

### 2.3 Abordagem

| Item | Decisão | Justificativa |
|---|---|---|
| Nível de teste | Sistema | O teste será feito diretamente pela interface do LocalEats. |
| Tipo de teste | Funcional | Quero verificar se as regras da funcionalidade estão funcionando corretamente. |
| Perspectiva | Caixa-preta | Vou trabalhar com as entradas e os resultados do sistema, sem precisar analisar o código. |
| Técnica | Tabela de decisão | O comportamento do sistema depende dos produtos adicionados e das alterações nas suas quantidades. |

### 2.4 Ambiente e responsabilidades

| Item | Definição |
|---|---|
| Ambiente necessário | LocalEats (https://local-eats-unisenac.vercel.app/), computador com navegador Chrome e internet, conta de teste cadastrada e restaurante com produtos disponíveis para pedido. |
| Responsável pelo planejamento | Daniel |
| Responsável pela especificação dos casos | Daniel |
| Responsável pela futura execução | Daniel |

### 2.5 Critérios

| Critério | Definição |
|---|---|
| Entrada | Sistema funcionando, conta de teste autenticada e produtos disponíveis com os seus valores. |
| Saída | Todos os três casos de teste executados, com os resultados registrados e possíveis erros identificados. |
| Suspensão | Sistema fora do ar, problema de conexão, impossibilidade de entrar na conta ou falta de produtos necessários para os testes. |

## 3. Tarefa 2: Riscos e técnicas de teste

### 3.1 Análise dos riscos

| ID | Integrante | Funcionalidade | Risco | Consequência | Probabilidade | Impacto | Prioridade | Justificativa |
|---|---|---|---|---|---|---|---|---|
| R01 | Daniel | Fazer pedido | O sistema calcular o valor errado ao adicionar produtos ou alterar suas quantidades. | O cliente pode pagar um valor diferente do que deveria. | Média | Alta | Alta | É um erro que afeta diretamente o valor do pedido e pode causar prejuízo ao cliente ou ao restaurante. |
| R02 | Daniel | Fazer pedido | O sistema permitir a confirmação de um pedido sem produtos. | O restaurante pode receber um pedido inválido e o cliente ficar sem saber o que foi solicitado. | Baixa | Alta | Média | Mesmo sendo uma situação menos provável, o sistema precisa impedir que pedidos vazios sejam realizados. |

As probabilidades são estimativas para o planejamento, não resultados de testes já realizados.

### 3.2 Aplicação da técnica

**Integrante:** Daniel  
**Funcionalidade:** Fazer pedido  
**Riscos relacionados:** R01 e R02  
**Técnica escolhida:** Tabela de decisão

**Por que escolhi essa técnica?**

Escolhi a tabela de decisão porque consigo separar as situações em que o cliente adiciona produtos, altera a quantidade ou fica sem nenhum produto no pedido. Dessa forma consigo definir o que o sistema deve fazer em cada situação.

**Aplicação da técnica**

Para os três cenários, considero o cliente autenticado e os produtos disponíveis.

| Regra | Pedido possui produtos? | Quantidade alterada? | Resultado esperado | Caso de teste |
|---|---|---|---|---|
| 1 | Sim | Não | Calcular o valor dos produtos adicionados e permitir seguir com o pedido. | CT01 |
| 2 | Sim | Sim | Atualizar o valor conforme a quantidade atual dos produtos. | CT02 |
| 3 | Não | Não se aplica | Impedir a realização do pedido. | CT03 |

**Casos derivados:** CT01, CT02 e CT03.

## 4. Tarefa 3: Casos de teste e rastreabilidade

### 4.1 Especificação dos casos de teste

#### CT01: Verificar o valor ao adicionar produtos ao pedido

**Integrante responsável:** Daniel  
**Funcionalidade:** Fazer pedido  
**Risco relacionado:** R01  
**Técnica utilizada:** Tabela de decisão

**Pré-condição:** O usuário está autenticado e existe um restaurante com pelo menos dois produtos disponíveis.

**Dados de entrada:**

- Produto A: 1 unidade.
- Produto B: 1 unidade.
- Valores dos produtos conforme o cardápio do restaurante.

**Passos:**

1. Acessar o LocalEats.
2. Selecionar um restaurante.
3. Adicionar uma unidade de cada produto ao pedido.
4. Conferir o valor apresentado.

**Resultado esperado:** O valor dos produtos deve ser a soma dos preços dos dois itens. Se houver alguma taxa informada, ela deve ser considerada separadamente no valor final. O sistema deve permitir seguir com o pedido se as demais condições estiverem atendidas.

#### CT02: Verificar o valor ao alterar a quantidade de um produto

**Integrante responsável:** Daniel  
**Funcionalidade:** Fazer pedido  
**Risco relacionado:** R01  
**Técnica utilizada:** Tabela de decisão

**Pré-condição:** O usuário está autenticado e existe apenas um produto no pedido com quantidade igual a 1.

**Dados de entrada:**

- Produto A: quantidade inicial 1.
- Nova quantidade: 2.
- Preço unitário conforme o cardápio.

**Passos:**

1. Acessar o pedido.
2. Alterar a quantidade do produto de 1 para 2.
3. Conferir a quantidade e o valor atualizado.

**Resultado esperado:** O sistema deve mostrar duas unidades do produto e atualizar o subtotal para duas vezes o seu preço unitário, somando ao total somente as taxas aplicáveis que forem informadas.

#### CT03: Impedir a realização de um pedido vazio

**Integrante responsável:** Daniel  
**Funcionalidade:** Fazer pedido  
**Risco relacionado:** R02  
**Técnica utilizada:** Tabela de decisão

**Pré-condição:** O usuário está autenticado e possui apenas um produto no pedido.

**Dados de entrada:**

- Produto A: 1 unidade.
- Quantidade de produtos após a remoção: 0.

**Passos:**

1. Acessar o pedido.
2. Remover o último produto.
3. Verificar se é possível confirmar o pedido sem produtos.

**Resultado esperado:** O sistema deve impedir a confirmação do pedido vazio, seja desabilitando a opção de confirmar ou informando que é necessário adicionar um produto. Nenhum pedido vazio deve ser criado.

### 4.2 Matriz de rastreabilidade

| Integrante | Funcionalidade | Risco ou requisito | Técnica utilizada | Casos de teste |
|---|---|---|---|---|
| Daniel | Fazer pedido | R01 – Cálculo incorreto do valor do pedido. | Tabela de decisão | CT01 e CT02 |
| Daniel | Fazer pedido | R02 – Realização de pedido vazio. | Tabela de decisão | CT03 |

Os dois riscos identificados possuem casos de teste relacionados.

## 5. Uso de inteligência artificial

**Ferramenta utilizada:** ChatGPT.

**Como foi utilizada:** Para ajudar a montar o planejamento, organizar os riscos e criar os casos de teste de acordo com a funcionalidade escolhida.

**Uma sugestão que precisou ser alterada ou rejeitada:** Ao invés de definir preços fixos para os produtos, foi utilizado o valor que estiver no cardápio, pois os preços podem mudar.

**Como as respostas foram verificadas:** O planejamento foi conferido com o enunciado da atividade, verificando a relação entre a funcionalidade, os dois riscos, a técnica e os três casos de teste. A página do LocalEats foi acessada e apresentou a tela de login. Os casos não foram executados e os resultados serão verificados futuramente.
