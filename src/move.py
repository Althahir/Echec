from board import board_to_string, square_to_indices, indices_to_square, create_empty_board, is_on_board, initial_position, BOARD_SIZE
from piece import is_enemy, get_color, WHITE, BLACK

DIRECTION_ROOK=[(+1,0),(-1,0),(0,+1),(0,-1)]                                       #on crée une liste qui indique toutes les directions possibles pour la tour(bas, haut, droite, gauche)
DIRECTION_BISHOP=[(+1,-1),(-1,-1),(+1,+1),(-1,+1)]                                 #on crée une liste qui indique toutes les directions possibles pour le fou(diagonale bas gauche, diag haut gauche, bas droite et diag haut droite)
DIRECTION_QUEEN=DIRECTION_ROOK + DIRECTION_BISHOP                                  #on créé la liste de direction de la dame (direction du fou + direction de la tour)
DIRECTION_KING=DIRECTION_QUEEN                                                     #on créé la liste de direction du roi (identique a la liste de direction de la dame mais n'avance que d'un pas grace à step_move)
DIRECTION_KNIGHT=[(+2,+1),(+2,-1),(-2,+1),(-2,-1),(+1,+2),(+1,-2),(-1,+2),(-1,-2)] #on créé la liste de direction du cavalier

CASTLING={                                          #données des 4 roques : CASTLING[couleur][côté][information]
    WHITE: {                                        #roques des blancs
        "short": {"king_start": "e1",               #petit roque : case de départ du roi
                  "king_end": "g1",                 #case d'arrivée du roi
                  "rook_start": "h1",               #case de départ de la tour
                  "rook_end": "f1",                 #case d'arrivée de la tour
                  "empty": ["f1", "g1"],            #cases qui doivent être vides
                  "safe": ["e1", "f1", "g1"]        #cases qui ne doivent pas être attaquées
                  }, 
        "long": {"king_start": "e1",                #grand roque : case du départ du roi
                 "king_end": "c1",                  #case d'arrivée du roi
                 "rook_start": "a1",                #case de départ de la tour
                 "rook_end": "d1",                  #case d'arrivée de la tour
                 "empty": ["b1", "c1", "d1"],       #cases qui foivent etre vides
                 "safe": ["e1", "d1", "c1"]         #cases qui ne doivent pas être attaquées
        }
    },
    BLACK: {                                        #roques des noirs
        "short": {"king_start": "e8",               #petit roque : case de départ du roi
                  "king_end": "g8",                 #case d'arrivée du roi
                  "rook_start": "h8",               #case de départ de la tour
                  "rook_end": "f8",                 #case d'arrivée de la tour
                  "empty": ["f8", "g8"],            #cases qui doivent être vides
                  "safe": ["e8", "f8", "g8"]        #cases qui ne doivent pas être attaquées
                  }, 
        "long": {"king_start": "e8",                #grand roque : case du départ du roi
                 "king_end": "c8",                  #case d'arrivée du roi
                 "rook_start": "a8",                #case de départ de la tour
                 "rook_end": "d8",                  #case d'arrivée de la tour
                 "empty": ["b8", "c8", "d8"],       #cases qui doivent etre vides
                 "safe": ["e8", "d8", "c8"]         #cases qui ne doivent pas être attaquées
        }
    }
}

