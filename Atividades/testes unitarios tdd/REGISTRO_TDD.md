# Registro do ciclo de TDD

## Cenário 1 - Taxa de R$ 5 até 3 km

- Red: o teste `test_taxa_entrega_ate_tres_km` falhou porque a função ainda não existia. Resultado: 1 falhou, 4 passaram.
- Green: foi criado o retorno de R$ 5. Resultado: 5 passaram.

## Cenário 2 - Taxa acima de 3 km

- Red: o teste `test_taxa_entrega_acima_de_tres_km` esperava R$ 7, mas a função retornava R$ 5. Resultado: 1 falhou, 5 passaram.
- Green: foi acrescentado R$ 2 por quilômetro que ultrapassa 3 km. Resultado: 6 passaram.

## Cenário 3 - Entrega gratuita

- Red: o teste `test_entrega_gratuita_a_partir_de_cem_reais` esperava R$ 0, mas a função retornava R$ 9. Resultado: 1 falhou, 6 passaram.
- Green: foi adicionada a condição para pedidos a partir de R$ 100. Resultado: 7 passaram.

## Refactor

A função foi simplificada usando uma variável para a taxa base e outra para a distância excedente. As importações dos testes foram agrupadas, sem alterar o comportamento.

Resultado final: 7 testes passaram, sendo 4 originais e 3 novos.
