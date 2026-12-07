# Atividade 4 — Testes Automatizados do LocalEats

## 1. Identificação

| Informação | Valor |
| --- | --- |
| Unidade curricular | Qualidade de Software |
| Turma | Qualidade de Software 2026 – 2 – manhã |
| Modalidade | Individual |
| Integrante | Daniel Luis Bortolin da Silva (@ddahnn) |
| Data da última execução | 07/12/2026 |
| Repositório | [exercicio-de-qualidade-software](https://github.com/ddahnn/exercicio-de-qualidade-software) |
| Diretório da atividade | `atividades/atividade-04` |

## 2. Integrante e responsabilidades

| ID | Integrante responsável | Tipo | Comportamento verificado | Arquivo e função |
| --- | --- | --- | --- | --- |
| TU01 | Daniel Luis Bortolin da Silva | Unitário | R$ 30,00 atinge o valor mínimo | `tests/test_regras_localeats.py::test_pedido_de_30_reais_atinge_minimo` |
| TU02 | Daniel Luis Bortolin da Silva | Unitário | R$ 29,99 fica abaixo do valor mínimo | `tests/test_regras_localeats.py::test_pedido_de_29_99_reais_nao_atinge_minimo` |
| TU03 | Daniel Luis Bortolin da Silva | Unitário | Valor negativo gera `ValueError` | `tests/test_regras_localeats.py::test_pedido_com_valor_negativo_gera_erro` |
| TF01 | Daniel Luis Bortolin da Silva | Funcional | O botão Criar Conta abre o formulário de cadastro | `tests/test_localeats.py::test_abre_formulario_de_cadastro` |

## 3. Testes unitários

A regra escolhida foi a do valor mínimo do pedido. A função `pedido_atingiu_valor_minimo(valor_pedido)` lança `ValueError` para valores negativos. Para os demais valores, ela retorna `True` a partir de R$ 30,00 e `False` abaixo desse limite. A implementação e os testes estão em [src/regras_localeats.py](src/regras_localeats.py) e [tests/test_regras_localeats.py](tests/test_regras_localeats.py).

## 4. Aplicação do TDD

### TDD de Daniel Luis Bortolin da Silva

| Etapa | O que foi feito |
| --- | --- |
| Regra escolhida | Verificar o valor mínimo do pedido. |
| Primeiro teste escrito | `test_pedido_de_30_reais_atinge_minimo` espera `True` para R$ 30,00. |
| Falha inicial | A função só tinha `raise NotImplementedError`. O teste falhou porque ainda faltava implementar o retorno. |
| Implementação mínima | A função retornou `True`, e o primeiro teste passou na execução seguinte. |
| Segundo teste escrito | `test_pedido_de_29_99_reais_nao_atinge_minimo` falhou porque a função ainda retornava `True` para R$ 29,99. Os dois testes passaram após a troca por `valor_pedido >= 30`. |
| Melhoria realizada | O terceiro teste mostrou que um valor negativo ainda retornava `False`. Foi adicionada uma verificação para lançar `ValueError` antes de comparar com o mínimo. |

## 5. Teste funcional com Playwright

O TF01 abre o [LocalEats](https://local-eats-unisenac.vercel.app/) em um navegador sem sessão. Na tela de login, o Playwright encontra o botão **Criar Conta** pelo nome e clica nele. Depois do clique, o teste verifica três resultados.

1. O campo de nome do cadastro, com o texto `Seu nome`, fica visível.
2. O botão **Registrar** fica visível dentro do formulário de cadastro.
3. O formulário de login fica oculto.

O teste usa os IDs dos formulários, o nome dos botões e o placeholder do campo de nome para localizar os elementos. As verificações do Playwright aguardam o estado esperado da página. O TF01 passou no Chromium. O código está em [tests/test_localeats.py](tests/test_localeats.py).

## 6. Resultado da execução

| Coletados | Aprovados | Reprovados |
| ---: | ---: | ---: |
| 4 | 4 | 0 |

A execução registrada foi feita no Linux com Python 3.12 e Chromium. A saída do pytest foi gravada com `tee`, equivalente ao `Tee-Object` do PowerShell. [relatorio-pytest.txt](relatorio-pytest.txt)

Para repetir a execução no PowerShell, rode os comandos a partir da raiz do repositório.

```powershell
cd atividades/atividade-4
python -m pip install -r requirements.txt
python -m playwright install chromium
python -m pytest -v | Tee-Object -FilePath relatorio-pytest.txt
```

## 7. Explicação individual

O teste escolhido foi o TF01. Ele começa sem uma conta conectada, por isso o LocalEats direciona o navegador para a tela de entrada. O clique testa se a pessoa consegue sair da tela de login e chegar ao formulário de cadastro. Se o botão mudar de aparência e o formulário continuar fechado, o teste falha. Ele também falha se a página deixar os dois formulários visíveis ao mesmo tempo.

## 8. Uso de inteligência artificial

| Item | Registro |
| --- | --- |
| Ferramenta utilizada | ChatGPT. |
| Como foi utilizada | Ajudou a organizar a atividade, escrever a função e os testes e registrar as etapas do TDD. |
| Sugestão alterada | A primeira ideia era testar o filtro de culinária. Ao abrir o site em um navegador sem sessão, o LocalEats redirecionou para o login. O teste passou a verificar a abertura do cadastro, que pode ser acessado a partir dessa tela. |
| Como o código foi verificado | Os testes unitários foram executados antes e depois dos ajustes na função. O teste funcional foi executado no Chromium contra o endereço real do LocalEats. O resultado dos quatro testes está no relatório. |

## 9. Diferenciais opcionais

Foi incluído um terceiro teste unitário, o TU03. Ele usa `pytest.raises(ValueError)` para confirmar que um valor negativo é tratado como entrada inválida. [tests/test_regras_localeats.py](tests/test_regras_localeats.py)
