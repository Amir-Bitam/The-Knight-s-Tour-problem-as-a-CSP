import time

import heuristics
from backtracking import backtracking
from config import BOARD_SIZE, KNIGHT_DELTAS, START
from knight import Knight


class KnightAdapter(Knight):

    def __init__(self, size=BOARD_SIZE, order="fixed", use_fc=False):
        super().__init__(size=size, start=START)
        self.moves = KNIGHT_DELTAS[:]
        self.visited = set(self.assignment)
        self.order = order
        self.use_fc = use_fc
        self.pruned = 0
        self._temporary_move = False
        self._fc_checked_move = None

    def legal_moves_from(self, pos):
        moves = []
        for delta in KNIGHT_DELTAS:
            x = pos[0] + delta[0]
            y = pos[1] + delta[1]
            if 0 <= x < self.size and 0 <= y < self.size:
                if (x, y) not in self.visited:
                    moves.append((x, y))
        return moves

    def possibleMoves(self):
        moves = super().possibleMoves()
        legal_moves = []
        for move in moves:
            if super().consistent(move):
                legal_moves.append(move)
        if self.order == "warnsdorff" and self.use_fc:
            return heuristics.h4(self, legal_moves)
        if self.order == "warnsdorff" or self.order == "lcv":
            return heuristics.order_moves(self, legal_moves)
        return legal_moves

    def consistent(self, move):
        if not super().consistent(move):
            return False
        if self.use_fc:
            if (self.order == "warnsdorff"
                    and self._fc_checked_move == move):
                self._fc_checked_move = None
                return True
            self._temporary_move = True
            try:
                consistent = heuristics.forward_check(self, move)
            finally:
                self._temporary_move = False
            if not consistent:
                self.pruned += 1
                return False
            if self.order == "warnsdorff":
                self._fc_checked_move = move
        return True

    def addMove(self, move):
        super().addMove(move)
        self.visited.add(move)
        if self._temporary_move:
            self.nb_additions -= 1

    def removeMove(self):
        move = self.assignment[-1]
        super().removeMove()
        self.visited.remove(move)
        if self._temporary_move:
            self.nb_backtracks -= 1

    def limitReached(self):
        return False


def solve(order="fixed", use_fc=False, size=BOARD_SIZE):
    knight = KnightAdapter(size=size, order=order, use_fc=use_fc)
    start_time = time.time()
    result = backtracking(knight)
    elapsed = time.time() - start_time

    path = None
    if result is not None and result.isComplete():
        path = result.assignment[:]

    return {
        "solved": path is not None,
        "nodes": knight.nb_calls,
        "backtracks": knight.nb_backtracks,
        "pruned": knight.pruned,
        "time": elapsed,
        "path": path,
    }
