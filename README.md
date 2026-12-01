# Knight's Tour as a Constraint Satisfaction Problem

This project explores the Knight's Tour problem as a constraint satisfaction
problem (CSP), as well as a backtracking search problem. The assignment asks
for a solver that visits every square of an 8×8 chessboard exactly once,
starting at `(0, 0)`.

> **Project status:** The graphical interface and plain backtracking solver
> are implemented. The CSP heuristics are still awaiting implementation.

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

Searches report whether a tour was found, along with nodes, backtracks,
forward-checking prunes, and runtime. The Simple variant may take a long time
to finish because it explores the search tree without a limit.

## Requirements

- Python 3
- `pygame-ce` for the graphical interface

The Pygame interface lets users choose a solver variant with the mouse. It
compares session searches in a table and provides Replay, New search, and
Clear table buttons.

Install the declared dependency with:

```bash
python -m pip install -r requirements.txt
```

## Launch the interface

```bash
python main.py
```

The Simple variant runs with plain backtracking. The heuristic variants show
an error until the member responsible for `heuristics.py` completes them.

## Project structure

| File or directory | Purpose |
|---|---|
| [`main.py`](main.py) | Entry point for the graphical application. |
| [`config.py`](config.py) | Board settings, move directions, and solver variants. |
| [`knight.py`](knight.py) | CSP state: current assignment, visited squares, legal moves, and constraints. |
| [`backtracking.py`](backtracking.py) | Recursive search and a solver interface for the application. |
| [`heuristics.py`](heuristics.py) | Move ordering and forward-checking heuristics. |
| [`gui.py`](gui.py) | Pygame menu, asynchronous search, solution animation, and session results. |
| [`ART/`](ART/) | Board and knight images for the visualization. |
