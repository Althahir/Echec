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

def create_empty_board(n_cells: int)->list[list[str]]:
    """Fonction qui recoit le nombre de ligne et de colonne et crée un plateau vide"""
    board=[]                                    #créé une liste vide qui sera le plateau
    for row in range(n_cells):                  #pour chaque ligne du plateau
        line=[]                                 #creation d'un nouvelle liste a chaque ligne
        for col in range(n_cells):              #pour chaque colonne du plateau
            line.append(".")                    #on ajoute une case vide (.) à la ligne
        board.append(line)                      #on insere la ligne dans le plateau
    return(board)                               #on retourne le plateau complet

def initial_position()->list[list[str]]:
    """Crée un plateau vide, y place les pièces dans la position de départ et renvoie ce plateau."""
    board=create_empty_board(BOARD_SIZE)        #on récupere un plateau vide
    for col in range(BOARD_SIZE):               #pour chaque colonne du plateau
        board[1][col]="p"                       #on ajoute les pions (p minuscule pour les pieces noires) en ligne 1 
        board[6][col]="P"                       #on ajoute les pions (P MAJUSCULE pour les pieces blanches) en ligne 6 

    for col in range(BOARD_SIZE):               #pour chaque colonne du plateau
        board[0][col]=PIECES_ORDER[col].lower() #on ajoute les pieces en fonction de l'ordre de la liste PIECES_ORDER (en minuscule pour les pieces noires) 
        board[7][col]=PIECES_ORDER[col]         #on ajoute les pieces en fonction de l'ordre de la liste PIECES_ORDER (en MAJUSCULE pour les pieces blanches) 
    return board                                # on retourne le plateau

def board_to_string(board: list[list[str]])->str:
    """
    Reçoit un plateau et renvoie le texte à afficher : chaque lettre est remplacée par son symbole (dictionnaire SYMBOLS),
    avec le numéro des rangées à gauche et les lettres des colonnes en bas.
    """
    lines=[]                                    #creation de la liste "ligne" vide
    letters=[]                                  #on prepare une liste qui contiendra les lettres du plateau
    number=BOARD_SIZE                           #compteur crée a partir de la variable BOARD_SIZE qui est le numero de la rangée
    for row in board:                           #Pour chaque ligne du plateau
        symbol=[]                               #On prepare une liste symbol vide
        for letter in row:                      #Pour chaque case de la ligne
            symbol.append(SYMBOLS[letter])      #on ajoute a la liste 'symbol' le sybole qui lui correspond
        text=" ".join(symbol)                   #on crée une variable 'text' qui sera le texte affiché
        lines.append(f"{number} {text}")        #on ajoute a la liste 'lines' le numero de ligne puis le texte
        number-=1                               #on enleve 1 au compteur pour la rangée suivante
    for l in range(BOARD_SIZE):                 #pour chaque colonne du plateau
        letters.append(chr(97+l))               #on ajoute a la liste de lettre la lettre qui, dans l'alphabet, correspond a l'emplacement du numero de colonne
    text_letter=" ".join(letters)               #on ajoute cette lettre dans une variable 'text_letter'
    lines.append(f"  {text_letter}")            #on ajoute une ligne qui contient toutes les lettres de 'text_letters'
    return "\n".join(lines)                     #on retourne chaque ligne du plateau en inserant un retour a la ligne entre chaque

def square_to_indices(square: str)->tuple[int, int]:
    """Reçoit une case avec une lettre et un chiffre (ex:"e2") et renvoie ses indices (ligne, colonne) dans le plateau"""
    col=ord(square[0])-ord("a")                 #ecart entre la lettre et "a" : a -> 0, b -> 1 ... h -> 7
    row=BOARD_SIZE - int(square[1])             #la rangée 8 est en haut (ligne 0) : 8 - 2 = ligne 6 ; int() car "2" est du texte
    return (row,col)

def indices_to_square(row: int,col: int)->str:
    """Reçoit un indice de ligne et de colonne et renvoie le nom de la case (ex : "e2")"""
    square_col=chr(col+ord("a"))                #inverse de square_to_indices : 0 -> a, 4 -> e ... 7 -> h
    square_row=BOARD_SIZE-row                   #ligne + rangée = 8, donc ligne 6 -> rangée 2
    return(f"{square_col}{square_row}")         #colle la lettre et le chiffre : "e2"

def is_on_board(row: int,col: int)->bool:
    """Reçoit un indice de ligne et de colonne et renvoie True si la case est sur le plateau, False sinon"""
    return(0<=row<=BOARD_SIZE-1 and 0<=col<=BOARD_SIZE-1)   ##ligne ET colonne entre 0 et 7 ; servira à refuser les déplacements qui sortent du plateau


if __name__=="__main__":
    # essais manuels faits au fur et à mesure du développement
    board=create_empty_board(BOARD_SIZE)
    # print(square_to_indices("f4"))
    board[4][3]="T"
    board[2][3]="P"
    board[4][5]="p"
    # print(board_to_string(board))
    print(board_to_string(initial_position()))
    # print(square_to_indices("e4")) 
    # print(square_to_indices("a8")) 
    # print(square_to_indices("h1")) 
    # print(indices_to_square(6,4))
    # print(indices_to_square(0,0))
    # print(indices_to_square(7,7))
    # print(is_on_board(8,3))