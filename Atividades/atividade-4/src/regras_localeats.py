def pedido_atingiu_valor_minimo(valor_pedido):
    """Verifica se o valor do pedido chega a R$ 30,00."""
    if valor_pedido < 0:
        raise ValueError("O valor do pedido deve ser maior ou igual a zero.")

    return valor_pedido >= 30
