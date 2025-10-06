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

def test_affiche_intervalle_simple():
    # 5..10  => 5(Buzz) 6(Fizz) 7 8 9(Fizz) 10(Buzz)
    assert affiche(5, 10) == "BuzzFizz78FizzBuzz"

def test_affiche_intervalle_decale():
    # 10..16 => 10(Buzz) 11 12(Fizz) 13 14 15(FrisBee) 16
    assert affiche(10, 16) == "Buzz11Fizz1314FrisBee16"

def test_affiche_intervalle_invalide():
    import pytest
    with pytest.raises(ValueError):
        affiche(10, 5)  # n2 < n1 -> erreur
