from tp.fizzbuzz import affiche

def _debut_1_a_15():
    return "12Fizz4BuzzFizz78FizzBuzz11Fizz1314FrisBee"

def test_affiche_sans_param():
    out = affiche()
    assert out.startswith(_debut_1_a_15())
    assert "Fizz" in out
    assert "Buzz" in out
    assert "FrisBee" in out
    assert len(out) > 0


def test_affiche_avec_n():
    attendu = "12Fizz4BuzzFizz78FizzBuzz11Fizz1314FrisBee"  # 1..15
    assert affiche(15) == attendu

