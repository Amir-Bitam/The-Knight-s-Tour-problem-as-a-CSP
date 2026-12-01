import time

from config import BOARD_SIZE, START
from knight import Knight


def backtracking(knight):
    # Count this call
    knight.nb_calls = knight.nb_calls + 1

    # Goal test
    if knight.isComplete():
        return knight

    all_possible_moves = knight.possibleMoves()

    for move in all_possible_moves:
        # Is this value consistent with the current assignment?
        if knight.consistent(move):
            # Assign it
            knight.addMove(move)

            # Recursive call to assign next variable
            result = backtracking(knight)

            # If the recursion found a solution, pass it up
            if result is not None:
                return result

            # sinon, dead end: undo move
            knight.removeMove()

    # No value worked = failure, go back
    return None


def solve(order="fixed", use_fc=False, size=BOARD_SIZE):
    # Creates knight and runs backtracking
    knight = Knight(
        size=size,
        start=START,
        order=order,
        use_fc=use_fc,
    )
    start_time = time.time()
    result = backtracking(knight)
    elapsed = time.time() - start_time

    solved = result is not None
    path = None
    if solved:
        path = result.assignment[:]

    return {
        "solved": solved,
        "nodes": knight.nb_calls,
        "backtracks": knight.nb_backtracks,
        "pruned": knight.pruned,
        "time": elapsed,
        "path": path,
    }
