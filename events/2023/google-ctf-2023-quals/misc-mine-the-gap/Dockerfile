# Builds the player handout's game board: generate_patterns.py expands the
# cell patterns, then generate_circuit3.py lays the yosys netlist
# (src/schematic.json) out as a minesweeper board (gameboard.txt, plus the
# author's gameboard-debug.txt). Rebuilds byte-identical to the original.
FROM python:3.12-slim
WORKDIR /build
COPY src/generate_patterns.py src/generate_circuit3.py src/schematic.json ./
COPY src/patterns-src/ patterns-src/
RUN python3 generate_patterns.py && python3 generate_circuit3.py >/dev/null