def slide_move(board: list[list], square: str, direction: list)->list[str]:
    """
    FONCTION DE DEPLACEMENT DE LIGNES ENTTIERES = Fonction qui reçoit le plateau, la case de depart et les directions et renvoie la liste des cases accessibles. 
    Utilisée pour déplacer la tour, la dame et le fou
    """
    cell=square_to_indices(square)                                                  #on transforme la case de la pièce en indices (ex: "d4" -> (4, 3)) 
    possibility_list=[]                                                             #on crée une liste qui contiendra les cases accessibles
    for a in direction:                                                             #pour chaque direction
        next_row=cell[0]                                                            #on réintialise l'indice de ligne a chaque boucle de la direction
        next_col=cell[1]                                                            #on réintialise l'indice de colonne a chaque boucle de la direction
        for _ in range(1,BOARD_SIZE):                                               #on avance case par case dans cette direction (7 pas au maximum)
            if is_on_board(next_row + a[0],next_col + a[1]):                        #si la case est bien sur le plateau
                next_row += a[0]                                                    #on ajoute a l'indice des lignes la direction possible (+1, 0 ou -1)
                next_col += a[1]                                                    #on ajoute a la colonne la direction possible (+1, 0 ou -1)
                if board[next_row][next_col]=="." :                                 #si la nouvelle case est vide
                    possibility_list.append(indices_to_square(next_row, next_col))  #on ajoute cette case à la liste des cases accessibles
                elif is_enemy(board[cell[0]][cell[1]],board[next_row][next_col]):   #si la case contient un ennemi
                    possibility_list.append(indices_to_square(next_row, next_col))  #on ajoute la case a la liste des cases accessibles
                    break                                                           #puis on interrompt la boucle dans cette direction
                else:                                                               #sinon (si la case contient un ami)
                    break                                                           #on interrompt la boucle dans cette direction
    return possibility_list                                                         #on retourne la liste des cases accessibles


def step_move(board: list[list], square: str, direction: list)-> list[str]:
    """
    FONCTION DE DEPLACEMENT DE CASES VOISINES = Fonction qui reçoit le plateau, la case de depart et les directions et renvoie la liste des cases accessibles. 
    Utilisée pour déplacer le roi et le cavalier
    """
    cell=square_to_indices(square)                                                                                      #on transforme la case de la pièce en indices (ex: "d4" -> (4, 3)) 
    possibility_list=[]                                                                                                 #on crée une liste qui contiendra les cases accessibles
    for a in direction:                                                                                                 #pour chaque direction
        next_row=cell[0]+a[0]                                                                                           #on definit quelle sera la ligne de la cellule de destination
        next_col=cell[1]+a[1]                                                                                           #on definit quelle sera la colonne de la cellule de destination
        if is_on_board(next_row, next_col):                                                                             #si la cellule definie est sur le plateau
            if (board[next_row][next_col]==".") or is_enemy(board[cell[0]][cell[1]], board[next_row][next_col]):        #si la cellule de destination est vide ou contient un ennemi
                possibility_list.append(indices_to_square(next_row,next_col))                                           #on ajoute la nouvelle cellule a la liste des cases accessibles
    return possibility_list                                                                                             #on retourne la liste de destination
            

