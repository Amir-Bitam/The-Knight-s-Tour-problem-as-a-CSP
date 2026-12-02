from knight import Knight


def backtracking(knight):
    # Count this call
    knight.nb_calls = knight.nb_calls + 1

    # Safety limite
    if knight.limitReached():
        return None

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




























def solve(size=8, start=(0, 0), max_calls=50000000):
    # Creates  knight and runs backtracking
    knight = Knight(size, start, max_calls)
    result = backtracking(knight)

    if result is None:
        if knight.limitReached():
            print("Stopped: safety limit reached, no solution found yet.")
        else:
            print("No solution exists.")
    else:
        print("Solution found!")

    print("Calls to backtracking:", knight.nb_calls)
    print("Moves added:", knight.nb_additions)
    print("Backtracks:", knight.nb_backtracks)
    return result
