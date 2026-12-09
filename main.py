import os


def _bfs_deque(rows, R, C, sr, sc, er, ec):
    # Bidirectional BFS over a flat grid padded with walls. Exact per-cell
    # distances on both sides. Only the E side checks for meetings: any
    # cell in both visited sets is found when the E side first reaches it,
    # and the minimum over that level's meetings is the exact answer
    # (strict alternation, first meeting level). The S side skips the check
    # to keep its hot loop short.
    W = C + 2
    grid = b"".join([b"#" * W] + [b"#" + row + b"#" for row in rows]
                    + [b"#" * W])
    n = len(grid)
    s = (sr + 1) * W + sc + 1
    e = (er + 1) * W + ec + 1
    da = [-1] * n
    db = [-1] * n
    da[s] = 0
    db[e] = 0
    qa = [s]
    qb = [e]
    ha = 0
    hb = 0
    dda = 0
    ddb = 0
    while True:
        # Expand S side one level (no meeting check here).
        dda += 1
        end = len(qa)
        while ha < end:
            u = qa[ha]
            ha += 1
            v = u - 1
            if grid[v] != 35 and da[v] < 0:
                da[v] = dda
                qa.append(v)
            v = u + 1
            if grid[v] != 35 and da[v] < 0:
                da[v] = dda
                qa.append(v)
            v = u - W
            if grid[v] != 35 and da[v] < 0:
                da[v] = dda
                qa.append(v)
            v = u + W
            if grid[v] != 35 and da[v] < 0:
                da[v] = dda
                qa.append(v)
        if len(qa) == ha:
            return -1
        # Expand E side one level, checking meetings against da.
        ddb += 1
        end = len(qb)
        best = -1
        while hb < end:
            u = qb[hb]
            hb += 1
            v = u - 1
            if grid[v] != 35 and db[v] < 0:
                db[v] = ddb
                k = da[v]
                if k >= 0:
                    t = ddb + k
                    if best < 0 or t < best:
                        best = t
                qb.append(v)
            v = u + 1
            if grid[v] != 35 and db[v] < 0:
                db[v] = ddb
                k = da[v]
                if k >= 0:
                    t = ddb + k
                    if best < 0 or t < best:
                        best = t
                qb.append(v)
            v = u - W
            if grid[v] != 35 and db[v] < 0:
                db[v] = ddb
                k = da[v]
                if k >= 0:
                    t = ddb + k
                    if best < 0 or t < best:
                        best = t
                qb.append(v)
            v = u + W
            if grid[v] != 35 and db[v] < 0:
                db[v] = ddb
                k = da[v]
                if k >= 0:
                    t = ddb + k
                    if best < 0 or t < best:
                        best = t
                qb.append(v)
        if best >= 0:
            return best
        if len(qb) == hb:
            return -1


def _solve(rows, R, C):
    sr = sc = er = ec = -1
    for r, row in enumerate(rows):
        j = row.find(b"S")
        if j >= 0:
            sr, sc = r, j
        j = row.find(b"E")
        if j >= 0:
            er, ec = r, j
    return _bfs_deque(rows, R, C, sr, sc, er, ec)


def main():
    names = [f for f in os.listdir("/input") if f.endswith(".in")]
    name = names[0] if names else os.listdir("/input")[0]
    with open("/input/" + name, "rb") as fh:
        data = fh.read()
    toks = data.split()
    t = int(toks[0])
    pos = 1
    out = []
    for _ in range(t):
        R = int(toks[pos])
        C = int(toks[pos + 1])
        pos += 2
        out.append(str(_solve(toks[pos:pos + R], R, C)))
        pos += R
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name[:-3] + ".out", "wb") as fh:
        fh.write(("\n".join(out) + "\n").encode())


main()
