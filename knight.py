"""
knight.py : l'objet "knight" du pseudo-code du PDF (état du backtracking).
Responsable : MEMBRE 1

Attention : ce n'est PAS la classe Knight du projet 2 (plus de chromosome).
Ici, le cavalier garde la liste des positions déjà choisies : X0, X1, X2 ...
"""

import time

from config import BOARD_SIZE, START, KNIGHT_DELTAS, MAX_NODES, TIME_LIMIT
import heuristics   # écrit par le membre 2 : heuristics.order_moves / heuristics.forward_check


class Knight:

    def __init__(self, size=BOARD_SIZE, order="fixed", use_fc=False,
                 max_nodes=MAX_NODES, time_limit=TIME_LIMIT):
        """
        Attributs obligatoires (CONTRAT) :
            self.size        : taille de l'échiquier (8 par défaut)
            self.order       : "fixed" | "warnsdorff" | "lcv"  (ordre des coups)
            self.use_fc      : True si on utilise le forward checking
            self.assignment  : liste des positions choisies, au départ [START]
            self.visited     : ensemble (set) des positions de assignment
                               (pour tester "déjà visité" rapidement)
            self.nodes       : compteur d'appels à backtracking(), au départ 0
            self.backtracks  : compteur de retours en arrière, au départ 0
            self.pruned      : compteur de coups REFUSES par le forward checking, au départ 0
            self.max_nodes, self.time_limit : limites de sécurité
            self.start_time  : time.time() au départ (sera remis à jour par solve)
            self.aborted     : False ; passe à True si une limite est atteinte
        """
        raise NotImplementedError

    def legal_moves_from(self, pos):
        """
        Liste (NON triée) des cases atteignables par un coup de cavalier depuis pos :
            - dans l'échiquier (0 <= x < size et 0 <= y < size)
            - pas encore visitées (absentes de self.visited)
        Parcourir KNIGHT_DELTAS dans l'ordre : le résultat est donc dans l'ordre 1 à 8.

        CONTRAT : ne modifie rien. Utilisée par possibleMoves() et par heuristics.py.
        """
        raise NotImplementedError

    def possibleMoves(self):
        """
        Les coups candidats pour la prochaine variable : les cases légales depuis
        la DERNIERE position de assignment, rangées selon l'heuristique choisie.

        TODO :
            moves = self.legal_moves_from(self.assignment[-1])
            return heuristics.order_moves(self, moves)
        (order_moves ne change rien si self.order == "fixed".)
        """
        raise NotImplementedError

    def consistent(self, move):
        """
        True si on peut jouer 'move' sans violer les contraintes :
            1. coup de cavalier depuis la dernière position, dans l'échiquier,
               et case non visitée  ->  move in self.legal_moves_from(derniere position)
            2. si self.use_fc est True : heuristics.forward_check(self, move) doit
               aussi être True (sinon impasse détectée -> on refuse le coup et on
               fait self.pruned += 1).
        Ne modifie pas l'état du cavalier (à part le compteur pruned).
        """
        raise NotImplementedError

    def addMove(self, move):
        """Ajoute move à self.assignment et à self.visited."""
        raise NotImplementedError

    def removeMove(self):
        """
        Retire la dernière position de self.assignment ET de self.visited
        (jamais la case START : le premier élément reste toujours).
        """
        raise NotImplementedError

    def isComplete(self):
        """True si assignment contient size * size positions (tour complet)."""
        raise NotImplementedError

    def limit_reached(self):
        """
        True si self.nodes > self.max_nodes
        ou si time.time() - self.start_time > self.time_limit.
        (Conseil : ne tester le temps que tous les 1000 nœuds, c'est plus rapide.)
        """
        raise NotImplementedError
