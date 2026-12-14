import unittest
from board import create_empty_board, initial_position, BOARD_SIZE
from move import move_tower

class TestMove(unittest.TestCase):
    def setUp(self):
        self.board=create_empty_board(BOARD_SIZE)

    def test_move_tower_meet_enemy(self):
        """Vérifie que la liste des déplacements de la tour contient toutes les directions correctes jusqu'au bord du plateau
        (si elle rencontre un ennemi elle interrompt son deplacement dans cette direction a la case de l'ennemi)"""
        self.board[4][3]="T"
        self.board[6][3]="p"
        self.assertCountEqual(move_tower(self.board, "d4"), ['d3', 'd2', 'd5', 'd6', 'd7', 'd8', 'e4', 'f4', 'g4', 'h4', 'c4', 'b4', 'a4'])

    def test_move_tower_meet_friend(self):
        """Vérifie que la liste des déplacements de la tour contient toutes les directions correctes jusqu'au bord du plateau
        (si elle rencontre un ami elle interrompt son deplacement dans cette direction avant la case de l'ami)"""
        self.board[4][3]="T"
        self.board[6][3]="P"
        self.assertCountEqual(move_tower(self.board, "d4"), ['d3', 'd5', 'd6', 'd7', 'd8', 'e4', 'f4', 'g4', 'h4', 'c4','b4','a4'])

    def test_move_tower_board_empty(self):
        """Vérifie que la liste des déplacements de la tour contient toutes les directions correctes jusqu'au bord du plateau
        (sur un plateau vide, sans autre pièce)"""
        self.board[4][3]="T"
        self.assertCountEqual(move_tower(self.board, "d4"), ['d3', 'd2', 'd1', 'd5', 'd6', 'd7', 'd8', 'e4', 'f4', 'g4', 'h4', 'c4', 'b4', 'a4'])

    def test_move_tower_initial_position(self):
        """Vérifie que la position initiale du plateau empeche la tour de se déplacer
        (bloqué par le cavalier a coté et le pion devant)"""
        self.board=initial_position()
        self.assertEqual(move_tower(self.board, "a1"),[])