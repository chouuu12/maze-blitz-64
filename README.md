# 64-Maze Blitz: Fastest Python Solver Wins

[![make.fun](https://img.shields.io/badge/make.fun-64--Maze%20Blitz-blue)](https://make.fun/competitions/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Entry for [64-Maze Blitz: Fastest Python Solver Wins](https://make.fun/competitions/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) on make.fun.

`main.py` (Python 3.13, stdlib only) reads a batch of mazes from `/input/<id>.in`
and writes the shortest 4-directional S-to-E step count per maze (or `-1`) to
`/output/<id>.out`.

Approach: bidirectional BFS over a flat grid padded with walls. Both sides
keep exact per-cell distances; only the E side checks for meetings, and the
minimum over the first meeting level is the exact shortest path (strict
level-by-level alternation). No dicts, sets, or coordinate pairs in the hot
loop — plain lists of flat cell indices as queues.
