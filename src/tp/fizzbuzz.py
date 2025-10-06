def _token(i: int) -> str:
    if i % 15 == 0:
        return "FrisBee"
    if i % 3 == 0:
        return "Fizz"
    if i % 5 == 0:
        return "Buzz"
    return str(i)

def affiche(*args) -> str:
    """
    - affiche()         -> 1..100
    - affiche(n)        -> 1..n
    - affiche(n1, n2)   -> n1..n2 (inclus)
    """
    if len(args) == 0:
        n1, n2 = 1, 100
    elif len(args) == 1:
        n1, n2 = 1, int(args[0])
    elif len(args) == 2:
        n1, n2 = int(args[0]), int(args[1])
        if n2 < n1:
            raise ValueError("n2 doit être >= n1")
    else:
        raise TypeError("affiche() prend 0, 1 ou 2 arguments")

    return "".join(_token(i) for i in range(n1, n2 + 1))

