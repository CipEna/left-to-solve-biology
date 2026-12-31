"""Exact signed layout certificate on 1,792 matched leaves."""
import json
from collections import Counter
from itertools import product
from math import comb

import numpy as np


if not __debug__:
    raise RuntimeError("Use a normal interpreter with assertions enabled.")


# Fourteen-row data of brownjasonlee-2 (#1354), reused in gearashi-1 (#1362).
ROW_TREE = "012..34.56...789..ab.cd...."
COLUMNS = """
3a.0c.67...1b.48..2d.59.... 6b.0c.37...1a.58..2d.49....
4d.0a.67...1c.38..2b.59.... 5d.0b.37...1c.68..2a.49....
4a.0c.57...1b.39..2d.68.... 5b.0c.47...1a.69..2d.38....
3d.0a.57...1c.49..2b.68.... 6d.0b.47...1c.59..2a.38....
4a.0c.68...1b.37..2d.59.... 5b.0d.38...1a.49..2c.67....
4d.0a.58...1c.67..2b.39.... 5c.0b.48...1d.69..2a.37....
3a.0d.68...1b.47..2c.59.... 6b.0c.38...1a.57..2d.49....
3d.0a.69...1c.47..2b.58.... 6c.0b.39...1d.57..2a.48....
4b.0c.59...1a.38..2d.67.... 5a.0d.49...1b.68..2c.37....
4c.0a.69...1d.38..2b.57.... 5d.0b.39...1c.68..2a.47....
3b.1c.57...0a.68..2d.49.... 5a.1c.47...0b.69..2d.38....
4c.1b.67...0d.38..2a.59.... 5d.1a.37...0c.49..2b.68....
4a.1d.67...0b.38..2c.59.... 6b.1d.37...0a.58..2c.49....
3c.1a.58...0b.47..2d.69.... 6d.1b.38...0a.57..2c.49....
3a.1d.68...0c.47..2b.59.... 6b.1c.38...0d.57..2a.49....
4d.1a.68...0b.37..2c.59.... 5c.1a.48...0b.67..2d.39....
3b.1d.58...0c.47..2a.69.... 6b.1c.48...0d.57..2a.39....
4c.1a.69...0b.37..2d.58.... 5c.1a.49...0b.67..2d.38....
3b.1d.69...0c.47..2a.58.... 6b.1d.49...0c.57..2a.38....
3c.1b.59...0a.48..2d.67.... 5d.1b.49...0a.68..2c.37....
4a.1d.59...0c.38..2b.67.... 5a.1c.39...0d.68..2b.47....
3c.2a.67...0d.48..1b.59.... 5d.2b.47...0c.68..1a.39....
3a.2d.57...0b.49..1c.68.... 5b.2c.37...0a.69..1d.48....
4c.2b.67...0d.39..1a.58.... 6d.2a.47...09.5c..18.3b....
3a.28.5c...09.4b..17.6d.... 5b.28.4d...09.6a..17.3c....
4d.28.6a...09.3c..17.5b.... 5d.28.3b...09.6c..17.4a....
3a.28.6c...09.4b..17.5d.... 6b.28.4c...09.5a..17.3d....
4d.28.5a...09.3c..17.6b.... 5c.28.4b...09.6d..17.3a....
3b.29.5c...08.4a..17.6d.... 6b.29.4d...08.5a..17.3c....
3c.29.6a...08.4d..17.5b.... 5c.29.3a...08.6d..17.4b....
4a.29.6c...08.3b..17.5d.... 6b.29.3d...08.5a..17.4c....
3d.29.6a...08.4c..17.5b.... 5d.29.4b...08.6c..17.3a....
""".split()

# New choice. Negating the whole mask column does not affect its score.
REMOVE = {3, 6, 9, 12, 50, 53, 56, 63, 74, 81, 84, 95, 97, 100, 111, 122}

# The second replacement uses a different Walsh rectangle.
ROWS = [0, 1, 2, 3, 4, 5, 8, 9, 16, 17, 30, 31, 32, 34, 36, 39]
DROP = {0, 2, 4, 6, 32, 34, 36, 38}

