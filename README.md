# Knight's Tour as a Constraint Satisfaction Problem

This project explores the Knight's Tour problem as a constraint satisfaction
problem (CSP), as well as a backtracking search problem. The assignment asks
for a solver that visits every square of an 8×8 chessboard exactly once,
starting at `(0, 0)`.

> **Project status:** This project is still in progress. Several solver,
> heuristic, experiment, GUI, and test functions are currently placeholders
> that raise `NotImplementedError`. The commands below describe the intended
> entry points and may not work until those parts are implemented.

## Problem formulation

The tour is represented by 64 variables, `X0` through `X63`, where `Xk` is
the board position occupied after move `k`.

- **Starting position:** `X0 = (0, 0)`.
- **Domain:** Each later variable can take an unvisited board position that
  can be reached from the previous position by a knight move.
- **Knight-move constraint:** Every consecutive pair of positions must be a
  legal knight move.
- **All-different constraint:** No board position may appear more than once.
- **Board constraint:** Each position must be within the 8×8 board.

A complete solution contains 64 distinct positions and visits every square.

## Planned solving approaches

The project is structured around the recursive backtracking approach
described in the assignment and planned comparisons of CSP search
improvements configured in
[`config.py`](config.py):

| Variant | Intended approach |
|---|---|
| Simple | Try legal moves in the fixed direction order. |
| H1 Warnsdorff | Try first the move that leaves the fewest onward moves. |
| H2 LCV | Try first the move that leaves the most onward moves. |
| H3 Forward checking | Reject moves that leave an obvious dead end among unvisited squares. |
| H4 Warnsdorff + FC | Combine Warnsdorff move ordering with forward checking. |

Search limits (`MAX_NODES` and `TIME_LIMIT`) are included to stop variants
that take too long, particularly on larger boards. The intended experiments
compare whether each variant finds a tour and report nodes, backtracks,
forward-checking prunes, and runtime.

## Requirements

- Python 3
- `pygame-ce` for the planned graphical interface

Install the declared dependency with:

```bash
python -m pip install -r requirements.txt
```

## Intended commands

When the outstanding implementations are complete, the intended entry
points are:

```bash
python main.py          # Launch the Pygame interface
python experiments.py   # Compare solver variants in the terminal
python test_knight.py   # Run Knight and backtracking tests
python test_heuristics.py  # Run heuristic and integration tests
```

At present, these are not expected to run successfully because important
functions in the project are unfinished.

## Project structure

| File or directory | Purpose |
|---|---|
| [`main.py`](main.py) | Entry point for the planned graphical application. |
| [`config.py`](config.py) | Board settings, move directions, solver variants, and limits. |
| [`knight.py`](knight.py) | CSP state: current assignment, visited squares, legal moves, and constraints. |
| [`backtracking.py`](backtracking.py) | Recursive search and a solver interface for the application and experiments. |
| [`heuristics.py`](heuristics.py) | Move ordering and forward-checking heuristics. |
| [`experiments.py`](experiments.py) | Planned comparison tables for variants and board sizes. |
| [`gui.py`](gui.py) | Planned Pygame menu, solution animation, and results display. |
| [`test_knight.py`](test_knight.py) | Tests for legal moves, state updates, and backtracking. |
| [`test_heuristics.py`](test_heuristics.py) | Tests for heuristics and solver integration. |
| [`ART/`](ART/) | Board and knight images for the planned visualization. |
