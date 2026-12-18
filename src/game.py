from board import initial_position, board_to_string, square_to_indices
from move import make_move
from rules import is_valid_move, get_legal_moves, is_checkmate, is_stalemate
from piece import get_color, WHITE, BLACK
import os

def clear_console():
    """Fonction qui nettoie l'invite de commande"""
    os.system('cls' if os.name == 'nt' else 'clear')    #si la machine est sur windows on nettoie avec 'cls' sinon on nettoie avec 'clear'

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
            while is_valid_start==False:                                                                #tant que la case de depart saisie n'est pas valide
                start=str(input(f"Joueur {color_text} : Quelle pièce voulez-vous jouer ?\n"))           #on demande au joueur quel pièce il veut jouer
                indices_start=square_to_indices(start)                                                  #on récupere l'emplacement de la pièce sur le plateau
                if get_color(board[indices_start[0]][indices_start[1]])!=color:                         #si la pièce n'est pas de la couleur du joueur
                    print(f"Joueur {color_text} : Cette entrée n'est pas valide.")                      #on lui indique que la case saisie n'est pas valide (pièce adverse ou case vide)
                elif not get_legal_moves(board, start):                                                 #si la pièce saisie n'a aucune destination possible
                    print(f"Joueur {color_text} : Cette pièce ne peut être mise nulle part")            #on indique au joueur que cette pièce ne peut être mise nulle part
                else:                                                                                   #sinon
                    is_valid_start=True                                                                 #on considére la case de départ valide

            while is_valid_end==False:                                                                  #tant que la case de destination saisie par le joueur n'est pas valide
                end=str(input(f"Joueur {color_text} : Où voulez-vous la mettre ?\n"))                   #on demande au joueur de saisir une case de destination
                indices_end=square_to_indices(end)                                                      #on recupere l'emplacement de la case de destination saisie par le joueur
                if get_color(board[indices_end[0]][indices_end[1]])==color:                             #si la case de destination saisie par le joueur a déjà une piéce de sa couleur
                    print(f"Joueur {color_text} : Cette case contient déjà un de vos pions.")           #on indique au joueur que sa case de destination est invalide
                elif not is_valid_move(board, start, end, color):                                       #si la case de destination saisie par le joueur n'est pas accessible par sa piéce
                    print(f"Joueur {color_text} : Cette pièce ne peut pas être sur cette case.")        #on indique au joueur que cette case n'est pas accessible par la piéce choisie
                else:                                                                                   #sinon
                    is_valid_end=True                                                                   #on considére la case de destination valide
                
            if is_valid_move(board, start, end, color):                                                 #si la case de depart et de destination sont valides
                old_end=make_move(board, start, end)                                                    #on execute le deplacement en gardant l'ancien contenu de le case de destination          
                is_valid_start=False                                                                    #on remet le booléén case de depart a invalide (pour pouvoir executer le coup suivant)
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
    board=initial_position()
    game(board)