# Nine tests for convex order between the 39A and 41A layout distributions

*By CipEna with Codex, CC BY-SA 4.0. A mathematical note for the maximum tanglegram crossing problem.*

Choose a tanglegram attaining the largest possible minimum crossing count **within** template 39A or 41A. Now sample a layout by ordering the two children at every internal vertex independently and uniformly. Its signed score is the number of agreeing pairs minus the number of crossing pairs. I compare these random scores even when extra independent randomness is added to the score on 39 leaves.

The 41A maximizers have **eight** different crossing distributions. The 39A maximizers have 32. To compare every pair in convex order, one pair of distributions and nine integer thresholds suffice for **arbitrary independent real noise** with the stated mean and support. Each threshold is necessary. For symmetric noise the nine tests reduce to one. In particular, for a sum of independent fair signs with integer coefficients, writing the coefficients as $a_i$, the complete criterion is
$$
 \boxed{\sum_i|a_i|\le11,\qquad\sum_i a_i^2\le67.}
$$

I also give the exact, different criteria for upper tails and likelihood ratios on the common lattice.

## Families and scope

Use the upper trees
$$
 ((0,1),((2,3),(4,5))),\qquad ((0,1),((2,3),(4,(5,6)))).
$$
Their tips index the rows and columns of a rectangle. Delete cells $(0,5),(2,5),(4,5)$ for 39A, or just $(2,5)$ for 41A. Graft a rooted binary tree on each row's occupied cells and likewise on each column. Match identical cells between the two sides.

I use the two families of [sturdy4days, PR 544](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/544) and the following earlier results.

