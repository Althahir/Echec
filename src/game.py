from board import initial_position, board_to_string, square_to_indices, is_on_board, create_empty_board, BOARD_SIZE
from move import make_move
from rules import is_valid_move, get_legal_moves, is_checkmate, is_stalemate, pawn_promotion, is_valid_promotion
from piece import get_color, WHITE, BLACK
import os

def clear_console():
    """Fonction qui nettoie l'invite de commande"""
    os.system('cls' if os.name == 'nt' else 'clear')    #si la machine est sur windows on nettoie avec 'cls' sinon on nettoie avec 'clear'

def valid_write(case: str)->bool:
    """Prend une case saisie par l'utilisateur et renvoie True si elle est valide ou False si la saisi n'est pas valide ou hors plateau en indiquant l'erreur constatée a l'ecran"""
    if  len(case)!=2:                                                       #si la saisie fait moins de deux caracteres
        print("La case saisie doit avoir 2 caracteres (ex: 'a2', 'e4')")    #erreur signalée
        return False                                                        #renvoie False
    elif not case[0].isalpha():                                             #si le premier caractere n'est pas une lettre
        print("Le premier caractere saisi doit être une lettre")            #erreur signalée
        return False                                                        #renvoie False
    elif not case[1].isdigit():                                             #si le 2e caractere n'est pas un chiffre
        print("Le deuxieme caractére saisi doit être un chiffre")           #erreur signalée
        return False                                                        #renvoie False
    indices_case=square_to_indices(case)                                    #on recherche l'emplacement de la case sur le plateau
    if not is_on_board(indices_case[0],indices_case[1]):                    #si la case saisie n'est pas sur le plateau
        print("Cette case n'est pas sur le plateau")                        #erreur signalée
        return False                                                        #renvoie False
    else:                                                                   #sinon
        return True                                                         #renvoie True


