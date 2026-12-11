# Registro do ciclo de TDD

## Cenário 1 — Taxa de entrega até 3 km

**Teste criado:** `test_taxa_entrega_ate_3_km`

- **Red:** o teste falhou na importação porque a função ainda não existia.
- **Green:** criei a função retornando 5.0. Os 5 testes passaram.

## Cenário 2 — Taxa acima de 3 km

**Teste criado:** `test_taxa_entrega_acima_de_3_km`

- **Red:** o teste esperava 7.0, mas a função retornava 5.0.
- **Green:** acrescentei R$ 2,00 por quilômetro acima de 3 km. Os 6 testes passaram.

## Cenário 3 — Entrega gratuita

**Teste criado:** `test_entrega_gratuita_a_partir_de_100_reais`

- **Red:** o teste esperava 0.0, mas a função retornava 9.0.
- **Green:** adicionei a condição para pedidos a partir de R$ 100,00, antes do cálculo da distância. Os 7 testes passaram.

## Refactor

Separei a taxa base e os quilômetros excedentes em variáveis. Usei o máximo entre zero e a diferença da distância para simplificar o cálculo, sem mudar as regras.

**Resultado final:** 7 testes passaram (4 do projeto original e 3 novos).
