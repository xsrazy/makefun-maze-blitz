"""Fastest Python solver for 64-Maze Blitz (make.fun).

Reads one batch file from /input/<id>.in, writes answers to
/output/<id>.out. Falls back to stdin/stdout only when /input
does not exist (so the listing's sample check still works).

Algorithm: breadth-first search, layer by layer, over a flat
grid padded with walls. The grid is a bytearray: 0 = wall or
already visited, 1 = open, 2 = the exit cell (sentinel). A cell
is marked visited by clearing it to 0, so each neighbour test is
a single bytearray lookup stored in a local, and the exit test is
a comparison against that same local -- no second lookup and no
coordinate comparison. No coordinate pairs, no dicts, no sets,
no per-cell distance array (the layer counter is the distance).
"""

import os
import sys

# '.' 'S' 'E' -> 1 (open), '#' -> 0 (wall)
_TRANS = bytes.maketrans(b".SE#", b"\x01\x01\x01\x00")


def solve_one(tokens, pos, out):
    """Solve one maze starting at tokens[pos] ('R C'); append answer."""
    r = int(tokens[pos])
    c = int(tokens[pos + 1])
    pos += 2
    w = c + 2  # padded width
    n = (r + 2) * w
    grid = bytearray(n)  # all walls (0); rows filled below
    start = -1
    end = -1
    base = w + 1  # index of row 0, col 0 in padded grid
    for i in range(r):
        row = tokens[pos]
        pos += 1
        grid[base + i * w: base + i * w + c] = row.translate(_TRANS)
        if start < 0:
            j = row.find(b"S")
            if j >= 0:
                start = base + i * w + j
        if end < 0:
            j = row.find(b"E")
            if j >= 0:
                end = base + i * w + j
    g = grid
    g[start] = 0
    g[end] = 2  # sentinel: stepping onto a 2 means E is reached
    frontier = [start]
    dist = 0
    while frontier:
        dist += 1
        nxt = []
        append = nxt.append
        for u in frontier:
            v = u - 1
            gv = g[v]
            if gv:
                if gv == 2:
                    out.append(dist)
                    return pos
                g[v] = 0
                append(v)
            v = u + 1
            gv = g[v]
            if gv:
                if gv == 2:
                    out.append(dist)
                    return pos
                g[v] = 0
                append(v)
            v = u - w
            gv = g[v]
            if gv:
                if gv == 2:
                    out.append(dist)
                    return pos
                g[v] = 0
                append(v)
            v = u + w
            gv = g[v]
            if gv:
                if gv == 2:
                    out.append(dist)
                    return pos
                g[v] = 0
                append(v)
        frontier = nxt
    out.append(-1)
    return pos


def solve(data):
    tokens = data.split()
    t = int(tokens[0])
    out = []
    pos = 1
    for _ in range(t):
        pos = solve_one(tokens, pos, out)
    return ("\n".join(map(str, out)) + "\n").encode()


def main():
    in_dir = "/input"
    if os.path.isdir(in_dir):
        names = os.listdir(in_dir)
        if names:
            name = names[0]
            with open(os.path.join(in_dir, name), "rb") as f:
                data = f.read()
            result = solve(data)
            os.makedirs("/output", exist_ok=True)
            stem = name[:-3] if name.endswith(".in") else name
            with open(os.path.join("/output", stem + ".out"), "wb") as f:
                f.write(result)
            return
    # Fallback: stdin -> stdout (sample check only; grading uses files).
    data = sys.stdin.buffer.read()
    sys.stdout.buffer.write(solve(data))


if __name__ == "__main__":
    main()