def move_pawn(board: list[list], square: str)->list[str]:
    """
    FONCTION DE DEPLACEMENT DU PION : Fonction qui reçoit le plateau et la case du pion et renvoie la liste des cases accessibles au pion.
    (- si la case devant lui est libre on l'ajoute aussi puis on renvoie la liste des cases accessibles
    - si le pion est sur sa case de depart et que les 2 cases devant sont libre, on ajoute les 2 cases de devant a la liste des cases accessibles
    - si un adversaire est dans une des 2 cases devant le pion en diagonale, on ajoute aussi ces cases a la liste)
    """
    cell=square_to_indices(square)                                                          #on transforme la case du pion en indices (ex: "d4" -> (4,3))
    color=get_color(board[cell[0]][cell[1]])                                                #on recupere la couleur du pion
    possibility_list=[]                                                                     #on prepare une liste vide qui contiendra les cases accessibles au pion
    if color=='black':                                                                      #si la couleur du pion est noire
        forward=1                                                                           #le sens de deplacement est positif (descend sur le plateau)
        start_row=1                                                                         #la ligne de depart des pions noirs est la ligne 1 du plateau (correspond a la rangée 7 dans le terminal)
    else:                                                                                   #sinon, si la couleur du pion est blanche
        forward=-1                                                                          #le sens de deplacement est negatif (monte sur le plateau)
        start_row=6                                                                         #la ligne de depart des pions blancs est la ligne 6 du plateau (correspond a la rangée 2 du terminal)
    if is_on_board(cell[0]+forward,cell[1]) and board[cell[0]+forward][cell[1]]==".":       #si la case qui est devant le pion est sur le plateau et qu'elle est vide
        if cell[0]==start_row and board[cell[0]+(forward*2)][cell[1]]==".":                 #on verifie si le pion est sur sa ligne de depart et que la 2e case devant lui est vide
            possibility_list.append(indices_to_square(cell[0]+(forward*2),cell[1]))         #si c'est le cas on ajoute a la liste des cases accessibles la 2e case devant lui
        possibility_list.append(indices_to_square(cell[0]+forward,cell[1]))                 #on ajoute la case devant lui a la liste des cases accessibles
    if (is_on_board(cell[0]+forward,cell[1]+1)                                              #si la cellule avant droite sur l'ecran est sur le plateau
            and is_enemy(board[cell[0]][cell[1]],board[cell[0]+forward][cell[1]+1])):       #et qu'elle contient un ennemi
        possibility_list.append(indices_to_square(cell[0]+forward,cell[1]+1))               #on l'ajoute a la liste des cases accessibles
    if (is_on_board(cell[0]+forward,cell[1]-1)                                              #si la cellule avant gauche sur l'ecran est sur le plateau
            and is_enemy(board[cell[0]][cell[1]],board[cell[0]+forward][cell[1]-1])):       #et qu'elle contient un ennemi
        possibility_list.append(indices_to_square(cell[0]+forward,cell[1]-1))               #on l'ajoute a la liste des cases accessibles
    return possibility_list                                                                 #on retourne la liste des cases accessibles

def get_possible_moves(board: list[list[str]], square: str)->list[str]:
    """
    Reçoit le plateau et une case, regarde quel pion/pièce est sur la case et appelle la fonction qui convient pour le pion/pièce
    (renvoie une liste vide si la case est vide ou une liste de cases si la case contient un pion/pièce)
    """
    cell=square_to_indices(square)              #on transforme la case du pion en indices (ex: "d4" -> (4,3))
    letter=board[cell[0]][cell[1]].upper()      #on enregistre la contenance de cette case dans la variable 'letter' en majuscule (evite de faire la comparaison avec majuscule/minuscule)
    match letter:                               #on regarde la variable 'letter'
        case ".":                               #si elle contient "." (case vide)
            return []                           #on retourne une liste vide
        case "T":                               #si elle contient un "T" (une tour)
            return move_rook(board, square)     #on appelle la fonction move_rook
        case "C":                               #si elle contient un "C" (un cavalier)
            return move_knight(board, square)   #on appelle la fonction move_knight
        case "F":                               #si elle contient un "F" (un fou)
            return move_bishop(board, square)   #on appelle la fonction move_bishop
        case "D":                               #si elle contient un "D" (une dame)
            return move_queen(board, square)    #on appelle la fonction move_queen
        case "R":                               #si elle contient un "R" (un roi)
            return move_king(board, square)     #on appelle la fonction move_king
        case "P":                               #si elle contient un "P" (un pion)
            return move_pawn(board, square)     #on appelle la fonction move_pawn
        case _:                                 #si elle contient un autre caractere
            return []                           #on retourne une liste vide
                                                                               
