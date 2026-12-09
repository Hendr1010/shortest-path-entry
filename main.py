import os
from heapq import heappop, heappush

INF = 1 << 62


def main():
    names = os.listdir("/input")
    fname = None
    for n in names:
        if n.endswith(".in"):
            fname = n
            break
    if fname is None:
        fname = names[0]
    cid = fname[:-3] if fname.endswith(".in") else fname
    with open("/input/" + fname, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    N = nums[0]
    M = nums[1]
    Q = nums[2]

    shift = (N - 1).bit_length()
    mask = (1 << shift) - 1
    adj = [[] for _ in range(N)]
    max_w = 0
    idx = 3
    for _ in range(M):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        if w > max_w:
            max_w = w
        adj[u].append((w << shift) | v)
    qs = nums[idx:]

    res = [-1] * Q
    by_src = {}
    for qi in range(Q):
        s = qs[qi * 2]
        t = qs[qi * 2 + 1]
        if s == t:
            res[qi] = 0
        else:
            lst = by_src.get(s)
            if lst is None:
                by_src[s] = [(qi, t)]
            else:
                lst.append((qi, t))

    if M > 0 and by_src:
        if max_w == 0:
            # Every edge costs 0: reachability only, answers are 0 / -1.
            seen = [0] * N
            stamp = 0
            for s, qlist in by_src.items():
                stamp += 1
                stack = [s]
                seen[s] = stamp
                while stack:
                    u = stack.pop()
                    for e in adj[u]:
                        v = e & mask
                        if seen[v] != stamp:
                            seen[v] = stamp
                            stack.append(v)
                for qi, t in qlist:
                    if seen[t] == stamp:
                        res[qi] = 0
        else:
            dist = [INF] * N
            mark = [0] * N
            cur_mark = 0
            touched = []
            if max_w <= 64:
                # Dial's algorithm: with integer weights bounded by C, every
                # unsettled label lies within C of the settled distance, so
                # C+1 circular buckets replace the heap entirely.
                nb = max_w + 1
                buckets = [[] for _ in range(nb)]
                for s, qlist in by_src.items():
                    cur_mark += 1
                    remaining = 0
                    for _, t in qlist:
                        if mark[t] != cur_mark:
                            mark[t] = cur_mark
                            remaining += 1
                    dist[s] = 0
                    touched.append(s)
                    buckets[0].append(s)
                    pending = 1
                    cur = 0
                    while remaining and pending:
                        b = buckets[cur % nb]
                        while b:
                            u = b.pop()
                            pending -= 1
                            if dist[u] != cur:
                                continue
                            if mark[u] == cur_mark:
                                remaining -= 1
                                mark[u] = 0
                                if remaining == 0:
                                    break
                            for e in adj[u]:
                                v = e & mask
                                nd = cur + (e >> shift)
                                dv = dist[v]
                                if nd < dv:
                                    if dv == INF:
                                        touched.append(v)
                                    dist[v] = nd
                                    buckets[nd % nb].append(v)
                                    pending += 1
                        if remaining == 0 or pending == 0:
                            break
                        cur += 1
                        while not buckets[cur % nb]:
                            cur += 1
                    for b in buckets:
                        del b[:]
                    for qi, t in qlist:
                        dv = dist[t]
                        if dv != INF:
                            res[qi] = dv
                    for u in touched:
                        dist[u] = INF
                    touched.clear()
            else:
                for s, qlist in by_src.items():
                    cur_mark += 1
                    remaining = 0
                    for _, t in qlist:
                        if mark[t] != cur_mark:
                            mark[t] = cur_mark
                            remaining += 1
                    dist[s] = 0
                    touched.append(s)
                    heap = [s]
                    while heap:
                        x = heappop(heap)
                        d = x >> shift
                        u = x & mask
                        if d != dist[u]:
                            continue
                        if mark[u] == cur_mark:
                            remaining -= 1
                            mark[u] = 0
                            if remaining == 0:
                                break
                        for e in adj[u]:
                            v = e & mask
                            nd = d + (e >> shift)
                            dv = dist[v]
                            if nd < dv:
                                if dv == INF:
                                    touched.append(v)
                                dist[v] = nd
                                heappush(heap, (nd << shift) | v)
                    for qi, t in qlist:
                        dv = dist[t]
                        if dv != INF:
                            res[qi] = dv
                    for u in touched:
                        dist[u] = INF
                    touched.clear()

    os.makedirs("/output", exist_ok=True)
    with open("/output/" + cid + ".out", "wb") as f:
        f.write(("\n".join(map(str, res)) + "\n").encode())


if __name__ == "__main__":
    main()
