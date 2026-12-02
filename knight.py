class Knight:

    def __init__(self, size=8, start=(0, 0), max_calls=5000000):
        self.size = size
        self.assignment = [start]

        self.moves = [(2, 1), (1, 2), (-1, 2), (-2, 1), (-2, -1), (-1, -2), (1, -2), (2, -1)]

        self.nb_calls = 0       # how many times backtracking() was called
        self.nb_additions = 0   # how many times we added a move
        self.nb_backtracks = 0  # how many times we removed a move (went back)

        # safety limite
        self.max_calls = max_calls

    def possibleMoves(self):
        current = self.assignment[-1]
        current_row = current[0]
        current_col = current[1]

        result = []
        for move in self.moves:
            new_row = current_row + move[0]
            new_col = current_col + move[1]

            # board boundaries: 0 <= row < size and 0 <= col < size
            if new_row >= 0 and new_row < self.size:
                if new_col >= 0 and new_col < self.size:
                    result.append((new_row, new_col))
        return result

    def consistent(self, move):
        # checks if  square visited ou pas
        if move in self.assignment:
            return False
        return True

    def addMove(self, move):
        self.assignment.append(move)
        self.nb_additions = self.nb_additions + 1

    def removeMove(self):
        self.assignment.pop()
        self.nb_backtracks = self.nb_backtracks + 1

    def limitReached(self):
        # True when we reach limit
        if self.nb_calls >= self.max_calls:
            return True
        return False

    def isComplete(self):
        # complete when all squares are visited.
        if len(self.assignment) == self.size * self.size:
            return True
        return False
