import unittest
import copy
from board import create_empty_board, initial_position, BOARD_SIZE
from move import move_rook, move_bishop, move_queen, move_king, move_knight, move_pawn, get_possible_moves, make_move, cancel_move, takeback
from piece import BLACK, WHITE
from rules import pawn_promotion, make_castle, make_en_passant

class TestMove(unittest.TestCase):
    def setUp(self):
        self.board=create_empty_board(BOARD_SIZE)

    def test_move_rook_meet_enemy(self):
        """
        Vérifie que la liste des déplacements de la tour contient toutes les directions correctes jusqu'au bord du plateau
        (si elle rencontre un ennemi elle interrompt son deplacement dans cette direction a la case de l'ennemi)
        """
        self.board[4][3]="T"
        self.board[6][3]="p"
        self.assertCountEqual(move_rook(self.board, "d4"), ['d3', 'd2', 'd5', 'd6', 'd7', 'd8', 'e4', 'f4', 'g4', 'h4', 'c4', 'b4', 'a4'])

    def test_move_rook_meet_friend(self):
        """
        Vérifie que la liste des déplacements de la tour contient toutes les directions correctes jusqu'au bord du plateau
        (si elle rencontre un ami elle interrompt son deplacement dans cette direction avant la case de l'ami)
        """
        self.board[4][3]="T"
        self.board[6][3]="P"
        self.assertCountEqual(move_rook(self.board, "d4"), ['d3', 'd5', 'd6', 'd7', 'd8', 'e4', 'f4', 'g4', 'h4', 'c4','b4','a4'])

    def test_move_rook_board_empty(self):
        """
        Vérifie que la liste des déplacements de la tour contient toutes les directions correctes jusqu'au bord du plateau
        (sur un plateau vide, sans autre pièce)
        """
        self.board[4][3]="T"
        self.assertCountEqual(move_rook(self.board, "d4"), ['d3', 'd2', 'd1', 'd5', 'd6', 'd7', 'd8', 'e4', 'f4', 'g4', 'h4', 'c4', 'b4', 'a4'])

    def test_move_rook_initial_position(self):
        """
        Vérifie que la position initiale du plateau empeche la tour de se déplacer
        (bloqué par le cavalier a coté et le pion devant)
        """
        self.board=initial_position()
        self.assertEqual(move_rook(self.board, "a1"),[])

    def test_move_bishop_meet_enemy(self):
        """
        Vérifie que la liste des déplacements du fou contient toutes les directions correctes jusqu'au bord du plateau
        (s'il rencontre un ennemi il interrompt son deplacement dans cette direction a la case de l'ennemi)
        """
        self.board[4][3]="F"
        self.board[6][1]="p"
        self.assertCountEqual(move_bishop(self.board, "d4"), ['c3', 'b2', 'c5', 'b6', 'a7', 'e3', 'f2', 'g1', 'e5', 'f6', 'g7', 'h8'])

    def test_move_bishop_meet_friend(self):
        """
        Vérifie que la liste des déplacements du fou contient toutes les directions correctes jusqu'au bord du plateau
        (si il rencontre un ami il interrompt son deplacement dans cette direction avant la case de l'ami)
        """
        self.board[4][3]="F"
        self.board[6][1]="P"
        self.assertCountEqual(move_bishop(self.board, "d4"), ['c3', 'c5', 'b6', 'a7', 'e3', 'f2', 'g1', 'e5', 'f6', 'g7', 'h8'])

    def test_move_bishop_board_empty(self):
        """
        Vérifie que la liste des déplacements du fou contient toutes les directions correctes jusqu'au bord du plateau
        (sur un plateau vide, sans autre pièce)
        """
        self.board[4][3]="F"
        self.assertCountEqual(move_bishop(self.board, "d4"), ['c3', 'b2', 'a1', 'c5', 'b6', 'a7', 'e3', 'f2', 'g1', 'e5','f6', 'g7', 'h8'])

    def test_move_bishop_initial_position(self):
        """
        Vérifie que la position initiale du plateau empeche le fou de se déplacer
        (bloqué par les pions de ses diagonales)
        """
        self.board=initial_position()
        self.assertEqual(move_bishop(self.board, "c1"),[])

    def test_move_queen_meet_enemy(self):
        """
        Vérifie que la liste des déplacements de la dame contient toutes les directions correctes jusqu'au bord du plateau
        (si elle rencontre un ennemi elle interrompt son deplacement dans cette direction à la case de l'ennemi)
        """
        self.board[0][0]="D"
        self.board[0][5]="p"
        self.assertCountEqual(move_queen(self.board, "a8"),['a7','a6', 'a5', 'a4', 'a3', 'a2','a1','b7', 'c6', 'd5', 'e4', 'f3', 'g2', 'h1', 'b8', 'c8', 'd8', 'e8', 'f8'])

    def test_move_queen_meet_friend(self):
        """
        Vérifie que la liste des déplacements de la dame contient toutes les directions correctes jusqu'au bord du plateau
        (si elle rencontre un ami elle interrompt son deplacement dans cette direction à la case avant la case de l'ami)
        """
        self.board[0][0]="D"
        self.board[0][5]="P"
        self.assertCountEqual(move_queen(self.board, "a8"),['a7','a6', 'a5', 'a4', 'a3', 'a2','a1','b7', 'c6', 'd5', 'e4', 'f3', 'g2', 'h1', 'b8', 'c8', 'd8', 'e8'])

    def test_move_queen_board_empty(self):
        """
        Vérifie que la liste des déplacements de la dame contient toutes les directions correctes jusqu'au bord du plateau
        (sur un plateau vide, sans autre pièce)
        """
        self.board[0][0]="D"
        self.assertCountEqual(move_queen(self.board, "a8"),['a7', 'a6', 'a5', 'a4', 'a3', 'a2', 'a1', 'b7', 'c6', 'd5', 'e4', 'f3', 'g2', 'h1', 'b8', 'c8', 'd8', 'e8', 'f8', 'g8', 'h8'])

    def test_move_queen_initial_position(self):
        """
        Vérifie que la position initiale du plateau empeche la dame de se deplacer
        (bloquée par le roi et le fou sur les cotés et les pions devant et sur les diagonales)
        """
        self.board=initial_position()
        self.assertEqual(move_queen(self.board, "d8"),[])

    def test_move_king_meet_enemy(self):
        """
        Vérifie que la liste des déplacements du roi contient toutes les directions 
        (si il rencontre un ennemi, la case de l'ennemi est bien comprise dans la liste)
        """
        self.board[4][4]="R"
        self.board[4][5]="p"
        self.assertCountEqual(move_king(self.board, "e4"),['d5', 'e5', 'f5', 'd4', 'f4', 'd3', 'e3', 'f3'])

    def test_move_king_meet_friend(self):
        """
        Vérifie que la liste des déplacements du roi contient toutes les directions
        (sauf si un ami est sur une case adjacente)
        """
        self.board[4][4]="R"
        self.board[4][5]="P"
        self.assertCountEqual(move_king(self.board, "e4"),['d5', 'e5', 'f5', 'd4', 'd3', 'e3', 'f3'])

    def test_move_king_board_empty_king_in_corner(self):
        """
        Vérifie que la liste des déplacements du roi placé dans un coin ne prend pas en compte les cases hors plateau
        """
        self.board[0][0]="R"
        self.assertCountEqual(move_king(self.board, "a8"),['b8', 'a7', 'b7'])

    def test_move_king_initial_position(self):
        """
        Vérifie que la position initiale du plateau empeche le roi de se déplacer
        (bloqué par la dame et le fou sur les cotés et les pions sur les cases de devant)
        """
        self.board=initial_position()
        self.assertEqual(move_king(self.board, "e1"),[])

    def test_move_knight_meet_enemy(self):
        """
        Vérifie que la liste des déplacements du cavalier contient toutes les cases correctes
        (s'il rencontre un ennemi, la case de l'ennemi est bien comprise dans la liste)
        """
        self.board[4][4]="C"
        self.board[6][5]="p"
        self.assertCountEqual(move_knight(self.board, "e4"),['f2', 'd2', 'g3', 'c3', 'c5', 'g5', 'd6', 'f6'])

    def test_move_knight_meet_friend(self):
        """
        Vérifie que la liste des déplacements du cavalier contient toutes les cases correctes
        (s'il rencontre un ami, la case de l'ami n'est pas prise en compte dans la liste)
        """
        self.board[4][4]="C"
        self.board[6][5]="P"
        self.assertCountEqual(move_knight(self.board, "e4"),['d2', 'g3', 'c3', 'c5', 'g5', 'd6', 'f6'])

    def test_move_knight_jumps_over_pieces(self):
        """
        Vérifie que la liste des cases d'arrivée du cavalier contient toutes les cases
        (si un pion ou une pièce est sur des cases adjacentes, il n'est pas bloqué)
        """
        self.board[4][4]="C"
        self.board[4][5]="p"
        self.board[5][5]="p"
        self.board[5][4]="p"
        self.board[5][3]="p"
        self.board[4][3]="p"
        self.board[3][3]="p"
        self.board[3][4]="p"
        self.board[3][5]="p"
        self.assertCountEqual(move_knight(self.board, "e4"),['f2', 'd2', 'g3', 'c3', 'c5', 'g5', 'd6', 'f6'])

    def test_move_knight_board_empty_knight_in_corner(self):
        """Vérifie que la liste des déplacements du cavalier placé dans un coin ne prend pas en compte les cases hors plateau"""
        self.board[0][0]="C"
        self.assertCountEqual(move_knight(self.board, "a8"), ['c7', 'b6'])

    def test_move_knight_initial_position(self):
        """Vérifie que la position initiale du plateau n'empeche pas le cavalier de se déplacer (peut sauter par dessus les pions)"""
        self.board=initial_position()
        self.assertCountEqual(move_knight(self.board, "g8"), ['f6', 'h6'])

    def test_move_pawn_initial_row(self):
        """Vérifie que la liste des deplacements du pion qui est sur la ligne de depart comprend bien les 2 cases devant lui"""
        self.board[1][0]="p"
        self.assertCountEqual(move_pawn(self.board, "a7"), ['a5', 'a6'])

    def test_move_pawn_other_row(self):
        """Vérifie que la liste des deplacements du pion qui n'est pas sur la ligne de depart ne comprend que la case devant lui"""
        self.board[2][0]="p"
        self.assertEqual(move_pawn(self.board, "a6"), ['a5'])

    def test_move_pawn_enemy_in_front(self):
        """Vérifie que la liste de deplacements du pion qui a un ennemi face à lui ne retourne aucune case disponible"""
        self.board[1][0]="p"
        self.board[2][0]="P"
        self.assertEqual(move_pawn(self.board, "a7"), [])

    def test_move_pawn_eat_enemy(self):
        """Vérifie que la liste des deplacements du pion qui n'a personne devant et un ennemi dans une des cases en diagonale face à lui retourne 2 cases accessibles"""
        self.board[2][0]="p"
        self.board[3][1]="P"
        self.assertCountEqual(move_pawn(self.board, "a6"), ['a5', 'b5'])

    def test_move_pawn_dont_eat_friend(self):
        """Vérifie que la liste des deplacements du pion qui a un ami dans une des cases en diagonale face a lui ne retourne que la case avant"""
        self.board[2][0]="p"
        self.board[3][1]="p"
        self.assertCountEqual(move_pawn(self.board, "a6"), ['a5'])

    def test_move_pawn_edge(self):
        """Vérifie que la liste de deplacements d'un pion arrivé contre la ligne adverse ne renvoie rien"""
        self.board[0][0]="P"
        self.assertEqual(move_pawn(self.board, "a8"), [])

    def test_move_pawn_double_step_blocked(self):
        """V
        érifie que la liste des deplacements d'un pion qui est sur sa ligne de depart et a un autre 
        pion/pièce 2 cases devant lui ne renvoie que la case devant lui
        """
        self.board[6][0]="P"
        self.board[4][0]="C"
        self.assertEqual(move_pawn(self.board, "a2"), ['a3'])

    def test_move_pawn_no_capture_across_board_edge(self):
        """
        Vérifie qu'un pion en colonne a ne peut pas prendre une pièce ennemie en colonne h
        (sans is_on_board, l'indice de colonne -1 ferait lire la dernière case de la ligne par Python)
        """
        self.board[6][0]="P"
        self.board[5][7]="p"
        self.assertCountEqual(move_pawn(self.board, "a2"), ['a3', 'a4'])

    def test_get_possible_moves_empty(self):
        """Vérifie que get_possible_moves renvoie une liste vide si la case qu'il regarde contient un '.'"""
        self.assertEqual(get_possible_moves(self.board, "a1"),[])

    def test_get_possible_moves_lower(self):
        """Vérifie qu'une lettre minuscule (pion/pièce noire) est comprise par get_possible_moves"""
        self.board[4][5]="p"
        self.assertEqual(get_possible_moves(self.board, "f4"),move_pawn(self.board, "f4"))

    def test_get_possible_moves_rook(self):
        """Vérifie que get_possible_moves renvoie les memes cases que la fonction move_rook pour une tour"""
        self.board[4][5]="t"
        self.assertEqual(get_possible_moves(self.board, "f4"),move_rook(self.board, "f4"))

    def test_get_possible_moves_knight(self):
        """Vérifie que get_possible_moves renvoie les memes cases que la fonction move_knight pour un cavalier"""
        self.board[4][5]="C"
        self.assertEqual(get_possible_moves(self.board, "f4"),move_knight(self.board, "f4"))

    def test_get_possible_moves_bishop(self):
        """Vérifie que get_possible_moves renvoie les memes cases que la fonction move_bishop pour un fou"""
        self.board[4][5]="F"
        self.assertEqual(get_possible_moves(self.board, "f4"),move_bishop(self.board, "f4"))

    def test_get_possible_moves_queen(self):
        """Vérifie que get_possible_moves renvoie les memes cases que la fonction move_queen pour une dame"""
        self.board[4][5]="d"
        self.assertEqual(get_possible_moves(self.board, "f4"),move_queen(self.board, "f4"))

    def test_get_possible_moves_king(self):
        """Vérifie que get_possible_moves renvoie les memes cases que la fonction move_king pour un roi"""
        self.board[4][5]="r"
        self.assertEqual(get_possible_moves(self.board, "f4"),move_king(self.board, "f4"))

    def test_get_possible_moves_pawn(self):
        """Vérifie que get_possible_moves renvoie les memes cases que la fonction move_pawn pour un pion"""
        self.board[4][5]="P"
        self.assertEqual(get_possible_moves(self.board, "f4"),move_pawn(self.board, "f4"))

    def test_get_possible_moves_unknown(self):
        """Vérifie qu'un caractere inconnu donné a get_possible_moves renvoie une liste vide"""
        self.board[4][5]="x"
        self.assertEqual(get_possible_moves(self.board, "f4"),[])

    def test_make_move_no_capture(self):
        """COUP SANS PRISE :
        Vérifie que :
        - make_move renvoie le contenu de la case de destination avant le coup (case vide)
        - le contenu de la case d'origine est bien vide apres coup (contient '.')
        - le contenu de la case d'arrivée contient bien le pion joué
        """
        board=initial_position()
        self.assertEqual(make_move(board, "a7", "a6"), ".")
        self.assertEqual(board[1][0],".")
        self.assertEqual(board[2][0],"p")

    def test_make_move_capture(self):
        """COUP AVEC PRISE :
        Vérifie que :
        - make_move renvoie le contenu de la case de destination avant le coup (case contenant un cavalier ennemi)
        - le contenu de la case d'origine est bien vide apres coup (contient '.')
        - le contenu de la case d'arrivée contient bien le pion joué
        """
        self.board[2][5]="p"
        self.board[3][4]="C"
        self.assertEqual(make_move(self.board, "f6", "e5"), "C")
        self.assertEqual(self.board[2][5],".")
        self.assertEqual(self.board[3][4],"p")

    def test_cancel_move_no_capture(self):
        """COUP SANS PRISE :
        Vérifie que :
        - cancel_move remet bien sur la case de départ le pion/pièce joué par make_move
        - cancel_move remet bien la case de destination vide comme elle l'était avant le dernier coup joué
        """
        board=initial_position()
        cancel=make_move(board, "a7", "a6")
        cancel_move(board, "a7", "a6", cancel)
        self.assertEqual(board[1][0],"p")
        self.assertEqual(board[2][0],".")

    def test_cancel_move_capture(self):
        """COUP AVEC PRISE :
        Vérifie que :
        - cancel_move remet bien sur la case de départ le pion/pièce joué par make_move
        - cancel_move remet bien sur la case de destination le pion/pièce qui a été mangé sur le coup joué
        """
        self.board[2][5]="p"
        self.board[3][4]="C"
        cancel=make_move(self.board, "f6", "e5")
        cancel_move(self.board, "f6", "e5", cancel)
        self.assertEqual(self.board[2][5],"p")
        self.assertEqual(self.board[3][4],"C")

    def test_takeback_no_promotion(self):
        """COUP SANS PROMOTION :
        Vérifie que :
        -Takeback gére bien le deballage du tuple reçu pour transmettre les bons éléments a cancel_move"""
        board=initial_position()
        history=[]
        start="a7"
        end="a6"
        pawn=None
        copy_board=copy.deepcopy(board)
        old_end=make_move(board, start, end)
        history.append((start, end, old_end, pawn))
        takeback(board, history[0])
        self.assertEqual(board, copy_board)

    def test_takeback_promotion_white(self):
        """COUP AVEC PROMOTION :
        Vérifie que :
        -Takeback gére bien le deballage du tuple reçu pour transmettre les bons éléments a cancel_move
        -Takeback remet bien le pion blanc avant promotion sur le plateau"""
        history=[]
        self.board[1][0]="P"
        start="a7"
        end="a8"
        pawn=None
        copy_board=copy.deepcopy(self.board)
        old_end=make_move(self.board, start, end)
        pawn=pawn_promotion(self.board, end, "d")
        history.append((start, end, old_end, pawn))
        takeback(self.board, history[0])
        self.assertEqual(self.board, copy_board)

    def test_takeback_promotion_black(self):
        """COUP AVEC PROMOTION :
        Vérifie que :
        -Takeback gére bien le deballage du tuple reçu pour transmettre les bons éléments a cancel_move
        -Takeback remet bien le pion noir avant promotion sur le plateau"""
        history=[]
        self.board[6][0]="p"
        start="a2"
        end="a1"
        pawn=None
        copy_board=copy.deepcopy(self.board)
        old_end=make_move(self.board, start, end)
        pawn=pawn_promotion(self.board, end, "c")
        history.append((start, end, old_end, pawn))
        takeback(self.board, history[0])
        self.assertEqual(self.board, copy_board)

    def test_takeback_castle(self):
        """Vérifie que lors de l'annulation d'un roque la tour et le roi sont revenus sur leurs cases"""
        self.board[7][6]="R"
        self.board[7][5]="T"
        history=[("e1", "g1", ".", None)]
        takeback(self.board, history[0])
        self.assertEqual(self.board[7][4], "R")
        self.assertEqual(self.board[7][5], ".")
        self.assertEqual(self.board[7][6], ".")
        self.assertEqual(self.board[7][7], "T")

    def test_takeback_rook_two_squares(self):
        """Vérifie qu'une tour qui a bougé de 2 colonnes (a1->c1) n'est pas considéré comme un roque"""
        self.board[7][2]="T"
        history=[("a1", "c1", ".", None)]
        takeback(self.board, history[0])
        self.assertEqual(self.board[7][0], "T")
        self.assertEqual(self.board[7][2], ".")
        self.assertEqual(self.board[7][3], ".")

    def test_takeback_make_en_passant(self):
        """Vérifie que l'annulation d'une prise en passant remet bien le pion sur sa case comme prevu"""
        history=[("d7", "d5", ".", None)]
        board=create_empty_board(BOARD_SIZE)
        board[3][4]="P"
        board[3][3]="p"
        copy_board=copy.deepcopy(board)
        make_en_passant(board, "e5", "d6", history)
        takeback(board, ("e5", "d6", ".", None))
        self.assertEqual(board, copy_board)

    def test_takeback_bishop(self):
        """Vérifie que takeback ne considere pas le fou comme un pion"""
        board=create_empty_board(BOARD_SIZE)
        board[6][3]="P"
        board[6][4]="f"
        copy_board=copy.deepcopy(board)
        make_move(board, "e2", "d3")
        takeback(board, ("e2", "d3", ".", None))
        self.assertEqual(board, copy_board)