def game (board: list[list[str]]):
    """Fonction qui traite une partie. Elle reçoit le plateau et gére le deroulement de la partie"""
    color_list=[WHITE, BLACK]                                                                           #on prepare une liste qui comprend les 2 couleurs des joueurs
    end_game=False                                                                                      #on prepare un booléén sur False qui terminera la partie
    is_valid_start=False                                                                                #on prepare un booléén qui verifiera si la case de départ saisie est valide
    is_valid_end=False                                                                                  #on prépare un booléén qui verifiera si la case de destination saisie est valide
    print(board_to_string(board))                                                                       #on imprime le plateau sur l'invite de commande
    while end_game==False:                                                                              #tant que le booléén de fin de partie est sur False
        for color in color_list:                                                                        #pour chaque couleur de la liste des 2 couleurs
            if color == WHITE :                                                                         #si la couleur est blanche
                color_text="blanc"                                                                      #on prepare une variable au nom de la couleur en français (blanc)
                rival=BLACK                                                                             #on prepare une variable de la couleur adverse (BLACK)
                rival_text="noir"                                                                       #on prepare une variable de la couleur de l'adversaire en français (noir)
            else:                                                                                       #sinon
                color_text="noir"                                                                       #on prepare une variable au nom de la couleur en français (noir)
                rival=WHITE                                                                             #on prepare une variable de la couleur adverse (WHITE)
                rival_text="blanc"                                                                      #on prepare une variable de la couleur de l'adversaire en français (blanc)
            while not is_valid_start:                                                                   #tant que la case de depart saisie n'est pas valide
                start=str(input(f"Joueur {color_text} : Quelle pièce voulez-vous jouer ?\n"))           #on demande au joueur quel pièce il veut jouer
                start=start.lower()                                                                     #on transforme la saisie de la case de depart en minuscule
                if valid_write(start):                                                                  #si la saisie de la case de depart de l'utilisateur est valide (au format case)
                    indices_start=square_to_indices(start)                                              #on récupere l'emplacement de la pièce sur le plateau
                    if board[indices_start[0]][indices_start[1]]==".":                                  #si la case saisie est une case vide
                        print(f"Joueur {color_text} : Cette case est vide.")                            #si le joueur choisi une case vide, on lui indique une erreur
                        continue                                                                        #on recommence la boucle
                    if get_color(board[indices_start[0]][indices_start[1]])!=color:                     #si la pièce n'est pas de la couleur du joueur
                        print(f"Joueur {color_text} : Cette piéce est à votre adversaire.")             #on lui indique que la case saisie n'est pas valide (pièce adverse)
                    elif not get_legal_moves(board, start):                                             #si la pièce saisie n'a aucune destination possible
                        print(f"Joueur {color_text} : Cette pièce ne peut être mise nulle part.")       #on indique au joueur que cette pièce ne peut être mise nulle part
                    else:                                                                               #sinon 
                        is_valid_start=True                                                             #on met la variable de validité de la saisie sur True pour sortir de la boucle

            while is_valid_end==False:                                                                  #tant que la case de destination saisie par le joueur n'est pas valide
                end=str(input(f"Joueur {color_text} : Où voulez-vous la mettre ?\n"))                   #on demande au joueur de saisir une case de destination
                end=end.lower()                                                                         #on transforme la saisie de la case de destination en minuscule
                if valid_write(end):                                                                    #si la saisie de la case de destination est valide   
                    indices_end=square_to_indices(end)                                                  #on recupere l'emplacement de la case de destination saisie par le joueur
                    if get_color(board[indices_end[0]][indices_end[1]])==color:                         #si la case de destination saisie par le joueur a déjà une piéce de sa couleur
                        print(f"Joueur {color_text} : Cette case contient déjà un de vos pions.")       #on indique au joueur que sa case de destination est invalide
                    elif not is_valid_move(board, start, end, color):                                   #si la case de destination saisie par le joueur n'est pas accessible par sa piéce
                        print(f"Joueur {color_text} : Cette pièce ne peut pas être sur cette case.")    #on indique au joueur que cette case n'est pas accessible par la piéce choisie
                    else:                                                                               #sinon
                        is_valid_end=True                                                               #on met la variable de validité de la saisie sur True pour sortir de la boucle
                
            if is_valid_move(board, start, end, color):                                                 #si la case de depart et de destination sont valides
                old_end=make_move(board, start, end)                                                    #on execute le deplacement en gardant l'ancien contenu de le case de destination          
                is_valid_start=False                                                                    #on remet le booléén case de depart a invalide (pour pouvoir executer le coup suivant)
                if is_valid_promotion(board, end):                                                          #si le coup joué a permis a un pion d'être promu
                    input(f"Joueur {color_text} : Votre pion doit être promu!!\n"
                    f"Veuillez indiquer une piéce qui remplacera le pion :\n"
                    f"- D = Dame\n"
                    f"- C = Cavalier\n"
                    f"- F = Fou\n"
                    f"- T = Tour")
                is_valid_end=False                                                                      #on remet le booléén case de destination a invalide (idem)
                clear_console()                                                                         #on nettoie l'invité de commande entre chaque coup joué
                print(board_to_string(board))                                                           #on reimprime le plateau de jeu modifié pour le joueur suivant
                
            if is_checkmate(board, rival) :                                                             #si l'adversaire du joueur actuel est en echec et mat
                print(f"Joueur {color_text} a gagné - ECHEC ET MAT! Bravo Joueur {color_text}")         #on annonce au joueur actuel qu'il a gagné
                end_game=True                                                                           #on met la variable de fin de partie sur True pour arreter le jeu
                break                                                                                   #on sort de la boucle

            if is_stalemate(board, rival):                                                              #si l'adversaire du joueur actuel est en pat
                print(f"PARTIE NULLE : Joueur {rival_text} est en pat! Bien joué")                      #on annonce la partie nulle
                end_game=True                                                                           #on met la variable de fin de partie sur True pour arreter le jeu
                break                                                                                   #on sort de la boucle

if __name__ == "__main__":
    # board=initial_position()
    board=create_empty_board(BOARD_SIZE)
    board[1][5]="P"
    game(board)