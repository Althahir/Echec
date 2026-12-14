import unittest
from board import create_empty_board, initial_position, BOARD_SIZE
from move import move_tower, move_bishop, move_queen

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

    def test_move_bishop_meet_enemy(self):
        """Vérifie que la liste des déplacements du fou contient toutes les directions correctes jusqu'au bord du plateau
        (si il rencontre un ennemi il interrompt son deplacement dans cette direction a la case de l'ennemi)"""
        self.board[4][3]="F"
        self.board[6][1]="p"
        self.assertCountEqual(move_bishop(self.board, "d4"), ['c3', 'b2', 'c5', 'b6', 'a7', 'e3', 'f2', 'g1', 'e5', 'f6', 'g7', 'h8'])

    def test_move_bishop_meet_friend(self):
        """Vérifie que la liste des déplacements du fou contient toutes les directions correctes jusqu'au bord du plateau
        (si il rencontre un ami il interrompt son deplacement dans cette direction avant la case de l'ami)"""
        self.board[4][3]="F"
        self.board[6][1]="P"
        self.assertCountEqual(move_bishop(self.board, "d4"), ['c3', 'c5', 'b6', 'a7', 'e3', 'f2', 'g1', 'e5', 'f6', 'g7', 'h8'])

    def test_move_bishop_board_empty(self):
        """Vérifie que la liste des déplacements du fou contient toutes les directions correctes jusqu'au bord du plateau
        (sur un plateau vide, sans autre pièce)"""
        self.board[4][3]="F"
        self.assertCountEqual(move_bishop(self.board, "d4"), ['c3', 'b2', 'a1', 'c5', 'b6', 'a7', 'e3', 'f2', 'g1', 'e5','f6', 'g7', 'h8'])

    def test_move_bishop_initial_position(self):
        """Vérifie que la position initiale du plateau empeche le fou de se déplacer
        (bloqué par les pions de ses diagonales)"""
        self.board=initial_position()
        self.assertEqual(move_bishop(self.board, "c1"),[])

