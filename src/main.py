from game import game
from board import initial_position


if __name__ == "__main__":
    """Point d'entrée du jeu d'échecs : lance les parties et propose de rejouer."""
    play="o"                                                        #on créé une variable 'play' initialisée sur "o" qui permet de lancer la partie
    while play=="o":                                                #tant que 'play' est égale a 'o'
        board=initial_position()                                    #on initie le plateau de départ dans la variable 'board'
        game(board)                                                 #on lance la partie avec le plateau initialisé
        play=None                                                   #en fin de partie, on vide la variable 'play' pour demander si une nouvelle partie est à lancer
        while play!="o" and play!="n":                              #tant que la variable 'play' est differente de 'o' ou 'n'
            play=input("\nVoulez-vous refaire une partie ?\n"       #on demande aux joueurs s'ils veulent rejouer et on enregistre la reponse dans 'play'
                       " - O = Oui\n - N = Non\n")                  #les joueurs doivent repondre 'o' pour oui ou 'n' pour non
            play = play.lower()                                     #on met la valeur de la variable 'play' en minuscule (au cas ou les joueurs aient saisi en majuscule)
        if play=="n":                                               #si les joueurs ont repondu non
            print("\nMerci d'avoir joué. Au revoir\n")              #on remercie et arrete le jeu. Si les joueurs ont repondu 'oui' le jeu se relance