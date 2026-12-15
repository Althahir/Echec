from board import board_to_string, square_to_indices, indices_to_square, create_empty_board, is_on_board, BOARD_SIZE
from piece import is_enemy

DIRECTION_ROOK=[(+1,0),(-1,0),(0,+1),(0,-1)]                                       #on crée une liste qui indique toutes les directions possibles pour la tour(bas, haut, droite, gauche)
DIRECTION_BISHOP=[(+1,-1),(-1,-1),(+1,+1),(-1,+1)]                                  #on crée une liste qui indique toutes les directions possibles pour le fou(diagonale bas gauche, diag haut gauche, bas droite et diag haut droite)
DIRECTION_QUEEN=DIRECTION_ROOK + DIRECTION_BISHOP                                  #on créé la liste de direction de la dame (direction du fou + direction de la tour)
DIRECTION_KING=DIRECTION_QUEEN                                                      #on créé la liste de direction du roi (identique a la liste de direction de la dame mais n'avance que d'un pas grace à step_move)
DIRECTION_KNIGHT=[(+2,+1),(+2,-1),(-2,+1),(-2,-1),(+1,+2),(+1,-2),(-1,+2),(-1,-2)]  #on créé la liste de direction du cavalier

def slide_move(board: list[list], case: str, direction: list)->list[str]:
    """FONCTION DE DEPLACEMENT DE LIGNES ENTTIERES = Fonction qui recoit le plateau, la case de depart et les directions et renvoie la liste des cases accessibles. 
    Utilisée pour déplacer la tour, la dame et le fou
    """
    cell=square_to_indices(case)                                                    #on transforme la case de la pièce en indices (ex: "d4" -> (4, 3)) 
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


def step_move(board: list[list], case: str, direction: list)-> list[str]:
    """FONCTION DE DEPLACEMENT DE CASES VOISINES = Fonction qui recoit le plateau, la case de depart et les directions et renvoie la liste des cases accessibles. 
    Utilisée pour déplacer le roi et le cavalier
    """
    cell=square_to_indices(case)                                                                                        #on transforme la case de la pièce en indices (ex: "d4" -> (4, 3)) 
    possibility_list=[]                                                                                                 #on crée une liste qui contiendra les cases accessibles
    for a in direction:                                                                                                 #pour chaque direction
        next_row=cell[0]+a[0]                                                                                           #on definit quelle sera la ligne de la cellule de destination
        next_col=cell[1]+a[1]                                                                                           #on definit quelle sera la colonne de la cellule de destination
        if is_on_board(next_row, next_col):                                                                             #si la cellule definie est sur le plateau
            if (board[next_row][next_col]==".") or is_enemy(board[cell[0]][cell[1]], board[next_row][next_col]):        #si la cellule de destination est vide ou contient un ennemi
                possibility_list.append(indices_to_square(next_row,next_col))                                           #on ajoute la nouvelle cellule a la liste des cases accessibles
    return possibility_list                                                                                             #on retourne la liste de destination
            
def move_rook(board: list[list], case: str)->list[str]:
    """MOUVEMENT DE LA TOUR :Recoit un plateau et une case de depart et les transmet à slide_move avec la liste 
    des directions possibles et renvoie la liste des cases accessibles pour la tour"""
    return slide_move(board, case, DIRECTION_ROOK)                      #transmet le plateau, la case de depart et la liste des directions à slide_move

def move_bishop(board: list[list], case: str)->list[str]:
    """MOUVEMENT DU FOU :Recoit un plateau et une case de depart et les transmet à slide_move avec la liste 
    des directions possibles et renvoie la liste des cases accessibles pour le fou"""
    return slide_move(board, case, DIRECTION_BISHOP)                      #transmet le plateau, la case de depart et la liste des directions à slide_move

def move_queen(board: list[list], case: str)->list[str]:
    """MOUVEMENT DE LA DAME :Recoit un plateau et une case de depart et les transmet à slide_move avec la liste 
    des directions possibles et renvoie la liste des cases accessibles pour la dame"""
    return slide_move(board, case, DIRECTION_QUEEN)                      #transmet le plateau, la case de depart et la liste des directions à slide_move

def move_king(board: list[list], case: str)->list[str]:
    """MOUVEMENT DU ROI : Recoit un plateau et une case de depart et les transmet à step_move avec la liste des
    directions possibles et renvoie la liste des cases accessibles pour le roi"""
    return step_move(board, case, DIRECTION_KING)                       #transmet le plateau, la case de depart et la liste des directions a step_move

def move_knight(board: list[list], case: str)->list[str]:
    """MOUVEMENT DU CAVALIER : Recoit un plateau et une case de depart et les transmet à step_move avec la liste des
    directions possibles et renvoie la liste des cases accessibles pour le cavalier"""
    return step_move(board, case, DIRECTION_KNIGHT)                      #transmet le plateau, la case de depart et la liste des directions a step_move



if __name__ == "__main__":
    board=create_empty_board(BOARD_SIZE)
    board[0][0]="C"
    print(board_to_string(board))
    print(move_knight(board,"a8"))