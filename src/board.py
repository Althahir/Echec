BOARD_SIZE=8

def create_empty_board(n_cells: int):
    """Fonction qui revois le nombre de ligne et de colonne et créé un plateau vide"""
    board=[]                            #créé une liste vide qui sera le plateau
    for row in range(n_cells):          #pour chaque ligne du plateau
        line=[]                         #creation d'un nouvelle liste a chaque ligne
        for col in range(n_cells):      #pour chaque colonne du plateau
            line.append(".")            #on ajouteune case vide (.) à la ligne
        board.append(line)              #on insere la ligne dans le plateau
    return(board)                       #on retourne le plateau complet

if __name__=="__main__":
    print(create_empty_board(BOARD_SIZE))