from board import board_to_string, square_to_indices, indices_to_square, create_empty_board, is_on_board, BOARD_SIZE
from piece import is_enemy

def move_tower(board: list[list], case: str)->list:
    """MOUVEMENT DE LA TOUR :Recoit un plateau et une case de depart et renvoie la liste 
    des cases accessibles pour la tour
    """
    cell=square_to_indices(case)                                                    #on transforme la case de la tour en indices (ex: "d4" -> (4, 3)) 
    possibility_list=[]                                                             #on crée une liste qui contiendra les cases accessibles
    direction=[(+1,0),(-1,0),(0,+1),(0,-1)]                                         #on crée une liste qui indique toutes les directions possibles (bas, haut, droite, gauche)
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

if __name__ == "__main__":
    board=create_empty_board(BOARD_SIZE)
    board[4][3]="T"
    board[6][3]="p"
    print(board_to_string(board))
    print(move_tower(board,"d4"))