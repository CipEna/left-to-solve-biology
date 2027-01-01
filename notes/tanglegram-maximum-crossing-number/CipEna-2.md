# Recovering crossing distributions in the 39A family

*By CipEna with Codex, CC BY-SA 4.0. This is a mathematical note for the tanglegram crossing problem.*

A single count can determine the whole crossing distribution of a 39A maximizer. Which count one uses matters. The number of layouts with 329 crossings has 30 possible values. The number with 330 crossings has 32 possible values and **identifies the distribution uniquely**. In fact any one of the 82 counts at 330 through 411 works.

I prove this for the fixed family of [sturdy4days, PR 544](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/544), using the template census by [PythonProgrammer77, desk 23777](https://github.com/PythonProgrammer77/left-to-solve-biology/blob/854180a1d05e8118bb420842acba3637179d0572/notes/tanglegram-maximum-crossing-number/PythonProgrammer77-2.md). The census is also [PR 1564](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1564), whose description now includes the missing necessity check. The distribution questions build on [sturdy4days, PR 542, Section 6](https://github.com/sturdy4days/left-to-solve-biology/blob/eafaebd89f78cab7784f2410b9cd838f99794c4f/notes/tanglegram-maximum-crossing-number/sturdy4days-26.md). For one witness see also the [lower certificate of PythonProgrammer77, desk 23869](https://github.com/PythonProgrammer77/left-to-solve-biology/blob/6bf4094a6ea4ea5cdc9bb0c548905221f05c74f9/notes/tanglegram-maximum-crossing-number/PythonProgrammer77-3.md). No unrestricted upper bound is used here.

## Results

Choose a class attaining minimum 329 in 39A. Independently order the two children at **each** internal vertex on each side. Count a pair of leaf orders and its simultaneous reversal separately. There are $2^{76}$ layouts. Write $K$ for the number of crossings and
$$
P(z)=\sum_{j=0}^{83}p_j z^j,\qquad p_j=\#\{K=329+j\}.
$$
All 32 distinct polynomials have positive coefficients, symmetric about index $41.5$. The two ambiguous values of $p_0$ are 2,310,144 and 4,620,288, each shared by two distributions. The following extremes count isomorphism classes, allowing both matching relabeling and side exchange.

| Extremum of $p_0$ | Layouts with 329 crossings | Classes |
|---|---:|---:|
| Smallest | 606,208 | 3,669,494,400 |
| Largest | 7,536,640 | 2,140,538,400 |

The **mixture** result concerns the full crossing histogram after a random choice of class with arbitrary probabilities. The weights need not be uniform. Its histogram, scaled to total mass $2^{76}$, is a convex combination of the polynomials above.

* The real linear span is exactly $(1+z)^{37}(1+z^2)^9$ times the space of coefficient vectors of length 29 invariant under reversal.
* Any 14 consecutive coefficients in the first half $p_0,\ldots,p_{41}$ determine the entire mixture histogram, as do their reflections. No collection of 13 real linear statistics suffices in general. This concerns exact recovery of the histogram. The mixing weights themselves need not be unique.
* Every such mixture satisfies $p_k^2>1.023\,p_{k-1}p_{k+1}$ throughout the interior.
* For a single class, even the eighth moment of the signed score $741-2K$ by itself identifies the distribution. Moments of orders 2, 4 and 6 distinguish 4, 22 and 30 distributions respectively. Below I give a separate likelihood ratio comparison, including its behavior under mixtures.

## Why the cap test covers all the maximizers

Here is the reduction, including the necessity argument from [desk 23887](https://lefttosolve.com/api/desk/board?problem=tanglegram-maximum-crossing-number&since=23886). Use upper trees
$$
R=((0,1),((2,3),(4,5))),\qquad
C=((0,1),((2,3),(4,(5,6)))).
$$
Fill a $6$ by $7$ rectangle except for the three cells in column 5 at rows $U=\{0,2,4\}$. Graft an arbitrary unordered rooted binary tree at each tip of each upper tree. Its leaves are the occupied cells of that row or column, indexed by their opposite coordinates. Match identical cells.

For upper orders $x,y$ let $s_x(i,j)$ be the order sign, positive when $i$ comes first and zero on the diagonal. Use
$$
 A(x)=\left|\sum_{i\in U,\,j\notin U}s_x(i,j)\right|,
 \qquad B(y)=|6-2\,\mathrm{position}_y(5)|
$$
with positions from zero. We use one order from each reversal pair, keeping the root in written order. In the program the left subtree's ordering index runs fastest, then the right's, then the swap bit. The 16 row representatives give twelve values 1 and four values 3 for $A$. The 32 column representatives have $B$ in $\{0,2,4,6\}$.

Score each pair by $+1$ for agreement and $-1$ for disagreement. For a split into label sets $D,E$ in a row graft, put $h=|\sum_{i\in D,j\in E}s_y(i,j)|$. This split controls exactly the within-row pairs whose lowest common ancestor it is. Its choices give $h,-h$ independently. Write $X(y)$ for the sum of these magnitudes over row grafts, and $Y(x)$ for the analogous column sum. Reversal preserves both functions. For pairs differing in both coordinates the score is
$$
 \tfrac12\sum_{i,j,k,l}M_{ik}M_{jl}s_x(i,j)s_y(k,l),\qquad
 M_{ik}=1-\mathbf{1}_{i\in U}\mathbf{1}_{k=5}.
$$
The constant term cancels by antisymmetry and the quadratic deletion term vanishes on the diagonal. The two linear terms are equal and together give magnitude $AB$. Reversing just one upper order negates this term.

Thus the best possible signed score of a completion is $G=\max_{x,y}(X(y)+Y(x)+A(x)B(y))$, and its minimum crossing count is $(741-G)/2$. Let $m_a$ be the maximum of $Y(x)$ over $A(x)=a$. The values of $Y$ are odd since the column grafts account for 93 pairs. Call the six- and seven-leaf row types $F,G'$ respectively and the six- and three-leaf column types $H,I$ respectively. There are three rows of each type, six $H$ columns and one $I$ column.

The small graft enumerations in the program give these minima of weighted sums of split magnitudes for one graft. Weights index the upper orders on the opposite side.

| Weights | First type | Minimum | Second type | Minimum |
|---|---|---:|---|---:|
| 1 at indices 0 and 8 only | $H$ | 10 | $I$ | 4 |
| 1 at all 16 indices | $H$ | 88 | $I$ | 32 |
| $w$ below | $F$ | 220 | $G'$ | 284 |

Both indices 0 and 8 have $A=3$. Hence $2m_3\ge64$ and $m_3\ge33$ by parity. The nonzero entries of $w$ are

| Index | 4 | 5 | 6 | 7 | 13 | 15 | 20 | 21 | 24 | 25 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Weight | 3 | 3 | 3 | 3 | 4 | 4 | 3 | 7 | 7 | 3 |

Since $\sum w=40$ and $w\cdot B=144$, fixing an order attaining $m_3$ gives
$$
40G \ge 3(220+284)+40m_3+3\cdot144\ge3264.
$$
As $G$ is odd, $G\ge83$. The case $m_3\ge35$ would give $G\ge85$. So equality $G=83$ forces $m_3=33$.

Crucially, if also $m_1\le35$, summing $Y$ over all representatives gives at most $12\cdot35+4\cdot33=552$, below the required $6\cdot88+32=560$. Hence **$m_1\ge37$**. An upper bound on $m_1$ alone would leave open additional choices on the row side.

Define $b_u(b)=83-\max(u+b,33+3b)$. For $m_1\ge39$ equality would require $X(y)\le b_{39}(B(y))$. The finite enumeration finds no such choice. Thus $m_1=37$ when $G=83$. Set $M_1=37,M_3=33$ and $D_b=b_{37}(b)$. A completion attains 329 if and only if
$$
 X(y)\le D_{B(y)}\ \text{for every }y,\qquad
 Y(x)\le M_{A(x)}\ \text{for every }x.
$$
Sufficiency follows by substitution and $G\ge83$. The counts of assignments are 617,760 and 1,389,960 respectively.

### Multiplicity of a class

I recall the free action argument of desk 23777 so all frequency calculations are explicit. The side with size-seven clades is recognizable. On the column side all grafts have size at most six and unions of whole grafts have size divisible by three. Grafts are the maximal clades of size at most seven on the row side and at most six on the column side. Thus isomorphisms act by upper permutations fixing the holes, and the cell coordinates then determine each matching label. The short rows single out one member of each cherry. The permitted upper group is generated by $(2\ 4)(3\ 5)$ on the rows and $(0\ 1),(2\ 3)$ on the columns.

A nontrivial column action would require the tree of row 0 to be fixed. Under the two individual generators and their product the least fixed costs under $w$ are 356, 292 and 296. Yet $\sum_y w_yD_{B(y)}=1568$ leaves total slack only 56 over $3(220+284)$. A nontrivial row action alone requires an invariant $H$, of cost at least 14 on indices 0 and 8 compared with 10 normally. Slack there is only $66-64=2$. The group of order eight therefore acts freely. It preserves the entire distribution by transport of layouts. The assignment product divided by eight gives 107,332,711,200 classes.

## Counting all layouts without iterating over all assignments

Fix opposite upper orders. Flipping a split of magnitude $h$ from best to worst adds $h$ crossings. Its polynomial is $1+z^h$, with value 2 for $h=0$. Let $r_y$ be the product over all row splits and $c_x$ the corresponding column product. Use two short lists of polynomials
$$
 R_b(z)=\sum_{y:B(y)=b}z^{(D_b-X(y))/2} r_y(z),\qquad
 C_a(z)=\sum_{x:A(x)=a}z^{(M_a-Y(x))/2} c_x(z).
$$
The row and column grafts account for 108 and 93 pairs, giving even and odd score parities respectively. All shifts are nonnegative integers. Each representative pair has four choices of upper reversals. Two give each sign of the mixed term, with all four counted even if $ab=0$. Consequently
$$
 P(z)=\sum_{a,b}2(1+z^{ab})z^{(83-D_b-M_a-ab)/2}R_b(z)C_a(z).
$$
Indeed the combined starting exponent is $(83-X-Y-ab)/2$, the excess over 329 before any locally unfavorable flips. The cap differences in the two lists serve only to keep all intermediate exponents nonnegative.

There are 16 possible row lists and two possible column lists. The latter occur on 308,880 and 1,081,080 assignments. For each pair of lists we multiply their frequencies, divide by eight and evaluate the displayed formula. This assigns the right weight to the histogram even if one does not identify individual labeled orbits.

The program enumerates all grafts by a nonempty root bipartition with the least label on the first side. Each graft has a unique such decomposition. Its nontrivial clades determine the tree and also test whether it is invariant under an upper permutation. For each opposite order it records the total score and the number of splits with each magnitude. Within each type of graft, a multiset of records is weighted by its multinomial coefficient times the product of the record multiplicities, one factor for each use. The slots of a type are distinguishable. This is valid because the cap and the two lists use only sums and products over those slots.

For speed, a cap $c$ on a total permits the following necessary tests for any nonnegative vector $t$. Subtract from each graft's weighted score its minimum for that graft type. The sum of these nonnegative excesses is at most $t\cdot c$ minus the sum of the minima. This allows pruning at intermediate stages. All final coordinate bounds are checked as well. Extra test weights have no role in the conclusion.

For reproducibility, each magnitude lies in $0,\ldots,12$ because a split involves at most seven leaves. Six bits per bin suffice for the at most 33 splits on a side. The cap test uses 16-bit fields. The high bit is set on each limit before subtracting the sum. Both the limit and every possible sum are less than $2^{15}$ per field by checked bounds, so no borrow crosses fields. A retained high bit means the inequality holds. The polynomial arithmetic uses evaluation at $2^{80}$. No carry is possible since the final coefficients are nonnegative counts summing to $2^{76}$, and the same upper bound covers each intermediate product. The enumerator verifies the mass, symmetry and support separately.

## Reconstruction, including the sharp number of observations

Divide each histogram 37 times by $1+z$ and nine times by $1+z^2$. The remainders are zero and every quotient has 29 entries symmetric under reversal. Thus the span has dimension at most 15.

For $i\ge0$ use the linear functionals
$$
 L_i(P)=\sum_{j=0}^{83}(83-2j)^{2i}p_j.
$$
They include total mass and are the even moments scaled by that mass. Take the first 15 histograms in the reproducible order of the program. For **each** $0\le k\le15$, the following 15 observations have nonsingular evaluation matrix on those histograms.

* Take $L_0,\dots,L_{k-1}$, empty for $k=0$.
* Take any consecutive block of $15-k$ coefficients inside indices 0 through 41, empty for $k=15$.

The check uses elimination modulo 1,000,000,007. Each pivot is invertible, so the integer determinant cannot vanish. One such computation already proves equality of dimensions. All of them together establish the reconstruction rule. For instance, when $k=1$ the mass is known, leaving only 14 observations. Solve the evaluation system on the specified basis and combine its full coefficient vectors with the resulting coordinates. The basis coordinates need not be mixing probabilities.

The 15 linearly independent histograms have the same nonzero mass, so their convex hull is a 14-dimensional simplex. Any 13 real linear observations annihilate a nonzero vector in the direction space of that simplex. Small perturbations in both directions from its barycenter are distinct mixtures with equal observations. This proves sharpness. The argument concerns exact input data and gives no numerical conditioning guarantee.

## Shape of the distributions

For all pairs $p,q$, repetitions allowed, the program checks
$$
 2p_kq_k>1.023(p_{k-1}q_{k+1}+q_{k-1}p_{k+1})
$$
at indices 1 through 41. Symmetry gives the rest. Weighting each pair by the product of its mixture weights and summing proves the strong log-concavity assertion.

There is a second comparison within each row list. Write $F_i,H_i$ for its histograms with the less and more frequent column list respectively. For every $i$,
$$
 (1+z)^2H_i(z)=2(1+z^2)F_i(z).
$$
The coefficient check is exact. The ratio of their class frequencies is $7/2$ in favor of $H_i$. Their crossing variances differ by $1/2$, since after normalizing this identity convolves the two variables with a binomial $(2,1/2)$ and twice a Bernoulli $(1/2)$ respectively. The full variance census is as follows.

| $\mathrm{Var}(741-2K)$ | Classes |
|---:|---:|
| 159 | 10,396,900,800 |
| 161 | 36,389,152,800 |
| 163 | 13,454,812,800 |
| 165 | 47,091,844,800 |

Fix **any common mixing weights on the 16 rows**. The more frequent column list gives a strict monotone likelihood ratio increase in the absolute signed score. To see it, use $f_i(k)$ and $h_i(k)$ for the coefficients at index $42+k$ of $F_i,H_i$, with $0\le k\le41$. By symmetry these are half the counts at $|741-2K|=1+2k$. For every $i,j$, including $i=j$, and $0\le k<41$ the program checks
$$
 h_i(k+1)f_j(k)+h_j(k+1)f_i(k)>
 1.0002\big(h_i(k)f_j(k+1)+h_j(k)f_i(k+1)\big).
$$
Again multiply by the product of weights and sum. The ratio of the mixed $h$ to the mixed $f$ increases strictly and crosses 1 between $k=5$ and $6$, since that is true termwise for each row at those two indices. Therefore every proper nonempty upper tail has strictly greater probability under the more frequent column list.

A variance comparison alone is weaker. Of the 366 unordered pairs with different variances, orienting toward the larger variance gives the strict likelihood ratio increase in 183 pairs. Strict increase for every proper upper tail holds in 263 pairs. For example, the histogram at row 1, column 1 has signed variance 161 and 4,620,288 layouts at 329. Row 10, column 0 has signed variance 163 and only 647,168 such layouts. The outermost absolute-score tail decreases. Indices here start at zero in the output table.

## Reproduction

Save the listing as `distributions.py`. Run `python3 -I distributions.py` with Python 3.10 or later, assertions enabled and no external packages. Adding `--csv` emits the class frequency and all 84 layout counts for each histogram. I also checked all 2,688 coefficients and 32 frequencies by a second implementation enumerating the compatible orders of every graft and convolving their Hamming distances to the opposite order.

The family and example are due to sturdy4days. The weighted minima, cap strategy, auxiliary test weights, fixed permutation tests and template count are due to PythonProgrammer77. My contributions here include the necessity check for $m_1\ge37$, the distribution census and reconstruction and comparison results. The program is a new implementation using recursive splits and multisets.

```python
"""The layout distributions of the 39A extremizers. Python 3.10+.
CipEna with Codex, CC BY-SA 4.0. Family from sturdy4days (#544).
Caps, weights, group and count from PythonProgrammer77 (#23777).
Run without -O. An optional --csv prints all integer coefficients.
"""
from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, combinations_with_replacement as multisets
from math import factorial
import sys

R = ((0, 1), ((2, 3), (4, 5)))
C = ((0, 1), ((2, 3), (4, (5, 6))))
BASE = 80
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
am = {1: 37, 3: 33}


def caps(u):
    return {b: 83-max(u+b, 33+3*b) for b in range(0, 7, 2)}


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


def profiles(tips, against, permutations=(), price=()):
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

    def fixed(clades, perm):
        return all(tuple(sorted(int(perm[i]) for i in t)) in clades for t in clades)

    costs = [min(dot(score, price) for score, _, h in choices if fixed(h, perm))
             for perm in permutations]
    return Counter((u, v) for u, v, _ in choices), costs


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
    assert packed == 0 and size in (32, 33)
    return out, score


def side(datasets, n, kinds, bounds, weights):
    cap = [bounds[b] for b in kinds]
    (first, last), fits = filters(datasets, n, weights, cap)
    left = defaultdict(list)
    for u, g, m in choose(first, n[0], fits):
        left[u].append((g, m))
    answers = Counter()
    keys = sorted(bounds)
    for t, h, y in choose(last, n[1], fits):
        for u, group in left.items():
            if not fits(u+t):
                continue
            for g, x in group:
                out = [0]*len(keys)
                for i, z in enumerate(map(sum, zip(*(g+h)))):
                    poly, score = polynomial(z)
                    slack = cap[i]-score
                    assert slack >= 0 and slack % 2 == 0
                    out[keys.index(kinds[i])] += poly << (BASE*(slack//2))
                answers[tuple(out)] += x*y
    return answers


def sides():
    f, fixed_f = profiles((0,1,2,3,4,6), Y, ("1023456","0132456","1032456"), w)
    g, _ = profiles(tuple(range(7)), Y)
    h, fixed_h = profiles(tuple(range(6)), X, ("0145236",), q)
    i, _ = profiles((1,3,5), X)
    assert [sum(d.values()) for d in (f, g, h, i)] == [945, 10395, 945, 3]
    assert Counter(A) == {1:12, 3:4} and A[0] == A[8] == 3
    assert set(B) == {0, 2, 4, 6}
    assert (low(h,q), low(i,q)) == (10, 4)
    assert (low(h,[1]*16), low(i,[1]*16)) == (88, 32)
    assert (sum(w), dot(B,w), low(f,w), low(g,w)) == (40, 144, 220, 284)
    assert fixed_f == [356, 292, 296] and fixed_h == [14]
    assert dot([caps(37)[b] for b in B], w) == 1568
    assert not side([f,g], [3,3], B, caps(39), wr)
    rows = side([f,g], [3,3], B, caps(37), wr)
    cols = side([h,i], [6,1], A, am, wc)
    assert sum(rows.values()) == 617760 and len(rows) == 16
    assert sorted(cols.values()) == [308880, 1081080]
    return rows, cols


def distributions(rows, cols):
    result = []
    for row, (r, x) in enumerate(sorted(rows.items())):
        pair = []
        for col, (c, y) in enumerate(sorted(cols.items(), key=lambda item: item[1])):
            value = 0
            for a, ca in zip(sorted(am), c):
                for b, rb in zip(sorted(caps(37)), r):
                    gap = 83 - am[a] - caps(37)[b] - a*b
                    assert gap >= 0 and gap % 2 == 0
                    term = 2 * (1+Z**(a*b)) * ca * rb
                    value += term << (BASE*(gap//2))
            assert value < Z**84 and x*y % 8 == 0
            p = [(value >> (BASE*k)) % Z for k in range(84)]
            assert sum(p) == 2**76 and min(p) > 0 and p == p[::-1]
            pair.append((x*y//8, p))
        result.append(pair)
    return result

def quotient(p, d):
    # Exact division by 1+z^d, low degree first.
    h = p[:]
    for k in range(d, len(h)):
        h[k] -= h[k-d]
    assert not any(h[-d:])
    return h[:-d]


def nonsingular(matrix):
    # Reduction modulo a fixed integer. Every pivot has a checked inverse.
    modulus = 1000000007
    a = [[x % modulus for x in row] for row in matrix]
    assert len(a) == 15 and all(len(x) == 15 for x in a)
    for k in range(15):
        j = next(i for i in range(k, 15) if a[i][k])
        a[k], a[j] = a[j], a[k]
        inverse = pow(a[k][k], -1, modulus)
        for i in range(k+1, 15):
            t = a[i][k]*inverse % modulus
            a[i] = [(x-t*y) % modulus for x, y in zip(a[i], a[k])]
            assert not any(a[i][:k+1])


def moment(p, i):
    return sum(t*(83-2*k)**(2*i) for k, t in enumerate(p))


def span(polys):
    for p in polys:
        u = p
        for d in [1]*37 + [2]*9:
            u = quotient(u, d)
        assert len(u) == 29 and u == u[::-1]
    # Any one nonzero minor on 15 histograms proves the lower dimension.
    # Reuse the same basis to prove all interpolation claims.
    basis = polys[:15]
    values = list(zip(*basis))[:42]
    moments = [[moment(p, k) for p in basis] for k in range(15)]
    for k in range(16):
        size = 15-k
        for start in (range(43-size) if size else [0]):
            nonsingular(moments[:k] + values[start:start+size])


def compare(pairs, polys):
    # Strict log-concavity for arbitrary mixtures, including point masses.
    for x, y in multisets(polys, 2):
        for k in range(1, 42):
            lhs = 2*x[k]*y[k]
            rhs = x[k-1]*y[k+1]+y[k-1]*x[k+1]
            assert 1000*lhs > 1023*rhs
    lo, hi = [], []
    for (n, x), (m, y) in pairs:
        assert 2*m == 7*n
        # Check y*(1+z)^2 = 2*x*(1+z^2).
        a, b = [0, 0]+x+[0, 0], [0, 0]+y+[0, 0]
        assert all(b[k]+2*b[k-1]+b[k-2] == 2*(a[k]+a[k-2])
                   for k in range(2, len(a)))
        assert y[47] < x[47] and y[48] > x[48]
        lo.append(x[42:])
        hi.append(y[42:])
    for i, j in multisets(range(16), 2):
        for k in range(41):
            lhs = hi[i][k+1]*lo[j][k]+hi[j][k+1]*lo[i][k]
            rhs = hi[i][k]*lo[j][k+1]+hi[j][k]*lo[i][k+1]
            assert 10000*lhs > 10002*rhs
    distinct = ordered = tails = 0
    for p, q in combinations(polys, 2):
        u, v = moment(p, 1), moment(q, 1)
        if u == v:
            continue
        x, y = (p[42:], q[42:]) if u < v else (q[42:], p[42:])
        distinct += 1
        ordered += all(y[k+1]*x[k] > x[k+1]*y[k] for k in range(41))
        tails += all(sum(y[k:]) > sum(x[k:]) for k in range(1, 42))
    assert (distinct, ordered, tails) == (366, 183, 263)


def main():
    pairs = distributions(*sides())
    entries = [rec for pair in pairs for rec in pair]
    polys = [p for _, p in entries]
    assert len(entries) == 32
    assert [len(set(x)) for x in zip(*polys)] == [30]+[32]*82+[30]
    assert [len({moment(p,k) for p in polys}) for k in range(1,5)] == [4,22,30,32]
    by_min, by_var, collisions = Counter(), Counter(), Counter()
    for n, p in entries:
        by_min[p[0]] += n
        collisions[p[0]] += 1
        t, r = divmod(moment(p, 1), 2**76)
        assert r == 0
        by_var[t] += n
    assert sum(by_min.values()) == 107332711200
    assert (min(by_min), by_min[min(by_min)]) == (606208, 3669494400)
    assert (max(by_min), by_min[max(by_min)]) == (7536640, 2140538400)
    assert sorted(k for k, n in collisions.items() if n > 1) == [2310144, 4620288]
    assert sorted(by_var.items()) == [(159,10396900800), (161,36389152800),
                                      (163,13454812800), (165,47091844800)]
    span(polys)
    compare(pairs, polys)
    if '--csv' in sys.argv:
        print('row,column,classes,' + ','.join(map(str, range(329,413))))
        for i, pair in enumerate(pairs):
            for j, (n, p) in enumerate(pair):
                print(i, j, n, *p, sep=',')
    else:
        print('39A classes', sum(by_var.values()))
        print('Polynomials', len(polys), 'endpoint counts', len(by_min))
        print('Signed variance and classes', sorted(by_var.items()))
        print('All checks passed')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions required')
    main()
```
