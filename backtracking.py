"""
backtracking.py : l'algorithme de backtracking du PDF + une fonction solve()
utilisée par l'interface et par les expériences.
Responsable : MEMBRE 1
"""

import time

from config import BOARD_SIZE, MAX_NODES, TIME_LIMIT
from knight import Knight


def backtracking(knight):
    """
    Pseudo-code du PDF, avec compteurs et limite de sécurité :

        knight.nodes += 1
        si knight.limit_reached() :
            knight.aborted = True ; retourner None
        si le tour est complet (knight.isComplete()) : retourner knight

        pour chaque move dans knight.possibleMoves() :
            si knight.consistent(move) :
                knight.addMove(move)
                result = backtracking(knight)
                si result n'est pas None : retourner result
                knight.removeMove()
                knight.backtracks += 1
                si knight.aborted : retourner None     # on remonte directement
        retourner None

    CONTRAT de comptage (pour que les tableaux soient comparables) :
        nodes      = nombre d'appels à backtracking() (le premier appel compte)
        backtracks = nombre de removeMove() faits après un échec
        pruned     = coups refusés par le forward checking (compté dans knight.consistent,
                     PAS dans backtracks : un coup refusé n'est jamais joué)
    """
    raise NotImplementedError


def solve(order="fixed", use_fc=False, size=BOARD_SIZE,
          max_nodes=MAX_NODES, time_limit=TIME_LIMIT):
    """
    Lance UN backtracking complet et retourne un dictionnaire (CONTRAT) :

        {
          "solved":     True si un tour complet a été trouvé,
          "aborted":    True si une limite (nœuds ou temps) a été atteinte,
          "nodes":      knight.nodes,
          "backtracks": knight.backtracks,
          "pruned":     knight.pruned,      (coups refusés par le forward checking)
          "time":       durée en secondes (float),
          "path":       copie de la liste des positions du tour (64 positions),
                        ou None si pas de solution
        }

    TODO :
        knight = Knight(size, order, use_fc, max_nodes, time_limit)
        knight.start_time = time.time()          # juste avant l'appel
        result = backtracking(knight)
        durée = time.time() - knight.start_time
        remplir et retourner le dictionnaire (path = result.assignment[:] si result)

    Remarque : la récursion descend à 64 niveaux (100 pour un 10x10), c'est OK
    avec la limite Python par défaut (1000).
    """
    raise NotImplementedError
