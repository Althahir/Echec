BOARD_SIZE=8                                    #taille du plateau
PIECES_ORDER=["T","C","F","D","R","F","C","T"]  #ordre des pieces (Tour, Cavalier, Fou, Dame, Roi, Fou, Cavalier, Tour)

def create_empty_board(n_cells: int):
    """Fonction qui recoit le nombre de ligne et de colonne et crée un plateau vide"""
    board=[]                            #créé une liste vide qui sera le plateau
    for row in range(n_cells):          #pour chaque ligne du plateau
        line=[]                         #creation d'un nouvelle liste a chaque ligne
        for col in range(n_cells):      #pour chaque colonne du plateau
            line.append(".")            #on ajoute une case vide (.) à la ligne
        board.append(line)              #on insere la ligne dans le plateau
    return(board)                       #on retourne le plateau complet



def initial_position():
    """Crée un plateau vide, y place les pièces dans la position de départ et renvoie ce plateau."""
    board=create_empty_board(BOARD_SIZE)        #on récupere un plateau vide
    for col in range(BOARD_SIZE):               #pour chaque colonne du plateau
        board[1][col]="p"                       #on ajoute les pions (p minuscule pour les pieces noires) en ligne 1 
        board[6][col]="P"                       #on ajoute les pions (P MAJUSCULE pour les pieces blanches) en ligne 6 

    for col in range(BOARD_SIZE):               #pour chaque colonne du plateau
        board[0][col]=PIECES_ORDER[col].lower() #on ajoute les pieces en fonction de l'ordre de la liste PIECES_ORDER (en minuscule pour les pieces noires) 
        board[7][col]=PIECES_ORDER[col]         #on ajoute les pieces en fonction de l'ordre de la liste PIECES_ORDER (en MAJUSCULE pour les pieces blanches) 
    return board                                # on retourne le plateau



if __name__=="__main__":
    print(initial_position())

