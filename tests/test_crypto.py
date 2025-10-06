from tp.crypto import crypt

def test_crypt_decalage_par_defaut_simple():
    # ABC -> BCD, xyz -> yza
    assert crypt("ABC") == "BCD"
    assert crypt("xyz") == "yza"

def test_crypt_conserve_non_lettres():
    # les espaces/ponctuations/chiffres restent tels quels
    assert crypt("Hello, World! 123") == "Ifmmp, Xpsme! 123"

def test_crypt_bouclage_fin_alphabet():
    # z -> a, Z -> A
    assert crypt("z") == "a"
    assert crypt("Z") == "A"

