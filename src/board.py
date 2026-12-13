BOARD_SIZE=8                                    #taille du plateau
PIECES_ORDER=["T","C","F","D","R","F","C","T"]  #ordre des pieces (Tour, Cavalier, Fou, Dame, Roi, Fou, Cavalier, Tour)
SYMBOLS={"T":"\u2656",                          #Symbole des pieces et pions : Tour blanche
         "C":"\u2658",                          #Cavalier blanc
         "F":"\u2657",                          #Fou blanc
         "D":"\u2655",                          #Dame blanche
         "R":"\u2654",                          #Roi blanc
         "P":"\u2659",                          #Pion blanc
         "t":"\u265C",                          #Tour noire
         "c":"\u265E",                          #Cavalier noir
         "f":"\u265D",                          #Fou noir
         "d":"\u265B",                          #Dame noire
         "r":"\u265A",                          #Roi noir
         "p":"\u265F",                          #Pion noir
         ".":"."}                               #Case vide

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

def board_to_string(board):
    """Reçoit un plateau et renvoie le texte à afficher : chaque lettre est remplacée par son symbole (dictionnaire SYMBOLS),avec le numéro des rangées à gauche et les lettres des colonnes en bas."""
    lines=[]                                    #creation de la liste "ligne" vide
    number=BOARD_SIZE                           #compteur crée a partir de la variable BOARD_SIZE qui est le numero de la rangée
    for row in board:                           #Pour chaque ligne du plateau
        symbol=[]                               #On prepare une liste symbol vide
        for case in row:                        #Pour chaque case de la ligne
            symbol.append(SYMBOLS[case])        #on ajoute a la liste 'symbol' le sybole qui lui correspond
        text=" ".join(symbol)                   #on crée une variable 'text' qui sera le texte affiché
        lines.append(f"{number} {text}")        #on ajoute a la liste 'lines' le numero de ligne puis le texte
        number-=1                               #on enleve 1 au compteur pour la rangée suivante
    lines.append("  a b c d e f g h")           #on ajoute les lettres de colonne en bas du plateau
    return "\n".join(lines)                     #on retourne chaque ligne du plateau en inserant un retour a la ligne entre chaque


if __name__=="__main__":
    print(board_to_string(initial_position()))

