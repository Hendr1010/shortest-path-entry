# Shortest Path Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Hendr1010/shortest-path-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Hendr1010/shortest-path-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for the make.fun bounty
`u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6`.

`main.py` (Python 3.13, standard library only) answers single-source
shortest-path queries on a large sparse directed graph with non-negative
integer edge weights. It reads the one case from `/input/<id>.in` and
writes one exact integer answer per query to `/output/<id>.out`
(`-1` when the target is unreachable, `0` when source equals target).

How it stays fast:

- **File I/O, not stdin/stdout.** The grader closes stdin and never
  reads stdout; the program finds the single `.in` file in `/input`
  and writes `/output/<id>.out`.
- **One search per distinct source.** Queries are grouped by source;
  each source is searched once and every query from it is answered
  from that search. Repeated pairs cost nothing extra.
- **Early exit.** A search stops the moment every target of its
  source is settled; it never walks past the last answer it owes.
- **Packed edges.** Each edge is a single integer
  `(weight << shift) | node` in a flat per-node list, so relaxing an
  edge is one list read plus a shift and a mask — no tuples.
- **Packed heap.** The heap holds single integers
  `(distance << shift) | node` instead of tuples, so `heapq` compares
  plain ints.
- **Dial's algorithm for small weights.** When every weight is at
  most 64, the search uses C+1 circular buckets instead of a heap:
  with integer weights bounded by C, no unsettled label is ever more
  than C past the settled distance.
- **All-zero fast path.** When every weight is 0, the answer is pure
  reachability (`0` or `-1`) via an iterative stack — no heap at all.
- **No per-source O(N) reset.** Distances live in one reused array;
  only the nodes a search actually touched are reset afterwards, and
  targets are tracked with a stamp array instead of a fresh set.
- **Exact integers throughout.** Distances are Python ints; totals
  past 2^53 (up to ~10^16 here) stay exact, and infinity is 2^62,
  far above any real path.

Run it with Python 3.13:

```sh
python3 main.py
```

Local check against the kit examples (4/4 pass, practice case
~0.15 s wall including interpreter start on this machine):

```sh
node cli/makefun.mjs grade-local --kit <kit dir> --bot <this repo> --driver docker
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=silver-panda-77&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)</sub>
