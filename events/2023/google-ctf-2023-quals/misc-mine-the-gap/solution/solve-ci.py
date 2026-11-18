#!/usr/bin/env python3
"""CI solver for Mine The Gap (Google CTF 2023 Quals).

The handout gameboard.txt is a giant Minesweeper board that encodes a logic
circuit. Solving it means recovering the circuit, finding the one input
assignment consistent with the fixed clues, and hashing those input bits —
the minesweeper client does the hash when the board validates.

This chains the author's own writeup scripts, which run byte-for-byte on
the handout (gameboard.txt is the same "release" rendering as the scripts'
circuit3-release.txt):

  1. solve.py  — pattern-match the Minesweeper wire/gate tiles into an
     ASCII circuit (`result`).
  2. solve3.py — rewrite gate names to single-char cells (`res3`).
  3. (inline) build the circuit as a 1-bit Z3 problem and solve for the
     single satisfying input assignment.
  4. (inline) map those inputs onto row 23's unknown cells and SHA-256 them,
     exactly as minesweeper.py does on a validated board.
"""
import hashlib
import shutil
import subprocess
import sys

import z3

HANDOUT = "/handout/gameboard.txt"


def run(script):
    subprocess.run([sys.executable, script], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def solve_circuit(res3_lines):
    """Z3 model of the parsed circuit; returns the input bits in order."""
    vs = {}

    def var(i, j):
        if (i, j) not in vs:
            vs[i, j] = z3.BitVec("v_%d_%d" % (i, j), 1)
        return vs[i, j]

    inputs = []
    s = z3.Solver()
    L = res3_lines
    for i in range(len(L)):
        for j in range(len(L[i])):
            c = L[i][j]
            if c in " \n":
                continue
            elif c == "I":
                inputs.append(var(i, j))
            elif c == "|":
                if L[i - 1][j] in "I-+|1":
                    s.add(var(i, j) == var(i - 1, j))
                if L[i + 1][j] in "I-+|1":
                    s.add(var(i, j) == var(i + 1, j))
            elif c == "-":
                if L[i][j - 1] in "I-+|1":
                    s.add(var(i, j) == var(i, j - 1))
                if L[i][j + 1] in "I-+|1":
                    s.add(var(i, j) == var(i, j + 1))
            elif c == "+":
                s.add(var(i, j) == var(i - 1, j))
                s.add(var(i, j) == var(i + 1, j))
                s.add(var(i, j) == var(i, j - 1))
                s.add(var(i, j) == var(i, j + 1))
            elif c == ">":
                s.add(var(i, j) == var(i, j + 1))
                s.add(var(i, j) == var(i - 1, j))
                s.add(var(i, j) == var(i + 1, j))
            elif c == "<":
                s.add(var(i, j) == var(i, j - 1))
                s.add(var(i, j) == var(i - 1, j))
                s.add(var(i, j) == var(i + 1, j))
            elif c == "H":
                s.add(var(i + 1, j) == var(i - 1, j))
                s.add(var(i, j + 1) == var(i, j - 1))
            elif c == "N":
                s.add(var(i + 1, j) != var(i - 1, j))
                s.add(var(i, j + 1) != var(i, j - 1))
            elif c == "A":
                s.add(var(i, j + 1) == (var(i - 1, j) & var(i + 1, j)))
            elif c == "O":
                s.add(var(i, j + 1) == (var(i - 1, j) | var(i, j - 1)))
            elif c == "X":
                s.add(var(i, j + 1) == (var(i - 1, j) ^ var(i, j - 1)))
            elif c == "1":
                s.add(var(i, j) == 1)
            else:
                raise ValueError(f"unexpected circuit cell {c!r}")

    assert s.check() == z3.sat, "circuit unsatisfiable"
    m = s.model()
    return [int(str(m[v])) for v in inputs]


def flag_from_board(board, input_bits):
    """Replicates minesweeper.py's hash: row 23's unknown cells, flipped."""
    circuit = [list(line) for line in board.replace(" ", "0").split("\n") if line]
    width = len(circuit[0])
    bits, k = [], 0
    for x in range(width):
        bit = 0
        if circuit[23][x] == "9":
            bit = 1 - input_bits[k]
            k += 1
        bits.append(bit)
    return "CTF{" + hashlib.sha256(bytes(bits)).hexdigest() + "}"


def main():
    board = open(HANDOUT, encoding="utf-8").read()
    shutil.copy(HANDOUT, "circuit3-release.txt")  # what the author scripts read
    run("solve.py")   # -> result
    run("solve3.py")  # -> res3
    with open("res3", encoding="utf-8") as f:
        res3_lines = f.readlines()
    input_bits = solve_circuit(res3_lines)
    print(flag_from_board(board, input_bits))


if __name__ == "__main__":
    main()
