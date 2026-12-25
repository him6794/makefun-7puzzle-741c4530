import os, sys
from collections import deque

# 2x4 sliding puzzle: only 7!/2 = 2520 states are reachable. BFS once from the
# solved board (12345670) at startup, then every query is an O(1) lookup.
GOAL = '12345670'
# blank neighbours for each cell index (row-major, 2 rows x 4 cols)
NEIGH = (
    (1, 4),      # cell 0 (row 0, col 0)
    (0, 2, 5),   # cell 1
    (1, 3, 6),   # cell 2
    (2, 7),      # cell 3
    (0, 5),      # cell 4 (row 1, col 0)
    (4, 6, 1),   # cell 5
    (5, 7, 2),   # cell 6
    (6, 3),      # cell 7
)


def _build_table():
    dist = {GOAL: 0}
    q = deque([GOAL])
    while q:
        s = q.popleft()
        d = dist[s] + 1
        b = s.index('0')
        for nb in NEIGH[b]:
            if b < nb:
                t = s[:b] + s[nb] + s[b+1:nb] + s[b] + s[nb+1:]
            else:
                t = s[:nb] + s[b] + s[nb+1:b] + s[nb] + s[b+1:]
            if t not in dist:
                dist[t] = d
                q.append(t)
    return dist


_TABLE = _build_table()


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    name = next((fn for fn in sorted(os.listdir(in_dir)) if fn.endswith(".in")), None)
    if name is None: return
    data = open(os.path.join(in_dir, name), "rb").read().split()
    if not data:
        return
    t = int(data[0])
    out = []
    for token in data[1:1 + t]:
        try:
            s = token.decode()
        except Exception:
            out.append('-1')
            continue
        out.append(str(_TABLE.get(s, -1)))
    os.makedirs(out_dir, exist_ok=True)
    open(os.path.join(out_dir, name[:-3] + ".out"), "w").write('\n'.join(out) + ('\n' if out else ''))


if __name__ == '__main__':
    main()
