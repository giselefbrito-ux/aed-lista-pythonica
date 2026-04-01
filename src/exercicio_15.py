def sum_numbers(n: int) -> int:
    """
    Calcula a soma dos números de 1 até n.

    Args:
        n (int): limite superior

    Returns:
        int: soma total
    """
    
    i = 1
    soma_total = 0 

    while i <= n: 
        soma_total += i
        i+= 1

    return soma_total 


    
