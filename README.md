# Checkers 4K

The strongest checkers engine in 4 KB of Python, an entry for the make.fun
bounty `tiny-checkers-01-run-20261201`.

`main.py` is the whole engine: bitboard move generation, alpha-beta search
with iterative deepening to a fixed 20,000-node budget, a transposition
table, capture-first move ordering, capture-only quiescence, and an
evaluation of material (man 100, king 200) plus piece-square tables and a
trade bonus. It plays the env protocol over HTTP and is fully deterministic
(no clock, no unseeded randomness).

## License

MIT — see LICENSE.
