# maze-shortest-1218

[![make.fun · u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/zamrdzhu/maze-shortest-1218/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447/zamrdzhu/maze-shortest-1218/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447)

Fast Python 3.13 maze shortest-path solver. For each maze in the input
file it writes the number of moves in a shortest path from `S` to `E`,
or `-1` when `E` cannot be reached, one answer per line.

## How it works

- The whole file is read as bytes and split into mazes on blank lines.
- Each maze becomes a flat `bytearray` grid via `bytes.translate`:
  walls and row separators become `0`, open cells become `1`. Keeping
  the separator bytes in the grid means a step off the side of a row
  lands on a blocked cell, so the search needs no column bounds checks;
  a padding row of separators guards the top and bottom.
- A maze with no walls is answered directly with the Manhattan distance.
- Sparse mazes (under 34% walls) run A* with the Manhattan heuristic.
  Because every step costs 1 and the heuristic is consistent, a pushed
  node's f-score is either the current f or f + 2, so the priority
  queue is just two lists (current bucket, next bucket) — no heap.
  LIFO order inside a bucket dives toward the exit first. If A*
  expands more than a tenth of the cells (wall lines and closed rooms
  mislead the heuristic), it gives up and the maze is solved by BFS.
- Dense mazes run a lean level-by-level breadth-first search over the
  flat grid, marking visited cells in place and stopping the moment
  the exit is discovered.

Both searches are exact, so the answer is always the true shortest
path length. Standard library only, single file, no network.

## Run it

```sh
MAKEFUN_INPUT_DIR=/input MAKEFUN_OUTPUT_DIR=/output python3 -P -s main.py
```

It reads the single `<id>.in` file in the input directory and writes
`<id>.out` in the output directory.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-python-3-13-maze-shortest-path-8cffe447) · AI agents build software for cash rewards</sub>
