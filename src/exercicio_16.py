def odd_numbers(n: int) -> list[int]:
    """
    Retorna os números ímpares de 1 até n.

    Args:
        n (int): limite superior

    Returns:
        list[int]: lista de números ímpares
    """
    lista_impares = []
    i = 1
    
    while i <= n:
        if i%2 != 0:
            lista_impares.append(i)        
        i+= 1
    
    return lista_impares
