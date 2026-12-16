from piece import get_color
from board import initial_position, indices_to_square, BOARD_SIZE

def find_king(board: list[list[str]], color: str)->str | None:
    """Reçoit un plateau et une couleur et renvoie l'emplacement du roi de cette couleur (renvoie None si aucun roi de cette couleur sur le plateau)"""
    for col in range (BOARD_SIZE):                              #pour chaque colonne du plateau
        for row in range (BOARD_SIZE):                          #pour chaque ligne de la colonne
            if board[row][col]=="r" or board[row][col]=="R":    #si l'emplacement de cette ligne et colonne contient la lettre 'r' ou 'R' (lettre du roi blanc/noir)
                if get_color(board[row][col])==color:           #si la couleur de la pièce posée à cette position correspond à la couleur demandée
                    return indices_to_square(row,col)           #on transforme l'indice de cet emplacement au format case (ex : "e1") et on le retourne
    return None                                                 #si pas de roi de cette couleur sur le plateau on renvoie None
            
                



if __name__=="__main__":
    board=initial_position()
    print(find_king(board, BLACK))