def make_move(board: list[list[str]], start: str, end: str)->str :
    """
    Reçoit le plateau, la case jouée, la case de destination. Place le pion/piece jouée sur la case de destination 
    et renvoie le contenu de la case de destination avant le coup pour pouvoir l'annuler si besoin
    """
    ind_start=square_to_indices(start)                                     #on transforme la case d'origine en indices (ex: "d4" -> (4,3))
    ind_end=square_to_indices(end)                                         #on transforme la case de destination en indices (ex: "d5" -> (3,3))
    old_end=board[ind_end[0]][ind_end[1]]                                  #on garde l'information du contenu de la case de destination avant le coup pour pouvoir annuler le coup si besoin
    board[ind_end[0]][ind_end[1]]=board[ind_start[0]][ind_start[1]]        #on met le contenu de la case jouée sur la case de destination
    board[ind_start[0]][ind_start[1]]="."                                  #vider la case jouée
    return old_end                                                         #on retourne le contenu de la case de destination avant le coup pour annuler si besoin

def cancel_move(board: list[list[str]], start: str, end:str, cancel:str)->None:
    """
    Reçoit le plateau, la case de départ et de destination du coup joué et le contenu de la case de destination avant le coup joué.
    Annule le coup joué et remet les cases de départ et de destination à leur contenu avant le coup joué
    """
    ind_start=square_to_indices(start)                                     #on transforme la case d'origine en indices (ex: "d4" -> (4,3))
    ind_end=square_to_indices(end)                                         #on transforme la case de destination en indices (ex: "d5" -> (3,3))
    board[ind_start[0]][ind_start[1]]=board[ind_end[0]][ind_end[1]]        #on remet sur la case de depart le contenu de la case d'arrivée
    board[ind_end[0]][ind_end[1]]=cancel                                   #on remet sur la case d'arrivée le contenu qu'elle avait avant le coup joué (parametre cancel)

def takeback(board: list[list[str]], move:tuple)->None:
    """
    Reçoit un plateau et un tuple contenant la case de depart, la case d'arrivée, le contenu de la case d'arrivée avant le coup joué 
    et la valeur du pion avant promotion s'il y a eu promotion (pion blanc ou noir). Remet le plateau comme il l'etait avant le coup joué
    (prend en compte un roque joué dans les derniers mouvements)
    """
    start, end, old_end, pawn=move                                          #on debale le contenu du tuple reçu dans les 4 variables
    indices_end=square_to_indices(end)                                      #on recherche les indices de la case de destination sur le plateau  
    indices_start=square_to_indices(start)                                  #on recherche les indices de la case de depart
    castle=False                                                            #on prepare un drapeau pour savoir si le dernier coup est un roque
    if pawn is not None:                                                    #s'il y a eu la promotion d'un pion (None = aucune promotion)
        board[indices_end[0]][indices_end[1]]=pawn                          #on remet sur la case de fin du plateau le pion qui existait avant promotion
    cancel_move(board, start, end, old_end)                                 #raméne la pièce sur la case de départ et remet sur la case d'arrivée ce qu'il y avait avant le coup joué (y compris une pièce prise)
    piece=board[indices_start[0]][indices_start[1]]                         #on prépare une variable qui prend la pièce de départ (utile dans le cas de la prise en passant)
    if (abs(indices_end[0]-indices_start[0])==1 and                         #si l'indice de ligne de fin est séparé d'une ligne par rapport a la ligne de départ (prise en passant)
        abs(indices_end[1]-indices_start[1])==1 and                         #et que l'indice de colonne est séparé d'une colonne par rapport a la colonne de départ (prise en passant)
        old_end == "."):                                                    #et que le old_end passé en parametre de la fonction est une case vide (prise en passant)
        if piece.lower()=="p":                                              #si la variable 'piece' est un pion (pour que le fou qui se deplace comme une prise en passant ne soit pas considéré comme une prise en passant)
            if piece=="p":                                                  #si la variable 'piece' est un pion noir
                board[indices_start[0]][indices_end[1]]="P"                 #alors on place un pion blanc dans la case qui est a l'indice de ligne de start et a l'indice de colonne de end
            else:                                                           #sinon (si la variable 'piece' est un pion blanc)
                board[indices_start[0]][indices_end[1]]="p"                 #alors on place un pion noir dans la case qui est a l'indice de ligne de start et a l'indice de colonne de end

    if board[indices_start[0]][indices_start[1]].lower()=="r":              #si la case de depart contient un roi (noir ou blanc)
        color=get_color(piece)                                              #on recupere la couleur de ce roi
        if indices_end[1] == indices_start[1] + 2:                          #si la colonne de la case de fin est egale a la colonne de la case de debut + 2 
            side="short"                                                    #on enregistre que le roque demandé est un petit
            castle=True                                                     #on met le drapeau roque sur True
        elif indices_end[1] == indices_start[1] - 2:                        #sinon, si la colonne de fin est egale a la colonne de debut - 2
            side="long"                                                     #on enregistre que le roque demandé est un grand
            castle=True                                                     #on met le drapeau roque sur True
    if castle:                                                              #si le drapeau roque est sur True
        dictionnaire=CASTLING[color][side]                                  #on créé une variable dictionnaire qui contiendra CASTLING
        make_move(board, dictionnaire["rook_end"],dictionnaire["rook_start"])#on fait un deplacement supplementaire pour remettre la tour a sa place

