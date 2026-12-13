import unittest
from piece import get_color, is_enemy
class TestPiece(unittest.TestCase):
    def test_get_color(self):
        """Verifie que get_color renvoie 'white' a une case qui contient une lettre en majuscule, 
        'black' a une case qui contient une lettre en minuscule et 'None' a une case vide
        """
        self.assertEqual(get_color("T"),"white")
        self.assertEqual(get_color("p"),"black")
        self.assertIsNone(get_color("."))

    def test_is_enemy(self):
        """Verifie que la fonction is_enemy renvoie 'True' si les cases entrées contiennent de pions/pieces de couleur differentes
        et 'False' si couleur identique ou si une case est vide
        """
        self.assertTrue(is_enemy("T","p"))
        self.assertFalse(is_enemy("T","P"))
        self.assertFalse(is_enemy("t","p"))
        self.assertFalse(is_enemy("T","."))
        self.assertFalse(is_enemy(".","p"))
        self.assertFalse(is_enemy(".","."))