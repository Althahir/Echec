import unittest
from board import create_empty_board
class TestBoard(unittest.TestCase):
    def test_create_empy_board(self):
        """Verifie que la fonction renvoie bien 8 lignes de 8 cases chacune"""
        self.assertEqual(create_empty_board())