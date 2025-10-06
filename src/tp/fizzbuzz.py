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
    - affiche()         -> concatène 1..100
    - affiche(n)        -> concatène 1..n
    """
    if len(args) == 0:
        n1, n2 = 1, 100
    elif len(args) == 1:
        n1, n2 = 1, int(args[0])
    else:
        raise TypeError("affiche() prend 0 ou 1 argument")

    return "".join(_token(i) for i in range(n1, n2 + 1))
