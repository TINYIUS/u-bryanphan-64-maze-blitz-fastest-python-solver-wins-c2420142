import os

# Translation table: '#' (35) and 'S' (83) -> 1 (blocked / already visited),
# every other byte -> 0 (open / unvisited). Marking 'S' here means the start
# is visited from the outset with no separate statement per maze.
_VIS = bytes(35) + b"\x01" + bytes(47) + b"\x01" + bytes(172)

_IN = "/input"
_OUT = "/output"


def solve(grid, s, e, w):
    # Flat BFS, layer by layer, over the padded grid.
    # vis marks walls as 1 from the start, so each neighbour needs one
    # bytearray lookup and no wall test. Distance is the layer number.
    vis = bytearray(grid.translate(_VIS))
    cur = [s]
    d = 0
    while cur:
        d += 1
        nxt = []
        ap = nxt.append
        for u in cur:
            v = u - 1
            if not vis[v]:
                if v == e:
                    return d
                vis[v] = 1
                ap(v)
            v = u + 1
            if not vis[v]:
                if v == e:
                    return d
                vis[v] = 1
                ap(v)
            v = u - w
            if not vis[v]:
                if v == e:
                    return d
                vis[v] = 1
                ap(v)
            v = u + w
            if not vis[v]:
                if v == e:
                    return d
                vis[v] = 1
                ap(v)
        cur = nxt
    return -1


def main():
    name = os.listdir(_IN)[0]
    with open(_IN + "/" + name, "rb") as f:
        data = f.read()
    # One whitespace split for the whole file: tokens are T, then per maze
    # R, C and its R rows. The padded grid is a single join: '#' + rows
    # joined by '##' (right pad of one row + left pad of the next) + '#',
    # between top and bottom wall rows. Measured ~22% faster than splitting
    # into lines and padding each row separately.
    tok = data.split()
    t = int(tok[0])
    i = 1
    out = []
    ap = out.append
    for _ in range(t):
        r = int(tok[i])
        c = int(tok[i + 1])
        i += 2
        w = c + 2
        wall = b"#" * w
        grid = wall + b"#" + b"##".join(tok[i:i + r]) + b"#" + wall
        i += r
        s = grid.index(83)  # 'S'
        e = grid.index(69)  # 'E'
        ap(str(solve(grid, s, e, w)))
    os.makedirs(_OUT, exist_ok=True)
    out_id = name[:-3] if name.endswith(".in") else name
    with open(_OUT + "/" + out_id + ".out", "wb") as f:
        f.write(("\n".join(out) + "\n").encode())


main()
