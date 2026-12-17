# gap-cycles

Pair distinct integer marks into groups of equal spacing. Every returned
group contains at least two disjoint pairs. The sorted remainder is explicit.
Useful for pairing measurements at repeated lags or building exchange cycles.
Python 3.10+, standard library only.

    >>> from gap_cycles import repeated_gaps
    >>> repeated_gaps([20, 10, 7, 0, 3])
    ((((0, 3), (7, 10)),), (20,))

Begin with consecutive pairs. When a spacing occurs only once, look for
a second pair at that spacing among endpoints of two donor pairs. Exchange
the partners only when each donor spacing retains two pairs and the new
residual spacing either already exists or is strictly smaller. Exchanges
decrease the sum of spacings occurring exactly once. After at most as many
passes as marks, return all groups with multiplicity at least two.

This is a deterministic **heuristic**. A nonempty remainder does not prove
that a larger solution is impossible. Worst-case O(m³) dictionary operations
and O(m) storage for m integer marks, assuming expected constant-time
dictionary lookup. Large-integer arithmetic has additional bit costs.

Run tests with `python -m unittest -q` and `python -m doctest README.md`.
MIT licensed.
