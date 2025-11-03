"""
Funções auxiliares para manipulação e formatação de dados.
"""


def parse_valor(valor_str: str) -> float:
    """
    Converte uma string de valor monetário em float.
    Exemplo: "R$ 250,00" → 250.00

    :param valor_str: valor como string
    :return: valor em float
    """
    valor_str = valor_str.replace("R$", "").replace(",", ".").strip()
    try:
        return float(valor_str)
    except ValueError:
        return 0.0
