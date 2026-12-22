# Task 2 — Chess Bot

## Candidate Details

- Name: Shreya Kshirsagar
- IITG Roll Number: 260103101

## Overview

The chess bot implements a deterministic evaluation
function combined with time-controlled game-tree search.

The required get_move(fen: str) -> str function accepts
a FEN position and returns a legal move in UCI notation
for playable positions.

## Evaluation Function

The evaluation function combines material balance and
positional heuristics.

| Piece | Value (centipawns) |
|---|---:|
| Pawn | 100 |
| Knight | 320 |
| Bishop | 330 |
| Rook | 500 |
| Queen | 900 |

Positional considerations include:

- Pawn advancement
- Centralization of knights and bishops
- Central pawn placement
- King safety while queens remain

Positive evaluations favour White and negative evaluations
favour Black. Checkmate is evaluated separately.

## Search Algorithm

The bot implements Minimax with alpha-beta pruning.

White maximizes the evaluation score while Black minimizes
it. Capture-first move ordering improves the opportunity
for pruning irrelevant search branches.

Iterative deepening progressively increases search depth
from one to eight plies, subject to the time budget.

The best move from the most recently completed search
depth is retained.

## Time Management

A search budget of 0.70 seconds is used to provide a
safety margin within the one-second tournament limit.

A legal fallback move is maintained throughout the search.

## Training Data and Dependencies

The bot uses manually designed evaluation heuristics.

No training dataset, pretrained model, external chess
engine, opening book or position-based lookup table is used.

The python-chess library provides board representation,
legal move generation and game-state detection.

## Limitations

The evaluation function uses simplified positional
heuristics. Search depth depends on position complexity
and available computation time.

The bot may overlook tactical combinations beyond its
search horizon.

## References and Assistance

- python-chess documentation:
  https://python-chess.readthedocs.io/
- Minimax and alpha-beta pruning concepts from the
  recruitment learning resources.
- OpenAI ChatGPT was used for guided implementation,
  conceptual explanations, code suggestions and debugging.