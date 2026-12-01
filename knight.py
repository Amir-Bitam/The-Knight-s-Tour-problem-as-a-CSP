import heuristics
from config import BOARD_SIZE, KNIGHT_DELTAS, START


class Knight:

    def __init__(self, size=BOARD_SIZE, start=START, order="fixed",
                 use_fc=False):
        self.size = size
        self.start = start
        self.assignment = [start]
        self.visited = {start}
        self.moves = KNIGHT_DELTAS[:]

        self.nb_calls = 0       # how many times backtracking() was called
        self.nb_additions = 0   # how many times we added a move
        self.nb_backtracks = 0  # how many times we removed a move (went back)

        self.order = order
        self.use_fc = use_fc
        self.pruned = 0
        self._temporary_move = False

    @property
    def nodes(self):
        return self.nb_calls

    @nodes.setter
    def nodes(self, value):
        self.nb_calls = value

    @property
    def backtracks(self):
        return self.nb_backtracks

    @backtracks.setter
    def backtracks(self, value):
        self.nb_backtracks = value

    def legal_moves_from(self, pos):
        current_x = pos[0]
        current_y = pos[1]

        result = []
        for move in self.moves:
            new_x = current_x + move[0]
            new_y = current_y + move[1]

            # board boundaries: 0 <= x < size and 0 <= y < size
            if new_x >= 0 and new_x < self.size:
                if new_y >= 0 and new_y < self.size:
                    new_position = (new_x, new_y)
                    if new_position not in self.visited:
                        result.append(new_position)
        return result

    def possibleMoves(self):
        current = self.assignment[-1]
        result = self.legal_moves_from(current)
        if self.order != "fixed":
            try:
                result = heuristics.order_moves(self, result)
            except NotImplementedError as exception:
                message = (
                    "The {} move-ordering heuristic is not implemented yet."
                    .format(self.order)
                )
                raise NotImplementedError(message) from exception
        return result

    def consistent(self, move):
        # checks if square is legal and not visited
        if move not in self.legal_moves_from(self.assignment[-1]):
            return False
        if self.use_fc:
            self._temporary_move = True
            try:
                try:
                    consistent = heuristics.forward_check(self, move)
                except NotImplementedError as exception:
                    message = "Forward checking is not implemented yet."
                    raise NotImplementedError(message) from exception
            finally:
                self._temporary_move = False
            if not consistent:
                self.pruned = self.pruned + 1
                return False
        return True

    def addMove(self, move):
        self.assignment.append(move)
        self.visited.add(move)
        if not self._temporary_move:
            self.nb_additions = self.nb_additions + 1

    def removeMove(self):
        move = self.assignment.pop()
        self.visited.remove(move)
        if not self._temporary_move:
            self.nb_backtracks = self.nb_backtracks + 1

    def isComplete(self):
        # complete when all squares are visited.
        if len(self.assignment) == self.size * self.size:
            return True
        return False
