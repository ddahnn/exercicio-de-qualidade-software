

def validar_item(item: dict) -> None:
    if item["preco"] <= 0:
        raise ValueError("O preco deve ser positivo.")

    if item["quantidade"] <= 0:
        raise ValueError("A quantidade deve ser positiva.")


def calcular_total(itens: list[dict]) -> float:
    """Calcula o total do pedido.
    """
    total = 0

    for item in itens:
        validar_item(item)
        total += item["preco"] * item["quantidade"]

    return total


def calcular_taxa_entrega(distancia_km, total_pedido):
    """Calcula a taxa de entrega conforme a distância e o valor do pedido."""
    if total_pedido >= 100:
        return 0

    taxa_base = 5
    distancia_excedente = max(0, distancia_km - 3)
    return taxa_base + distancia_excedente * 2
