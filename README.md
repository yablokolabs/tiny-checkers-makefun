# tiny-checkers

A deterministic English draughts (8x8 checkers, OpenSpiel dialect) engine in one
file of Python, under 4 KB. It plays through the make.fun env HTTP protocol:
fixed-node iterative-deepening alpha-beta with capture quiescence, material and
piece-square evaluation, compulsory captures with multi-jumps, crowning ends the
move. No clock in the search and no unseeded randomness, so replays match.

Built for make.fun's "The strongest checkers engine in 4 KB of Python" bounty.

## Run

```sh
MAKEFUN_ENV_URL=http://store:8080 python3 -P -s main.py
```
