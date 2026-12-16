import unittest
from board import initial_position, BOARD_SIZE, create_empty_board
from piece import BLACK, WHITE
from rules import find_king, is_attacked_king

class TestRules(unittest.TestCase):
    def setUp(self):
        self.board=initial_position()

    def test_find_king_white(self):
        """Vérifie que find_king renvoie bien l'emplacement du roi blanc quand il est demandé"""
        self.assertEqual(find_king(self.board, WHITE),"e1")

    def test_find_king_black(self):
        """Vérifie que find_king renvoie bien l'emplacement du roi noir quand il est demandé"""
        self.assertEqual(find_king(self.board, BLACK),"e8")

    def test_find_king_alone(self):
        """Vérifie que find_king renvoie bien l'emplacement du roi demandé même s'il est seul sur le plateau"""
        board=create_empty_board(BOARD_SIZE)
        board[5][5]="R"
        self.assertEqual(find_king(board, WHITE),"f3")

    def test_find_king_empty(self):
        """Vérifie que find_king renvoie None quand il n'y a pas de roi sur le plateau"""
        board=create_empty_board(BOARD_SIZE)
        self.assertIsNone(find_king(board, WHITE))

    def test_is_attacked_king_pawn(self):
        """Vérifie que is_attacked_king renvoie True si le roi de la couleur demandée est accessible par un pion adverse"""
        self.board[1][3]="P"
        self.assertTrue(is_attacked_king(self.board, BLACK))

    def test_is_attacked_king_false(self):
        """Vérifie que is_attacked_king renvoie False avec la disposition de depart de toutes les pièces"""
        self.assertFalse(is_attacked_king(self.board, WHITE))   

    def test_is_attacked_king_no_king(self):
        """Vérifie que is_attacked_king renvoie False si aucun roi de la couleur demandée n'est sur le plateau"""
        board=create_empty_board(BOARD_SIZE)
        self.assertFalse(is_attacked_king(board, WHITE))   

    def test_is_attacked_king_rook_true(self):
        """Vérifie que is_attacked_king renvoie True si le roi de la couleur demandée est accessible par une tour adverse"""
        self.board[1][4]="."
        self.board[3][4]="T"
        self.assertTrue(is_attacked_king(self.board, BLACK))

    def test_is_attacked_king_rook_false(self):
        """Vérifie que is_attacked_king renvoie False si le roi de la couleur demandée est dans la même colonne que la tour adverse mais qu'un pion est entre eux"""
        self.board[3][4]="T"
        self.assertFalse(is_attacked_king(self.board, BLACK))

    def test_is_attacked_king_false_pawn(self):
        """Vérifie que is_attacked_king renvoie False si un pion ennemi est face au roi (inaccessible par le pion adverse puisqu'il capture en diagonale)"""
        self.board[1][4]="P"
        self.assertFalse(is_attacked_king(self.board, BLACK))

    def test_is_attacked_king_true_knight(self):
        """Vérifie que is_attacked_king renvoie True si le roi de la couleur demandée est accessible par un cavalier adverse même si des pions sont entre eux"""
        self.board[2][3]="C"
        self.assertTrue(is_attacked_king(self.board, BLACK))    