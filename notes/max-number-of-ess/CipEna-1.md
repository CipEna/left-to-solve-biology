# Fewer than three billion vertices can be strict maxima of one quadratic

**A mathematical note on the 54-cell transportation construction for
[maximum ESS](https://lefttosolve.com/biology/p/max-number-of-ess).**

On the fixed transportation polytope below, **every quadratic has at most
2,999,736,641 vertices that are strict local maxima**. The quadratic
can have arbitrary cross terms. In contrast, one separable cubic has
all **3,146,862,188** vertices as strict local maxima. Thus the least
polynomial degree for attaining every vertex is three.

There is also a rigidity result. On a specified subset of just 808
vertices, satisfying even the weak first derivative tests forces the
quadratic to be a scalar multiple of squared norm plus a quadratic in
four individual cells, up to a constant. Those are exactly the four
marks in the coupled-game construction. This includes arbitrary linear
terms and interactions between columns.

The set on which one optimizes matters. The bound counts **vertices**
of the unshifted section only. It allows other local maxima away from
vertices. It puts no upper bound on $U_{54}$ for games on the whole
simplex. In particular the shifted margins and finite penalty in
[PR #1357](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1357)
give a different problem and permit the larger count 3,041,998,489.
The result here shows a limitation of trying to get that many by just
changing the reward on the original section.

## 1. Section, vertices and derivatives

Use rows $0,\ldots,4$ and columns $0,\ldots,17$. The allowed rows of
each column are the set bits, indexed from zero, of its mask in this list.

```text
7 7 11 11 13 14 14 21 21 22 22 25 26 26 26 28 28 28
```

This is the layout of [PR #1278](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1278).
Coordinates $x_{tr}$ are indexed by column $t$ then allowed row $r$.
Require $x\ge0$, every column sum equal to 5, and row sums
$5q_r+4$ with $q=(2,3,3,3,3)$. Call the resulting polytope $P$.
Dividing by 90 embeds it in the probability simplex.

The positive cells of a vertex are a tree on the 23 row and column nodes.
A cycle would allow a two-sided alternating displacement. A forest
determines its positive entries uniquely by peeling leaves, hence gives
a vertex if feasible. All nodes occur, and in any component the sum of
the row demands must be divisible by five. The number of rows in it is
therefore divisible by five too. Thus the support is connected. There
are 22 positive cells. There must be at least 14 singleton columns and
row $r$ can take at most $q_r$ of them. Hence exactly those quotas are
used. The other four columns each have two positive entries. Suppress
these four column nodes to get a tree on the rows with four distinct
column labels on its edges.

Root this tree at its centroid. For five nodes this is unique and each
arm has length one or two. Removing the incoming edge to a subtree of
$s$ rows leaves residual demand $4s-5(s-1)=5-s$ inside it. On that
edge give $5-s$ to the child and $s$ to its parent. Conversely these
positive masses and the singleton choices work for every such labelled
tree. This gives a bijection. It is the unshifted version of the
row-tree enumeration of #1278 and #1357.

For a missing cell, add it to the support tree and put alternating signs
on the unique cycle starting with $+1$ there. This is a feasible direction
for a sufficiently small positive step. These directions generate the
feasible cone at the vertex. Indeed one can first match all the new
entries with nonnegative multiples of these directions, and the remaining
zero-margin vector supported on a tree vanishes. To compute a derivative
for gradient $g$, assign prices to the rows so that $g_{tr}$ minus
the price of $r$ is constant among the active cells of column $t$.
The derivative for a missing cell equals its adjusted value minus
that constant, by cancellation around the cycle.

With $g=x$, put the centroid price at zero. A middle row on a long arm,
a direct leaf and a depth-two leaf have prices 1, 3 and 4 respectively.
The adjusted value of an active singleton is at least 1. On the first
edge of each arm it is 1 or 2. Only the last edge on a long arm can
give zero, with value 0 at both active cells. All inactive derivatives
are therefore negative integers except in the following situation.

**Contact.** A long arm goes from the centroid $c$ via $i$ to $j$.
The proximal column is $v$ and the distal column $u$ also allows $c$.
The masses on $v$ at $c,i$ are $2,3$ and those on $u$ at $i,j$ are
$1,4$. The contact direction, of zero derivative for $g=x$, is

$$
 d=e_{uc}-e_{ui}+e_{vi}-e_{vc}.
$$

Here $e_{tr}$ is a coordinate vector. In particular both columns retain
$c,i$. A vertex has at most two contacts.

**The cubic.** Take $F(x)=\sum_{tr}(500x_{tr}^2-x_{tr}^3)$. At a
contact, $\sum d_{tr}x_{tr}^2=0-1+9-4=4$, giving derivative $-12$.
Every other derivative is at most $-1000+3\cdot10\cdot25<0$, since a
simple cycle visits at most five rows and every cell lies in $[0,5]$.
Strict negativity on all generators gives a strict local maximum. For
example, on the compact set of unit feasible directions the derivative
is uniformly negative. The cubic is strictly convex on $P$, so a
nonvertex cannot also be a local maximum.

## 2. A four-vertex exclusion for quadratics

Fix $Q(x)=a+f^Tx+x^THx/2$ with $H$ symmetric. There are 128 choices of
an unordered column pair and a pair of distinct common allowed rows.
Fix one and its direction $d$ as above, up to sign.

If $d^THd\le0$, consider the vertices at which the two columns are
singletons on the two specified rows. Swapping the singletons gives
disjoint pairs of vertices separated by $5d$ up to sign. A concave or
linear function on this segment cannot have strict local maxima at
both ends. The exact enumeration below gives at least 215,527,368
such pairs **for each** of the 128 directions. This case alone is
stronger than the bound claimed. Hence assume $d^THd>0$ on all 128
directions. At a vertex with a contact, strict local maximality now
requires **strictly** negative derivative on that contact, since zero
would give increase at second order.

Fix the two rows $c,i$ and two columns $u,v$. The third rows of $u,v$
are $j,k$ respectively. Consider four classes, with the direct or
length-two arms on the remaining rows still to be specified.

| Class | Center | Main long arm | Proximal, distal | Direction |
|---|---|---|---|---|
| $X_c$ | $c$ | $c,i,j$ | $v,u$ | $d$ |
| $Y_c$ | $c$ | $c,i,k$ | $u,v$ | $-d$ |
| $X_i$ | $i$ | $i,c,j$ | $v,u$ | $-d$ |
| $Y_i$ | $i$ | $i,c,k$ | $u,v$ | $d$ |

Suppose that points from these classes satisfy

$$ X_c-Y_c=X_i-Y_i. \tag{1} $$

The sum of the four prescribed derivatives is zero. This follows
immediately by expanding the affine gradient $f+Hx$. The four vertices
cannot all be strict local maxima. The same conclusion holds if each
of the four points is a convex combination of vertices from its class.
If all constituents were strict maxima, the four averaged derivatives
would still have strictly negative sum.

The two main columns already satisfy (1). Writing $D_t(a,b)=e_{ta}-e_{tb}$,
their common difference at $u$ is $4e_{uj}-2e_{uc}-2e_{ui}$ and at
$v$ it is $2e_{vc}+2e_{vi}-4e_{vk}$. Equivalently,
$X_c-X_i=Y_c-Y_i$ has $-D_u(c,i)-D_v(c,i)$ on these columns.

I count exclusions by pairing classes in one of two ways. In a
horizontal pairing, each pair consists of $X_c,Y_c$ or of $X_i,Y_i$.
Every pair of the first kind combines with every pair of the second
kind in the same group to satisfy (1). Thus one side must lose at
least one vertex from every pair on that side. Use the smaller of
the two counts. A vertical pairing compares $X_c,X_i$ with $Y_c,Y_i$
and uses the equivalent identity. A pair may itself use small convex
combinations. One lost constituent still suffices as a necessary loss.
Fractional weights are also valid whenever each vertex has total
incident weight at most one. Sum the weights of pairs that must be
broken and charge each to one lost constituent.

## 3. Six disjoint counts

Use one ordering of the two columns and of the two common rows per
direction, for example $u<v$ and $c<i$. Within each pairing keep all
unmentioned assignments fixed. A column specified by a triple retains
exactly those three rows. Every split uses the masses of Section 1.

### 1. Equal masks

When $j=k$, interchange $u,v$ within each center. The remaining entries
are unchanged, so (1) holds for any horizontal pairs on opposite sides.
A vertex with two contacts of this equal-mask kind is used with weight
one half at each. The swap preserves that multiplicity. Every other
vertex used here has weight one. For the remaining counts use only
vertices with **no** equal-mask contact.

Now $j\ne k$ and let $h$ be the fifth row. In $X$ the two rows outside
the main arm are $h,k$ and in $Y$ they are $h,j$.

### 2. The same last column

Take a second long arm through $h$ with terminal column $t$ retaining
$h,j,k$. Pair horizontally by changing its tip from $k$ to $j$, keeping
its first column. Outside $u,v$ the difference is $4D_t(k,j)$ at either
center. Group by $t$.

### 3. The same first column

Again take a long arm through $h$, excluding case 2. Its first column
$l$ retains $c,i,h$. Pair vertically by switching centers. The extra
difference is $2D_l(c,i)$ on both sides. Group by $l$. At most one of
the contacts at a vertex can select it for case 2 or 3. In case 2 the
other arm has no contact. In case 3 a second contact would have $h$
as its middle, and its proximal column's spare row would be the middle
of the original arm. The required order of the two remaining rows
would then be reversed. The enumeration also checks uniqueness.

### 4. Two short arms against a long arm

First let $c$ be the center with two short arms outside the main one.
Choose actual labels $t$ of type $\{c,h,k\}$ and $s$ of type
$\{c,h,j\}$. For $X_c$, send the two arms to $k,h$ on $t,s$ respectively.
For $Y_c$, send them to $h,j$ instead. The extra difference is

$$4D_t(k,h)+4D_s(h,j).$$

At center $i$ take a second long arm with middle $h$, with first column
$l$ retaining $i,h$ **but not** $c$. In $X_i$ use $t$ for its last
edge and $s$ as a singleton at $h$. In $Y_i$ use $s$ for the last edge
and $t$ as that singleton. This gives exactly the same difference. Also
count the reversed choice of which center has the two short arms.

Here and below the minimum concerns **fixed labels**, since the
difference in (1) depends on those labels. The following symmetry
simplifies the count. Among columns of $t$'s type select $r\ge1$ and
among those of $s$'s type select $p\ge1$. Exactly one selected column
is terminal and all others are singletons at $h$. The remaining
columns of these types cannot be singletons at $h$. For each fixed
assignment elsewhere, the complete bipartite graph of possible
pairings of terminal choices has $r,p$ vertices on its sides. Give
each edge weight $1/\max(r,p)$, for total weight $\min(r,p)$.
No vertex has load above one. Permuting labels within each type
spreads this total uniformly over possible labels $t,s$. The same
is true on the short-arm side. Hence summing over the labels before
taking the minimum gives exactly the sum of the separate minima.

### 5. Switching centers by averaging

Both outside arms are now short. The direct edge to $h$ uses a fixed
column $l$ of type $\{c,i,h\}$. Match columns $t$ of type $\{c,i,k\}$
other than $v$, one-to-one with columns $s$ of type $\{c,i,j\}$ other
than $u$, in label order until one list runs out.

The $X$ side has a short arm to $k$ via $t$ and a singleton on $s$.
The $Y$ side has a short arm to $j$ via $s$ and a singleton on $t$.
The spare singleton goes to $c$ or $i$. On the remaining columns choose
one filling for each possibility, with the corresponding quota reduced
by one. Use the **same two fillings** for all four classes. Pair these
fillings one-to-one until the shorter list is exhausted.

This produces eight vertices. At center $c$ take the mixture with spare
singleton at $c$ with probability $3/5$ and at $i$ with probability
$2/5$. At center $i$ reverse the probabilities. For both $X_c-X_i$
and $Y_c-Y_i$, the direct spoke gives one unit of row difference,
and the spare singleton also gives one unit, since $5(3/5-2/5)=1$.
The $h$ column and the remaining mixtures contribute identically.
This proves (1) and costs at least one vertex per eight. No vertex is
reused. The spoke determines its matched column, and the singleton
assignment identifies the pair of fillings.

### 6. Switching tips by averaging

Use two short outside arms again. For center $c$, the direct spoke to
$k$ or $j$ is now $t$ of type $\{c,j,k\}$. Choose $s$ of type
$\{i,j,k\}$ and any further label $w$ retaining $j,k$. These last
two are singletons, one at $j$, one at $k$. In both $X_c$ and $Y_c$
take the two possible assignments with the rest fixed. In $X_c$
give probability $9/10$ to $s$ at $k$. In $Y_c$ give it $1/10$.
Then the extra difference is

$$4D_t(k,j)+4D_s(k,j)-4D_w(k,j).$$

At center $i$ use $s$ as the direct spoke and $t,w$ as the singletons.
Use the same probabilities with $t$ replacing $s$. The displayed
difference is unchanged. Thus (1) holds between these groups of four.
The label of the short arm to $h$ may differ between centers.

To bound reuse, fix one center and the direct spoke. Among the
remaining singletons on columns retaining $j,k$, let $J,K$ count
assignments to $j,k$ respectively. Let $J_B,K_B$ count those of
the type of the other center's spoke, for example $\{i,j,k\}$ when
the center is $c$. There are

$$e=J_B K+K_B J$$

choices of the ordered pair of singleton labels at a vertex. The
degree $e'$ after interchanging the singletons can differ. Assign the
group of four weight $1/\max(e,e')$. This bounds the load at each
constituent by one. Count each group once from the assignment with
$s$ at $j$ and $w$ at $k$ on the $c$ side. Then $e'=e$ when both
are of type $B$, and $e'=e+J-K$ otherwise. Group by the third
row of $w$. Within that type the action of permuting identical masks
is transitive on triples of distinct labels $t,s,w$. Thus as in case
4 we may take the minimum of total weights for the two centers
within that type.

**Disjointness.** Cases 2 and 3 use a second long arm, and are
separated by its last column. On the long-arm side of case 4 its
first column excludes the other center and its last excludes the
other tip. This last column excludes the actual center too, so there
is no second contact. In the short-arm cases there is just one contact.
Look at the third row of the spoke from the center to the outside tip.
It is $h$ in case 4, the other center in case 5, and the other tip
in case 6. These are distinct. Inside each case the load rules above
therefore suffice.

## 4. Exact tally

The check below enumerates the 125 possible row trees by arm lengths.
It assigns distinct allowed labels to the four edges in 78,388 ways.
For remaining column masks $T$ and remaining singleton quotas $q$,
the count is the coefficient of $\prod z_i^{q_i}$ in
$\prod_{t\in T} \sum_{i\in t}z_i$. The recursion takes off its last
factor. Repeated factors still represent distinct columns.

| Pairing | Necessary loss, allowing fractional weights |
|---|---:|
| Equal masks | 80,066,098 |
| Same last column | 28,448,472 |
| Same first column | 14,333,064 |
| Short arms against long | 15,779,676 |
| Switching centers | 1,508,690 |
| Switching tips | 733,902,418 / 105 |

The sum is $15448182418/105$, so at least **147,125,547** vertices
are lost. Subtracting this from 3,146,862,188 gives **2,999,736,641**.
If any direction has nonpositive curvature the singleton-pair test
already gives a larger loss. This finishes the quadratic bound and,
together with the cubic, the degree claim.

## 5. Why four particular cells matter

There is a separate obstruction for weak first-order tests. It uses
only the 808 vertices encoded in Appendix B. Define the four marked
coordinates by the following (column, row) pairs.

$$ M=((0,2),(2,3),(7,2),(8,2)). $$

These are the marks introduced in [desk #20945](https://github.com/TanmayPatil-1/left-to-solve-biology/tree/796695c205595af67ae570d318de2c76646a9c17/evidence/max-number-of-ess/TanmayPatil-1-2)
and used in [#1352](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1352)
and [desk #21796](https://github.com/rorcores/left-to-solve-biology/tree/588e0a65933f433aafb6cbbe04ec2a8e3c36f5aa/evidence/max-number-of-ess/rorcores-1).

**Rigidity.** Suppose a real quadratic $Q$ has nonpositive directional
derivative on the indicated contact at every one of the 808 vertices.
Then, on the affine hull of $P$,

$$ Q(x) = a\,\|x\|^2/2 + q(x_M) $$

for a real scalar $a$ and a polynomial $q$ of degree at most two
in the four marks. Conversely all polynomials of that form have zero
derivative on those contacts. No assumption is made about cross-column
interactions or about the other vertices.

In particular, if $Q(x)-\mu z^Tx$ passes those weak tests for **two
distinct prices** $\mu$, the linear charge $z^Tx$ must be affine in
the four marks on the section. Equivalently its coefficient vector is
supported on the marks after subtracting row and column potentials.
Indeed, subtract the two identities for $Q-\mu z^Tx$ and use the
independence of the squared norm from mark-only quadratics. This
restricts preserved first-order comparisons on the unshifted section.
Changing the margins or the retained vertices can change the conclusion.

**Dimension argument.** An active spanning tree has rank 22 for the
margin equations. Each missing cell at such a vertex supplies one
independent feasible cycle direction. Thus the affine hull has dimension
$54-22=32$. Quadratics modulo constants on it have dimension
$32+32\cdot33/2=560$. The contact map sends a quadratic to its 808
specified directional derivatives.

All chosen directions have zero in each marked position and $x^Td=0$.
The four marks vary independently on the affine hull. For instance,
the four rectangles using the corresponding marked cell, row 0 and
respectively columns $1,3,1,1$ as the other column each vary exactly
one mark. Squared norm is nonconstant along an unmarked cycle.
This gives $4+10+1=15$ independent kernel elements modulo constants.
The rank is at most 545.

Appendix B forms an integer matrix $F$ of size $808\times545$.
Every column is in the image. The columns are derivatives of selected
coordinates and products of coordinates, including squares. For
instance the derivative of $x_i x_j$ is $d_i x_j+x_i d_j$. The check
uses only a subset of the coordinates and products. It needs no
assumption that they form a coordinate system.

Let $B$ consist of the first 545 rows of $F$, $s=2^{22}$, and $P_0$
be the integer matrix constructed in the check. Use the maximum absolute
row sum norm for matrices. For positive integer weights $w$ from the
certificate define

$$
 \eta=\|P_0 B-sI\|_\infty,\quad b=\|P_0\|_\infty,\quad
 r=\|w^T F\|_1,\quad m=\min_i w_i.
$$

The two checked inequalities are $\eta<s$ and $br<(s-\eta)m$.
The first gives
$(s-\eta)\|u\|_\infty\le b\|Bu\|_\infty$ for all $u$.
Thus $B$ is invertible and the columns of $F$ span the full image.
If $Fu\le0$ componentwise then

$$
 m\|Fu\|_\infty\le -w^T Fu\le r\|u\|_\infty
 \le\frac{rb}{s-\eta}\|Fu\|_\infty.
$$

This forces $Fu=0$. Thus passing all these weak tests forces membership
in the kernel, of dimension exactly 15. This proves rigidity.

It follows even without the large count that no quadratic can have
all 808 vertices as strict local maxima. If $a\ge0$, a contact ray has
zero slope and nonnegative second derivative. If $a<0$, the check finds
two distinct vertices agreeing on all four marks. On their segment the
quadratic is strictly concave, so they cannot both be local maxima.

## Reproduction, discovery and scope

The counts and the rigidity argument are independent. Each appendix
contains one complete program. Save the respective code blocks as
`count.py` and `rigidity.py` and run `python3 -I count.py` and
`python3 -I rigidity.py` with assertions enabled. Python 3.12 suffices
for A. B also uses NumPy. The programs require no network or search.
A separate local C++ audit enumerated the $3^4\binom{18}{4}=247860$
choices of split columns and omitted rows, recovered the flows, and
counted the six losses by individual labels. It gave the same numbers.

For B, each line gives the bit mask of the support in hexadecimal and
one positive integer weight. Cell index zero is the low bit. A tree
with one long and two short arms recovers the flow and its single
contact. I screened examples from the passing branches of #1357 that
avoid the marks, searched for positive dependencies by linear
programming and selected rows by numerical rank tests. These steps
are for discovery only. The appendix reconstructs every witness and
requires no external branch list. Its rounded inverse is also just a
hint. An example run gave $(\eta,b,r,m)=(3834,5049162054,3971,2387783111)$.
Other hints satisfying the same inequalities work.

In B, entries of $F$ have magnitude at most 10. The hint is checked
below $10^8$ before conversion to signed 64-bit integers. Each entry of
$P_0 B$ has magnitude at most $545\cdot10^9$, and even summing 545
absolute errors fits. Each entry of $w^T F$ is bounded by
$808\cdot10^{14}$. Its absolute sum and the final comparisons use
arbitrary-precision Python integers. A uses Python integers and exact
fractions throughout.

The row layout comes from #1278. The branch tests and the question
of how far one can change their signs build on #1357 and its
[supplement](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1357/files).
The pairing inequalities, degree separation and 808-vertex obstruction
are the results proposed here. This is a mathematical note for human
review. It does not propose a new game record or a new asymptotic rate.

Generated for CipEna by OpenAI Codex, model `gpt-6.3-astra`.

## Appendix A · Vertex and exclusion counts

```python
"""Counts for the fixed 54-cell transportation polytope. Python 3.12, exact integers."""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import combinations, permutations, product
from math import comb, prod

if not __debug__:
    raise SystemExit("Use Python with assertions enabled")

R = range(5)
M = (7, 7, 11, 11, 13, 14, 14, 21, 21, 22, 22, 25, 26, 26, 26, 28, 28, 28)
Z = range(len(M))
Q = (2, 3, 3, 3, 3)
rows = [frozenset(i for i in R if m >> i & 1) for m in M]
assert all(len(h) == 3 for h in rows)
pairs = {(i, j): tuple(t for t in Z if {i, j} <= rows[t])
         for i, j in permutations(R, 2)}


def allowed(*ids):
    return [t for t in Z if rows[t] == set(ids)]


def lower(*ids):
    return tuple(q - ids.count(i) for i, q in enumerate(Q))


@cache
def ways(masks, need):
    # Factors stay labelled even when the masks repeat.
    if not masks:
        return int(not any(need))
    return sum(ways(masks[:-1], need[:i]+(need[i]-1,)+need[i+1:])
               for i in R if masks[-1] >> i & 1 and need[i])


def fill(used, need=Q):
    assert len(used) == len(set(used))
    masks = tuple(sorted(M[t] for t in Z if t not in used))
    assert sum(need) == len(masks) and min(need) >= 0
    return ways(masks, need)


def shapes():
    # At the centroid each arm has one or two further rows.
    for c in R:
        rest = sorted(set(R)-{c})
        yield c, [(a,) for a in rest]
        for a, b in permutations(rest, 2):
            yield c, [(a, b)] + [(i,) for i in rest if i not in (a, b)]
        for a, b, x, y in permutations(rest):
            if a < x:
                yield c, [(a, b), (x, y)]


def frame_counts():
    total = num = 0
    use = Counter()
    capacity = Counter()
    for c, arms in shapes():
        choices = []
        for arm in arms:
            if len(arm) == 1:
                choices.append([(z,) for z in pairs[c, arm[0]]])
            else:
                i, j = arm
                choices.append(list(product(pairs[c, i], pairs[i, j])))
        for labels in product(*choices):
            used = sum(labels, ())
            if len(set(used)) != 4:
                continue
            num += 1
            use[tuple(sorted(M[t] for t in used))] += 1
            w = fill(used)
            total += w
            # Contact tuples store the center, middle, tip, distal and proximal columns.
            contacts = [(c, a[0], a[1], z[1], z[0]) for a, z in zip(arms, labels)
                        if len(a) == 2 and c in rows[z[1]]]
            equal = [t for t in contacts if rows[t[3]] == rows[t[4]]]
            if equal:
                # Capacities in this function are doubled.
                for c0, i, j, u, v in equal:
                    capacity[1, c0, i, u, v, -1] += (3-len(equal))*w
                continue
            chosen = []
            for c0, i, j, u, v in contacts:
                k, = rows[v] - {c, i}
                h, = set(R) - {c, i, j, k}
                if (h, k) not in arms:
                    continue
                a, t = labels[arms.index((h, k))]
                if j in rows[t]:
                    chosen.append((2, c, i, u, v, t))
                elif i in rows[a]:
                    chosen.append((3, c, i, u, v, a))
            assert len(chosen) <= 1
            for key in chosen:
                capacity[key] += 2*w
    loss = Counter()
    for (case, c, i, u, v, t), n in list(capacity.items()):
        z = capacity[case, i, c, u, v, t]
        x = capacity[case, c, i, v, u, t]
        y = capacity[case, i, c, v, u, t]
        if case == 3:
            assert (n, x) == (z, y)
        else:
            assert (n, z) == (x, y)
        if c < i and u < v:
            loss[case] += min(x, z)
    assert all(v % 2 == 0 for v in loss.values())
    return num, total, use, [loss[i]//2 for i in (1, 2, 3)]


def axes():
    for u, v in combinations(Z, 2):
        for c, i in combinations(sorted(rows[u] & rows[v]), 2):
            yield u, v, c, i


def singleton_min(use):
    # Exclude u and v from the four split labels, then assign them to c and i.
    inventory = Counter(M)
    result = []
    for u, v, c, i in axes():
        reserved = Counter((M[u], M[v]))
        n = 0
        for types, mult in use.items():
            available = inventory - Counter(types)
            num = prod(comb(available[t], k) for t, k in reserved.items())
            den = prod(comb(inventory[t], k) for t, k in reserved.items())
            a, rem = divmod(mult*num, den)
            assert rem == 0
            if a:
                rest = tuple(sorted((available-reserved).elements()))
                n += a*ways(rest, lower(c, i))
        result.append(n)
    return len(result), min(result)

def star_path(u, v, c, i, j, k, h):
    A = allowed(c, h, k)
    B = allowed(c, h, j)
    a, b = len(A), len(B)
    if not a or not b:
        return 0
    # A star uses one A and one B. For a path leave the unused one at h.
    stars = a*b*fill([u, v, A[0], B[0]])
    paths = 0
    for l in pairs[i, h]:
        if c in rows[l]:
            continue
        rest = [M[z] for z in Z if z not in (u, v, l) and z not in A+B]
        for r, s in product(range(1, a+1), range(1, b+1)):
            if r+s-1 > Q[h]:
                continue
            F = rest + [M[A[0]] ^ (1 << h)]*(a-r) + [M[B[0]] ^ (1 << h)]*(b-s)
            ways_left = ways(tuple(sorted(F)), lower(*([h]*(r+s-1))))
            paths += comb(a, r)*comb(b, s)*min(r, s)*ways_left
    return min(stars, paths)


def swap_centers(u, v, c, i, j, k, h):
    A = [z for z in allowed(c, i, k) if z != v]
    B = [z for z in allowed(c, i, j) if z != u]
    return sum(min(fill([u, v, l, a, b], lower(c)),
                   fill([u, v, l, a, b], lower(i)))
               for l in allowed(c, i, h) for a, b in zip(A, B))


def swap_tips(u, v, c, i, j, k, h):
    # For center c, count all packets indexed by the types of t, s and w.
    # One actual t is the direct spoke. In the reference assignment s is
    # a j singleton and w a k singleton. They exchange roles in its mate.
    out = Counter()
    def choices(t, m):
        return [(a, b, m-a-b, comb(m, a)*comb(m-a, b))
                for a in range(min(m, Q[j])+1)
                for b in range(min(m-a, Q[k])+1) if m-a-b <= Q[t]]
    A, B, D = [allowed(j, k, t) for t in (c, i, h)]
    if not A or not B:
        return out
    for l in pairs[c, h]:
        used = {u, v, l, *A, *B, *D}
        free = tuple(sorted(M[t] for t in Z if t not in used))
        for data in product(choices(c, len(A)-1), choices(i, len(B)), choices(h, len(D))):
            J, K, H, factors = zip(*data)
            q = list(Q)
            q[j] -= sum(J)
            q[k] -= sum(K)
            if min(q) < 0:
                continue
            for t, v0 in zip((c, i, h), H):
                q[t] -= v0
            assert sum(q) == len(free) and min(q) >= 0
            number = len(A)*prod(factors)*ways(free, tuple(q))
            deg = J[1]*sum(K) + K[1]*sum(J)
            for p, label in enumerate((c, i, h)):
                if J[1]*K[p]:
                    reverse = deg if p == 1 else deg+sum(J)-sum(K)
                    out[label] += Fraction(number*J[1]*K[p], max(deg, reverse))
    return out


def all_counts():
    n, vtx, use, losses = frame_counts()
    directions, low = singleton_min(use)
    stars, centers, tips = 0, 0, Fraction(0)
    for u, v, c, i in axes():
        if rows[u] == rows[v]:
            continue
        j, = rows[u]-{c, i}
        k, = rows[v]-{c, i}
        h, = set(R)-{c, i, j, k}
        stars += star_path(u, v, c, i, j, k, h) + star_path(u, v, i, c, j, k, h)
        centers += swap_centers(u, v, c, i, j, k, h)
        left = swap_tips(u, v, c, i, j, k, h)
        right = swap_tips(u, v, i, c, j, k, h)
        tips += sum(min(left[t], right[t]) for t in (c, i, h))
    losses.extend([stars, centers, tips])
    bound = (vtx-min(low, sum(losses)))//1
    print("Frames, vertices, directions, minimum singleton pairs", n, vtx, directions, low)
    print("Losses", *losses)
    print("Total loss", sum(losses), "upper bound", bound)
    assert (n, vtx, directions, low) == (78388, 3146862188, 128, 215527368)
    assert losses == [80066098, 28448472, 14333064, 15779676, 1508690, Fraction(733902418, 105)]
    return bound


if __name__ == "__main__":
    assert all_counts() == 2999736641
```

## Appendix B · Contact certificate

```python
import numpy as np
DATA = """0bd51915921294 72321490075
2cc5a325294522 549602046916
128cdb14c612a4 392353056655
0e469894874b09 293923471717
267294a2321aa2 706076528283
342542744e42ac 1000000000000
2446a294575312 309164033305
324cc312853b11 2368572057242
1144c3253156a6 1441063119636
0aa7172c861324 477049773837
0a514b12c4d64a 7603091269
25c916a426c464 2038564553091
0a24a92657132a 595807018849
354d431290d2a2 659691353438
0dce4654461911 215289475208
0a711b21565294 870779997999
324658e52918a2 218668066833
214898a56617a1 220829787152
2685531aa49924 154598438327
24509c957212d4 13841337920
244499a9794864 17948304316
242722899339a2 182707700789
216b4b499118a2 1000000000000
0e4a3326a49524 128706497983
329144513566a2 758550547918
145898528f4a61 267165746254
21d128716d1522 825676773907
0c594849551533 693529521362
0a92c2ca521a93 156852377321
2c4b266455148c 507660878681
0c8a234a5ac48b 367298577698
2124cd09b2172c 572053137425
158a631aa622a2 1367440339841
2384d654364324 7063007458
12854d1329548b 2969765704022
22852a6648d661 1000000000000
22aa126c792314 784009298260
0ca7385432294a 556016669347
1593126246cb21 658946045065
21489d0c53338c 502868422742
2252b266b1248c 623216114954
0b85193145c31c 797190877352
0a854b11253d13 723604409944
21d19a56921314 450397953084
14989b62694509 702315715033
244a168d45684b 368087991471
0c696b2c46228a 11206949089
1353471149c491 691375346415
2e29c84d8a4461 28340271268
1a561b3444a321 2639087849
1a9644b1b094a4 434806846851
128992ac992499 582280166872
0a4648e944c74c 483425701817
1145cd222cd50c 401049858900
26a53522315454 1000000000000
146a130e4ab322 144192470865
0c44e94a91c661 1077530546534
2284a6558a6263 631912008529
148e9449894665 974401816425
0a264c61a548cd 390519062295
22c638b52a4462 153171271691
22363331a52912 614079870400
118515619aa2e2 632701422302
09249923b25d09 719372188822
2c51ab624612a2 70542870956
215122b44f149a 587543038044
0b309b74924461 1000000000000
2ad51714852311 226131939563
0a9154728a929a 986559173799
1a972912b0a291 192615745310
22261c8c2e5d21 32546638228
24252711aa14d6 827847655830
2cca370a44c861 502332233412
0a9227ad2a14a2 594928169163
14a6475544990c 405071830837
0b26199392990a 710640902635
1485298b5a9464 390706675575
0c25546295ca89 292911911156
32662b6285188c 474544983489
0e8d1b0c4b4889 221471669275
238cab0a30d324 150668132742
244562e2529694 181608615573
0d4e4c6150ca62 1411289268573
218a626a44c731 785995508202
228a125635652c 768658837204
1186e50c474a4c 990633016458
22891aa244d2ce 560025652336
314ac90a475509 1000000000000
1e464554a54254 493154932936
145917144716a1 23377495924
32961ad44a1312 448351665514
0cc515226b18b1 319357370376
1489da54c9188a 911764706915
14ae5462aa148c 62313843199
224e929c852529 1000000000000
0a7a269491948a 656913939915
2244d8ca8a1ae1 1000000000000
2cc4a919aa1524 542380240158
215312529642d6 922277271927
243152c94a4752 516574298183
2e253521852b0a 777201597972
094a190ea6564c 48443599485
0c454a625ad311 192465845676
0926645c961899 932825325387
12864a895166a9 2705205756216
09521a542643ab 881052504444
1624c3214e5d14 116625348963
1584952c4b1865 148236637606
234b55254894a1 323486980138
2425e265d218a4 48067757838
13325d0ab1150a 521713739061
0b51191ac8c25a 191986499380
2645485b45630c 603849093628
0a522312a4dc6a 280627811178
248513aa52c4cc 134863929883
14a9e891861554 272963614383
14309d11b1466a 37427800280
168a3531a522a2 528491657885
0ad2333550c48c 891895967724
3186c8cd264324 234117986915
0944c2a4b26a8b 2088884958476
252544622e952c 38093367261
23a54262525c62 1000000000000
1525392d912451 53988185287
1175472254988a 304717385391
0bb215529214a9 231589454409
2445952a274664 685158021066
2684d513b1150c 618491427780
2246589a589313 281099632953
214a33744544d1 262565845381
138a2d62a492a4 4499269144344
0a30a325c6235a 1000000000000
0ac542cc9942a5 385883394204
11c948a1672456 620598651057
128f429431d494 501510058359
22662c4a963264 726435951854
0976630d922511 436133547104
0c70dc6550c30c 3351721183279
3246428c4b5711 450064311931
12529892875c4a 100574445982
22251521a91cab 364849396053
232e1d09514711 252611463833
0925292c789332 8368850552
318aca8b8a1852 394928169163
228ae68a8a628a 9366983542
1cb1446b4612a4 3082161832114
24309452b26669 1654983347210
348ac652d0a509 294000524942
1c50aaa2354a8a 1000000000000
318a299d4a1292 1000000000000
1244d90c49178d 25598183575
21563275864464 385920129600
142a9d0c2a6a8c 1000000000000
1550c4942f548c 27606997165
214514a4cb5272 328867868854
2148ab14c4a749 2651651577
0e4613a28d48a9 517464835285
1a321852d1931a 702809122648
1498d29d8a1514 606140584482
21ad4b62311512 35498256395
123718a184c674 903459822666
1184a88d913cc9 563995012848
0a6549acb0a44c 131921404272
22889a622a3ccc 1613422871731
268a5789294514 1450852329336
1199931290c2f2 134733240386
1256385458a44b 158985778364
14509a54575861 2201325541688
11d4ca5c9222a1 442793466525
3485330eb12314 2336224528770
0c52146a372313 798840603276
1991237428b894 139321434986
3228b5218caa62 727791306411
152b191ca94489 1009535534112
34a644895255a1 4147084745716
0e49488c5a968a 418931338737
12a7390c289964 443983330653
1284c2654a17a5 739422640207
15c4c5222a558c 1200912583357
2154c319474523 683486757593
328a5265654464 178817335377
246aab32312452 704000248852
22b1a2614b5894 113329612780
14a6145a95426c 14398057436
2239a84c5092e6 1040266759612
0e4626642a3394 2763490046912
133128568552b1 1000000000000
0a932661589722 574065797240
1453428a5ab88a 238097199357
1185427199d524 398900178478
2151130e2ab8b4 521326656308
0a454b0cc89761 639592120197
0a46e2e48a248b 706969884573
2c64a95189450d 1025965202678
142d58519918d2 207316837461
0a8e153145a899 1196778984374
098b466225cd0a 489500168662
0a32231530b572 938840648080
2c2e1c8c2a4b0a 100840812275
2286b88a322a8e 1000000000000
2287426a2d4523 217489905688
0e86458b45990c 279396225709
0bca150a91d44c 170245246841
12c5192145ad4c 237242219913
14451326a92751 240296165399
1e50aa5495284a 778528330725
2292e45149c691 293030115427
0c28c50d70ac4b 37276002136
2450aa8b2899a3 317902233985
2e86230a513872 1729427615400
346d450a28c662 997388536170
14c89913316466 454837199770
24711b7224a921 295999751148
1250c6a2a4bc4c 280097411263
2b94a264aa42a4 641579003189
0a6a48d1c8d50a 160510863643
0c4748ea46185a 1646942741932
0c88a86a599529 63769727943
0d84ad0c315d0c 144915776459
0c4a570a56644a 736286148166
14254509a8ea63 1098203286409
0c2b428986c533 75471721860
162ca3244cca54 880385525137
12b34ae224a862 114018136993
219533115a4692 537147401324
3189984a89d909 195453422211
143a455948c48b 89290721363
0a44a8a689d26a 86037102505
2284d4544e234b 1000000000000
098ac666a4c861 176463917141
167142e265448c 695085001289
21a568e5462889 256708302402
2448e84a571721 241449452082
2448ac622952ab 1544006996905
0c64c2ccd25324 503412630743
23aa551544a30a 883823585187
1929690c269714 43764788976
2a5338a544950c 152973244094
098529312ec4a5 7460478340
1495a992b0948c 103047320378
147316a22e18a2 443620554781
1d52a854a518a1 1000000000000
0a894d094f1a94 732834253746
122a191e58929c 939796864723
1150d594851c8b 1000000000000
0c70c47128b91c 1000000000000
16321563b0a262 381508572220
342644ad662509 103576075743
22264a91266b13 3379669895435
1992a332a6250a 562554065300
0b88bb098a5322 3524332033621
0b8746518d490a 861041530964
228a6a8a52e44a 1000000000000
144d686245a2d1 549852558463
0c9114a96662b4 991631149448
2226998c5213a3 1070454516135
0c861571516315 66520335598
11aa2c6286d461 249626155993
11c4b72431a314 398835852196
0c26988c35c929 1000000000000
0c452993972489 404192981151
24332aab461852 605071830837
0a30c5322ec29a 1066686130211
0b954c4d9222a1 1120154459918
0d70d50ca5190c 369303868448
0a4899645994cc 497019293006
21514756a4a30a 75379494635
2c45429c5622aa 583073135023
228cdab190a8a1 545333100146
0d88c562666254 782171609095
24a5324c5a294c 414511902301
215926628b1691 402556706836
298e9522a4990c 159870954143
0a8552a1932d52 776843030885
2969186291d28c 22471277654
094ea9a4a5428a 824785442938
1652131a456315 396150906372
218a2549252cd5 293759784453
09c4c8718a486e 174323226093
198b2462855651 1366462334750
2446b4528b4351 324242880544
1448cd0949545d 312626281880
0c31d48c30c4cd 462829455325
0a9539312a24d2 1000000000000
1a2acc6589444a 907962702659
2593245d51228a 96085484717
214644552a3a72 3329368864126
1a4cd911849964 869578686513
2e313b21522292 342801844132
2c4d6912289952 87559552899
0c6b190a2d4b11 153432148868
1a91439326a522 28366146061
118aa29c8b14d2 1846148607491
0c52a50944ed4c 522733373088
2231a35284ca56 33168677129
0985445cd0d26c 414960755278
1d852364462465 1589370537620
2431164eaa28c9 711260235116
22915c5238d50c 1000000000000
14c4a91359c262 614116605796
2134c2cc324a9c 32174358004
0c854a4a313b31 2720660795552
3170952145cb0c 1127968621682
2285c556a52889 340721007833
19d0d86552230a 80440146150
292a488b34e911 231341162796
212a64ed849322 636372429725
0b86c5a52a2312 635091843438
23d0b491861722 771071500682
122628742ea2e2 683313869789
0a2a298c3954b1 601099821522
11532b0a88e391 834278084539
1ad4c50d851864 919559853850
21534a89366894 165721915461
1148c95439a68a 502980706994
24a4c66ab1484c 493237894343
0ca918ac7a1462 805087397755
143532a424a72a 226471618504
1986a45494ca61 690835966695
214e990933289c 487446890650
2cd0a494649334 742952292276
2144c52955466a 1166973218083
3529a90a8a1a91 392976260443
097094ac85c84d 936230272057
3490d4cd50c264 781331933167
12322263a8959c 1148908421099
218a987226c70c 1000000000000
2b4a48894ab312 124066746436
1285e8a225c463 628597252336
228e9331b12522 15343602919
242c953131a51c 553221015626
092a259c871499 1055283981725
2395648ca62254 341013838248
123936a4853252 1525581672361
1444b9624e146c 917416467035
0a50d28c9ad8a1 780775321209
2c8966a144c394 374367145692
1184e92931a8a3 214004491798
358a26ac312292 910633427351
12661913caa889 237528604736
0c4d18ac44ca4e 398045820954
2389d50948c362 320056861165
224ab32238a554 675757119456
2146c4a15498ea 9672350411
1ca9428c46c2a5 314654634985
0985694c2e18d4 111443269027
242f24e23094a3 430440034226
143164cc34a6a1 67174674613
2b952aa284a851 358420996811
11aa28ab98a28a 279824425753
09251b21861b1e 533523596897
0c8ea4498d4a8c 601954179046
0c695ba2851511 389522375939
29d2445b28c322 1187461542343
0c2744cc529313 536739782473
1c88d262562b11 256650844376
1cd0949290d709 141604135651
246964624ca34a 1402947296351
132a13346aa88a 1162455648168
1155425485aa5a 362668792781
0cacad222a454a 904899552698
0aba4acc511312 28341588908
2c8e2c49522561 2595512703955
0e48c85459c34a 505945407680
2174a48c94d84c 695282614609
0a36284c54932b 56005681612
2c51c2ad314494 1000000000000
193228722e151a 912456961956
1c47585591444c 656087693648
21b0a48b8ae889 1000000000000
3131498944b90e 608064698497
14a8b94d891322 1000000000000
094e455184c4cd 243410760222
0e6a25214ab292 273564048146
24ad1a6a9222a1 997612216889
222aeae424a314 765882013085
13455912869a62 219224678791
148a2655293c52 1640317270337
0b3354a586150a 676513019862
21262509b13571 1569762404401
129748514ca313 96540177334
138a544c495c4a 223156969115
1454c462252a73 843147622679
1a54c88c2ad322 1000000000000
222ac6529ac28a 298611659121
198b2264553511 808783125812
12b1c51138aa94 585488097699
0c66a254914d51 376692180931
1191424d29672a 3174843179070
12b2448b5594a1 574511740082
216ea862525252 202481774630
12d0c5a3452272 24931357704
0c8915ac251ce2 73951974201
2664d89592150c 416621663301
1c4a5ca5249524 3823900158108
2130ad15709853 489670510392
1495424a51159d 1305703865148
0930a86994cb31 707088088844
11d294a190eaa1 1000000000000
16261522589335 91241146259
1a52134a8e246c 87885606769
16329a9c91150a 94440757397
22d1525d852862 239260977190
1a27526490a94c 461523583305
224ec24a86266c 1170645136371
0a8b13618e26a2 278019205949
295aa724461294 340617793546
0c48c4969492b5 1000000000000
3144c3142e68ac 760865682032
1949d7218614a4 679943138835
2284b2f290c664 231495700403
32254863532256 387411275983
2a84a8ac5a328c 1000000000000
22a6256348e44c 644302162226
2352a28a929554 701388340879
216544f444a859 325213591683
0a87268c90bc61 5210928280725
1172438b54a911 599087825176
13ce2b0989288a 211513881200
0ab0a3225a952a 374188632150
1130d24c97191c 201159396724
0c322459ca952a 428195648812
0a46232c44aa5e 1319055592732
0a30a869909cec 1040105280565
21509315266b1c 1101510276455
13d2244a8d528c 138958469036
1670931c4a388c 304914998711
0dd2188b46190e 1000000000000
26549ae42a2521 63555631375
0a89130ca966a9 2437722609259
1344c8f188a85c 2337202301033
11859aa4535311 2667893624504
13974712264462 440413209573
11294854a4d2f1 685590899502
0a251921b152b3 647989220079
3246499a2a14ac 391935301503
1455998d88a861 552783315093
0a7093a435452c 400912174824
1ca8a8e23154a1 736358309648
24cca265d0a324 6715730024
3291951245d889 195181432502
215716549a150c 559586790427
19aa288994c46c 1001287917380
143494948e135a 252180611137
2ad216498a2d21 1075930954721
0d5222c986a52c 74984767632
142958ca8b1499 523133412004
118d66644e2451 119614474863
249534494942ea 1515513561770
0dca34a59094a1 418708231815
0a4658c999270a 2504844137643
2947290986ab21 300353625991
147a528ca8a911 1000000000000
1128c30d90aa73 343651424076
1286eaa4694489 297684284967
1e30a31b912511 233258785029
158e2b4c5112a2 964501743605
346514a289b311 1000000000000
1e2a426144b934 102087046899
2155351424a29d 412756228170
0a8e198a25c85c 252512673074
34aa146269a509 148533352466
22b0ea998a18a2 17948812891
1550bc644a1aa1 612389624514
192529618cc46c 215398322941
0e91149b9898a1 487317041011
1ad518a4454549 61927927705
3331428a84992e 490203026114
0cc5444a993d09 761902800643
3530a8d4a4c30c 583102355549
0cace8a1b14312 686170769068
0b4a2aa428dc8a 2585610796499
0c2b3526a61454 154079575977
358a22ca893891 589146016662
19474564a51521 151296561041
1452b85148972a 514988232027
0b292ca484b38a 1000000000000
2e28c50c2ac561 1814557012099
1450e3544624ce 106725247759
2c5144c92b54a4 643525133980
0a35670c9898a1 551089442182
1a854c6caa2254 429405084015
142cc58c4e264a 92075400938
2231e2499144e6 371402747664
11393925c8c44a 972102054849
1e8944e244a469 45677055645
14a8cca1509ba2 4579562284899
1446b84c29232b 252061493445
353094a38e1854 40709460622
1c291c8c92b254 191216874188
2931451b362452 402528807541
248ca5ad51244a 2387783111
0c8614f155390a 1000000000000
223214f16ac2a2 907744958827
23393a4c88c30c 132075721331
2a70c31234d914 276053063435
0c25271590945e 466476403103
2298a24c4ac2e6 1000000000000
122644a3a89c99 373521075927
2c5a36a224c88c 179721819803
1ab0c5612938a2 124108383365
2c99428952d514 820278180197
2454a64c4b2d09 1000000000000
0a50a911a56a99 401722284413
1e514294719494 618977112427
248922d638a49c 193111977286
1953424c529714 537303872287
1294a2a42ca55c 1426123367148
1cd0a85245c329 690510995102
2444a4b44d52a9 1849120507069
1425a86c4cc26c 82583532965
21522c8b26529c 3727485122796
328898e27312a4 612588724017
2228e26429dd14 254492165320
0c9528c9461cac 456996652701
152628544e9529 339932151633
0a72157184a86c 794158229416
13d1ab1184c464 788486118800
232a42ea24a915 1000000000000
31b0aa5c91444c 538264391490
12999a62932461 867924278669
1a5149924692aa 158548129967
22af2b1448c489 324637838208
22289d0b91564c 1208011611529
0c90a2694d495a 886987214460
152d4509992352 771376051533
139a5a94521292 398642146625
2991a94d312511 588736121211
0d50a29c872899 2224739402452
2150a6a5449873 8359355845
1cb11b4c4a4254 1000000000000
2675252148d462 1000000000000
11324489a49d1d 1096994766253
096659a528c90a 478556219789
09b2664c3245a1 464267150074
1c51438a5154b1 50519629832
31a5451428c2b5 578929713348
1495a449992a54 923242803900
0c24b9292a451d 110476334484
0c69495164c2b4 26965060991
0d992849962a62 353954226135
1c4748914e4352 847347309418
0a2a3b09995852 2659381762535
0a366889926352 448910557818
2224b3a28d4711 889322392182
1435c45c262a62 651111093687
21a948c94a546a 1820600703187
113a34a1863a52 1270344555125
1528c8622ea86a 544618827034
0d72445172a50a 618278924399
142d4c8c45d509 56844965611
2278c494319a94 215117438403
22c946a22cac52 405567654167
2145ac548e2a4a 479814497884
0a51138c9596a4 747487326926
118a299a249c9c 132455535142
1456359188a4d1 606717198775
213227a9a8c891 254918693880
09ba474c314511 659382206454
2439350a28c6b1 198959029700
3274a50c895461 416908942875
254e624cb12521 313829230932
23d11492919295 1000000000000
214542a5651d1a 1827856963324
1451428aa56a5a 2385187504680
1292b30a4742e2 224195603419
12a548e26a94a1 17270273542
118634f430a2a3 587150656939
2289d8b250948b 9664967851
2a266b1c464254 996261274615
1184c59c5544c9 97665674147
0b32155b90950c 1000000000000
2e5218d5511511 2154500022313
09334459961712 77722728073
21c89863332326 60043978567
2a66588ca8c861 838872870096
1468eb6289188a 552659503807
1626451953248d 542215617489
0ea8c513851531 1075560189605
2a523ca12a2a92 275691475668
1985e4a1914691 1349999999997
115162a4253b92 2111083387636
0e8e4491333892 314423876470
3451950a49d30a 405895054024
132a1c8c89c549 138379406744
3430c4ad711312 717606588880
1326252b8c92a4 1000000000000
213129a9794452 536123781234
31b0c51d45190a 236389000838
1488995179a314 469852334498
092929646ce451 183208048022
2e8624d585284a 728505379927
33452b148a92a2 1000000000000
14b2ba8c48c84a 376783885046
138e950c28ab0c 145475376967
0c49daa690a291 88235293085
149aa28a8616a6 1279545483862
347528a228c551 583091057125
15722aa98a248a 630696131552
254a1ca232a54a 1222511411945
0d5a35142a1a92 646045773865
2c5144895ad2a2 224220068967
2b3112618a4d62 1000000000000
1a8ac98aa91511 750480826263
1e32a525449322 506845067064
166a150a85564c 1291869217666
0a70c30e48d90e 313605227961
2129194c2f18a3 1000000000000
098525318a94b5 478673343692
1a8542b446c46c 501267791749
0c44c57296244b 609855370378
1190d471912c99 3775858350
2468a9a94622a5 445927914450
24aa2c99b0a294 1068225464019
0a90a34c6a6474 594031131067
2a2a66ac90a252 176858753395
21334669d21894 522950226163
23d1524a8a1b14 1000000000000
2a593b14852451 27897945151
1691a875312454 417415269042
0cd5271450e291 466563265761
11cd1934a91312 1398438714781
12c644d42964a9 545162800230
26754494b0a451 583378336699
0d47350c8a154c 341053954935
1a525c4d88a861 1400595287118
113214e992a46a 543003347299
2444a30d69439c 1052718773400
22254a4c6a17a1 204456832458
21c8b26429c962 601164147804
1ac94894259a94 110606454740
2255a30a98a654 417719833128
1128c2a69598aa 425488259918
129093728547a1 345724429445
0a4d49ac4492a3 1363016719635
1172254b8522b1 379003807942
0d524551256895 1762582443869
22d2a6728a148c 2462057068593
0cab3a61912511 692947179929
0b4ec4a18a548a 652042848403
195a98a186550c 429761532805
1135c326b0c2a2 344169364530
16b19b0c29290a 554244459690
0c99255425a68a 981163794778
1155a921589562 76757196100
233ac895261912 601357853375
2a2612a4534d51 1000000000000
1135488c2499ab 1520869252745
092aa90c34c66a 1276694174468
2134a2a186cb32 1000000000000
2a88929491d46c 2698321327579
1430b86a331714 775804396581
1433148a95ca51 1000000000000
342a125299c94a 494054592320
0a32b46438c68c 303866820311
1c4615a355284a 715036555427
0e8922a18ed4a2 579246680865
0990aa61c64761 350153136957
248935714516a2 139567214935
1190cc9570988b 496488151689
15c696a4864264 2654281031699
2254e2a28ca88b 781607927189
32a9c8a1a4a88c 1031351116350
0a98a5298914f2 29983591551
11d6230a88eb11 471508806534
32b2185154c961 512684729721
2274cca5521462 6222550120367
15514249992d54 228623948467
2548e26294ca64 1000000000000
0bc6c30caa1914 927678509925
31b2250b499852 1037135294556
1c9095a9a62864 249519173737
1a8732a4322694 628928499318
2229a94c4b148b 314841978934
0c3095599a468c 718900367047
0c98b4528e434a 94685296009
0991a39c264694 1171251441627
0a34c99432c48b 170276065540
2c46234c593854 888827252844
12862a6239558c 6647542264736
1148e2a48ea2d2 818391384427
226cd51444ca4c 130421313487
1a98d28c8a550c 144525587405
2139286991a2d2 970016408449
1a34cd118a454a 1000000000000
0caca852934a4a 886670387220
1ab1a91148d891 437411229667
3465152d8a228c 525455016511
13524baa451891 364908156562
292a684c464d49 538073301409
1d90a8d250d889 818503303306
2c31448a7a9891 235104692274
133143325498aa 1283675527193
1134c39486991a 223006735685
2a35672184a854 823141246605
225664e2252499 468392072809
1447590a474a61 396015213245
0c4f286145c2d4 292389055593
123352642528d6 1000000000000
21b1e851b0c862 511771904746
32b1cb0a509322 413714182897
1298b2948d189a 992123032175
333224d184a315 509796973886
2c6cc24c51494c 723946936565
1990ad54a62889 1567772557695
1195c88931caa2 315720229184
22cac85aa52851 905559242603
0e562b1c3094a4 557206533475
2588baac4a4451 946011814713
128b324c8922f2 310404110101
09d213919244b5 975068642296
1cb13491909554 562588770333
2c68a94ca5230c 161127129904
156e23222a5494 1000000000000
1d88c64c52238c 1000000000000
11914451a8b571 1191367287841
0c88aa9426666a 2277245108244
198542b450d332 394618757215
21c6135ca64324 28522631242
0a2e29998898d2 1750436835082
359222d5462891 1553811895791
2c5a1aca854861 107549803728
22d0d7a144a90c 602810696551
0a88e3642d289a 654300936682
198b568c8a150a 142461203449
0b58d52450aa51 855474412595
168557144a6291 1000000000000
3491524a535854 1000000000000
1293231a2aa49a 387788495668
0a8f230c51149e 402170910188
2e2d488d8a4291 2094845555199
352e13158a488a 1000000000000
13349d24aa42a1 154955563440
3185286228e86e 239134317968
2c4548913aab12 775779931033
1a9944aca91491 192529455096
24889495662c4b 504251881240
1430c48d266ae1 544821794132
14b2149929552a 630959604381
242624e94728ca 1197231222912
1444e4a18d5c8c 445260358642
1459c2918d4552 119135643216
214498f452931c 1029544156659
0a4cc3a18d46a2 18602206880
0a90c54929e8ac 530147665502
34521ae94a288a 23413495880
0c8d631a322493 450147441537
0a87351188c2b3 689595889899
147aa849892b0a 506661922701
2299988dc64264 1000000000000
1298d50a8916b1 1400000000000
258f4489a89914 675362161792
0e2644632f4322 457784382511
15314509572551 596129702380
33564a9428c852 947267576023
11321461aa52f2 314409100498
24454651aa3ca1 1579585318397
262e2462259954 441644976030
0e48c8518eca62 420753319135
14991af44a2291 1000000000000
12b34ac988c464 600931971697
219a345930a722 8917938125
353134642a5454 162774500837
13b0d8654a2889 116176414813
238ae511b11494 658986161752
33265b22322511 52732423977
3484a5125a12b5 1000000000000
3532445b44a909 203732096530
1c9a2351b0a522 807470544904
124e19544712d4 512553109350
0d4a445a86a44d 571804351188
0953168c91cc89 18765446105
3249c88c459354 203470091263
242b32544e588a 177523397581
1c99284a2ca961 152652690582
2691235aa52852 971477368758
223568d58612a2 488092703111
0c889c6169590b 6738104282869
29d1466a85190a 399232981966
2193254a2998d2 522962212794
2231e4a5c4c254 440160337416
3531a855914291 1254934700747
2334b4a1925454 1000000000000
1cd1129b8548a1 309489004898
12b1e86245584a 262769235543
265113918d2895 203138939005
2a88cc9286c34a 1190857550475
1230ab2148d672 1000000000000
0c44c8ce3a231c 1732665381717
0c361859314b1a 2141873635937
2c2518a14ec50d 69895175731
1a30e4a285c34a 889393545260
2234c4d438a899 745155862357
144e984a992859 792683162539
1524c2ac91688d 851763362394
1c50a94b4d2851 513508022269
268894eca8a861 340214074395
244b23528494f4 384585933629
133aa90c28d88c 63576544494
0c3a24d194c453 306470478638
14b91862562a4a 1000000000000
1650c89338a856 421441812730
2625227491b464 1000000000000
1530a85297530a 403870297620
358a24cc292455 166412426187
29919ca1264954 1711903382549
2a4f42a2854551 191985495328
1c89634d852862 1000000000000"""
if not __debug__:
    raise SystemExit("Use Python with assertions enabled")

masks = [7, 7, 11, 11, 13, 14, 14, 21, 21, 22, 22, 25, 26, 26, 26, 28, 28, 28]
cells = [(t, i) for t, m in enumerate(masks) for i in range(5) if (m>>i)&1]
marked = [2, 8, 22, 25]
assert [cells[i] for i in marked] == [(0, 2), (2, 3), (7, 2), (8, 2)]
use = [1, 5, 7, 9, 10, 12, 14, 16, 17, 18, 20, 23, 26, 28, 29, 32, 33, 35,
       36, 38, 40, 41, 42, 46, 47, 49, 50, 53] + marked


def check(record):
    m, weight = record.split()
    mask = int(m, 16)
    assert 0 < mask < 2**54 and mask.bit_count() == 22
    x = np.zeros(54, dtype=np.int64)
    adj = [set() for _ in range(5)]
    labels = {}
    for t in range(18):
        group = [i for j, (z, i) in enumerate(cells) if t == z and mask>>j&1]
        assert len(group) in (1, 2)
        if len(group) == 1:
            x[cells.index((t, group[0]))] = 5
        else:
            a, b = group
            assert (a, b) not in labels
            labels[a, b] = labels[b, a] = t
            adj[a].add(b)
            adj[b].add(a)
    c, = [i for i, a in enumerate(adj) if len(a) == 3]
    i, = [i for i, a in enumerate(adj) if len(a) == 2]
    assert i in adj[c]
    j, = adj[i]-{c}
    assert all(len(adj[r]) == 1 for r in set(range(5))-{c, i})
    for a, b in [(c, r) for r in adj[c]]+[(i, j)]:
        t = labels[a, b]
        x[cells.index((t, a))] = 2 if b == i else 1
        x[cells.index((t, b))] = 3 if b == i else 4
    assert [sum(x[r] for r, (_, h) in enumerate(cells) if h == a)
            for a in range(5)] == [14, 19, 19, 19, 19]
    u, v = labels[i, j], labels[c, i]
    d = np.zeros(54, dtype=np.int64)
    for t, r, sign in [(u, c, 1), (u, i, -1), (v, i, 1), (v, c, -1)]:
        d[cells.index((t, r))] = sign
    assert not d[marked].any() and d@x == 0
    assert min(x+d) >= 0
    return mask, x, d, int(weight)


records = [check(s) for s in DATA.strip().splitlines()]
m, x, d, weights = zip(*records)
assert len(records) == len(set(m)) == 808
X, D, w = map(np.array, (x, d, weights))
assert len(set(map(tuple, X[:, marked]))) < 808
assert len(set(map(tuple, D))) == 188
assert 0 < int(min(w)) <= int(max(w)) < 10**13
Y, A = X[:, use], D[:, use]
H = A[:, :, None]*Y[:, None, :]
i, j = np.triu_indices(32)
F = np.column_stack((A[:, :28], (H+H.transpose(0, 2, 1))[:, i, j]))
F = np.delete(F[:, :546], 14, axis=1)
assert F.shape == (808, 545) and abs(F).max() <= 10

# The inverse supplies an untrusted hint. All decisions below use integers.
B = F[:545]
scale = 2**22
hint = np.rint(np.linalg.inv(B)*scale)
assert np.all(np.abs(hint) < 10**8)
P = hint.astype(np.int64)
eta = int(abs(P@B - scale*np.eye(545, dtype=np.int64)).sum(axis=1).max())
norm = int(abs(P).sum(axis=1).max())
residual = sum(abs(int(v)) for v in w@F)
assert eta < scale and norm*residual < (scale-eta)*int(min(w))
print("Residual test", eta, norm, residual, int(min(w)))
```
