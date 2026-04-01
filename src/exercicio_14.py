def generate_numbers(n: int) -> list[int]:
    """
    Gera uma lista de números de 1 até n.

    Args:
        n (int): limite superior

    Returns:
        list[int]: lista [1, 2, ..., n]
    """
    lista_numeros = []
    i = 0
    while i < n:
        i+= 1
        lista_numeros.append(i)        

    return lista_numeros
