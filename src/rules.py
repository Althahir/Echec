from piece import get_color, is_enemy, WHITE, BLACK
from board import initial_position, indices_to_square, square_to_indices, create_empty_board, board_to_string, BOARD_SIZE
from move import get_possible_moves, make_move, cancel_move, takeback, CASTLING
def find_king(board: list[list[str]], color: str)->str | None:
    """Reçoit un plateau et une couleur et renvoie l'emplacement du roi de cette couleur (renvoie None si aucun roi de cette couleur sur le plateau)"""
    for col in range (BOARD_SIZE):                              #pour chaque colonne du plateau
        for row in range (BOARD_SIZE):                          #pour chaque ligne de la colonne
            if board[row][col]=="r" or board[row][col]=="R":    #si l'emplacement de cette ligne et colonne contient la lettre 'r' ou 'R' (lettre du roi blanc/noir)
                if get_color(board[row][col])==color:           #si la couleur de la pièce posée à cette position correspond à la couleur demandée
                    return indices_to_square(row,col)           #on transforme l'indice de cet emplacement au format case (ex : "e1") et on le retourne
    return None                                                 #si pas de roi de cette couleur sur le plateau on renvoie None

def is_attacked_king(board: list[list[str]], color: str)->bool:
    """Reçoit un plateau et une couleur et renvoie True si le roi de cette couleur est atteignable par une pièce ennemie, False sinon"""
    square_king=find_king(board, color)                                         #on recherche si un roi de la couleur demandée est sur le plateau, si oui on enregistre son emplacement
    if square_king is None:                                                     #si pas de roi de la couleur demandée sur le plateau
        return False                                                            #on renvoie False
    indices_king=square_to_indices(square_king)                                 #on recupere les indices de l'emplacement du roi de la couleur demandée
    king=board[indices_king[0]][indices_king[1]]                                #on enregistre la valeur du roi demandé ('r' ou 'R') dans la variable 'king'
    for col in range(BOARD_SIZE):                                               #pour chaque colonne du plateau
        for row in range(BOARD_SIZE):                                           #pour chaque case de la colonne
            tested=board[row][col]                                              #on enregistre la valeur de la case dans la variable 'tested'
            square_tested=indices_to_square(row, col)                           #on recupere l'emplacement sous forme de case (ex: 'e2') de la case testée
            if is_enemy(king,tested):                                           #si l'element testé est un ennemi du roi demandé
                if(square_king in get_possible_moves(board,square_tested)):     #si le roi est atteignable par l'élement testé
                    return True                                                 #on retourne True
    return False                                                                #si aucun attaquant trouvé on retourne False

def is_attacked_square(board: list[list[str]], square: str, color:str)->bool:
    """Reçoit un plateau, une case et une couleur et renvoie True si cette case est attaquable par une pièce adverse et False sinon"""
    square_king=find_king(board, color)                   #on recherche la case du roi de la couleur donnée
    if square_king != square:                             #si la case demandée n'est pas celle du roi
        old_piece=make_move(board, square_king, square)   #on place le roi de la couleur donnée sur la case donnée en conservant la pièce qui y etait dans 'old_piece'
    attacked=is_attacked_king(board, color)               #on prepare une variable qui contient 'True' si cette case est attaquable et 'False' sinon
    if square_king != square:                             #si la case demandée n'est pas celle du roi
        cancel_move(board, square_king, square, old_piece)#on annule le mouvement en remettant ce que contenait cette case avant le changement
    return attacked                                       #on retourne la valeur trouvée

def get_legal_moves(board: list[list[str]], square: str)->list[str]:
    """Reçoit le plateau et une case et renvoie la liste des coups qui ne mettent pas le joueur en echec (plateau inchangé)"""
    legal_moves=[]                                      #on prepare une liste vide pour y enregistrer les coups legaux (qui ne mette pas le roi du joueur en echec)
    indices_square=square_to_indices(square)            #on recuper les indices d'emplacement de la case 
    piece=board[indices_square[0]][indices_square[1]]   #on recherche quelle pièce est sur cet emplacement et on le met dans la variable 'piece'
    color=get_color(piece)                              #on récupere la couleur de la pièce en question
    for move in get_possible_moves(board, square):      #pour chaque mouvement possible de la pièce en question
        cancel=make_move(board, square, move)           #on execute le mouvement (en mettant dans la variable 'cancel' le contenu de la case de destination en cas d'annulation)
        if not is_attacked_king(board, color):          #si le coup ne laisse pas le roi du joueur en echec
            legal_moves.append(move)                    #on ajoute le coup a la liste preparée en debut de fonction
        cancel_move(board, square, move, cancel)        #on annule le coup
    return legal_moves                                  #on retourne la liste des coups legaux
                
