import unittest
import copy
from board import initial_position, BOARD_SIZE, create_empty_board
from piece import BLACK, WHITE
from rules import find_king, is_attacked_king, get_legal_moves, is_valid_move, has_legal_moves, is_checkmate, is_stalemate, is_valid_promotion, is_promotion, pawn_promotion, is_attacked_square, has_moved, can_castle, make_castle, get_en_passant, make_en_passant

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

    def test_is_attacked_square_true(self):
        """Vérifie que is_attacked_square renvoie True si la case est attaquable par un adversaire"""
        board=create_empty_board(BOARD_SIZE)
        board[7][4]="R"
        board[6][6]="p"
        self.assertTrue(is_attacked_square(board, "f1", WHITE))

    def test_is_attacked_square_false(self):
        """Vérifie que is_attacked_square renvoie False si la case n'est pas attaquable par un adversaire"""
        board=create_empty_board(BOARD_SIZE)
        board[7][4]="R"
        board[6][6]="p"
        self.assertFalse(is_attacked_square(board, "g1", WHITE))

    def test_is_attacked_square_similar(self):
        """Vérifie que is_attacked_square remet bien le plateau identique à avant son traitement quand il a fini"""
        copy_board=copy.deepcopy(self.board)
        is_attacked_square(self.board, "h8", BLACK)
        self.assertEqual(self.board, copy_board)

    def test_is_attacked_square_king(self):
        """Vérifie que is_attacked_square fonctionne même quand la case donnée est celle du roi"""
        board=create_empty_board(BOARD_SIZE)
        board[7][4]="R"
        board[2][4]="t"
        self.assertTrue(is_attacked_square(board, "e1", WHITE))

    def test_get_legal_moves_bishop_stucked(self):
        """Vérifie que get_legal_moves sur un fou qui protége le roi ne peut aller nulle part"""
        board=create_empty_board(BOARD_SIZE)
        board[7][4]="R"
        board[3][4]="F"
        board[0][4]="t"
        self.assertEqual(get_legal_moves(board, "e5"),[])

    def test_get_legal_moves_rook_stucked(self):
        """Vérifie que get_legal_moves sur une tour qui protége le roi ne peut se déplacer que dans la colonne qui ne met pas le roi en echec"""
        board=create_empty_board(BOARD_SIZE)
        board[7][4]="R"
        board[3][4]="T"
        board[0][4]="t"
        self.assertCountEqual(get_legal_moves(board, "e5"),["e2", "e3", "e4", "e6", "e7", "e8"])

    def test_get_legal_moves_king_warning(self):
        """Vérifie que get_legal_moves sur un roi renvoie la liste des cases qui ne le mette pas en danger"""
        board=create_empty_board(BOARD_SIZE)
        board[7][4]="R"
        board[0][4]="t"
        self.assertCountEqual(get_legal_moves(board, "e1"),["d1","d2","f2","f1"])

    def test_get_legal_moves_dont_change_board(self):
        """Vérifie que le plateau est bien inchangé apres le passage de get_legal_moves"""
        self.board[2][4]="P"
        copy_board=copy.deepcopy(self.board)
        get_legal_moves(self.board, "e6")
        self.assertEqual(self.board, copy_board)

    def test_is_valid_move_color_player(self):
        """Vérifie que le joueur qui a la couleur blanche attribuée ne peut pas déplacer un pion noir"""
        self.assertFalse(is_valid_move(self.board, "b7", "b6", WHITE))

    def test_is_valid_move_empty(self):
        """Vérifie que si le joueur choisit une case vide à jouer, is_valid_move renvoie False"""
        self.assertFalse(is_valid_move(self.board, "d4", "d8", BLACK))

    def test_is_valid_move_bad_move(self):
        """
        Vérifie que si le joueur choisit une case de destination qui n'est pas accessible a sa pièce, la fonction
        is_valid_move renvoie False
        """
        self.assertFalse(is_valid_move(self.board, "b8", "d6", BLACK))

    def test_is_valid_move_white(self):
        """Vérifie que le joueur qui a la couleur blanche attribuée peut jouer un pion blanc"""
        self.assertTrue(is_valid_move(self.board, "a2", "a4", WHITE))

    def test_is_valid_move_black(self):
        """Vérifie que le joueur qui a la couleur noire attribuée peut jouer une pièce noire"""
        self.assertTrue(is_valid_move(self.board, "b8", "c6", BLACK))

    def test_is_valid_move_bishop_defend_king(self):
        """Vérifie qu'un fou qui protège un roi ne peut pas se déplacer"""
        board=create_empty_board(BOARD_SIZE)
        board[7][4]="R"
        board[3][4]="F"
        board[0][4]="t"
        self.assertFalse(is_valid_move(board, "e5", "d6", WHITE))

    def test_has_legal_moves_true(self):
        """Vérifie que has_legal_moves renvoit True lorsque la couleur demandée a encore des coups a jouer"""
        self.assertTrue(has_legal_moves(self.board, WHITE))

    def test_has_legal_moves_false(self):
        """Vérifie que has_legal_moves renvoit False lorsque la couleur demandée n'a plus de coup a jouer"""
        board=create_empty_board(BOARD_SIZE)
        board[0][1]="P"
        board[5][2]="r"
        self.assertFalse(has_legal_moves(board, WHITE))

    def test_has_legal_moves_stalemate(self):
        """Vérifie que lorsque un roi est en pat, has_legal_moves renvoit False"""
        board=create_empty_board(BOARD_SIZE)
        board[0][7]="r"
        board[1][0]="T"
        board[7][6]="T"
        self.assertFalse(has_legal_moves(board, BLACK))

    def test_is_checkmate_true(self):
        """Vérifie que is_checkmate renvoie True quand un roi est en echec et mat"""
        board=create_empty_board(BOARD_SIZE)
        board[0][7]="r"
        board[0][0]="T"
        board[7][7]="T"
        board[7][0]="F"
        self.assertTrue(is_checkmate(board, BLACK))

    def test_is_checkmate_false_when_stelemate(self):
        """Vérifie que is_checkmate renvoie False quand le roi est en pat"""
        board=create_empty_board(BOARD_SIZE)
        board[0][7]="r"
        board[1][0]="T"
        board[7][6]="T"
        board[2][5]="P"
        self.assertFalse(is_checkmate(board, BLACK))

    def test_is_checkmate_false_pawn_hero(self):
        """Vérifie que is_checkmate renvoie False si un pion peut s'intercaler entre le roi attaqué et l'attaquant"""
        board=create_empty_board(BOARD_SIZE)
        board[1][7]="r"
        board[1][0]="T"
        board[2][6]="p"
        board[2][7]="p"
        board[0][6]="p"
        board[0][7]="p"
        self.assertFalse(is_checkmate(board, BLACK))

    def test_is_stalemate_true(self):
        """Vérifie que is_stalemate renvoie True si le roi est en pat"""
        board=create_empty_board(BOARD_SIZE)
        board[0][7]="r"
        board[1][0]="T"
        board[7][6]="T"
        board[2][5]="P"
        self.assertTrue(is_stalemate(board, BLACK))

    def test_is_stalemate_false(self):
        """Vérifie que is_stalemate renvroie False si le roi est en echec et mat"""
        board=create_empty_board(BOARD_SIZE)
        board[0][7]="r"
        board[0][0]="T"
        board[7][7]="T"
        board[7][0]="F"
        self.assertFalse(is_stalemate(board, BLACK))

    def test_is_promotion_true_white(self):
        """Vérifie que is_promotion renvoie True si un pion blanc est en ligne 0"""
        board=create_empty_board(BOARD_SIZE)
        board[0][7]="P"
        self.assertTrue(is_promotion(board, "h8"))

    def test_is_promotion_true_black(self):
        """Vérifie que is_promotion renvoie True si un pion noir est en ligne 7"""
        board=create_empty_board(BOARD_SIZE)
        board[7][7]="p"
        self.assertTrue(is_promotion(board, "h1"))

    def test_is_promotion_not_last_row(self):
        """Vérifie que is_promotion renvoie False si un pion n'est pas en derniere ligne"""
        board=create_empty_board(BOARD_SIZE)
        board[1][7]="P"
        self.assertFalse(is_promotion(board, "h7"))   

    def test_is_promotion_not_pawn(self):
        """Vérifie que is_promotion renvoie False si la pièce qui est en derniere ligne n'est pas un pion"""
        board=create_empty_board(BOARD_SIZE)
        board[0][7]="C"
        self.assertFalse(is_promotion(board, "h8")) 

    def test_is_valid_promotion_queen(self):
        """Vérifie que is_valid_promotion renvoie True si la promotion demandée est valide (est une lettre des promotion saisie en minuscule ou majuscule)"""
        self.assertTrue(is_valid_promotion("D"))
        self.assertTrue(is_valid_promotion("d"))
        self.assertTrue(is_valid_promotion("C"))
        self.assertTrue(is_valid_promotion("c"))
        self.assertTrue(is_valid_promotion("F"))
        self.assertTrue(is_valid_promotion("f"))
        self.assertTrue(is_valid_promotion("T"))
        self.assertTrue(is_valid_promotion("t"))

    def test_is_valid_promotion_other(self):
        """Vérifie que is_valid_promotion renvoie False si la promotion demandée n'est pas une lettre D, F, C ou T"""
        self.assertFalse(is_valid_promotion("r"))

    def test_pawn_promotion_last_row_white(self):
        """Vérifie que pawn_promotion renvoie le pion blanc s'il est sur la derniere ligne du plateau et que la promotion est bien sur la case apres tratement de la fonction"""
        board=create_empty_board(BOARD_SIZE)
        board[0][7]="P"  
        self.assertEqual(pawn_promotion(board, "h8", "D"),"P")
        self.assertEqual(board[0][7],"D")

    def test_pawn_promotion_last_row_black(self):
        """Vérifie que pawn_promotion renvoie le pion noir s'il est sur la derniere ligne du plateau et que la promotion est bien sur la case apres tratement de la fonction"""
        board=create_empty_board(BOARD_SIZE)
        board[7][7]="p"  
        self.assertEqual(pawn_promotion(board, "h1", "D"),"p")
        self.assertEqual(board[7][7],"d")

    def test_pawn_promotion_not_last_row(self):
        """Vérifie que pawn_promotion renvoie False si le pion n'est pas sur la derniere ligne du plateau"""
        board=create_empty_board(BOARD_SIZE)
        board[1][7]="P"  
        self.assertFalse(pawn_promotion(board, "h7", "D"))

    def test_pawn_promotion_not_pawn(self):
        """Vérifie que pawn_promotion renvoie False si la case ne contient pas un pion"""
        board=create_empty_board(BOARD_SIZE)
        board[0][7]="F"  
        self.assertFalse(pawn_promotion(board, "h8", "D"))

    def test_pawn_promotion_black_pawn_row_0(self):
        """Vérifie que pawn_promotion renvoie False si la ligne 0 contient un pion noir (ne peut pas arriver en situation de jeu)"""
        board=create_empty_board(BOARD_SIZE)
        board[0][7]="p"  
        self.assertFalse(pawn_promotion(board, "h8", "D"))

    def test_has_moved_empty_history(self):
        """Vérifie que has_moved renvoie False si l'historique est vide"""
        history=[]
        self.assertFalse(has_moved(history, "e3"))

    def test_has_moved_start(self):
        """Vérifie que has_moved renvoie True si il trouve la case en case de départ"""
        history=[("g2", "g3", "." ,None)]
        self.assertTrue(has_moved(history, "g2"))

    def test_has_moved_end(self):
        """Vérifie que has_moved renvoie True si il trouve la case en case d'arrivée"""
        history=[("g2", "g3", "." ,None)]
        self.assertTrue(has_moved(history, "g3"))

    def test_has_moved_other_square(self):
        """Vérifie que has_moved renvoie False si il trouve, dans l'historique, des cases qui ne sont pas celle demandée"""
        history=[("g2", "g3", "." ,None)]
        self.assertFalse(has_moved(history, "f2"))

    def test_can_castle_initial_position(self):
        """Vérifie que can_castle renvoie False quand les cases du fou et du cavalier ne sont pas vide et qu'un petit roque est demandé"""
        history=[]
        self.assertFalse(can_castle(self.board, history, WHITE, "short"))

    def test_can_castle_white_short(self):
        """Vérifie que can_castle renvoie True quand le petit roque est possible pour les blancs"""
        history=[]
        board=create_empty_board(BOARD_SIZE)
        board[7][4]="R"
        board[7][7]="T"
        self.assertTrue(can_castle(board, history, WHITE, "short"))

    def test_can_castle_white_long(self):
        """Vérifie que can_castle renvoie True quand le grand roque est possible pour les blancs"""
        history=[]
        board=create_empty_board(BOARD_SIZE)
        board[7][4]="R"
        board[7][0]="T"
        self.assertTrue(can_castle(board, history, WHITE, "long"))

    def test_can_castle_black_short(self):
        """Vérifie que can_castle renvoie True quand le petit roque est possible pour les noirs"""
        history=[]
        board=create_empty_board(BOARD_SIZE)
        board[0][4]="r"
        board[0][7]="t"
        self.assertTrue(can_castle(board, history, BLACK, "short"))

    def test_can_castle_black_long(self):
        """Vérifie que can_castle renvoie True quand le grand roque est possible pour les noirs"""
        history=[]
        board=create_empty_board(BOARD_SIZE)
        board[0][4]="r"
        board[0][0]="t"
        self.assertTrue(can_castle(board, history, BLACK, "long"))

    def test_can_castle_rook_moved(self):
        """Vérifie que can_castle renvoie False quand un roque est demandé mais que la tour a bougé"""
        history=[("h1", "h2", ".", None), ("h2", "h1", ".", None)]
        board=create_empty_board(BOARD_SIZE)
        board[7][4]="R"
        board[7][7]="T"
        self.assertFalse(can_castle(board, history, WHITE, "short"))

    def test_can_castle_king_moved(self):
        """Vérifie que can_castle renvoie False quand un roque est demandé mais que le roi a bougé"""
        history=[("e1", "e2", ".", None), ("e2", "e1", ".", None)]
        board=create_empty_board(BOARD_SIZE)
        board[7][4]="R"
        board[7][7]="T"
        self.assertFalse(can_castle(board, history, WHITE, "short"))

    def test_can_castle_attacked_square(self):
        """Vérifie que can_castle renvoie False quand les cases 'safe' du dictionnaire sont attaqaubles"""
        history=[]
        board=create_empty_board(BOARD_SIZE)
        board[7][4]="R"
        board[7][7]="T"
        board[2][5]="t"
        self.assertFalse(can_castle(board, history, WHITE, "short"))

    def test_can_castle_in_check(self):
        """Vérifie que can_castle renvoie False quand un roque est demandé mais que le roi est en echec"""
        history=[]
        board=create_empty_board(BOARD_SIZE)
        board[7][4]="R"
        board[7][7]="T"
        board[2][4]="t"
        self.assertFalse(can_castle(board, history, WHITE, "short"))

    def test_can_castle_b1_attacked(self):
        """
        Vérifie que can_castle renvoie True quand une case du dict 'empty' est bien vide mais attaquable par un adversaire
        (b1 peut être attaqué puisque le roi va de e1 en c1 et ne passe donc pas par b1)
        """
        history=[]
        board=create_empty_board(BOARD_SIZE)
        board[7][4]="R"
        board[7][0]="T"
        board[2][1]="t"
        self.assertTrue(can_castle(board, history, WHITE, "long"))

    def test_make_castle_short(self):
        """Vérifie que make_castle deplace le roi et la tour sur les bonnes cases dans un petit roque"""
        board=create_empty_board(BOARD_SIZE)
        board[7][4]="R"
        board[7][7]="T"
        make_castle(board, WHITE, "short")
        self.assertEqual(board[7][4],".")
        self.assertEqual(board[7][7],".")
        self.assertEqual(board[7][6],"R")
        self.assertEqual(board[7][5],"T")

    def test_make_castle_long(self):
        """Vérifie que make_castle deplace le roi et la tour sur les bonnes cases dans un grand roque"""
        board=create_empty_board(BOARD_SIZE)
        board[7][4]="R"
        board[7][0]="T"
        make_castle(board, WHITE, "long")
        self.assertEqual(board[7][4],".")
        self.assertEqual(board[7][0],".")
        self.assertEqual(board[7][2],"R")
        self.assertEqual(board[7][3],"T")

    def test_get_en_passant_white(self):
        """Vérifie que get_en_passant renvoie la bonne case quand un pion noir vient de faire un double pas"""
        board=create_empty_board(BOARD_SIZE)
        board[3][4]="P"
        board[3][3]="p"
        history=[("d7", "d5", ".", None)]
        self.assertEqual(get_en_passant(board, history, "e5"), "d6")

    def test_get_en_passant_black(self):
        """Vérifie que get_en_passant renvoie la bonne case quand un pion blanc vient de faire un double pas"""
        board=create_empty_board(BOARD_SIZE)
        board[4][3]="p"
        board[4][4]="P"
        history=[("e2", "e4", ".", None)]
        self.assertEqual(get_en_passant(board, history, "d4"), "e3")

    def test_get_en_passant_history_empty(self):
        """Vérifie que get_en_passant renvoie False si l'historique est vide"""
        board=create_empty_board(BOARD_SIZE)
        board[4][3]="p"
        board[4][4]="P"
        history=[]
        self.assertFalse(get_en_passant(board, history, "d4"))   

    def test_get_en_passant_last_simple(self):
        """Vérifie que get_en_passant renvoie False si le dernier coup joué est un pas simple"""
        board=create_empty_board(BOARD_SIZE)
        board[4][3]="p"
        board[4][4]="P"
        history=[("e3", "e4", ".", None)]
        self.assertFalse(get_en_passant(board, history, "d4"))     

    def test_get_en_passant_rook_last_game(self):
        """Vérifie que get_en_passant renvoie False si le dernier coup joué est une tour"""
        board=create_empty_board(BOARD_SIZE)
        board[4][3]="p"
        board[4][4]="T"
        history=[("e2", "e4", ".", None)]
        self.assertFalse(get_en_passant(board, history, "d4"))

    def test_get_en_passant_far(self):
        """Vérifie que get_en_passant renvoie False si le dernier coup joué est un pion mais que plus d'une colonne le separe au pion qui joue"""
        board=create_empty_board(BOARD_SIZE)
        board[3][0]="p"
        board[3][4]="P"
        history=[("a7", "a5", ".", None)]
        self.assertFalse(get_en_passant(board, history, "e5"))

    def test_get_en_passant_rook(self):
        """Vérifie que get_en_passant renvoie False dans le cas ou la pièce qui joue est une tour"""
        board=create_empty_board(BOARD_SIZE)
        board[4][3]="t"
        board[4][4]="P"
        history=[("e2", "e4", ".", None)]
        self.assertFalse(get_en_passant(board, history, "d4"))

    def test_make_en_passant_square_end(self):
        """Vérifie que make_en_passant met bien le pion qui prend sur sa case d'arrivée"""
        board=create_empty_board(BOARD_SIZE)
        board[3][4]="P"
        board[3][3]="p"
        make_en_passant(board,"e5","d6",[("d7","d5",".",None)])
        self.assertEqual(board[2][3], "P")

    def test_make_en_passant_square_start(self):
        """Vérifie que make_en_passant vide bien la case de départ du pion qui joue"""
        board=create_empty_board(BOARD_SIZE)
        board[3][4]="P"
        board[3][3]="p"
        make_en_passant(board,"e5","d6",[("d7","d5",".",None)])
        self.assertEqual(board[3][4], ".")

    def test_make_en_passant_square_taken_square_with_white(self):
        """Vérifie que make_en_passant vide bien la case du pion qui est pris lorsqu'un pion blanc prend"""
        board=create_empty_board(BOARD_SIZE)
        board[3][4]="P"
        board[3][3]="p"
        make_en_passant(board,"e5","d6",[("d7","d5",".",None)])
        self.assertEqual(board[3][3], ".")

    def test_make_en_passant_square_taken_square_with_black(self):
        """Vérifie que make_en_passant vide bien la case du pion qui est pris lorsqu'un pion noir prend"""
        board=create_empty_board(BOARD_SIZE)
        board[4][4]="P"
        board[4][3]="p"
        make_en_passant(board,"d4","e3",[("e2","e4",".",None)])
        self.assertEqual(board[4][4], ".")

    def test_make_en_passant_return_black_pawn(self):
        """Vérifie que make_en_passant renvoie bien le pion pris ("p" pour un pion noir)"""
        board=create_empty_board(BOARD_SIZE)
        board[3][4]="P"
        board[3][3]="p"
        pawn=make_en_passant(board,"e5","d6",[("d7","d5",".",None)])
        self.assertEqual(pawn, "p")

    def test_make_en_passant_return_white_pawn(self):
        """Vérifie que make_en_passant renvoie bien le pion pris ("P" pour un pion blanc)"""
        board=create_empty_board(BOARD_SIZE)
        board[4][4]="P"
        board[4][3]="p"
        pawn=make_en_passant(board,"d4","e3",[("e2","e4",".",None)])
        self.assertEqual(pawn, "P")

    def test_get_en_passant_in_check(self):
        """Vérifie que get_en_passant renvoie False si la prise en passant met le joueur en echec"""
        board=create_empty_board(BOARD_SIZE)
        board[3][4]="P"
        board[3][3]="p"
        board[3][5]="R"
        board[3][2]="t"
        history=[("d7", "d5", ".", None)]
        self.assertFalse(get_en_passant(board, history, "e5"))