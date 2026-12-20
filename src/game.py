from board import initial_position, board_to_string, square_to_indices, is_on_board
from move import make_move, takeback, CASTLING
from rules import is_valid_move, get_legal_moves, is_checkmate, is_stalemate, pawn_promotion, is_promotion, is_valid_promotion, is_attacked_king, can_castle, make_castle
from piece import get_color, WHITE, BLACK
import os

def clear_console():
    """Fonction qui nettoie l'invite de commande"""
    os.system('cls' if os.name == 'nt' else 'clear')    #si la machine est sur windows on nettoie avec 'cls' sinon on nettoie avec 'clear'

def valid_write(case: str)->bool:
    """Prend une case saisie par l'utilisateur et renvoie True si elle est valide ou False si la saisi n'est pas valide ou hors plateau en indiquant l'erreur constatée a l'ecran"""
    if  len(case)!=2:                                                       #si la saisie ne fait pas deux caracteres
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


def game(board: list[list[str]]):
    """Fonction qui  reçoit le plateau et gére le deroulement de la partie (alternance entre les joueurs, vérification des coups saisis, promotion, historique)"""
    color_list=[WHITE, BLACK]                                                                           #on prepare une liste qui comprend les 2 couleurs des joueurs
    end_game=False                                                                                      #on prepare un booléén sur False qui terminera la partie
    is_valid_start=False                                                                                #on prepare un booléén qui verifiera si la case de départ saisie est valide
    is_valid_end=False                                                                                  #on prépare un booléén qui verifiera si la case de destination saisie est valide
    promotion=""                                                                                        #on prépare une variable promotion qui servira en cas de promotion d'un pion
    history=[]                                                                                          #on prepare une liste qui recevra l'historique des coups joués (tuple (start, end, old_end, pawn)
    pawn=None                                                                                           #on prepare une variable pawn qui recevra un pion lors de promotion (None=aucune promotion)
    clear_console()                                                                                     #on nettoie l'invite de commande avant le demarrage
    print(board_to_string(board))                                                                       #on imprime le plateau sur l'invite de commande
    while end_game==False:                                                                              #tant que le booléén de fin de partie est sur False
        for color in color_list:                                                                        #pour chaque couleur de la liste des 2 couleurs
            castled=False                                                                               #on prepare un drapeau pour savoir si un roque est a faire
            if color == WHITE :                                                                         #si la couleur est blanche
                color_text="blanc"                                                                      #on prepare une variable au nom de la couleur en français (blanc)
                rival=BLACK                                                                             #on prepare une variable de la couleur adverse (BLACK)
                rival_text="noir"                                                                       #on prepare une variable de la couleur de l'adversaire en français (noir)
            else:                                                                                       #sinon
                color_text="noir"                                                                       #on prepare une variable au nom de la couleur en français (noir)
                rival=WHITE                                                                             #on prepare une variable de la couleur adverse (WHITE)
                rival_text="blanc"                                                                      #on prepare une variable de la couleur de l'adversaire en français (blanc)
            while not is_valid_start and not is_valid_end:                                              #on prepare une boucle qui verifie que la pièce choisie et la destination sont valides (permet de pouvoir changer de piece apres selection)
                while not is_valid_start:                                                               #tant que la case de depart saisie n'est pas valide
                    player_text_start=f"Joueur {color_text} : Quelle pièce voulez-vous jouer ?\n"       #on prepare le texte de demande de mouvement au joueur
                    if len(history)>=2:                                                                 #si l'hitorique de jeu comprend au moins 2 coups
                        player_text_start=player_text_start+("\nPour annuler un coup, "                 #on ajoute au texte la possibilité d'annuler le dernier coup
                        "veuillez saisir 'Annuler'\n" )                                                 #en tapant le mot 'Annuler'
                    dict_cast=CASTLING[color]                                                           #on créé la variable qui contiendra le dictionnaire de CASTLING
                    if can_castle(board, history, color,"short"):                                       #si le petit roque est possible
                        player_text_start=player_text_start + ("\nPour faire un petit roque, "          #on affiche un message au joueur
                        "veuillez saisir 'pr'\n")                                                       #indiquant qu'il peut faire un petit roque
                    if can_castle(board, history, color,"long"):                                        #si le grand roque est possible
                        player_text_start=player_text_start + ("\nPour faire un grand roque, "          #on affiche un message au joueur 
                        "veuillez saisir 'gr'\n")                                                       #indiquant qu'il peut faire un grand roque
                    start=str(input(player_text_start))                                                 #on demande au joueur quel pièce il veut jouer
                    start=start.lower()                                                                 #on transforme la saisie de la case de depart en minuscule
                    if start == 'annuler':                                                              #si le joueur saisi le mot "annuler"
                        if len(history)<2:                                                              #si l'historique est inferieur a 2 coups joués (un blanc et un noir)
                            print("Annulation impossible, pas assez de coup joués")                     #on affiche le message 'annulation impossible'
                            continue                                                                    #puis on relance la boucle
                        else:                                                                           #sinon (si l'historique contient au moins 2 coups joués)
                            back=[]                                                                     #on créé une liste back qui contiendra les 2 tupes des 2 derniers coups joués
                            back.append(history.pop())                                                  #on ajoute le dernier coup joué a la liste back et on le supprime de l'historique
                            back.append(history.pop())                                                  #on ajoute l'avant dernier coup joué a la liste de back et on le supprime de l'historique
                            takeback(board, back[0])                                                    #on lance la fonction takeback avec le premier tuple de la liste back
                            takeback(board, back[1])                                                    #on lance la fonction takeback avec le second tuple de la liste back
                            clear_console()                                                             #on reinitialise l'invit de commande
                            print(board_to_string(board))                                               #on réaffiche le plateau de jeu
                            print("Les 2 derniers coups ont étés annulés")                              #on affiche un message de confirmation d'annulation
                            continue                                                                    #on redemarre la boucle pour demandé au joueur un nouveau mouvement
                    if start=="pr":                                                                     #si le joueur a taper 'pr' (demande de petit roque)
                         side="short"                                                                   #on créé une variable contenant 'petit' (pour petit roque)
                         if can_castle(board, history, color, side):                                    #si le petit roque est possible
                            make_castle(board, color, side)                                             #on met le petit roque en place
                            history.append((dict_cast[side]["king_start"],                              #on enregistre dans l'historique le petit roque (manuellement car cas particulier - case de depart du roi)
                                            dict_cast[side]["king_end"],                                #case d'arrivée du roi
                                            ".",                                                        #la case d'arrivée du roi etait forcement vide ("." puisque le petit roque etait possible)
                                            None))                                                      #aucune promotion                                                             
                            castled=True                                                                #on met le drapeau du roque sur True
                            is_valid_start=True                                                         #on considere que la saisie de case d'entrée du joueur est valide (pour ne pas lui redemander de jouer)
                            is_valid_end=True                                                           #on considere que la saisie de case d'arrivée est valide (pour ne pas lui redemander de jouer)
                            continue                                                                    #on sort de la boucle
                         else:                                                                          #si le petit roque n'est pas possible
                             print(f"\nJoueur {color_text} : "                                          #on indique au joueur avec un message 
                                   "Vous ne pouvez pas faire de petit roque.\n")                        #'petit roque impossible'
                    if start=="gr":                                                                     #si le joueur tape 'gr' (demande de grand roque)
                        side="long"                                                                     #on créé une variable contenant 'grand' (pour grand roque)
                        if can_castle(board, history, color, side):                                     #si le grand roque est possible
                            make_castle(board, color, side)                                             #on met en place le grand roque
                            history.append((dict_cast[side]["king_start"],                              #on ajoute dans l'historique les données (manuellement car cas exceptionnel - case de départ du roi)
                                            dict_cast[side]["king_end"],                                #case d'arrivée du roi
                                            ".",                                                        #on saisie le contenu de la case d'arrivée du roi avant traitement(qui etait forcement vide puisque grand roque possible)
                                            None))                                                      #aucune promotion   
                            castled=True                                                                #on met le drapeau du roque sur True
                            is_valid_start=True                                                         #on considere la case d'entrée demander par le joueur comme valide (pour ne pas lui redemander de jouer)
                            is_valid_end=True                                                           #on considere la case d'arrivée du joueur comme valide (pour ne pas lui redemander de jouer)
                            continue                                                                    #on sort de la boucle
                        else:                                                                           #sinon, si le grand roque n'est pas possible
                            print(f"\nJoueur {color_text} : "                                           #on indique par un message au joueur
                            "Vous ne pouvez pas faire de grand roque.\n")                               #'grand roque impossible'
                    if valid_write(start):                                                              #si la saisie de la case de depart de l'utilisateur est valide (au format case)
                        indices_start=square_to_indices(start)                                          #on récupere l'emplacement de la pièce sur le plateau
                        if board[indices_start[0]][indices_start[1]]==".":                              #si la case saisie est une case vide
                            print(f"Joueur {color_text} : Cette case est vide.")                        #si le joueur choisi une case vide, on lui indique une erreur
                            continue                                                                    #on recommence la boucle
                        if get_color(board[indices_start[0]][indices_start[1]])!=color:                 #si la pièce n'est pas de la couleur du joueur
                            print(f"Joueur {color_text} : Cette pièce est à votre adversaire.")         #on lui indique que la case saisie n'est pas valide (pièce adverse)
                        elif not get_legal_moves(board, start):                                         #si la pièce saisie n'a aucune destination possible
                            print(f"Joueur {color_text} : Cette pièce ne peut être mise nulle part.")   #on indique au joueur que cette pièce ne peut être mise nulle part
                        else:                                                                           #sinon 
                            is_valid_start=True                                                         #on met la variable de validité de la saisie sur True pour sortir de la boucle

                while is_valid_end==False:                                                              #tant que la case de destination saisie par le joueur n'est pas valide
                    end=str(input(f"Joueur {color_text} : Où voulez-vous la mettre ?\n"                 #on demande au joueur de saisir une case de destination
                                "Pour changer de pièce, tapez 'changer'\n"))                            #on propose au joueur de changer la selection de la pièce
                    end=end.lower()                                                                     #on transforme la saisie de la case de destination en minuscule
                    if end=="changer":                                                                  #si le joueur tape le mot 'changer'
                        is_valid_start=False                                                            #on remet la variable d'entrée en False pour selectionner une nouvelle pièce
                        break                                                                           #on sort de la boucle de selection de case de destination                                                                   
                    if valid_write(end):                                                                #si la saisie de la case de destination est valide   
                        indices_end=square_to_indices(end)                                              #on recupere l'emplacement de la case de destination saisie par le joueur
                        if get_color(board[indices_end[0]][indices_end[1]])==color:                     #si la case de destination saisie par le joueur a déjà une pièce de sa couleur
                            print(f"Joueur {color_text} : Cette case contient déjà une de vos pièces.") #on indique au joueur que sa case de destination est invalide
                        elif not is_valid_move(board, start, end, color):                               #si la case de destination saisie par le joueur n'est pas accessible par sa pièce
                            print(f"Joueur {color_text} : Cette pièce ne peut pas être sur cette case.")#on indique au joueur que cette case n'est pas accessible par la pièce choisie
                        else:                                                                           #sinon
                            is_valid_end=True                                                           #on met la variable de validité de la saisie sur True pour sortir de la boucle
                
            if not castled:                                                                             #si aucun roque n'a eu lieu sur ce coup
                old_end=make_move(board, start, end)                                                    #on execute le deplacement en gardant l'ancien contenu de le case de destination          
                if is_promotion(board, end):                                                            #si le coup joué a permis à un pion d'être promu
                    while not is_valid_promotion(promotion):                                            #tant que la saisie de la pièce voulue en promotion n'est pas valide
                        promotion=input(f"\nJoueur {color_text} : Votre pion doit être promu!!\n"       #on indique au joueur que son pion doit avoir une promotion
                        f"Veuillez indiquer une pièce qui remplacera le pion :\n"                       #on lui propose les lettres qui correspondent a chaque pièce
                        f"- D = Dame\n"                                                                 #D pour la dame
                        f"- C = Cavalier\n"                                                             #C pour le cavalier
                        f"- F = Fou\n"                                                                  #F pour le fou
                        f"- T = Tour\n")                                                                #T pour la tour
                    pawn=pawn_promotion(board, end, promotion)                                          #on promeut le pion en conservant l'ancien pion dans la variable pawn en cas d'annulation
                    promotion = ""                                                                      #on remet la variable promotion a son etat initial en cas de prochaine promotion
            if is_checkmate(board, rival):                                                              #si l'adversaire est en echec et mat
                print(board_to_string(board))                                                           #on affiche le plateau modifié
                input(f"Joueur {color_text} : Vous avez mis Joueur {rival_text} en échec et mat!!\n"    #On l'annonce au joueur en cours
                      "BRAVO vous avez gagné. Appuyez sur 'Entrée' pour passer")                        #le joueur en cours doit appuyer sur 'Entrée' pour passer l'ecran                                  
            elif is_attacked_king(board, rival):                                                        #si le joueur en cours a mis l'adversaire en echec
                input(f"Joueur {color_text} : Vous avez mis Joueur {rival_text} en échec!\n"            #on l'annonce au joueur en cours
                        "Appuyez sur la touche 'Entrée' pour passer")                                   #le joueur en cours doit appuyer sur 'Entrée' pour passe l'ecran
            if not castled:                                                                             #si aucun roque n'a eu lieu sur ce coup
                history.append((start,end,old_end,pawn))                                                #on ajoute a l'historique un tuple qui comprend la case de départ, d'arrivé, l'ancienne pièce de la case de destination et le pion
            pawn=None                                                                                   #on reinitialise la variable pawn 
            is_valid_start=False                                                                        #on remet le booléén case de depart a invalide (pour pouvoir executer le coup suivant)
            is_valid_end=False                                                                          #on remet le booléén case de destination a invalide (idem)
            clear_console()                                                                             #on nettoie l'invité de commande entre chaque coup joué
            print(board_to_string(board))                                                               #on réimprime le plateau de jeu modifié
            if is_checkmate(board, rival) :                                                             #si l'adversaire du joueur actuel est en echec et mat
                clear_console()                                                                         #on nettoie l'invite de commande
                print(board_to_string(board))                                                           #on affiche le plateau modifié
                print(f"Joueur {color_text} a gagné - ECHEC ET MAT! Bravo Joueur {color_text}")         #on annonce au joueur actuel qu'il a gagné
                end_game=True                                                                           #on met la variable de fin de partie sur True pour arreter le jeu
                break                                                                                   #on sort de la boucle                                                           
            elif is_attacked_king(board, rival):                                                        #sinon, si l'adversaire est en échec
                print(f"Joueur {rival_text}: Joueur {color_text} vous a mis en échec!")                 #on l'annonce au rival
            if is_stalemate(board, rival):                                                              #si l'adversaire du joueur actuel est en pat
                clear_console()                                                                         #on nettoie l'invite de commande
                print(board_to_string(board))                                                           #on affiche le plateau modifié
                print(f"PARTIE NULLE : Joueur {rival_text} est en pat! Bien joué")                      #on annonce la partie nulle
                end_game=True                                                                           #on met la variable de fin de partie sur True pour arreter le jeu
                break                                                                                   #on sort de la boucle

if __name__ == "__main__":                                         
    board=initial_position()                                    
    game(board)  