# Control, 56-column comparison and order-64 seed from #1362 and #1215.
OLD = {42, 108, 41, 50, 63, 67, 65, 37, 24, 15, 92, 113, 122, 127, 102, 20}
HALF = [
    3, 6, 12, 9, 17, 34, 20, 40, 19, 38, 28, 41, 22, 44, 25, 35,
    51, 54, 60, 57, 65, 66, 68, 72, 67, 70, 76, 73, 87, 110, 93, 107,
    91, 103, 94, 109, 113, 114, 116, 120, 21, 42, 26, 37, 31, 47, 90,
    101, 95, 111, 117, 122, 0, 15, 63, 112,
]
SEED = [0, 1, 2, 4, 8, 16, 32, 7, 3, 29, 50, 59, 46, 11, 19, 52]


def panel_checks():
    # Column scores, including the character sums used in the proof.
    scores = [abs(8 - 2 * x.bit_count()) for x in range(256)]
    moments = (280, 40, -8, 8, -40)
    for a in range(256):
        if a.bit_count() % 2 == 0:
            v = sum(scores[x] * (-1)**((a & x).bit_count()) for x in range(128))
            assert v == moments[a.bit_count() // 2]
    for x in range(256):
        assert sum(scores[x ^ j] for j in range(128)) == 280
        assert 2*scores[x] + sum(scores[x ^ (1 << i)] for i in range(8)) == (
            8*scores[x] + 16*(scores[x] == 0))
    for ms, width, best in [(HALF, 56, 126), (set(range(128))-OLD, 112, 250),
                            (set(range(128))-REMOVE, 112, 248)]:
        assert len(ms) == width
        hist = Counter(sum(scores[x ^ m] for m in ms) for x in range(128))
        assert max(hist) == best
        print(json.dumps(dict(width=width, histogram=dict(sorted(hist.items())))))


def decode(shape, grafts):
    parts = []
    for token in shape:
        if token != ".":
            parts.append(grafts[int(token, 16)])
        else:
            right = parts.pop()
            parts.append((parts.pop(), right))
    root, = parts
    return root


def make_pair(omit, use_rectangle):
    def pack(indices, labels):
        return [sum(((i & j).bit_count() & 1) << k
                    for k, j in enumerate(labels)) for i in indices]

    masks = {
        1: [0]*896,
        2: [0, 2]*224,
        4: list(range(0, 16, 2))*28,
        8: sorted(set(range(128))-omit),
        16: (pack(sorted(set(range(64))-DROP), ROWS) if use_rectangle
             else pack(range(8, 64), SEED)),
        32: pack(sorted(set(range(32))-{0, 1, 2, 4}), range(32)),
        64: pack(SEED[:14], range(64)),
    }
    for size, stream in masks.items():
        assert size * len(stream) == 896 and all(0 <= m < 2**size for m in stream)
        stream.reverse()

    def row(seq):
        n = len(seq)
        if n == 1:
            return seq[0]
        m = masks[n//2].pop()
        lo = [2*k + ((m >> k) & 1) for k in range(n//2)]
        return row([seq[i] for i in lo]), row([seq[i ^ 1] for i in lo])

    rows = [row(range(128*i, 128*i+128)) for i in range(14)]
    assert not any(masks.values()) and len(COLUMNS) == 64

    def columns(j, width):
        if width == 1:
            return decode(COLUMNS[j % 64], range(j, 1792, 128))
        half = width//2
        return columns(j, half), columns(j+half, half)

    return decode(ROW_TREE, rows), columns(0, 128)


def intervals(tree):
    # A fork is a triple of cuts delimiting its two child blocks.
    order, cuts = [], []

    def walk(t):
        if isinstance(t, int):
            order.append(t)
        else:
            a = len(order)
            walk(t[0])
            b = len(order)
            walk(t[1])
            cuts.append((a, b, len(order)))

    walk(tree)
    assert sorted(order) == list(range(1792)) and len(cuts) == len(order)-1
    return order, cuts


def objective(left, right):
    # Plot each matching edge by its two ranks. Rectangle counts are
    # constant-time queries on the two-dimensional prefix sum.
    l, lcuts = intervals(left)
    r, rcuts = intervals(right)
    n = len(l)
    table = np.zeros((n+1, n+1), dtype=np.int64)
    table[1 + np.argsort(l), 1 + np.argsort(r)] = 1
    for axis in (0, 1):
        table.cumsum(axis=axis, out=table)
    a, b, c = np.array(rcuts).T
    A = np.empty((n-1, n-1), dtype=np.int64)
    count = 0
    for i, (u, v, w) in enumerate(lcuts):
        upper = table[v] - table[u]
        lower = table[w] - table[v]
        agree = (upper[b] - upper[a]) * (lower[c] - lower[b])
        oppose = (upper[c] - upper[b]) * (lower[b] - lower[a])
        count += int(agree.sum() + oppose.sum())
        A[i] = agree - oppose
    assert count == comb(n, 2)
    return A


def blocks(A):
    # Find bipartite connected components. Exclude only isolated signs.
    mask = A != 0
    seen = np.zeros(len(A), dtype=bool)
    for i in np.flatnonzero(mask.any(axis=1)):
        if seen[i]:
            continue
        rows = np.array([i])
        while True:
            cols = np.flatnonzero(mask[rows].any(axis=0))
            enlarged = np.flatnonzero(mask[:, cols].any(axis=1))
            if len(enlarged) == len(rows):
                break
            rows = enlarged
        assert not seen[rows].any()
        seen[rows] = True
        yield rows, cols


def fixed_rows(A):
    if len(A) <= 16:
        return [0]
    # For the largest block discover sign symmetries from the actual
    # matrix. A permutation of its columns preserves the score.
    assert A.shape == (28, 32) and np.all(abs(A) == 1)
    columns = Counter(map(tuple, A.T))
    actions = []
    for v in A.T:
        signs = v*A[:, 0]
        assert Counter(map(tuple, A.T * signs)) == columns
        actions.extend((signs, -signs))
    pinned = []
    for i in range(len(A)):
        guess = pinned + [i]
        if len({tuple(x[guess]) for x in actions}) == 2**len(guess):
            pinned = guess
    assert len(pinned) == 6
    return pinned


def signs(n):
    return np.array(list(product((-1, 1), repeat=n)), dtype=np.int64)


def optimize(A):
    if len(A) > A.shape[1]:
        value, right, left = optimize(A.T)
        return value, left, right
    fixed = fixed_rows(A)
    free = [i for i in range(len(A)) if i not in fixed]
    l, r = free[::2], free[1::2]
    X, Y = signs(len(l)), signs(len(r))
    # Split the free signs into two tables and combine every pair of
    # rows in batches. This enumerates the whole remaining cube.
    V = X @ A[l] + A[fixed].sum(axis=0)
    W = Y @ A[r]
    best = -1
    witness = np.ones(len(A), dtype=np.int64)
    for i in range(0, len(V), 32):
        table = np.abs(V[i:i+32, None, :] + W[None, :, :]).sum(axis=2)
        j, k = np.unravel_index(table.argmax(), table.shape)
        if table[j, k] > best:
            best = int(table[j, k])
            witness[l], witness[r] = X[i+j], Y[k]
    other = np.where(witness @ A < 0, -1, 1)
    assert int(witness @ A @ other) == best
    return best, witness, other


def layout(tree, signs):
    values = iter(signs)

    def visit(t):
        if isinstance(t, int):
            return [t]
        a, b = visit(t[0]), visit(t[1])
        return a+b if next(values) == 1 else b+a
    order = visit(tree)
    assert next(values, None) is None and sorted(order) == list(range(1792))
    return order


def newick(t):
    return str(t) if isinstance(t, int) else f"({newick(t[0])},{newick(t[1])})"


def certify(name, omit, use_rectangle, expected, *, emit=False):
    left, right = make_pair(omit, use_rectangle)
    A = objective(left, right)
    n = len(A)+1
    x, y = np.ones((2, n-1), dtype=np.int64)
    parts = []
    for rows, cols in blocks(A):
        value, x[rows], y[cols] = optimize(A[np.ix_(rows, cols)])
        parts.append((len(rows), len(cols), value))
    score = sum(v for _, _, v in parts)
    assert score == int(x @ A @ y)
    L, R = layout(left, x), layout(right, y)
    rank = {e: i for i, e in enumerate(R)}
    inv = sum(rank[a] > rank[b] for j, b in enumerate(L) for a in L[:j])
    assert 2*inv == comb(n, 2)-score and inv == expected
    info = dict(control=not emit, name=name, components=sorted(parts), score=score, crt=inv)
    if emit:
        info.update(L=newick(left)+";", R=newick(right)+";",
                    matching=list(range(n)), attaining=[L, R])
    print(json.dumps(info, separators=(",", ":")))
    return inv


if __name__ == "__main__":
    panel_checks()
    certify("PR 1362", OLD, False, 800079)
    certify("change 8-row panel", REMOVE, False, 800080)
    result = certify("change both panels", REMOVE, True, 800082, emit=True)
    print(json.dumps({"interval": [str(result), str(result)]}))
