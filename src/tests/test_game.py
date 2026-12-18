import unittest
from game import valid_write

class TestGame(unittest.TestCase):
    def test_valid_write_true(self):
        """Vérifie que valid_write renvoie True si la case saisie est juste"""
        self.assertTrue(valid_write("e2"))

    def test_valid_write_short(self):
        """Vérifie que valid_write renvoie False si la saisie est a moins de 2 caracteres"""
        self.assertFalse(valid_write("e"))

    def test_valid_write_long(self):
        """Vérifie que valid_write renvoie False si la saisie est a plus de 2 caracteres"""
        self.assertFalse(valid_write("e2e4"))

    def test_valid_write_empty(self):
        """Vérifie que valid_write renvoie False si la saisie est vide"""
        self.assertFalse(valid_write(""))

    def test_valid_write_first_integer(self):
        """Vérifie que valid_write renvoie False si le premier caractere de la case saisie est un chiffre"""
        self.assertFalse(valid_write("22"))

    def test_valid_write_last_string(self):
        """Vérifie que valid_write renvoie False si le 2e caractere de la case saisie est une lettre"""
        self.assertFalse(valid_write("ee"))

    def test_valid_write_first_bang(self):
        """Vérifie que valid_write renvoie False si le premier caractere de la case saisie est un point d'exclamation"""
        self.assertFalse(valid_write("!2"))

    def test_valid_write_last_bang(self):
        """Vérifie que valid_write renvoie False si le 2e caractere de la case saisie est un point d'exclamation"""
        self.assertFalse(valid_write("e!"))

    def test_valid_write_column_outside(self):
        """Vérifie que valid_write renvoie False si la case saisie a une colonne qui est en dehors du plateau"""
        self.assertFalse(valid_write("i2"))

    def test_valid_write_row_outside(self):
        """Vérifie que valid_write renvoie False si la case saisie a une ligne qui est en dehors du plateau"""
        self.assertFalse(valid_write("f9"))

    def test_valid_write_row_0(self):
        """Vérifie que valid_write renvoie False si numéro de ligne demandée est le 0"""
        self.assertFalse(valid_write("e0"))