def is_valid_move(board: list[list[str]], start: str, end: str, color_player: str)-> bool:
    """
    Reçoit le plateau, la case du pion joué, la case où le joueur veut mettre le pion et la couleur du joueur et renvoie True ou False
    -Si le joueur joue un pion/pièce qui n'est pas de la couleur qui lui est attribué : renvoie False
    -Si le joueur veut mettre son pion/pièce a une case qui ne lui est pas accessible : renvoie False
    -Si le joueur veut faire un coup qui mettrait son roi en echec : renvoie False
    """
    cell=square_to_indices(start)                         #on transforme la case du pion en indices (ex: "d4" -> (4,3))
    color=get_color(board[cell[0]][cell[1]])              #on recupere la couleur du pion
    if color != color_player:                             #si la couleur du joueur est differente de la couleur du pion joué.
        return False                                      #retourne False
    return end in get_legal_moves(board, start)           #renvoie True si la case d'arrivée fait partie des coups legaux, sinon False

def has_legal_moves(board: list[list[str]], color:str)->bool:
    """Reçoit un plateau et une couleur et renvoie True si le joueur a au moins encore un coup possible a jouer et False sinon"""
    for col in range(BOARD_SIZE):                           #pour chaque colonne du plateau
        for row in range(BOARD_SIZE):                       #pour chaque case de la colonne
            if get_color(board[row][col])==color:           #si la pièce sur cette case est identique a la couleur demandée
                case=indices_to_square(row, col)            #on recherche le nom de la case de la pièce
                if get_legal_moves(board, case):            #si un mouvement legal existe pour cette pièce
                    return True                             #on renvoie True
    return False                                            #sinon on renvoie False

def has_moved(history: list[tuple], square: str)->bool:
    """Reçoit un historique de jeu et une case et renvoie True si l'historique contient cette case et False sinon"""
    for move in history:                        #pour chaque tuple qui est dans l'historique
        start, end, old_end, pawn = move        #on le deballe dans 4 variables
        if start == square or end == square:    #si la case correspond a ces variables
            return True                         #on renvoie True
    return False                                #sinon on renvoie False

def is_checkmate(board: list[list[str]], color: str)->bool:
    """Reçoit un plateau et une couleur et retourne True si le roi de la couleur est en echec et mat sinon False"""
    return is_attacked_king(board, color) and not has_legal_moves(board, color)

def is_stalemate(board: list[list[str]], color: str)->bool:
    """Reçoit un plateau et une couleur et retourne True si le roi est en pat sinon False"""
    return not is_attacked_king(board, color) and not has_legal_moves(board, color)

def is_valid_promotion(promotion: str)->bool:
    """Reçoit une lettre en parametre, si la lettre convient pour une promotion (D=Dame, F=Fou, C=Cavalier et T=Tour) renvoie True sinon renvoie False"""
    promotion=promotion.upper()                 #on passe la lettre saisie par l'utilisateur en majuscule
    return promotion in ["D","F","C","T"]       #si la lettre est un D, un F, un C ou un T on retourne True sinon False

def is_promotion(board: list[list[str]], area: str)->bool:
    """Reçoit un plateau et une case et renvoie True si la case doit avoir une promotion et False sinon"""
    indices_area=square_to_indices(area)                                #on recupere l'emplacement du pion
    pawn=board[indices_area[0]][indices_area[1]]                        #on recupere la valeur qui est sur cet emplacement
    if pawn in ["p","P"]:                                               #si cette valeur est "p" (pion noir) ou "P" (pion blanc)
        if get_color(pawn)==WHITE and indices_area[0]==0:               #si la couleur du pion est blanche et qu'il est arrivé en ligne 0 
            return True                                                 #renvoie True
        elif get_color(pawn)==BLACK and indices_area[0]==7:             # si la couleur du pion est noire et qu'il est arrivé en ligne 7
            return True                                                 #renvoie True
        else:                                                           #sinon (si le pion n'est pas sur la derniere case du plateau)                               
            return False                                                #renvoie False
    else:                                                               #sinon (si la case entrée n'est pas un pion)
        return False                                                    #renvoie False
    
