import unittest
from board import create_empty_board, BOARD_SIZE, initial_position, board_to_string, square_to_indices, indices_to_square, is_on_board
class TestBoard(unittest.TestCase):
    def test_create_empty_board(self):
        """Verifie que la fonction renvoie bien 8 lignes de 8 cases chacune"""
        board=create_empty_board(BOARD_SIZE)
        lines=len(board)
        columns=len(board[0])
        self.assertEqual(lines,BOARD_SIZE)
        self.assertEqual(columns,BOARD_SIZE)

    def test_piece_position_changes_only_one_square(self):
        """Verifie qu'une pièce posée sur une case n'apparait pas sur une autre"""
        board=create_empty_board(BOARD_SIZE)
        board[7][0]="T"
        self.assertEqual(board[7][0],"T")
        self.assertEqual(board[0][0],".")

    def test_initial_position(self):
        """Verifie que initial_position place bien les pions et pièces aux bons emplacements"""
        board=initial_position()
        self.assertEqual(board[7][0],"T")   #a1 doit contenir une tour blanche
        self.assertEqual(board[7][4],"R")   #e1 doit contenir un roi blanc
        self.assertEqual(board[0][3],"d")   #d8 doit contenir une dame noire
        self.assertEqual(board[6][4],"P")   #e2 doit contenir un pion blanc
        self.assertEqual(board[1][4],"p")   #e7 doit contenir un pion noir
        self.assertEqual(board[4][4],".")   #e4 doit contenir une case vide

    def test_board_to_string(self):
        """
        Verifie que le plateau contient la ligne de lettres, contient le numero de 
        ligne '8 ' (la rangée du haut) et contient le symbole du roi (\u2654)
        """
        test=board_to_string(initial_position())
        self.assertIn("  a b c d e f g h",test)
        self.assertIn("8 ",test)
        self.assertIn("\u2654",test)

    def test_square_to_indices(self):
        """Verifie qu'un indice de position sur le plateau donné renvoie le bon tuple"""
        self.assertEqual(square_to_indices("e2"),(6,4))
        self.assertEqual(square_to_indices("a8"),(0,0))
        self.assertEqual(square_to_indices("h1"),(7,7))

    def test_indices_to_square(self):
        """Verifie qu'un tuple donnée renvoie un indice de position sur le plateau"""
        self.assertEqual(indices_to_square(6,4),"e2")
        self.assertEqual(indices_to_square(0,0),"a8")
        self.assertEqual(indices_to_square(7,7),"h1")

    def test_is_on_board(self):
        """Verifie qu'un tuple donné renvoie True si c'est un indice de position du plateau et False sinon"""
        self.assertTrue(is_on_board(0,0))
        self.assertTrue(is_on_board(7,7))
        self.assertFalse(is_on_board(8,3))
        self.assertFalse(is_on_board(3,-1))


    