* The [39A count of PythonProgrammer77, PR 1564](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1564), including the necessity argument in its description, and [my 39A histogram formula and census, desk 23893](https://github.com/CipEna/left-to-solve-biology/blob/68383d35ed0d2c5572f30eee0fe1bc6f2d5952a8/notes/tanglegram-maximum-crossing-number/CipEna-2.md).
* The [41A count of PythonProgrammer77, desk 23880](https://github.com/PythonProgrammer77/left-to-solve-biology/blob/c535cbc977cb91711b68e42eb93cbc59fc58e2ef/notes/tanglegram-maximum-crossing-number/PythonProgrammer77-4.md), including the two disjoint products of admissible graft sets. See also [my independent check, desk 23895](https://lefttosolve.com/api/desk/board?problem=tanglegram-maximum-crossing-number&since=23894).
* The questions about random layouts and likelihood ratios are motivated by [sturdy4days, PR 542, Section 6](https://github.com/sturdy4days/left-to-solve-biology/blob/eafaebd89f78cab7784f2410b9cd838f99794c4f/notes/tanglegram-maximum-crossing-number/sturdy4days-26.md).

The caps and freeness used below are from the two fixed-template counts. I do not use a classification or maximum outside these two templates.

## Layout census

Let $X$ denote a score in 39A and $Y$ one in 41A. They equal $741-2K$ and $820-2K$ respectively for crossing count $K$. Each law is symmetric, as reversing one tree negates the score. Their supports are respectively the odd integers from $-83$ to $83$ and even integers from $-94$ to $94$. The minimum crossing counts are 329 and 363. The multiplicities count ordered layouts, before quotienting by simultaneous reversal. Thus each mass in the two families has denominator $2^{76}$ or $2^{80}$ respectively.

Here are all eight 41A distributions, identified by their endpoint counts. Any **one** of the 95 counts for 363 through 457 crossings distinguishes the eight, as verified by the program.

| Layouts at 363 | Signed variance | Isomorphism classes |
|---:|---:|---:|
| 89,763,840 | 240 | 555,984,000 |
| 134,618,112 | 240 | 185,328,000 |
| 138,559,488 | 240 | 30,888,000 |
| 139,616,256 | 240 | 148,262,400 |
| 177,942,528 | 244 | 85,536,000 |
| 266,861,568 | 244 | 28,512,000 |
| 277,094,400 | 244 | 4,752,000 |
| 278,028,288 | 244 | 17,107,200 |

The special laws $X_*$ and $Y_*$ have respectively **1,294,336** and **134,618,112** minimizing layouts. Each identifies a unique histogram in its own family.

## Criterion for arbitrary noise

Write $A\preceq_{\rm cx}B$ if $\mathbb E f(A)\le\mathbb E f(B)$ for all real convex functions $f$ on the real line for which the expectations exist. Let $W$ be integrable and independent of the sampled layouts. Then
$$
 X+W\preceq_{\rm cx} Y\quad\text{for every pair of the two families}
$$
if and only if all of the following hold.

1. $\mathbb E W=0$.
2. $|W|\le11$ almost surely.
3. For $s=-8,-6,-4,-2,0,2,4,6,8$,
$$
 \mathbb E|X_*+W-s|\ \le\ \mathbb E|Y_*-s|. \tag{1}
$$

The same criterion works if either family is enlarged by all its mixtures, with noise independent of the class choice as well. Necessity follows by choosing pure laws. Sufficiency follows by averaging inequalities for each pair.

For necessity, affine functions give the mean condition. Apply the convex function $(|u|-94)_+$ and use independence and positive mass at both endpoints of $X$. Any positive probability outside the stated noise interval would violate the bound. The nine tests are themselves instances of the required comparison.

For sufficiency it is enough to compare $\mathbb E|X+W-t|$ and $\mathbb E|Y-t|$ at the even integers $t=-92,-90,\ldots,92$. Indeed the two sides agree outside $(-94,94)$, and between consecutive even knots the first is convex in $t$ and the second affine. This gives the inequalities at every real $t$. Together with equal means they imply the comparison for every convex piecewise linear function by expressing its changes of slope with positive multiples of absolute values. Linear interpolation on finer meshes gives the result for any convex function on the common compact range.

For an even $t$ put
$$
 D_{X,Y,t}(w)=\mathbb E|X+w-t|-\mathbb E|Y-t|,
 \qquad D_{*,s}=D_{X_*,Y_*,s}.
$$
Every such function of $w$ is affine between consecutive **odd** integers since $X$ has odd support. Split the mass at each $w$ onto the adjacent knots in $-11,-9,\ldots,11$, using barycentric weights. This preserves all these expectations and the mean. Every centered distribution on those knots is a mixture of the 36 centered two-point laws on $u<0<v$. The total absolute first moment on the negative knots equals that on the positive knots. Split these two totals into matching pieces, each linking one negative to one positive knot. A matched amount $a$ puts masses $a/(-u)$ and $a/v$ on that pair. These pieces recover the distribution.

For $0\le t\le92$ even let $s=\min(t,8)$. The exact finite check below proves
$$
 100\,\mathbb E D_{X,Y,t}(W)\le c_t\,\mathbb E D_{*,s}(W)
 \tag{2}
$$
for all 36 two-point laws, using the following integers.

| $t$ | $0,2,4,6,8$ | 10 | 12 | 14 | 16 | 18 | 20 | 22 | 24 | 26 | 28 | 30 | 32 | 34 | 36 | 38 | $\ge40$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $c_t$ | 100 | 90 | 80 | 70 | 60 | 50 | 40 | 30 | 24 | 18 | 13 | 9 | 6 | 4 | 3 | 2 | 0 |

Specifically, at each $t$ use the **minimum** right-hand distance over the eight laws of $Y$ to maximize the left side of (2). For a pair $u,v$ the expectation of any $D$ has numerator $vD(u)-uD(v)$ over $v-u$. Clearing this denominator and the layout masses uses only integers. Reflection of the noise gives the negative thresholds by symmetry of $X,Y$. Therefore (1) implies all required comparisons.

### Why none of the nine tests can be omitted

Each row below gives a centered noise law as a list of value and mass pairs. Divide all masses by their sum. Only the indicated test in (1) fails. The other eight hold strictly. Reflection supplies the missing signs.

| Failing $s$ | Pairs $(w,\text{mass})$ |
|---:|---|
| 0 | $(-9,13),(-7,10),(7,10),(9,13)$ |
| 2 | $(-9,13),(-7,39),(7,3),(9,41)$ |
| 4 | $(-11,13),(-3,24),(-1,5),(11,20)$ |
| 6 | $(-11,24),(-5,57),(-3,37),(11,60)$ |
| 8 | $(-9,45),(-5,172),(11,115)$ |

## Symmetric noise and sums of signs

For symmetric noise the criterion is just the support condition and
$$
 \mathbb E\max(|X_*|,|W|)\le \mathbb E|Y_*|. \tag{3}
$$
Averaging over signs shows that (3) is the central test. Indeed $(|x+w|+|x-w|)/2=\max(|x|,|w|)$. To see that it implies the other tests, at every odd knot $w$ the program checks
$$
 100\,(D_{*,t}(w)+D_{*,t}(-w))\le 2b_tD_{*,0}(w),
 \quad (b_0,b_2,b_4,b_6,b_8)=(100,99,96,90,84).
$$
Use linear interpolation and symmetry.

Suppose now $W=\sum a_i\epsilon_i$ with integer $a_i$ and independent fair signs, independent also of the layout. Replace coefficients by their absolute values and discard zeros. The support condition is exactly $\sum a_i\le11$. Under that constraint only four evaluations of (3) are needed. The program verifies strict success for $(8,1,1,1)$ and $(7,4)$, and strict failure for $(9)$ and $(8,2)$.

To see the reduction, $\mathbb E|X_*+\sum a_i\epsilon_i|$ is convex in the coefficient vector, even in each coordinate and invariant under permutations. It increases weakly when an absolute coefficient increases. Transferring a unit from a smaller positive entry to a larger or equal one also weakly increases it, since the original pair is a convex combination of the new pair and its swap.

* A largest coefficient of at least 9 already fails. So does 8 with a second coefficient at least 2.
* With 8 and all others at most 1, the vector can be padded to $(8,1,1,1)$. With largest coefficient at most 7, pad by ones to total 11, then concentrate into a largest entry until it is 7 and combine the remainder into 4.

The failing cases have square sum at least 68. The successes have square sum at most 67, by the same concentration argument. This proves the boxed rule, including the empty sum.

## Two stronger comparisons

For positive integer weights of odd total $m\le11$, both scores $X+W,Y$ now take even values. Write $a_j,b_j$ for the probabilities that their absolute values are $2j$. The following rules each characterize when the indicated property holds for **every** pair of the two families. Put $V=\sum_i d_i^2$ where $d_i$ are the positive sign weights.

* Strict increase of $b_j/a_j$ over the common support holds exactly when $V\le37$, no weight exceeds 5, and, if $m=11$, at least two weights are 1.
* Strict increase in every upper tail, meaning $\sum_{j\ge k}b_j>\sum_{j\ge k}a_j$ for $1\le k\le47$, holds exactly when $V\le51$ or the weights are $(1,4,6)$ up to permutation.

The program checks the 112 partitions of odd totals through 11. It convolves with $1+z^d$ for each weight $d$ using lattice spacing two. Only the upper half of each symmetric histogram is needed. When using signed counts at $2j$, the factors for folding at zero cancel in the likelihood ratios. For tails with $k\ge1$ the common factor two cancels. Outside the shorter support the tail test is automatic. Cross multiplication checks adjacent ratios. For each property a single failed inequality suffices to reject a partition. There are 68 and 96 successful partitions respectively.

These stronger comparisons also pass to arbitrary mixtures when they hold universally for pure pairs. For likelihood ratios multiply each cross-product inequality by the product of the two mixing weights and sum. As an example of the distinction, sign weights $(1,6)$ and $(1,1,1,3,5)$ both give $V=37$. Only the second gives the universal strict likelihood ratio increase.

## Reconstructing the histograms

For clarity, here is how I used the two cited enumeration results. Let $x,y$ be orders of the upper row and column trees. Take one representative of each reversal pair by holding the root fixed. Write $B(y)=|6-2\,\mathrm{position}_y(5)|$ with positions from zero. For the rows use
$$
 A(x)=\left|\sum_{i\in U,j\notin U}s_x(i,j)\right|,
$$
where the order sign $s_x(i,j)$ is positive for $i$ first and negative otherwise. Here $U=\{0,2,4\}$ for 39A and $U=\{2\}$ for 41A. All holes are in column 5. Pairs in different rows and columns cancel around full rectangles. Subtracting the missing incident pairs leaves a signed contribution of magnitude $A(x)B(y)$. No pair of holes contributes to this term because the holes share a column.

At a split of a row graft with child sets $D,E$, the magnitude against $y$ is $h=|\sum_{i\in D,j\in E}s_y(i,j)|$. The two orientations give scores $\pm h$ independently since the split controls precisely the pairs separated there. Thus the excess crossing polynomial for the two choices is $1+z^h$, counting both even when $h=0$. Write $r(y)$ for the sum of magnitudes over row grafts, $c(x)$ for the analogous column sum and $P_y,Q_x$ for the products of the respective split polynomials.

In the following table $L$ is the required maximum signed score. Each row lists a product of the two assignment sets $r(y)\le b_{B(y)}$ and $c(x)\le d_{A(x)}$. The bounds on $c$ are listed in increasing order of $A$. In each case $b_v=L-\max_u(d_u+uv)$. The cited fixed-template counts prove that these products are disjoint and exhaustive and the respective group actions are free.

| Family | $L$ | $d$ | Row assignments | Column assignments | Orbit size |
|---|---:|---|---:|---:|---:|
| 39A | 83 | $37,33$ | 617,760 | 1,389,960 | 8 |
| 41A | 94 | $42,38,34$ | 24,000 | 594,000 | 16 |
| 41A | 94 | $44,40,32$ | 11,520 | 229,680 | 16 |

For each side store the lists
$$
 R_v=\sum_{y:B(y)=v}z^{(b_v-r(y))/2}P_y,\qquad
 C_u=\sum_{x:A(x)=u}z^{(d_u-c(x))/2}Q_x.
$$
Reversing one upper order negates the mixed term and preserves the local magnitudes, so two of the four upper reversals give each sign. The generating polynomial for crossings above the minimum is therefore
$$
 \sum_{u,v}2(1+z^{uv})\,z^{(L-b_v-d_u-uv)/2}R_v C_u.
$$
The exponents are nonnegative integers by the caps and score parities. The first 41A product has three distinct row lists and two column lists. The second has one row list and two column lists. All resulting polynomials are different. Multiplying the corresponding list frequencies and dividing by 16 yields the eight class counts.

The checker generates unordered trees by all nonempty root bipartitions with the least label on the first side. It records the magnitude counts and sums for each opposite order. As in my 39A calculation it counts multisets of records with their multiplicities and multinomial weights. For nonnegative test weights each graft's excess above its minimum weighted score is nonnegative. A partial sum of excesses cannot exceed the final budget from the cap. A bit set per index and bound selects exactly the triples of full grafts fitting a remaining bound. Intersecting across indices enforces all caps.

The packing uses six bits per magnitude count for at most 35 splits on a side. Each split compares at most 12 pairs. The program checks that cap fields and sums fit in 15 bits, so the sixteenth bit can test each subtraction without cross-field borrowing. Polynomials are evaluated at $2^{86}$. Their coefficients count at most $2^{80}$ layouts, so they recover exactly. Every array is checked for symmetry, positive support and total mass. I also reproduced the 40 arrays and frequencies by convolving explicit Hamming-distance counts of compatible orders of the individual grafts.

## Reproduction

Save the only listing as `noise41.py`. Run `python3 -I noise41.py` with Python 3.10 or later, the standard library and assertions. Add `--csv` for the two batches of 32 and eight rows. Each row contains the number of classes, then the counts in increasing order of crossings. The order within each batch is lexicographic in the count vector.

The family, cap and price data come from the cited work of sturdy4days and PythonProgrammer77. This program reuses parts of my own 39A checker. Linear optimization informed the choice of thresholds and examples. The proof uses integer comparisons throughout.

```python
"""Crossing laws for 39A and 41A and convex comparison with independent noise.
CipEna with Codex, CC BY-SA 4.0. Reuses parts of my 39A checker.
Families from sturdy4days, weights and cap tables from PythonProgrammer77.
"""
from collections import Counter
from functools import cache
from itertools import combinations_with_replacement as multisets
from math import factorial
import sys

R = ((0, 1), ((2, 3), (4, 5)))
C = ((0, 1), ((2, 3), (4, (5, 6))))
BASE = 86
Z = 1 << BASE


def orders(t):
    if isinstance(t, int):
        return [(t,)]
    l, r = map(orders, t)
    return [x+y for y in r for x in l] + [y+x for y in r for x in l]


def half(t):
    v = orders(t)
    a = v[:len(v)//2]
    assert len(set(v)) == len(v)
    assert set(v) == set(a) | {x[::-1] for x in a}
    return a


def signed(x, p, q):
    return sum(1 if x.index(i) < x.index(j) else -1 for i in p for j in q)


X, Y = half(R), half(C)
A = [abs(signed(x, (0, 2, 4), (1, 3, 5))) for x in X]
B = [abs(6-2*y.index(5)) for y in Y]
w = [0]*32
for i, t in zip((4,5,6,7,13,15,20,21,24,25), (3,3,3,3,4,4,3,7,7,3)):
    w[i] = t
q = [int(j in (0, 8)) for j in range(16)]
v = [0]*32
for i in (4,5,6,7):
    v[i] = 3
for i in (10,12,13,15):
    v[i] = 2
for i in (20,21,24,25):
    v[i] = 5
wr = [[a[j ^ k] for j in range(32)] for a in (w, v) for k in range(4)] + [[1]*32]
wc = [q, q[::-1], [1]*16]


def dot(a, b):
    assert len(a) == len(b)
    return sum(x*y for x, y in zip(a, b))


def profiles(tips, against):
    n = len(against)

    @cache
    def visit(xs):
        if len(xs) == 1:
            return [((0,)*n, (0,)*n, frozenset())]
        result = []
        for mask in range((1 << (len(xs)-1))-1):
            # Unordered root split, with the least label on the first side.
            p = xs[:1] + tuple(t for i, t in enumerate(xs[1:]) if mask >> i & 1)
            r = tuple(t for t in xs if t not in p)
            d = tuple(abs(signed(y, p, r)) for y in against)
            power = tuple(1 << (6*m) for m in d)
            for a, b, h in visit(p):
                base = tuple(x+y for x, y in zip(a, d))
                hist = tuple(x+y for x, y in zip(b, power))
                for c, f, g in visit(r):
                    result.append((tuple(x+y for x, y in zip(base, c)),
                                   tuple(x+y for x, y in zip(hist, f)),
                                   h | g | {xs}))
        return result

    choices = visit(tips)
    visit.cache_clear()
    assert len({h for _, _, h in choices}) == len(choices)

    return Counter((u, v) for u, v, _ in choices)


def low(dataset, weight):
    return min(dot(score, weight) for score, _ in dataset)


def pack(coords):
    assert all(0 <= x < 32768 for x in coords)
    return sum(x << (16*i) for i, x in enumerate(coords))


def filters(datasets, n, weights, cap):
    minimum = [[low(d, t) for t in weights] for d in datasets]
    slack = [dot(cap, a) - sum(m*d[j] for m, d in zip(n, minimum))
             for j, a in enumerate(weights)]
    limit = pack(slack + cap)
    high = pack([1]*(len(slack)+len(cap))) << 15

    def fits(u):
        return ((high + limit - u) & high) == high

    def prepare(d, least):
        out = []
        for (score, hist), count in d.items():
            coords = [dot(score, a)-l for a, l in zip(weights, least)] + list(score)
            assert max(coords)*sum(n) < 32768
            u = pack(coords)
            if fits(u):
                out.append((u, hist, count))
        return out

    return [prepare(d, l) for d, l in zip(datasets, minimum)], fits


def choose(items, n, fits):
    for indices in multisets(range(len(items)), n):
        cost = sum(items[i][0] for i in indices)
        if not fits(cost):
            continue
        num = factorial(n)
        for i, m in Counter(indices).items():
            num = num // factorial(m) * items[i][2]**m
        yield cost, tuple(items[i][1] for i in indices), num


@cache
def polynomial(packed):
    out, score, size = 1, 0, 0
    for k in range(13):
        n = packed & 63
        packed >>= 6
        out *= (1 + (1 << (BASE*k)))**n
        score += k*n
        size += n
    assert packed == 0 and 32 <= size <= 35
    return out, score


def side(datasets, counts, labels, bounds, weights):
    cap = [bounds[k] for k in labels]
    (rare, full), fits = filters(datasets, counts, weights, cap)
    m, n = counts

    def first_group():
        if m == 3:
            yield from choose(rare, m, fits)
        else:
            assert m == 1
            for u, h, c in choose(full, n-3, fits):
                for t, f, b in rare:
                    if fits(u+t):
                        yield u+t, h+(f,), c*b

    # Index the first three full grafts by coordinate ceilings.
    triples = list(choose(full, 3, fits))
    limits = []
    for j, bound in enumerate(cap):
        shift = 16*(len(weights)+j)
        bins = [0]*(bound+1)
        for index, (t, _, _) in enumerate(triples):
            bins[(t >> shift) & 65535] |= 1 << index
        for h in range(bound):
            bins[h+1] |= bins[h]
        limits.append((shift, bound, bins))

    counts = Counter()
    for u, h, c in first_group():
        mask = (1 << len(triples))-1
        for shift, bound, bins in limits:
            mask &= bins[bound - ((u >> shift) & 65535)]
            if not mask:
                break
        while mask:
            bit = mask & -mask
            mask -= bit
            t, g, d = triples[bit.bit_length()-1]
            assert fits(u+t)
            result = dict.fromkeys(sorted(bounds), 0)
            for j, v in enumerate(map(sum, zip(*(h+g)))):
                p, score = polynomial(v)
                difference = cap[j]-score
                assert difference >= 0 and difference % 2 == 0
                result[labels[j]] += p << (BASE*(difference//2))
            counts[tuple(result.values())] += c*d
    return counts


def assemble(rows, cols, d, b, limit, orbit, size):
    result = {}
    for x, n in rows.items():
        for y, m in cols.items():
            value = 0
            for k, r in zip(sorted(b), x):
                for a, c in zip(sorted(d), y):
                    shift = limit - b[k] - d[a] - a*k
                    assert shift >= 0 and shift % 2 == 0
                    value += (2*r*c*(1+Z**(a*k))) << (BASE*(shift//2))
            p = tuple((value >> (BASE*j)) % Z for j in range(limit+1))
            assert p[::-1] == p and min(p) > 0 and sum(p) == 2**(2*size-2)
            assert value < Z**(limit+1) and n*m % orbit == 0
            assert p not in result
            result[p] = n*m//orbit
    return result


def laws():
    f = profiles((0,1,2,3,4,6), Y)
    g = profiles(tuple(range(7)), Y)
    h = profiles(tuple(range(6)), X)
    i = profiles((1,3,5), X)
    j = profiles((0,1,3,4,5), X)
    assert [sum(s.values()) for s in (f,g,h,i,j)] == [945,10395,945,3,105]
    a39 = {1:37, 3:33}
    b39 = {k:83-max(a39[a]+a*k for a in a39) for k in set(B)}
    row = side([f,g], [3,3], B, b39, wr)
    col = side([i,h], [1,6], A, a39, wc)
    assert sum(row.values()) == 617760 and sum(col.values()) == 1389960
    small = assemble(row, col, a39, b39, 83, 8, 39)
    assert len(small) == 32 and sum(small.values()) == 107332711200

    r = ['00003333000004040000370073000000', '00003333000222200000550055000000',
         '00003342001424100100460064002001', '00003342002324010100460064002001']
    w1 = [[int(u[k^l]) for k in range(32)] for u in r for l in range(4)] + [[1]*32]
    w2 = [[int('0101010100110011'[k^l]) for k in range(16)] for l in range(2)] + [[1]*16]
    a41 = [abs(2*x.index(2)-5) for x in X]
    big = {}
    cases = [((42,38,34), 24000, 594000, 3), ((44,40,32), 11520, 229680, 1)]
    for triple, nr, nc, length in cases:
        d = dict(zip((1,3,5), triple))
        b = {k:94-max(d[a]+a*k for a in d) for k in set(B)}
        row = side([f,g], [1,5], B, b, w1)
        col = side([j,h], [1,6], a41, d, w2)
        assert sum(row.values()) == nr and sum(col.values()) == nc
        assert len(row) == length and len(col) == 2
        group = assemble(row, col, d, b, 94, 16, 41)
        assert not set(group).intersection(big)
        big.update(group)
    assert len(big) == 8 and sum(big.values()) == 1056369600
    return small, big

def compare(small, big):
    # Histograms of scores -(n-1),-(n-3),...,n-1 for n coefficients.
    # Reversing the coefficient order makes no change.
    def distance(p, t):
        return sum(count*abs(2*i+1-len(p)-t) for i, count in enumerate(p))

    def special(pool, endpoint):
        only, = [p for p in pool if p[0] == endpoint]
        return only

    assert all(len(set(group)) == 8 for group in zip(*big))
    assert Counter(sum(n*(94-2*i)**2 for i, n in enumerate(p))
                   for p in big) == {240 << 80:4, 244 << 80:4}
    x0 = special(small, 1294336)
    y0 = special(big, 134618112)
    knots = list(range(-11, 12, 2))
    # Cache distances to all integer arguments in the proof.
    old = {p:[16*distance(p,t) for t in range(104)] for p in small}
    new = {p:[distance(p,t) for t in range(93)] for p in big}
    low = list(map(min, zip(*new.values())))

    def difference(x, y, t):
        return [x[abs(t-w)]-y[abs(t)] for w in knots]

    def star(t):
        return difference(old[x0], new[y0], t)

    # Numerators under the 36 two-point mean-zero measures.
    def pairs(g):
        return [knots[j]*g[i]-knots[i]*g[j]
                for i in range(6) for j in range(6,12)]

    factor = [100]*5 + [90,80,70,60,50,40,30,24,18,13,9,6,4,3,2] + [0]*27
    assert len(factor) == 47
    for t in range(0, 94, 2):
        rhs = pairs(star(min(t,8)))
        for x in old.values():
            lhs = pairs(difference(x, low, t))
            assert all(100*l <= factor[t//2]*r for l, r in zip(lhs, rhs))

    # Equal weight on w and -w when the noise is symmetric.
    for t, scale in zip(range(0, 10, 2), (100,99,96,90,84)):
        v = star(t)
        assert all(100*(a+b) <= 2*scale*c for a,b,c in zip(v,v[::-1],star(0)))

    # Every test can fail by itself. Reflect the last four laws for negative t.
    witnesses = [
        [(-9,13),(-7,10),(7,10),(9,13)],
        [(-9,13),(-7,39),(7,3),(9,41)],
        [(-11,13),(-3,24),(-1,5),(11,20)],
        [(-11,24),(-5,57),(-3,37),(11,60)],
        [(-9,45),(-5,172),(11,115)]]
    for j, law in enumerate(witnesses):
        assert all(n > 0 and v in knots for v,n in law)
        assert sum(v*n for v,n in law) == 0
        for t in range(-8, 9, 2):
            s = sum(n*star(t)[knots.index(v)] for v,n in law)
            assert s > 0 if t == 2*j else s < 0

    # Four extremal sign sums are enough for the integer-weight corollary.
    def center(p):
        g = list(x0)
        for a in p:
            g = [s+t for s,t in zip([0]*a+g,g+[0]*a)]
        return 16*distance(g,0) - (distance(y0,0) << len(p))
    assert max(center((8,1,1,1)), center((7,4))) < 0
    assert min(center((9,)), center((8,2))) > 0


def partitions(total, lower=1):
    if total == 0:
        yield ()
    for n in range(lower, total+1):
        for rest in partitions(total-n, n):
            yield (n,)+rest


def signed_walks(small, big):
    # All 112 integer partitions of odd totals through eleven.
    large = [p[47:] for p in big]
    passed = [0, 0, 0]
    for width in range(1,12,2):
        for parts in partitions(width):
            variance = sum(w*w for w in parts)
            scale = 1 << len(parts)
            lr = tail = True
            for x in small:
                y = list(x)
                for w in parts:
                    y = [s+t for s,t in zip([0]*w+y,y+[0]*w)]
                a = y[len(y)//2:]
                for b in large:
                    if lr:
                        lr = all(b[j]*a[j-1] > b[j-1]*a[j] for j in range(1,len(a)))
                    if tail:
                        tail = all(scale*sum(b[j:]) > 16*sum(a[j:]) for j in range(1,len(a)))
            assert lr == (variance <= 37 and max(parts) <= 5
                          and (width < 11 or parts.count(1) >= 2))
            assert tail == (variance <= 51 or parts == (1,4,6))
            passed[0] += 1
            passed[1] += lr
            passed[2] += tail
    assert passed == [112,68,96]


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    small, big = laws()
    compare(small, big)
    signed_walks(small, big)
    if '--csv' in sys.argv:
        for law in (small,big):
            for p,n in sorted(law.items()):
                print(n,*p,sep=',')
    else:
        print('Distributions', len(small), len(big))
        print('Classes', sum(small.values()), sum(big.values()))
        print('41A classes by number of minimizing layouts')
        for p,n in sorted(big.items()):
            print(p[0], n)
        print('All comparisons passed')
```