def pawn_promotion(board: list[list[str]], area: str, promotion:str)->str | bool:
    """
    Reçoit un plateau, la case du pion a promouvoir et une lettre qui correspond à la pièce voulue 
    et change le pion en la pièce voulue quand il est sur la derniere ligne du plateau puis renvoie le pion pour pouvoir annuler le coup si besoin
    ou renvoie False si la case ne contient pas un pion ou si elle n'est pas sur la dernière ligne
    """
    indices_area=square_to_indices(area)                                #on recupere l'emplacement du pion
    pawn=board[indices_area[0]][indices_area[1]]                        #on recupere la valeur qui est sur cet emplacement
    if is_promotion(board, area):                                       #si il doit y avoir une promotion
        if get_color(pawn)==WHITE:                                      #on regarde si la couleur du pion est blanhe
            board[indices_area[0]][indices_area[1]]=promotion.upper()   #on met la promotion demandée en majuscule
        else:                                                           #si la couleur du pion est noire
            board[indices_area[0]][indices_area[1]]=promotion.lower()   #on met la promotion demandée en minuscule
        return pawn                                                     #on retourne le pion d'origine en cas d'annulation
    else:                                                               #sinon (si il n'y a pas de promotion a prevoir)
        return False                                                    #on renvoie False

def can_castle(board: list[list[str]], history: list[tuple], color: str, side: str)-> bool:
    """Reçoit un plateau et l'historique de jeu et renvoie True si le roque est possible et False sinon"""
    dictionnary=CASTLING[color][side]                                   #on créé une variable qui contient le dictionnaire de roque
    if (has_moved(history, dictionnary["king_start"]) or                #si l'emplacement du roi est enregistré dans l'historique
        has_moved(history, dictionnary["rook_start"])):                 #ou si l'emplacement de la tour est enregistré dans l'inventaire
        return False                                                    #on retourne False
    
    for square_empty in dictionnary["empty"]:                           #pour chaque case du dict 'empty'
        indices_square_empty=square_to_indices(square_empty)            #on recupere ses indices sur le plateau
        if board[indices_square_empty[0]][indices_square_empty[1]]!=".":#on regarde si ces indices de plateau sont des cases non vides
            return False                                                #si c'est le cas on retourne False

    for square_safe in dictionnary["safe"]:                             #pour chaque case du dict 'safe'
        if is_attacked_square(board, square_safe, color):               #si ces cases sont attaquables a un adversaire
            return False                                                #on retourne False
    return True                                                         #sinon on retourne True

def make_castle(board: list[list[str]], color: str, side: str)->None:
    """Reçoit le plateau, la couleur et la taille du roque et deplace la tour et le roi concerné"""
    dictionnaire=CASTLING[color][side]                                      #on créé une variable qui contient le dictionnaire de roque
    make_move(board, dictionnaire["king_start"], dictionnaire["king_end"])  #on deplace le roi sur sa case en fonction du roque choisi
    make_move(board, dictionnaire["rook_start"], dictionnaire["rook_end"])  #on deplace la tour sur sa case en fonction du roque choisi

