import pytest

from src.regras_localeats import pedido_atingiu_valor_minimo


# Responsável: Daniel Luis Bortolin da Silva
def test_pedido_de_30_reais_atinge_minimo():
    assert pedido_atingiu_valor_minimo(30) is True


# Responsável: Daniel Luis Bortolin da Silva
def test_pedido_de_29_99_reais_nao_atinge_minimo():
    assert pedido_atingiu_valor_minimo(29.99) is False


# Responsável: Daniel Luis Bortolin da Silva
def test_pedido_com_valor_negativo_gera_erro():
    with pytest.raises(ValueError):
        pedido_atingiu_valor_minimo(-0.01)
