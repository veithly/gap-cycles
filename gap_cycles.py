"""Pair integer marks so that each used difference occurs at least twice.

Construction only, not a guarantee that all marks can be used.
"""


def repeated_gaps(values):
    """Return (cycles, unused), sorted immutable tuples.

    Each cycle is a tuple of at least two disjoint increasing pairs with
    a common difference. Every mark occurs exactly once, including unused.
    Distinct integers only. Deterministic under reordering of inputs.
    """
    xs = list(values)
    if any(type(x) is not int for x in xs):
        raise TypeError("marks must be plain integers")
    if len(set(xs)) != len(xs):
        raise ValueError("marks must be distinct")
    xs.sort()
    mate, counts = {}, {}

    def link(a, b):
        mate[a] = b
        mate[b] = a
        counts[b-a] = counts.get(b-a, 0) + 1

    for a, b in zip(xs[::2], xs[1::2]):
        link(a, b)
    # Avoid an exponential dependence on the bit length: cap at len(xs)
    # passes. A successful switch strictly decreases the sum of the
    # singleton differences without increasing their number.
    for _ in range(len(xs)):
        changed = False
        for d in sorted((d for d, c in counts.items() if c == 1), reverse=True):
            if counts[d] != 1:
                continue
            best_cost, best = d, None
            for a in xs:
                b = a + d
                if a not in mate or b not in mate or mate[a] == b:
                    continue
                u, v = mate[a], mate[b]
                e, f = abs(a-u), abs(b-v)
                # Losing one (or two) edges must leave two donors.
                if min(counts[e], counts[f]) < 3 + (e == f):
                    continue
                u, v = sorted((u, v))
                cost = 0 if counts.get(v-u) else v-u
                if cost < best_cost:
                    best_cost, best = cost, (a, b, u, v, e, f)
                    if not cost:
                        break
            if best is not None:
                a, b, u, v, e, f = best
                counts[e] -= 1
                counts[f] -= 1
                link(a, b)
                link(u, v)
                changed = True
        if not changed:
            break
    groups, unused = {}, []
    for x in xs:
        if x not in mate or counts[abs(mate[x]-x)] == 1:
            unused.append(x)
        elif x < mate[x]:
            groups.setdefault(mate[x]-x, []).append((x, mate[x]))
    return tuple(tuple(groups[d]) for d in sorted(groups)), tuple(unused)
