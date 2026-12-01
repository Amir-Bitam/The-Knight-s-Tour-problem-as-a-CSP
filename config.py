"""
config.py : constantes partagées par TOUS les fichiers (le "contrat").
A valider ensemble à la réunion de départ, puis personne ne modifie
sans prévenir les autres.
(Repris du projet 2 : même échiquier, mêmes directions.)
"""

# ----------------------------------------------------------------------
# 1) L'échiquier
# ----------------------------------------------------------------------
BOARD_SIZE = 8          # échiquier 8 x 8
START = (0, 0)          # X0 : position de départ (coin haut-gauche)

# Convention de coordonnées : position = (x, y)
#   x = colonne (0 à 7, de gauche à droite)
#   y = ligne   (0 à 7, de HAUT en BAS)
# Dans l'interface, on affiche x + 1 et y + 1 (cases numérotées de 1 à 8).

# ----------------------------------------------------------------------
# 2) Les 8 mouvements du cavalier : direction -> (dx, dy)
# ----------------------------------------------------------------------
MOVES = {
    1: (1, -2),    # up-right
    2: (2, -1),    # right-up
    3: (2, 1),     # right-down
    4: (1, 2),     # down-right
    5: (-1, 2),    # down-left
    6: (-2, 1),    # left-down
    7: (-2, -1),   # left-up
    8: (-1, -2),   # up-left
}

# Les 8 déplacements (dx, dy) dans l'ORDRE 1 à 8.
# Cet ordre compte : le backtracking "simple" essaie les coups dans cet ordre,
# et les heuristiques départagent les égalités avec cet ordre.
KNIGHT_DELTAS = list(MOVES.values())

# ----------------------------------------------------------------------
# 3) Les variantes comparées : nom -> (ordre des coups, forward checking ?)
#    ordre : "fixed" | "warnsdorff" | "lcv"
# ----------------------------------------------------------------------
VARIANTS = {
    "Simple": ("fixed", False),                 # backtracking du PDF, sans heuristique
    "H1 Warnsdorff": ("warnsdorff", False),     # moins de sorties d'abord (MRV sur la variable suivante)
    "H2 LCV": ("lcv", False),                   # plus de sorties d'abord (valeur la moins contraignante)
    "H3 Forward checking": ("fixed", True),     # détection des impasses
    "H4 Warnsdorff + FC": ("warnsdorff", True), # les deux ensemble
}

# ----------------------------------------------------------------------
# 4) Limites de sécurité (le backtracking simple peut ne jamais finir !)
# ----------------------------------------------------------------------
MAX_NODES = 2000000     # abandon après ce nombre d'appels à backtracking()
TIME_LIMIT = 20         # abandon après ce nombre de secondes
