import os

# Translate table: walls and row separators become 0 (blocked), every
# other cell becomes 1 (open). Keeping the newline bytes in the grid
# means a step left/right off a row lands on a separator, never on the
# neighbouring row, so no column bounds checks are needed.
TABLE = bytes(0 if i in (35, 10) else 1 for i in range(256))
INF = 1 << 30


def bfs(g, W, s, e):
    """Level-by-level breadth-first search over the flat byte grid."""
    g[s] = 0
    frontier = [s]
    d = 0
    while frontier:
        d += 1
        nxt = []
        ap = nxt.append
        for c in frontier:
            n = c - 1
            if g[n]:
                if n == e:
                    return d
                g[n] = 0
                ap(n)
            n = c + 1
            if g[n]:
                if n == e:
                    return d
                g[n] = 0
                ap(n)
            n = c - W
            if g[n]:
                if n == e:
                    return d
                g[n] = 0
                ap(n)
            n = c + W
            if g[n]:
                if n == e:
                    return d
                g[n] = 0
                ap(n)
        frontier = nxt
    return -1


def astar(g, W, s, e, sr, sc, er, ec, cap):
    """A* with Manhattan heuristic, Dial bucket queue.

    Edge cost is 1 and the heuristic is consistent, so a pushed node's
    f is either the current f (a step toward E) or f + 2 (a step away):
    two lists, current bucket and next bucket, are the whole priority
    queue. Within a bucket, LIFO order dives toward E first.
    Returns None if expansions exceed cap (caller falls back to BFS).
    """
    gs = [INF] * len(g)
    gs[s] = 0
    cur = [s]
    nxt = []
    f = abs(sr - er) + abs(sc - ec)
    expanded = 0
    while cur:
        while cur:
            n = cur.pop()
            r, c = divmod(n, W)
            gc = f - (abs(r - er) + abs(c - ec))
            if gs[n] != gc:
                continue
            if n == e:
                return gc
            expanded += 1
            if expanded > cap:
                return None
            g[n] = 0
            ng = gc + 1
            m = n - 1
            if g[m] and ng < gs[m]:
                gs[m] = ng
                (nxt if c <= ec else cur).append(m)
            m = n + 1
            if g[m] and ng < gs[m]:
                gs[m] = ng
                (cur if c < ec else nxt).append(m)
            m = n - W
            if g[m] and ng < gs[m]:
                gs[m] = ng
                (nxt if r <= er else cur).append(m)
            m = n + W
            if g[m] and ng < gs[m]:
                gs[m] = ng
                (cur if r < er else nxt).append(m)
        cur, nxt = nxt, []
        f += 2
    return -1


def solve(raw):
    nl = raw.find(b"\n")
    W = nl + 1 if nl >= 0 else len(raw) + 1  # stride, newline included
    s = raw.find(b"S")
    e = raw.find(b"E")
    sr, sc = divmod(s, W)
    er, ec = divmod(e, W)
    manhattan = abs(sr - er) + abs(sc - ec)
    walls = raw.count(b"#")
    if walls == 0:
        return manhattan
    rows = (len(raw) + 1) // W
    cells = rows * (W - 1)
    pad = b"\n" * W
    tail = pad if raw[-1:] == b"\n" else b"\n" + pad
    g = bytearray(pad + raw + tail).translate(TABLE)
    s += W
    e += W
    # Sparse grids: A* usually expands a small fraction of the cells
    # BFS would visit. Dense mazes mislead the heuristic, so they go
    # straight to BFS; a capped A* attempt that runs long (wall lines,
    # closed rooms) also falls back to BFS.
    if cells >= 3000 and manhattan >= 40 and walls * 100 < cells * 34:
        ans = astar(g, W, s, e, sr + 1, sc, er + 1, ec, cells // 10 + 1000)
        if ans is not None:
            return ans
        g = bytearray(pad + raw + tail).translate(TABLE)
    return bfs(g, W, s, e)


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        data = fh.read()
    answers = [str(solve(maze)) for maze in data.split(b"\n\n")]
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as fh:
        fh.write("\n".join(answers) + "\n")


main()
