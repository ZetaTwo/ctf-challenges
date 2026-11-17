---
title: Mine The Gap
event: Google CTF 2023 Quals
year: 2023
category: misc
difficulty: unknown
tags: [minesweeper, logic-puzzle, circuit-encoding]
authors: [Calle Svensson]
source_repo: https://github.com/google/google-ctf
source_path: 2023/quals/misc-mine-the-gap
---

# Mine The Gap

Take a break from the other challenges and play a relaxing game of
Minesweeper. I have even solved most of the board for you and marked many
of the mines. I am completely sure they are correct so you just need to
find the remaining ones.

Instructions: the game client requires pygame. Navigate the board with
the arrow keys. Click an unexplored cell to toggle a flag marking a cell
as containing a mine. Already-placed flags can not be removed. Every cell
with a number should have that many flags adjacent to it. Press "m" to
validate the board. The flag will appear in the console.

## Context

The Minesweeper board isn't a normal random board — it's a huge, generated
board encoding a logic circuit (see `src/schematic.v` /
`src/generate_circuit3.py`), where repeatable Minesweeper "wire" patterns
carry a signal of two possible states. Solving the puzzle means
recognizing the wire/gate patterns, decoding the encoded circuit, and
figuring out what input makes it evaluate correctly (the remaining unmarked
mines) to reveal the flag. The author's own writeup walks through spotting
the wire structure and reverse-engineering the circuit.

## Files

- `src/` — challenge source: circuit generator, Minesweeper client
  (`minesweeper.py`), and circuit data files. The `Dockerfile` generates the
  board `gameboard.txt` handed out with `minesweeper.py` (CI builds it; not
  committed; rebuilds byte-identical to the original).
- `solution/` — author's writeup (`README.md`) and solve scripts.
