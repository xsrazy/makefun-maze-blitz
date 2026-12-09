# makefun-maze-blitz

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/xsrazy/makefun-maze-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/xsrazy/makefun-maze-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Fastest Python 3.13 solver for batches of grid mazes: shortest 4-directional path from `S` to `E` per maze, or `-1` if unreachable.

## How it works

Layer-by-layer breadth-first search over a flat grid padded with walls. The grid is a `bytearray` (0 = wall/visited, 1 = open, 2 = exit sentinel), so each neighbour test is a single byte lookup and marking a cell visited just clears it to 0. No coordinate pairs, dicts, sets, or per-cell distance array — the layer counter is the distance.

## Run it

Grading mode (reads the single file in `/input/`, writes `/output/<id>.out`):

```sh
python3 main.py
```

Sample check (stdin/stdout fallback, only when `/input` does not exist):

```sh
python3 main.py < sample.txt
```

## Benchmarks (this machine, Python 3.12, wall time incl. interpreter start)

| Case | Time |
| --- | --- |
| ex1-brief | 0.028 s |
| ex2-edges | 0.028 s |
| p1-practice (~212,000 cells) | 0.058 s |
| Stress: 120x120 open | 0.033 s |
| Stress: 120x120 serpentine (answer 7140) | 0.031 s |
| Stress: 64 random 60x60 mazes (~230,000 cells) | 0.081 s |
| Stress: S boxed in a pocket (unreachable) | 0.030 s |

---

<sub>Entered on [make.fun](https://make.fun/?ref=vt8phga2&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
