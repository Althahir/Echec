import unittest
from board import initial_position, BOARD_SIZE, create_empty_board
from piece import BLACK, WHITE
from rules import find_king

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