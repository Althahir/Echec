WHITE="white"
BLACK="black"

def get_color(piece: str)-> str | None:
    """Renvoie la couleur du pion ou piece donnée ou indique None si c'est une case vide"""
    if piece==".":                  #si la case est vide
        return None                 #renvoie None
    if piece.isupper():             #si la case contient une majuscule
        return WHITE                #renvoie 'white'
    else:                           #sinon
        return BLACK                #renvoie 'black'


def is_enemy(piece_a: str,piece_b: str)->bool:
    """
    Prend 2 cases en entrée et renvoie True si ce sont des couleurs differentes 
    et False si elles sont de la meme couleur ou si l'une d'entre elle est vide
    """
    color_a=get_color(piece_a)      #identification de la couleur de piece_a (ou None si case vide)
    color_b=get_color(piece_b)      #identification de la couleur de piece_b (ou None si case vide)
    return color_a != color_b and color_a is not None and color_b is not None   #renvoie True si couleur differente et False si couleur identique ou si un est None



if __name__=="__main__":
    # essais manuels faits au fur et à mesure du développement
    print(get_color("T"))