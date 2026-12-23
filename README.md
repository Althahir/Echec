# Moteur de jeu d'échecs en Python

TP2 B3-T1 " Algorithmique avancée en Python ".

Jeu d'échecs pour **deux joueurs humains**, dans le terminal.

Le programme est écrit **sans POO** (uniquement des fonctions) et **sans bibliothèque d'échecs externe** : toutes les règles sont codées à la main.

---

## Prérequis

- **Python 3.10 minimum**, car le programme utilise `match / case` dans `get_possible_moves`. Il a été développé et testé avec Python 3.13.
- Aucune installation supplémentaire : seuls les modules standards `os`, `copy` et `unittest` sont utilisés.

## Lancer le jeu

Depuis le dossier `src` :

```
cd src
python main.py
```

## Comment jouer

Le plateau s'affiche avec les rangées 1 à 8 à gauche et les colonnes a à h en bas. Les blancs sont en bas et commencent.

À chaque tour, le joueur saisit **deux cases**, l'une après l'autre :

1. la case de la pièce à jouer (ex : `e2`) ;
2. la case de destination (ex : `e4`).

Les majuscules sont acceptées (`E2` = `e2`).

### Mots-clés

| Saisie | Quand | Effet |
|---|---|---|
| `annuler` | à la question " Quelle pièce voulez-vous jouer ? ", dès que 2 coups ont été joués | annule les **2 derniers coups** (le sien et celui de l'adversaire) |
| `changer` | à la question " Où voulez-vous la mettre ? " | revient au choix de la pièce |
| `D`, `C`, `F`, `T` | quand un pion atteint la dernière rangée | promotion en Dame, Cavalier, Fou ou Tour |
| `o` / `n` | en fin de partie | rejouer une partie ou quitter |
| `pr` |(petit roque) Option qui n'est possible que lorsque le petit roque est possible | execute le petit roque |
| `gr` |(grand roque) Option qui n'est possible que lorsque le grand roque est possible | execute le grand roque |

L'énoncé demande d'" annuler le dernier coup ".

Un joueur qui veut revenir sur **son** dernier coup doit forcément annuler aussi la réponse de l'adversaire qui l'a suivi. Sinon, ce serait à l'adversaire de taper `annuler` pour défaire le coup de l'autre. Annuler deux coups ramène donc le joueur à la position où il avait joué, et c'est de nouveau à lui de jouer.


### Messages d'erreur

Le programme ne plante pas sur une mauvaise saisie : il explique l'erreur et redemande. Par exemple : case de plus ou de moins de 2 caractères, case hors du plateau (`z9`), case vide, pièce de l'adversaire, pièce qui ne peut aller nulle part, destination occupée par une de ses pièces, destination inaccessible ou qui laisserait son roi en échec.

### Annonces

- **Échec** : annoncé au joueur qui vient de jouer (avec une pause, il appuie sur Entrée), puis au joueur attaqué après l'effacement de l'écran. Le message est affiché deux fois exprès : si les joueurs se passent l'ordinateur, chacun voit le message qui le concerne.
- **Échec et mat** et **pat** : la partie s'arrête automatiquement, puis le programme propose de rejouer.

---

## Règles implémentées

- Plateau 8 × 8, position initiale, affichage avec symboles Unicode.
- Prises : une pièce ne peut pas prendre une pièce de sa couleur, et les pièces qui glissent (tour, fou, dame) s'arrêtent sur la première pièce rencontrée.
- Interdiction de jouer une pièce de l'adversaire.
- Roque : ne peut être executé que lorsque le roi et la tour concernés n'ont jamais bougés, cases vides entre eux, roi pas en echec et cases traversées pas attaquées
- Prise en passant : ne peut être executée que lorsque le dernier coup joué par l'adversaire est un pion qui fait un pas de 2 et que le pion du joueur en cours est a coté du pion de l'adversaire
- **Interdiction de laisser son roi en échec**, y compris en déplaçant une pièce qui le protège.
- Détection de l'échec, de l'**échec et mat** et du **pat** (partie nulle).
- **Promotion** du pion (au choix : Dame, Tour, Fou, Cavalier).
- **Historique** des coups, **annulation**, possibilité de **changer de pièce** avant de jouer.
- **Recommencer** une partie et fin de partie automatique.

---

## Architecture

```
Echec/
├── README.md
└── src/
    ├── main.py       point d'entrée : lance les parties et propose de rejouer
    ├── game.py       déroulement d'une partie : saisies, alternance, annonces
    ├── board.py      plateau : création, position initiale, affichage, coordonnées
    ├── piece.py      couleur d'une pièce, pièces ennemies
    ├── move.py       déplacements de chaque pièce, jouer et annuler un coup
    ├── rules.py      règles : échec, coups légaux, mat, pat, promotion, roque et prise en passant
    └── tests/
        ├── test_board.py
        ├── test_piece.py
        ├── test_move.py
        ├── test_rules.py
        └── test_game.py
```

Les fichiers sont séparés par rôle. `board`, `piece`, `move` et `rules` ne font **aucun affichage** et ne demandent rien au clavier : ils travaillent seulement sur les données, ce qui permet de les tester. Seuls `game.py` et `main.py` dialoguent avec les joueurs.

### Choix de modélisation

- **Plateau** : une liste de 8 listes de 8 cases, `board[row][col]`.
  - `row` 0 = rangée 8 (en haut, côté noirs), `row` 7 = rangée 1 (en bas, côté blancs).
  - `col` 0 = colonne a, `col` 7 = colonne h.
  - Exemple : `e2` → `(6, 4)`.
- **Pièces** : une lettre française. **R** roi, **D** dame, **T** tour, **F** fou, **C** cavalier, **P** pion.
  - **Majuscule = blanc**, **minuscule = noir**, `"."` = case vide.
- **Affichage** : les symboles Unicode servent **uniquement à l'affichage** (dictionnaire `SYMBOLS`). Les données restent des lettres, plus simples à comparer et à tester.
- **Déplacements** : chaque pièce est décrite par une liste de **directions** `(ligne, colonne)`. Deux fonctions générales font tout le travail :
  - `slide_move` pour les pièces qui glissent jusqu'à un obstacle (tour, fou, dame) ;
  - `step_move` pour les pièces qui font un seul pas (roi, cavalier).
  - La dame utilise les directions de la tour + celles du fou.
- **Coups légaux** : pour savoir si un coup laisse son roi en échec, on **joue le coup, on regarde si le roi est attaqué, puis on annule le coup**. Le plateau est ainsi remis dans son état d'origine.
- **Historique** : une liste de tuples `(départ, arrivée, ancien contenu de l'arrivée, pion avant promotion)`. Ce tuple contient tout ce qu'il faut pour annuler un coup, y compris une prise ou une promotion.

---

## Fonctions

### board.py

| Fonction | Rôle |
|---|---|
| `create_empty_board(n_cells)` | crée un plateau vide (cases `"."`) |
| `initial_position()` | renvoie un plateau avec la position de départ |
| `board_to_string(board)` | renvoie le texte du plateau à afficher (symboles, rangées, colonnes) |
| `square_to_indices(square)` | `"e2"` → `(6, 4)` |
| `indices_to_square(row, col)` | `(6, 4)` → `"e2"` |
| `is_on_board(row, col)` | `True` si les indices sont dans le plateau |

### piece.py

| Fonction | Rôle |
|---|---|
| `get_color(piece)` | renvoie `WHITE`, `BLACK` ou `None` (case vide) |
| `is_enemy(piece_a, piece_b)` | `True` si les deux pièces sont de couleurs opposées |

### move.py

| Fonction | Rôle |
|---|---|
| `slide_move(board, square, direction)` | cases atteignables en glissant dans chaque direction jusqu'à un obstacle |
| `step_move(board, square, direction)` | cases atteignables en un seul pas dans chaque direction |
| `move_rook` / `move_bishop` / `move_queen` | cases accessibles à la tour / au fou / à la dame |
| `move_king` / `move_knight` | cases accessibles au roi / au cavalier |
| `move_pawn(board, square)` | cases accessibles au pion (avance, double pas, prise en diagonale) |
| `get_possible_moves(board, square)` | appelle la bonne fonction selon la pièce de la case |
| `make_move(board, start, end)` | joue le coup et renvoie l'ancien contenu de la case d'arrivée |
| `cancel_move(board, start, end, cancel)` | annule un coup joué avec `make_move` |
| `takeback(board, move)` | annule un coup de l'historique, promotion, roque et prise en passant compris |

CASTLING : dictionnaire qui contient les informations nécessaires a connaitre pour executer un petit ou grand roque.

### rules.py

| Fonction | Rôle |
|---|---|
| `find_king(board, color)` | case du roi de cette couleur (`None` s'il n'y en a pas) |
| `is_attacked_king(board, color)` | `True` si le roi de cette couleur est en échec |
| `is_attacked_square(board, square, color)` | `True` si le roi de cette couleur serait en échec sur cette case (plateau inchangé) |
| `get_legal_moves(board, square)` | coups possibles qui ne laissent pas son roi en échec |
| `is_valid_move(board, start, end, color_player)` | `True` si le coup est permis à ce joueur |
| `has_legal_moves(board, color)` | `True` s'il reste au moins un coup légal à ce joueur |
| `is_checkmate(board, color)` | en échec **et** aucun coup légal |
| `is_stalemate(board, color)` | **pas** en échec **et** aucun coup légal |
| `is_valid_promotion(promotion)` | `True` si la lettre est D, F, C ou T |
| `is_promotion(board, area)` | `True` si un pion est arrivé sur la dernière rangée |
| `pawn_promotion(board, area, promotion)` | remplace le pion par la pièce choisie et renvoie le pion d'origine |
| `has_moved(history, square)`| `True` si une pièce est partie de cette case ou arrivée dessus |
| `can_castle(board, history, color, side)`|`True` si le roque demandé est permis |
| `make_castle(board, color, side)`| déplace le roi et la tour sur les cases correspondantes au roque demandé |
| `get_en_passant(board, history, square)` | renvoie la case ou doit se trouver le pion qui prend en passant ou False si la prise en passant n'est pas possible |
| `make_en_passant(board, pawn_start, pawn_end, history)` | déplace le pion qui prend en passant sur la case derriere le pion qui est pris et renvoie le pion pris |

### game.py et main.py

| Fonction | Rôle |
|---|---|
| `clear_console()` | efface le terminal (`cls` sous Windows, `clear` sinon) |
| `valid_write(case)` | vérifie le format d'une case saisie et affiche l'erreur s'il y en a une |
| `game(board)` | déroule une partie complète jusqu'au mat ou au pat |
| `main.py` | boucle qui relance une partie tant que les joueurs répondent `o` |

---

## Tests

Depuis le dossier `src` :

```
cd src
python -m unittest discover -s tests
```

**143 tests**, tous au vert :

| Fichier | Tests | Ce qui est testé |
|---|---|---|
| `test_board.py` | 7 | plateau vide, position initiale, affichage, conversions de coordonnées, bords du plateau |
| `test_piece.py` | 2 | couleur d'une pièce, pièces ennemies |
| `test_move.py` | 49 | déplacements des 6 pièces (plateau vide, obstacle ami, obstacle ennemi, bords), aiguillage `get_possible_moves`, jouer et annuler un coup, jouer une prise en passant et l'annuler |
| `test_rules.py` | 74 | recherche du roi, échec, case attaquée, coups légaux, coup valide, mat, pat, promotion, verification historique, roque, prise en passant |
| `test_game.py` | 11 | validation des saisies (`valid_write`) |

Les tests utilisent de petites positions préparées à la main sur un plateau vide, pour vérifier une seule règle à la fois.

---

## Limites connues

- **Affichage** : dans certains terminaux Windows, le pion noir ♟ s'affiche en emoji coloré au lieu d'un symbole simple. Les autres pièces s'affichent normalement.
- L'annulation n'est proposée qu'à partir de 2 coups joués (voir plus haut pourquoi elle annule 2 coups).
