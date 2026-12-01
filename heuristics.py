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
    return len(knight.legal_moves_from(pos))


def order_moves(knight, moves):
    deg = {}

    for m in moves:
        deg[m]= degree(knight,m)

    if knight.order == 'warnsdorff':
        
        Moves = sorted(moves, key=lambda m: deg[m])
        return Moves

    if knight.order == 'lcv':
        
        Moves = sorted(moves, key=lambda m: deg[m],reverse= True)
        return Moves
    
    
    return moves.copy()
            


def forward_check(knight, move):
    ones = 0
    knight.addMove(move)              

    for x in range(knight.size):
        for y in range(knight.size):
            if (x, y) in knight.visited:
                continue              

            nb = len(knight.legal_moves_from((x, y)))
            dx = x - move[0]
            dy = y - move[1]

            if (abs(dx), abs(dy)) == (1, 2) or (abs(dx), abs(dy)) == (2, 1) :
                nb += 1
            if nb == 1 :
                ones+=1
            else:
                if nb == 0 :
                    knight.removeMove()
                    return False   

    if ones <=1:
        knight.removeMove()   
        return True

    
    knight.removeMove()
    return False
    ...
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
