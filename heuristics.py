"""
heuristics.py : les heuristiques CSP (ordre des valeurs + forward checking).
Responsable : MEMBRE 2

Ce fichier ne dépend que de config.py. Les fonctions reçoivent l'objet
'knight' (du membre 1) et n'utilisent que :
    knight.size, knight.visited, knight.assignment,
    knight.legal_moves_from(pos), knight.addMove(move), knight.removeMove()
Pour tester sans attendre le membre 1, créer une petite fausse classe
FakeKnight qui a ces attributs et méthodes.
"""

from config import KNIGHT_DELTAS


def degree(knight, pos):
    """
    Nombre de sorties de la case pos = nombre de coups légaux depuis pos
    = len(knight.legal_moves_from(pos)).
    (pos ne compte pas comme voisine d'elle-même, un cavalier ne peut pas
    rester sur place.)
    """
    raise NotImplementedError


def order_moves(knight, moves):
    """
    Range la liste de coups 'moves' (cases candidates) selon knight.order.
    Retourne une NOUVELLE liste (ne modifie pas l'argument).

        "fixed"      : ne rien changer (ordre 1 à 8)
        "warnsdorff" : trier par degree(knight, case) CROISSANT
                       (le coup qui laisse le moins de sorties d'abord)
        "lcv"        : trier par degree(knight, case) DECROISSANT
                       (le coup qui laisse le plus de sorties d'abord)

    Conseil : le tri de Python (sorted / list.sort avec key=) est STABLE : à
    degré égal, l'ordre 1 à 8 d'origine est conservé. C'est ce qui permet de
    retrouver les valeurs de contrôle du README.
    """
    raise NotImplementedError


def forward_check(knight, move):
    """
    Forward checking : True si, après avoir joué 'move', il reste une chance
    de terminer le tour ; False si on détecte une impasse.

    Règle (voir README pour l'explication) :
        Après avoir joué move, pour CHAQUE case q non visitée, compter ses
        voisines libres :
            nb = len(knight.legal_moves_from(q))
                 + 1 si q est à un coup de cavalier de 'move'
                     (move devient la case courante, on peut encore en sortir vers q)
        - si nb == 0 pour une case q -> False (q ne sera jamais atteignable)
        - si nb == 1 pour PLUS D'UNE case -> False
          (une case avec une seule voisine ne peut être que la case FINALE du tour)
        - sinon -> True
        Si le tour est complet après move (aucune case non visitée) -> True.

    TODO (méthode simple) :
        knight.addMove(move)          # on joue le coup "pour voir"
        ... parcourir toutes les cases (x, y) de l'échiquier non visitées ...
        knight.removeMove()           # IMPORTANT : on remet l'état comme avant
        return résultat

    CONTRAT : l'état du knight est identique avant et après l'appel.
    Savoir si q est à un coup de move : (abs(dx), abs(dy)) vaut (1, 2) ou (2, 1).
    """
    raise NotImplementedError
