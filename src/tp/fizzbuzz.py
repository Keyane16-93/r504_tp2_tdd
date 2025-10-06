def _token(i: int) -> str:
    if i % 15 == 0:
        return "FrisBee"
    if i % 3 == 0:
        return "Fizz"
    if i % 5 == 0:
        return "Buzz"
    return str(i)

def affiche() -> str:
    # Retourne la concaténation de 1 à 100 avec les règles Fizz/Buzz/FrisBee
    return "".join(_token(i) for i in range(1, 101))