def get_en_passant(board: list[list[str]], history:list[tuple], square: str)->bool | str:
    """
    Reçoit un plateau, un historique et une case et renvoie False si la prise en passant n'est pas possible 
    ou renvoie la case ou le pion qui prend doit être placé apres la prise si la prise en passant est possible
    """
    if history == []:                                           #si l'hitorique est vide
        return False                                            #on retourne False
    history_tuple=history[-1]                                   #on recupere le dernier tuple de l'historique
    last_start=history_tuple[0]                                 #on recupere la derniere case de depart du dernier tuple
    last_end=history_tuple[1]                                   #on recupere la derniere case d'arrivée du dernier tuple
    square_start=square_to_indices(last_start)                  #on recherche les indices de la case de depart 
    square_end=square_to_indices(last_end)                      #on recherche les indices de la case d'arrivée
    indices_square=square_to_indices(square)                    #on recherche les indices de la case donnée a la fonction (case du pion qui joue)
    if(board[square_end[0]][square_end[1]]).lower()!="p" :      #si la case d'arrivée recupérée dans le tuple de l'historique ne contient pas un pion
        return False                                            #renvoie False (la prise en passant n'est possible a faire que si le pion qui vient de jouer a fait un pas de 2)
    if abs(square_start[0]-square_end[0]) != 2:                 #si le pion qui vient de joué n'a pas fait un pas de 2
        return False                                            #renvoie False (la prise en passant n'est possible que si le pion qui vient de joué a fait un pas de 2)
    if (indices_square[0]!=square_end[0] or                     #si la ligne du pion qui demande et la ligne du pion qui vient de jouer sont differente
    abs(indices_square[1]-square_end[1]) != 1 or                #ou que la colonne du pion qui demande et la colonne du pion qui vient de joué n'ont pas un ecart de 1 ou de -1
    board[indices_square[0]][indices_square[1]].lower() != "p"):#ou que la piéce qui fait la demande n'est pas un pion
        return False                                            #on renvoie False (la prise en passant n'est possible que si la piçce qui demande est un pion)
    row=(square_start[0] + square_end[0])//2                    #on recherche la ligne ou devra se trouver le pion qui demande
    col=square_end[1]                                           #on recherche la colonne ou devra se trouver le pion qui demande (meme colonne que le pion qui vient de joué)
    square_return=indices_to_square(row, col)                   #on transforme ces 2 indices en case 
    color=get_color(board[indices_square[0]][indices_square[1]])#on recupere la couleur du pion qui joue
    make_en_passant(board, square, square_return, history)      #on teste de faire une prise en passant
    is_check=is_attacked_king(board, color)                     #on verifie si le roi de la couleur qui joue est en echec (auquel cas la prise en passant est interdite)
    takeback(board,(square, square_return, ".", None))          #on annule la prise en passant qu'on vient de faire
    if is_check:                                                #si le roi etait en echec lors du test de la prise en passant
        return False                                            #on retourne False
    return square_return                                        #sinon on retourne la case trouvée

def make_en_passant(board: list[list[str]], pawn_start:str, pawn_end: str, history: list)->str:
    """Reçoit un plateau, la case de départ et d'arrivée du pion qui joue et l'historique de jeu et renvoie le pion capturé"""
    history_tuple=history[-1]                                           #on récupere le dernier element de l'historique
    pawn_taken=history_tuple[1]                                         #on recupere la case d'arrivée du pion qui vient de jouer
    indices_pawn_taken=square_to_indices(pawn_taken)                    #on recherche l'indice de la case du pion qui viet de jouer
    captured_pawn=board[indices_pawn_taken[0]][indices_pawn_taken[1]]   #on recupere le pion qui vient de jouer dans une variable ("p" si c'est un pion noir ou "P" si c'est un pion blanc)
    make_move(board, pawn_start,pawn_end)                               #on deplace le pion qui joue de sa case de depart à sa case d'arrivée
    board[indices_pawn_taken[0]][indices_pawn_taken[1]]="."             #on met la case du plateau qui contenait le pion qu'on a capturé vide
    return captured_pawn                                                #on retourne le pion capturé
    
if __name__=="__main__":
    # essais manuels faits au fur et à mesure du développement
    board=create_empty_board(BOARD_SIZE)
    # board=initial_position()
    board[3][4]="P"
    board[3][3]="p"
    print(board_to_string(board))
    # board[1][3]='P'
    # print(get_legal_moves(board, "e8"))
    # print(has_legal_moves(board, WHITE))
    # print(is_checkmate(board, BLACK))
    # print(pawn_promotion(board, "e8", "D"))
    # print(is_attacked_square(board, "h1", WHITE))
    # make_castle(board, WHITE, "short")
    print(make_en_passant(board,"e5","d6",[("d7","d5","p","None")]))
    print(board_to_string(board))