def move_rook(board: list[list], square: str)->list[str]:
    """
    MOUVEMENT DE LA TOUR :Reçoit un plateau et une case de depart et les transmet à slide_move avec la liste 
    des directions possibles et renvoie la liste des cases accessibles pour la tour
    """
    return slide_move(board, square, DIRECTION_ROOK)                      #transmet le plateau, la case de depart et la liste des directions à slide_move

def move_bishop(board: list[list], square: str)->list[str]:
    """
    MOUVEMENT DU FOU :Reçoit un plateau et une case de depart et les transmet à slide_move avec la liste 
    des directions possibles et renvoie la liste des cases accessibles pour le fou
    """
    return slide_move(board, square, DIRECTION_BISHOP)                      #transmet le plateau, la case de depart et la liste des directions à slide_move

def move_queen(board: list[list], square: str)->list[str]:
    """
    MOUVEMENT DE LA DAME :Reçoit un plateau et une case de depart et les transmet à slide_move avec la liste 
    des directions possibles et renvoie la liste des cases accessibles pour la dame
    """
    return slide_move(board, square, DIRECTION_QUEEN)                      #transmet le plateau, la case de depart et la liste des directions à slide_move

def move_king(board: list[list], square: str)->list[str]:
    """
    MOUVEMENT DU ROI : Reçoit un plateau et une case de depart et les transmet à step_move avec la liste des
    directions possibles et renvoie la liste des cases accessibles pour le roi
    """
    return step_move(board, square, DIRECTION_KING)                       #transmet le plateau, la case de depart et la liste des directions a step_move

def move_knight(board: list[list], square: str)->list[str]:
    """
    MOUVEMENT DU CAVALIER : Reçoit un plateau et une case de depart et les transmet à step_move avec la liste des
    directions possibles et renvoie la liste des cases accessibles pour le cavalier
    """
    return step_move(board, square, DIRECTION_KNIGHT)                      #transmet le plateau, la case de depart et la liste des directions a step_move


if __name__ == "__main__":
    board=create_empty_board(BOARD_SIZE)
    # board[7][4]="R"
    # board[7][7]="T"
    board[3][4]="P"
    board[3][3]="p"
    board[3][5]="R"
    board[3][2]="t"
    # board=initial_position()
    # board[6][6]="p"
    # print(move_pawn(board, "g2"))
    # board[0][7]="r"
    # board[1][0]="T"
    # board[7][6]="T"
    # board[1][1]="F"
    # board[3][5]="F"

    # board[3][4]="T"
    # board[1][0]="p"
    # board[3][4]="C"
    print(board_to_string(board))
    # print(move_pawn(board,"a1"))
    # get_possible_moves(board, "a1")
    # cancel=make_move(board, "a7", "a6")
    # print(board_to_string(board))
    # cancel_move(board, "a7", "a6", cancel)
    # print(board_to_string(board))