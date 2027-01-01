# The maximum on a four-by-eleven grid with one hole is 401

*By CipEna with Codex. CC BY-SA 4.0.*

The largest minimum crossing number in the entire four-by-eleven family with one deleted cell is **401**. The proof includes an example and a finite exclusion of 402 in this family.

This gives a separation at 43 leaves. The distinct five-by-nine, two-hole family already attains 402 by [mrcoven94, PR 711](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/711), as does the six-by-eight family in [sturdy4days, example 43A](https://github.com/sturdy4days/left-to-solve-biology/blob/0e258262a1e1cfd6ff6c6b9f19aaff7dfc02573e/evidence/tanglegram-maximum-crossing-number/sturdy4days-19/README.md). The result here concerns one family. The unrestricted maximum at 43 remains open.

The proof also determines the exact value of a randomized relaxation. If one may randomize the row grafts before the opponent chooses upper orders, the least worst-case **expected signed score** is
$$
 \frac{11647}{120}=97+\frac7{120}.
$$
I give an optimal strategy using 240 equiprobable choices and show that 240 is minimal. I identify the marked upper trees, classify the column grafts at equality, and characterize the symmetric optimal mixtures of row grafts. This quantifies what a proof using nonnegative weighted averages of order constraints can achieve. The integer optimum requires a further step.

I use ideas from [sturdy4days on incomplete grids, PR 544](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/544) and [weighted split costs, PR 542](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/542). Related work by PythonProgrammer77 includes [the one-hole census at 41](https://github.com/PythonProgrammer77/left-to-solve-biology/blob/c535cbc977cb91711b68e42eb93cbc59fc58e2ef/notes/tanglegram-maximum-crossing-number/PythonProgrammer77-4.md), [five by nine with two holes](https://github.com/PythonProgrammer77/left-to-solve-biology/blob/cb9a235bff33fd6785ea2e911942f717db5fa4dc/notes/tanglegram-maximum-crossing-number/PythonProgrammer77-5.md) and [the complete four-by-eleven calculation at 44](https://github.com/PythonProgrammer77/left-to-solve-biology/blob/c8277f02c117cb21f6335d323ffc6da62dc68d6a/notes/tanglegram-maximum-crossing-number/PythonProgrammer77-6.md). My checker recomputes the bounds for the present family without assuming any earlier numerical conclusion.

## 1. One hole and four envelopes

Use any rooted binary upper tree $R$ on four row tips and $C$ on eleven column tips. Delete cell $(r,j)$. Graft a binary tree on the occupied column labels in each row and another on the occupied row labels in each column. Each occupied cell determines one matching edge. Denote the row and column grafts by $F_i$ and $H_l$.

Count an agreement as $+1$ and a crossing as $-1$. Thus the minimum number of crossings of a fixed completion is $(903-G)/2$, where $G$ is the maximum signed score. In particular $G$ is odd. For an opposing order $o$ and a graft $f$, let
$$
 p_f(o)=\sum_{D\mid E}\left|\sum_{i\in D,k\in E}s_o(i,k)\right|.
$$
The outer sum uses the two child sets at each split. The sign is $+1$ when $i$ is earlier and $-1$ otherwise. The split sign controls precisely the pairs that have that split as lowest common ancestor. All split signs can be optimized independently.

For orders $x,y$ of $R,C$ put
$$
 A(x)=|3-2\,\mathrm{pos}_x(r)|,\qquad B(y)=|10-2\,\mathrm{pos}_y(j)|,
 \qquad X(y)=\sum_i p_{F_i}(y),\qquad Y(x)=\sum_l p_{H_l}(x),
$$
using positions from zero. Pairs in different rows and columns cancel on each full rectangle. Deleting the one cell leaves a signed term of magnitude $AB$ by summing the contributions incident to that cell. Reversing one upper order flips its sign without affecting the local magnitudes. Consequently
$$
 G=\max_y\{X(y)+H(B(y))\}, \qquad
 H(b)=\max(u+b,v+3b), \tag{1}
$$
where $u,v$ are the maxima of $Y$ at $A=1,3$ respectively. Take one upper order per reversal pair, giving four row orders and 512 column orders. If $A=1$ is absent, put $u=0$. In this case $v+3b$ suffices.

For the columns, enumerate both shapes of $R$ and all choices of the marked row. Ten column slots have grafts on four tips, and the marked column has a graft on the three other tips. The possible sums are calculated by adding one profile at a time. An available profile dominated coordinatewise by a smaller one can always be replaced when minimizing (1). The nondominated pairs are
$$
 (0,39),\quad(33,33),\quad(39,31),\quad(41,25),\quad(43,21).
$$
The envelope of $(0,39)$ is everywhere at least that of $(33,33)$. It can be dropped. The remaining four envelopes are all attainable. For the upper exclusion it suffices that each omitted choice is bounded below pointwise by a retained choice.

## 2. An explicit integer example

In a tree string two children appear side by side in parentheses. Digits and the letter `a` stand for labels 0 through 10. Use the upper trees
$$
 R=(0(1(23))),\qquad C=((((01)(23))((45)6))((78)(9a))).
$$
The hole is at $(2,4)$. In column 4 take $((03)1)$, in column 0 take $(((01)3)2)$, and in all nine remaining columns take $(((02)1)3)$. This gives $(u,v)=(41,25)$.

| Row | Graft |
|---:|---|
| 0 | `((((a6)2)((75)1))((93)((84)0)))` |
| 1 | `((((74)2)(a1))(((95)3)((86)0)))` |
| 2 | `((((a6)3)(81))(((95)2)(70)))` |
| 3 | `((((86)2)((94)1))((73)((a5)0)))` |

The checker evaluates (1) on all 1,024 compatible column orders, obtaining 101, hence 401 crossings. As a control it feeds this same quartet to the last compatibility test. It must accept score 101 and reject score 99. Separately, a direct enumeration by graft-order inversion polynomials found 168,823,808 minimizing layouts among $2^{84}$, and an optimal pair of leaf orders with 314 mixed, 76 within-row and 11 within-column crossings.

## 3. A sharp bound using weighted averages

Fix the upper trees, hole and column grafts. A player chooses a probability distribution on assignments of row grafts. An opponent knows this distribution and chooses an upper order $y$ before the assignment is revealed. The payoff is $\mathbb E X(y)+H(B(y))$. Minimizing its maximum permits all correlations between the row choices. Point masses give the ordinary deterministic problem. We minimize also over the fixed data, which are known to both sides.

For a nonzero nonnegative weight vector $w$ on the 512 orders and any nonempty label set $S$, define $L_w(S)$ as the minimum weighted sum of a graft profile. At a split $S=D\sqcup E$ write $h(D,E)$ for the vector of the individual absolute split contributions. Then
$$
 L_w(S)=\min_{D\mid E}\big[L_w(D)+L_w(E)+w\cdot h(D,E)\big]. \tag{2}
$$
The singleton cost is zero. Taking the least label on one specified side visits every unordered root split exactly once. Induction gives (2). Write $T$ for all eleven labels and $U=T\setminus\{j\}$. Every randomized or deterministic choice has worst-case score at least
$$
 \frac{3L_w(T)+L_w(U)+\sum_y w_yH(B(y))}{\sum_y w_y}. \tag{3}
$$
This follows by taking the weighted average over orders for each assignment and then the expectation.

There are 207 unordered upper shapes on eleven tips, generated recursively by child sizes and sorting child shapes of equal sizes. One labeling per shape suffices since grafts are arbitrary. First use uniform weights in all $207\cdot11\cdot4=9,108$ cases. For the fast uniform calculation, at an upper split $P\mid Q$ the coefficient from $D\mid E$ is
$$
 |D\cap P||E\cap Q|-|D\cap Q||E\cap P|.
$$
Every pair is included at exactly one upper split. The absolute value of the sum of these coefficients times independent signs gives the split cost. For its uniform mean we can discard coefficient signs and sort the magnitudes. Ten digits in base 32 distinguish the sorted lists since no split has more than 30 cross pairs. The program convolves the signed values and counts **all** $2^{10}$ words here, doubling the numerator and denominator compared with the representative convention.

Only 22 cases require further tests to reach $11647/120$. Use these five weight vectors indexed by $B=0,2,4,6,8,10$, giving each order the displayed weight for its value of $B$.
$$
\begin{array}{rrrrrr}
0&0&1&0&0&2\\
1&14&8&0&0&30\\
1&0&0&0&0&3\\
0&15&0&8&0&22\\
0&45&0&38&0&52
\end{array}
$$
The maximum lower bound among these tests reaches the target in every case. Only two markings give equality, interchanged by swapping members of a cherry. Both have exactly the marked shape of $C$ in Section 2, with $(u,v)=(41,25)$. Uniform equality itself is impossible as the reduced denominator 120 does not divide 1,024.

For this marked shape the fourth price has total weight 3,840. Its two graft minima are 48,960 and 41,760. It gives exactly $11647/120$ in (3). Its support includes $B=2$ and $10$, where the two different branches of the envelope are active respectively. Thus increasing either of $u,v$ while keeping the other at least as large forces strict inequality. The envelope with $A=1$ absent is strictly worse. This also explains why replacing dominated column choices earlier cannot conceal another equality case.

## 4. Attainment and the size of the mixture

Use the fixed data in Section 2. The function `example` in the checker gives four lists of sixteen trees each. The first two lists consist of full grafts and the last two of short grafts. Make an array of 720 full grafts by repeating the first list 13 times and the second 32 times. For the 240 short grafts, repeat the third list ten times, use its first ten entries, use the last six entries of the fourth list, and repeat the fourth list four more times. One short graft and three consecutive full grafts give each assignment. Their ordering among the three full slots is immaterial. Choose one of the 240 assignments uniformly.

The checker sums the scores of these assignments for each of the 1,024 upper column orders. The largest sum is 23,294 and is reached on 512 orders. Dividing by 240 proves attainment of $11647/120$.

This many equally likely choices are necessary, allowing repetitions. At a worst order the sum of $N$ scores must be $11647N/120$. Every summand in (1) for a fixed order, after the remaining optimizations, has the parity of 903. Thus $120$ divides $N$ by reduction of the fraction, and $N$ is even. The sum must be even as well, forcing $N/120$ even.

## 5. Equality structure

### Columns

For a column assignment with $(u,v)=(41,25)$ the enumeration of the four-tip side forces the comb shape with the marked row in the bottom cherry. Label it as in Section 2. Use row orders $0123,0231,0132,0321$ with imbalances $1,1,3,1$ respectively. Every full column has profile sum at least 14 and the short column at least 8. The sum of the caps $41+41+25+41=148$ equals $10\cdot14+8$. Thus equality holds coordinatewise, and every column has minimum sum.

The four full minimum-sum profiles, each realized by one labeled tree, are
$$
 (6,2,4,2),\ (4,4,2,4),\ (4,2,6,2),\ (2,4,4,4).
$$
The short ones are $(3,1,3,1)$ and $(1,3,1,3)$, again one tree each. For the first short choice the full multiplicities must be $(0,9,0,1)$. For the second the possibilities are $(0,9,1,0)$ and $(1,8,0,1)$. This gives $10+10+90=110$ assignments in the labeled slots.

There are **24 orbits of column assignments** under the marked upper automorphisms. To see this, the row stabilizer is trivial. The unmarked column tips have four orbits, two balanced blocks of four tips, the mate of the marked tip, and the singleton adjoining that cherry. The two blocks of four occupy different upper positions. A single exceptional full column gives four orbits in each of the first two cases. For the last case the two exceptions are distinguished. There are twelve ordered pairs of different tip orbits. Inside either four-tip block, there are two ordered-pair orbits, siblings and nonsiblings. This gives $4+4+12+4=24$. This count concerns the column assignments with the upper data fixed.

### Rows

At the sharp marked shape use the representative orders with positive root sign in the display of Section 2. For a pair of subtrees, the checker generates all left-then-right orders first, with the left index varying fastest, then the swapped orders in the same index order. The mark-preserving automorphisms act on these 512 orders modulo reversal. There are eight orbits of size 64, enumerated by first occurrence. Their values of $B$ are $2,0,0,2,10,8,8,6$.

Equality in (3) at the fourth price forces **every row graft used with positive probability** to be an individual price minimizer. It also forces the expected score to equal the game value at every positively priced order. To recover all price minimizers, retain the splits achieving the minimum in (2) and recursively combine them, tracking multiplicity. Write the eight sums of the costs over the order orbits as an ordered vector.

* There are 4,096 minimizing full grafts, giving 2,048 distinct individual profiles. Grouping by the eight sums yields eight types of 256 profiles each. Index them by $l=0,1,2,3$ and $q=0,1$. With $a=512+128l+48q$ and $b=560+128l-48q$ the vector is
$$
 (a,b,b,a,\ 1120-128l-112q,\ 1008-128l+112q,\ 1248-128l-128q,\ 1120-128l+128q).
$$
* There are 1,024 minimizing short grafts and 480 distinct profiles. The three types of 160 profiles each have $l=0,1,2$. Their first four entries equal $504+128l$ and their last four equal $888-128l$.

Let $D$ be the expected sum of the four $l$ indices, and $Q$ the expected sum of the three $q$ indices. Averaging over order orbits, the three positively priced score sums for $B=2,6,10$ must be equal. In this order they are
$$
 4792+128D+48Q,\quad 7256-128D+128Q,\quad 7768-128D-112Q .
$$
Solving gives
$$
 Q=\frac{32}{15},\qquad D=\frac{247}{24}.
$$

Conversely, take any distribution on these minimizing row grafts with these two means. Average it under the marked column automorphisms acting simultaneously on the four row grafts. This is a change of the labels on the row grafts alone. The column grafts stay fixed, and the expected score becomes constant on each order orbit. The three active values are $11647/120$ after division by 64. Substituting in the other sums gives $11293/120$ at $B=0$ and $3731/40,3861/40$ at $B=8$, all smaller. Thus these conditions characterize the invariant optimal strategies. The explicit distribution in Section 4 was verified on all orders without relying on this characterization.

## 6. Why score 99 cannot occur

The sharp mixed bound by itself gives $G\ge99$ for actual assignments. To close the remaining gap, suppose $G\le99$. For a fixed marked upper pair and one of the four envelopes the required row condition is
$$
 X(y)\le c_y=99-H(B(y))\quad\text{for every }y. \tag{4}
$$
We must exclude every such choice, now using actual grafts.

### First screening

Uniform weights leave 272 cases out of 9,108. Identify a marked column tree by its recursive string with ordinary leaves `.`, marked leaf `M` and the two child strings sorted at every node. Equality of such strings is equivalent to marked isomorphism by induction. Including the choice of $(u,v)$ leaves **123** cases.

The listing contains one price suggestion per case. It rediscovers the case keys and checks that their set is exactly the one supplied. A price line starts with the tree code and the pair. It has tag `B` for weights indexed by $B/2$, or tag `O` for weights on classes of orders. For the latter, write the **ordered** shape string with `M` and `x` for marked and ordinary tips. Identify its word with its reversal by taking the smaller of the two display strings. Use the sorted list of distinct keys. The ordered shapes simply define a partition of the 512 orders for our tests. It is not necessary to assume any symmetry of a solution.

For each suggestion the checker recomputes (2) using nonnegative integers. A strict comparison
$$
 3L_w(T)+L_w(U)>w\cdot c
$$
rules out the case. This leaves **14**. At this step and below, the prices are hints. Their quality or optimality is never used for an exclusion.

### Subtree budgets

For each of the 14 cases, sum the split costs over each order class separately. These class sums are linear coordinates, priced by indicators of the classes. Include also the uniform total and the supplied price as two further coordinates. Write $f(S)$ for the vector of separate minima at subset $S$ obtained by (2). If $S=D\sqcup E$, the nonnegative excess of the split in these coordinates is
$$
 e(S,D)=h'(D,E)+f(D)+f(E)-f(S),
$$
where $h'$ denotes the same class sums and two further coordinates of its split vector. These excesses telescope to the actual cost vector less the minimum vector of the graft. Hence the total over all four trees cannot exceed the vector of caps from (4) minus $3f(T)+f(U)$.

Start the full and short roots with this total allowance. If a split costs more than the current allowance in any coordinate, discard it. Otherwise pass the remaining allowance to both children. When several parents lead to a subset, take coordinatewise maxima. Processing parents before children gives safe upper bounds on the allowed excess at every used subtree. Indeed, along any path of a feasible graft, subtracting the used split excesses leaves room for the entire descendant subtree. Discarding the requirements of siblings can only loosen the bound.

Now process smaller subsets first. Record every attainable class-sum vector within the allowance, together with **all** contributing child vectors and splits. For the full sets form triples of full-row types with repetition, together with one short type. Intersect bit sets of full types meeting the residual cap at each coordinate. For a fixed short type and first full type, first filter possible partners by subtracting the coordinatewise minimum full type. Then try each remaining second type and intersect against the actual residual for the third. Using nondecreasing full-type indices counts each multiset once.

### Lifting the sums to all 512 orders

Ten cases have no compatible quadruple even at the level of class sums. All four with surviving quadruples use the column shape of Section 2. The marks here refer to that displayed labeling, up to an automorphism. Each type is an attainable aggregate surviving the stated filters.

| Mark | Pair | Full types | Short types | Compatible aggregate quadruples |
|---|---|---:|---:|---:|
| 4 or 5 | $(41,25)$ | 134 | 17 | 266 |
| 4 or 5 | $(43,21)$ | 47 | 7 | 4 |
| 6 | $(41,25)$ | 72 | 15 | 83 |
| 6 | $(43,21)$ | 22 | 7 | 3 |

For each of the 356 quadruples recover every individual profile of its four types by following all stored splits. A profile is now the full array of 512 magnitudes summed over graft vertices. For each upper swap of two identical, unmarked sibling shapes, the checker forms the induced permutation on the 512 orders modulo reversal. It checks directly that this is a permutation preserving the cap and that each of the four sets of profiles is closed under it. Consequently we may restrict one set to a representative per orbit. An assignment lost this way can be transformed by the same permutation on **all four** sets to give a retained solution. The choice of the first set affects only speed.

For a retained first profile try the second profiles, leaving residual vector $r$ for the last two sets $L,N$. If the sum of their two coordinatewise minima exceeds $r$ anywhere, discard that pair. Each profile on either remaining list must fit alongside the minima of its partner. Filter by that requirement at up to 64 coordinates. Then for each remaining $l\in L$ intersect sets of possible last profiles meeting $n_i\le r_i-l_i$ for **all** 512 coordinates. The intersections are all empty. This certifies that (4) is impossible. As $G$ is odd, every completion has $G\ge101$. The example of Section 2 attains equality.

### Finite arithmetic and reproduction

All comparisons use integers. Each split compares at most 30 pairs, and an entire graft compares at most 55 pairs. Signed 16-bit arithmetic suffices for the split determinants and all signed sums over the ten upper vertices because the sum of the absolute coefficients is at most the number of separated pairs. The uniform count uses at most $30\cdot1024$ per split. Prices are bounded by $10^8$. Weighted tree totals are at most $55\cdot512\cdot10^8$, and sums and differences of the few such terms in the recurrence fit signed 64-bit arithmetic.

For the grouping stage, each coordinate has a 48-bit field. The high bit on each cap is set before subtracting the packed proposal. All relevant cap and sum digits are less than $2^{47}$, so no borrow can affect a neighboring field. A high bit survives precisely when its inequality holds. For the exact lift, one byte holds a coordinate as additions never exceed 55 inside a graft. The final join subtracts in wider signed arithmetic. Every price in the certificate is integral. Linear programming was used to suggest the prices and to find small mixtures. The proof checker needs no optimization package.

Save the single listing as `one_hole.py`. Run `python3 -I one_hole.py` with Python 3.12, NumPy 2 and assertions enabled. It uses no input files. The price lines at the end are part of the listing. Expected milestones are 23,294 as the largest sum for the 240 assignments, 101 for the single example, the 22 refined fractional cases with two tight markings, and the counts 272, 123, 14 and 356 for the integer exclusion. The checker also reports the same ten possible eleven-tip shapes under the necessary uniform test for row score 54 in the related complete grid. That diagnostic is not needed to bound the one-hole family.

I cross-checked the result with a C++ computation of uniform and weighted prices, aggregate joins and integer feasibility. The Python listing is sufficient on its own. All claims concern this one-hole grid and its explicitly defined randomized relaxation.

```python
"""The four-by-eleven grid with a single hole.
CipEna with Codex, CC BY-SA 4.0. Python 3.12 and NumPy 2.
"""
from collections import Counter
from functools import cache
from itertools import combinations, product
import sys
import numpy as np

# The two coordinates correspond to 1 and 3 units of upper row imbalance.
PAIRS = [(33,33), (39,31), (41,25), (43,21)]
TARGET, DEN = 11647, 120
WEIGHTS = np.array([
    (0,0,1,0,0,2),
    (1,14,8,0,0,30),
    (1,0,0,0,0,3),
    (0,15,0,8,0,22),
    (0,45,0,38,0,52)
], dtype=np.int64)


def orders(t):
    if type(t) is int:
        return [(t,)]
    a,b = map(orders,t)
    return [x+y for y in b for x in a] + [y+x for y in b for x in a]


@cache
def grafts(labels):
    if len(labels) == 1:
        return labels
    result = []
    for size in range(1,len(labels)):
        for p in combinations(labels,size):
            if labels[0] in p:
                q = tuple(x for x in labels if x not in p)
                result.extend(product(grafts(p),grafts(q)))
    return tuple(result)


def four_profile(t, opposite):
    layouts = orders(t)
    n = len(layouts[0])
    return tuple(n*(n-1)//2-2*min(sum(y.index(a)>y.index(b)
                 for a,b in combinations(z,2)) for z in layouts) for y in opposite)


def minimal(vectors):
    result = []
    for v in sorted(set(vectors), key=sum):
        if not any(all(a<=b for a,b in zip(x,v)) for x in result):
            result.append(v)
    return result


def column_test():
    all_pairs = []
    equality_marks = set()
    assert len(grafts((0,1,2,3))) == 15
    for t in [((0,1),(2,3)), (0,(1,(2,3)))]:
        x = orders(t)[:4]
        one = minimal(four_profile(f,x) for f in grafts((0,1,2,3)))
        V = [(0,0,0,0)]
        for _ in range(10):
            V = minimal(tuple(a+b for a,b in zip(p,q)) for p,q in product(V,one))
        for r in range(4):
            imbalance = [abs(3-2*y.index(r)) for y in x]
            shorts = grafts(tuple(j for j in range(4) if j!=r))
            for u,f in product(V,shorts):
                z = tuple(a+b for a,b in zip(u,four_profile(f,x)))
                all_pairs.append(tuple(max((a for a,b in zip(z,imbalance) if b==k),
                                           default=0) for k in (1,3)))
                first,third = all_pairs[-1]
                if first<=41 and third<=25:
                    equality_marks.add((t,r))
    assert equality_marks == {((0,(1,(2,3))),q) for q in (2,3)}
    assert set(minimal(all_pairs)) == set(PAIRS) | {(0,39)}
    print("Nondominated column pairs", sorted(minimal(all_pairs)))


@cache
def shapes(n):
    if n == 1:
        return ('.',)
    return tuple('('+x+y+')' for k in range(1,n//2+1)
                 for x in shapes(k) for y in shapes(n-k)
                 if 2*k<n or x<=y)


def indexed(tree):
    text,labels = iter(tree),iter(range(11))
    splits = []
    def visit():
        if next(text)=='.':
            return 1 << next(labels)
        u,v = visit(),visit()
        assert next(text)==')'
        splits.append((u,v))
        return u+v
    assert visit()==2047 and len(splits)==10 and next(text,None) is None
    return splits


@cache
def moment(code):
    # Sum on all 1024 words, including the global sign.
    sums = Counter({0:1})
    for _ in range(10):
        code, d = divmod(code,32)
        out = Counter()
        for v,n in sums.items():
            out[v+d] += n
            out[v-d] += n
        sums = out
    assert code == 0
    return sum(abs(s)*n for s,n in sums.items())


class Splits:
    def __init__(self):
        self.count = np.array([i.bit_count() for i in range(2048)], dtype=np.int16)
        left,right = [],[]
        self.ranges = []
        for k in range(2,12):
            parent,start = [],[]
            for v in range(2048):
                if v.bit_count()!=k:
                    continue
                parent.append(v)
                start.append(len(left))
                rest = v & (v-1)
                a = rest
                while a:
                    left.append(a)
                    right.append(v-a)
                    a = (a-1) & rest
            self.ranges.append((parent,np.array(start),len(left)))
        self.p,self.q = map(np.array,(left,right))
        assert len(left)==(3**11-2*2**11+1)//2

    def prices(self,t):
        h = self.count
        a,b = self.p,self.q
        d = np.stack([h[a&u]*h[b&v]-h[b&u]*h[a&v] for u,v in t],axis=1)
        assert np.abs(d).sum(1).max()<=30
        # Sort absolute coefficients and encode with ten base-32 digits.
        key = np.sort(np.abs(d),axis=1) @ (32**np.arange(10,dtype=np.int64))
        unique,back = np.unique(key,return_inverse=True)
        uniform = np.array([moment(int(z)) for z in unique],dtype=np.int64)
        return d, self.best(uniform[back.ravel()])

    def best(self,fee):
        # One exact minimum for each nonempty subset and each price vector.
        val = np.zeros((2048,)+fee.shape[1:],dtype=np.int64)
        for parent,start,end in self.ranges:
            a = start[0]
            prices = fee[a:end]+val[self.p[a:end]]+val[self.q[a:end]]
            val[parent] = np.minimum.reduceat(prices,start-a,axis=0)
        return val


def all_grids():
    dp = Splits()
    # Rows are upper orientations with one sign fixed.
    signs = np.array([z+(1,) for z in product((-1,1),repeat=9)],dtype=np.int16)
    tested,live,full_shapes = 0,0,0
    tight = []
    assert len(shapes(11))==207
    for shape in shapes(11):
        tree = indexed(shape)
        d,minimum = dp.prices(tree)
        if 4*minimum[-1]<=54*1024:
            full_shapes += 1
        costs = None
        for mark in range(11):
            short = 2047-(1<<mark)
            c = [v.bit_count() if (u>>mark)&1 else
                 -u.bit_count() if (v>>mark)&1 else 0 for u,v in tree]
            B = np.abs(signs @ np.array(c,dtype=np.int16)).astype(np.int64)
            assert np.all(B%2==0) and B.max()==10
            weighted = None
            for u,v in PAIRS:
                tested += 1
                H = np.maximum(u+B,v+3*B)
                base = int(3*minimum[-1]+minimum[short]+2*H.sum())
                if DEN*base >= 1024*TARGET:
                    continue
                live += 1
                if costs is None:
                    # Merge identical split coefficient vectors only for evaluation.
                    rows = np.ascontiguousarray(d).view('V20').ravel()
                    _,pick,back = np.unique(rows,return_index=True,return_inverse=True)
                    costs = np.abs(d[pick] @ signs.T).astype(np.int64)
                if weighted is None:
                    W = WEIGHTS[:,B//2].copy()
                    fee = (costs @ W.T)[back.ravel()]
                    weighted = dp.best(fee)
                    den = W.sum(1)
                    assert den.min()>0
                num = 3*weighted[-1]+weighted[short]+W@H
                gap = DEN*num-TARGET*den
                assert gap.max() >= 0
                if gap.max()==0:
                    tight.append((shape,mark,u,v))
    print('Uniform tests, refined tests, potentially tight',tested,live,len(tight))
    print('Complete-grid shapes with mean allowing 54',full_shapes)
    assert (tested,live,full_shapes)==(9108,22,10)
    assert tight == [('(((..)(..))((.(..))((..)(..))))', k, 41, 25) for k in (5,6)]
    return tight

# Matching fractional row assignment. Digits 0 through 9 and a encode tips.
def parse(s):
    source = iter(s)
    def visit():
        z = next(source)
        if z!='(':
            return '0123456789a'.index(z)
        u,v = visit(),visit()
        assert next(source)==')'
        return u,v
    root = visit()
    assert next(source,None) is None
    return root


def example():
    C = parse('((((01)(23))((45)6))((78)(9a)))')
    top = (0,(1,(2,3)))
    A = [abs(3-2*o.index(2)) for o in orders(top)]
    # Ten full column trees and the three-leaf tree for column 4.
    Y = [9*m+n+h for m,n,h in zip(
        four_profile((((0,2),1),3), orders(top)),
        four_profile((((0,1),3),2), orders(top)),
        four_profile(((0,3),1), orders(top)))]
    assert tuple(max(v for u,v in zip(A,Y) if u==a) for a in (1,3))==(41,25)
    O = orders(C)
    index = {o:i for i,o in enumerate(O)}
    assert len(index)==1024
    B = np.array([abs(10-2*o.index(4)) for o in O],dtype=np.int64)
    charge = np.maximum(41+B,25+3*B)
    ranks = np.argsort(np.array(O),axis=1)
    comp = np.sign(ranks[:,None,:]-ranks[:,:,None])
    def score(t):
        if type(t) is int:
            return [t],np.zeros(1024,dtype=np.int64)
        a,u = score(t[0])
        b,v = score(t[1])
        return a+b,u+v+np.abs(comp[:,a,:][:,:,b].sum((1,2)))
    raw = """((((a4)3)((86)1))(((75)2)(90))) ((((86)2)((a4)1))(((75)3)(90))) ((((a5)3)(81))(((76)2)((94)0))) (((82)((a5)1))(((74)3)((96)0))) ((((a6)3)((74)1))((92)((85)0))) ((((a4)2)((76)1))(((95)3)(80))) ((((a5)3)(71))(((84)2)((96)0))) ((((75)2)(a1))(((84)3)((96)0))) ((((96)3)((84)1))((72)((a5)0))) ((((94)2)((86)1))((73)((a5)0))) (((93)((85)1))(((a4)2)((76)0))) (((92)((85)1))(((74)3)((a6)0))) ((((76)3)((94)1))((82)((a5)0))) ((((76)2)((94)1))(((85)3)(a0))) ((((95)3)(71))(((a6)2)((84)0))) (((92)((75)1))(((a6)3)((84)0)))
((((a5)3)((86)1))(((74)2)(90))) ((((a5)2)((86)1))((73)((94)0))) ((((a4)3)(81))(((76)2)((95)0))) (((82)((a4)1))(((75)3)((96)0))) ((((76)3)((a5)1))(((94)2)(80))) ((((a6)2)((75)1))((83)((94)0))) ((((74)3)(a1))(((86)2)((95)0))) (((a2)((74)1))(((96)3)((85)0))) ((((85)3)((96)1))(((74)2)(a0))) ((((95)2)((86)1))((73)((a4)0))) (((93)((84)1))(((a5)2)((76)0))) (((92)((84)1))(((75)3)((a6)0))) ((((75)3)((96)1))(((a4)2)(80))) ((((76)2)((95)1))(((84)3)(a0))) ((((94)3)(71))(((a6)2)((85)0))) (((92)((74)1))(((a6)3)((85)0)))
(((a3)(6(81)))(((95)2)(70))) (((a2)(6(81)))(((95)3)(70))) (((83)(5(a1)))((92)((76)0))) (((a2)(5(81)))((93)((76)0))) (((6(a3))(71))(((95)2)(80))) (((72)(6(a1)))((83)((95)0))) (((73)(5(a1)))(((86)2)(90))) (((5(72))(a1))(((86)3)(90))) (((6(93))(81))(((a5)2)(70))) (((82)(6(91)))((73)((a5)0))) (((5(83))(91))((a2)((76)0))) (((92)(5(81)))((a3)((76)0))) (((73)(6(91)))(((85)2)(a0))) (((6(72))(91))(((a5)3)(80))) (((5(73))(91))(((a6)2)(80))) (((72)(5(91)))(((86)3)(a0)))
(((a3)((86)1))(((95)2)(70))) (((a2)((86)1))(((95)3)(70))) (((83)((a5)1))((92)((76)0))) (((a2)((85)1))((93)((76)0))) ((((a6)3)(71))(((95)2)(80))) (((72)((a6)1))((83)((95)0))) (((73)((a5)1))(((86)2)(90))) ((((75)2)(a1))(((86)3)(90))) ((((96)3)(81))(((a5)2)(70))) (((82)((96)1))((73)((a5)0))) ((((85)3)(91))((a2)((76)0))) (((92)((85)1))((a3)((76)0))) (((73)((96)1))(((85)2)(a0))) ((((76)2)(91))(((a5)3)(80))) ((((75)3)(91))(((a6)2)(80))) (((72)((95)1))(((86)3)(a0)))
"""
    integral = ['((((a6)3)(81))(((95)2)(70)))', '((((a6)2)((75)1))((93)((84)0)))', '((((74)2)(a1))(((95)3)((86)0)))', '((((86)2)((94)1))((73)((a5)0)))']
    a,b,f,g = (line.split() for line in raw.splitlines())
    assert all(len(v)==16 for v in (a,b,f,g))
    full = a*13 + b*32
    short = f*10 + f[:10] + g[10:] + g*4
    assert len(full)==720 and len(short)==240

    @cache
    def values(s, hole):
        labels,h = score(parse(s))
        check = [u for u in range(11) if not (hole and u==4)]
        assert sorted(labels)==check
        return h

    total = np.zeros(1024,dtype=np.int64)
    for n,r in enumerate(short):
        total += charge + values(r,True)
        for j in range(3):
            total += values(full[3*n+j],False)
    assert int(total.max())*DEN == TARGET*240
    assert total.max()==23294 and int((total==total.max()).sum())==512
    print('Uniform mixture over 240 choices, maximum numerator',total.max())
    pure = charge + values(integral[0], True)
    for item in integral[1:]:
        pure += values(item,False)
    assert pure.max()==101
    control = [values(integral[0],True)]+[values(z,False) for z in integral[1:]]
    pools = [Family({int.from_bytes(x[:512].astype(np.uint8).tobytes(),'little')}, [])
             for x in control]
    assert not no_match(pools[:], 101-charge[:512])
    assert no_match(pools[:], 99-charge[:512])
    print('Integral example',pure.max(),'minimum crossings',(903-int(pure.max()))//2)



# Supplement to the fractional certificate. No solver is required.
from bisect import bisect_right
from itertools import combinations_with_replacement

def mark_codes(t, r):
    # The unordered marked shape, and the ordered forms under the root sign convention.
    if type(t) is int:
        s = 'M' if t==r else '.'
        return s, [s.replace('.', 'x')]
    a,L = mark_codes(t[0],r)
    b,R = mark_codes(t[1],r)
    key = '('+min(a,b)+max(a,b)+')'
    return key, ['('+p+q+')' for q in R for p in L]+['('+q+p+')' for q in R for p in L]


def display(shape):
    src, count = iter(shape),iter(range(11))
    def read():
        if next(src)=='.':
            return next(count)
        x,y = read(),read()
        assert next(src)==')'
        return x,y
    return read()


def price_list(data):
    bank = {}
    for line in data.strip().splitlines():
        code,u,v,kind,*prices = line.split()
        key = code,int(u),int(v)
        assert key not in bank and kind in ('B','O')
        w = list(map(int,prices))
        assert 0<=min(w)<=max(w)<=10**8
        bank[key] = kind,np.asarray(w,dtype=np.int64)
    assert len(bank)==123
    return bank


def orbit_index(words):
    # Each simultaneous relabeling preserves the marked display.
    codes = [min(a,b) for a,b in zip(words[:512],words[::-1])]
    ids = {k:i for i,k in enumerate(sorted(set(codes)))}
    return np.array([ids[x] for x in codes])


def screen(dp, data, test):
    bank = price_list(data)
    total = found = tried = 0
    seen = set()
    signs = (1-2*((np.arange(512)[:,None]>>np.arange(10))&1)).astype(np.int16)
    for shape in shapes(11):
        C = display(shape)
        t = indexed(shape)
        d,first = dp.prices(t)
        costs = None
        for i in range(11):
            short = 2047-(1<<i)
            c = np.array([b.bit_count() if a>>i&1 else
                          -a.bit_count() if b>>i&1 else 0 for a,b in t],dtype=np.int16)
            B = np.abs(signs@c).astype(np.int64)
            for u,v in PAIRS:
                cap = 99-np.maximum(u+B,v+3*B)
                if 3*first[-1]+first[short]>2*cap.sum():
                    continue
                total += 1
                marked,words = mark_codes(C,i)
                key = marked,u,v
                if key in seen:
                    continue
                seen.add(key)
                kind,w = bank[key]
                classes = orbit_index(words)
                if costs is None:
                    basis = np.ascontiguousarray(d).view('V20').ravel()
                    _,pick,back = np.unique(basis,return_index=True,return_inverse=True)
                    back = back.ravel()
                    costs = np.abs(d[pick] @ signs.T).astype(np.int16)
                if kind=='B':
                    assert len(w)==6
                    weight = w[B//2]
                else:
                    assert len(w)==1+classes.max()
                    weight = w[classes]
                low = dp.best((costs@weight)[back])
                if 3*low[-1]+low[short]>weight@cap:
                    continue
                found += 1
                assert kind=='O'
                print('Search',marked,u,v,len(w),flush=True)
                tried += test(dp,C,i,costs,back,w,classes,cap)
    assert set(bank)==seen and (total,len(seen),found)==(272,123,14)
    print('Uniform cases, marked cases, refined cases, lifted tuples',
          total,len(seen),found,tried,flush=True)
    return tried


def pack(a):
    # Each field is below 2^47. The guard bit tests a componentwise cap.
    assert not len(a) or 0<=int(min(a))<=int(max(a))<2**47
    return sum(int(t)<<(48*j) for j,t in enumerate(a))


def aggregate(dp, short, costs, back, w, classes, cap):
    k = len(w)
    order = np.argsort(classes)
    start = np.cumsum(np.r_[0,np.bincount(classes)[:-1]])
    size = np.bincount(classes)
    assert len(size)==k and size.min()>=1
    grouped = np.add.reduceat(costs[:,order],start,axis=1,dtype=np.int64)
    C = np.add.reduceat(cap[order],start)
    limits = np.r_[C, C.sum(), w@C].astype(np.int64)
    fees = np.column_stack((grouped, grouped.sum(1), grouped@w))[back]
    low = dp.best(fees)
    slack = limits - 3*low[2047] - low[short]
    assert (slack>=0).all()
    # Top-down upper bounds on the excess allowed in any used subtree.
    room = np.full_like(low,-1)
    room[2047] = room[short] = slack
    moves = [[] for _ in range(2048)]
    for parents, starts, end in reversed(dp.ranges):
        a = starts[0]
        u = np.repeat(parents, np.diff(np.r_[starts,end]))
        p,q = dp.p[a:end],dp.q[a:end]
        extra = low[p]+low[q]+fees[a:end]-low[u]
        assert extra.min()>=0
        remain = room[u]-extra
        ok = np.where((remain>=0).all(axis=1))[0]
        for side in (p,q):
            np.maximum.at(room,side[ok],remain[ok])
        for h in ok:
            moves[u[h]].append((p[h],q[h],a+h))
    # Each retained sum remembers all ways to split it.
    choices = [{} for _ in range(2048)]
    guard = pack([1]*(k+2)) << 47
    for m in range(1,2048):
        if room[m,0]<0:
            continue
        out = choices[m]
        if not m&(m-1):
            out[0] = []
            continue
        limit = guard + pack(low[m]+room[m])
        for a,b,e in moves[m]:
            v = pack(fees[e])
            for x in choices[a]:
                t = v+x
                for y in choices[b]:
                    h = t+y
                    if (limit-h)&guard==guard:
                        out.setdefault(h,[]).append((a,x,b,y,back[e]))
    return choices,limits


def lift_tuples(F,S,limits):
    # Select one short type and three full types with repetition.
    # Index all full types by the maximum amount available in each field.
    d = len(limits)
    def unpack(h):
        return tuple((h>>(48*j)) % (1<<48) for j in range(d))
    f = list(map(unpack,F))
    s = list(map(unpack,S))
    if not f or not s:
        return
    smallest = list(map(min,zip(*f)))
    table = []
    for column in zip(*f):
        bins = {}
        for i,x in enumerate(column):
            bins[x] = bins.get(x,0) | (1<<i)
        values = sorted(bins)
        h = [0]
        for v in values:
            h.append(h[-1] | bins[v])
        table.append((values,h))
    n = len(f)
    order = sorted(range(d),key=lambda j:int(limits[j])-3*smallest[j]-min(x[j] for x in s))
    def active(left, need, allowed):
        for t in order:
            xs,mask = table[t]
            allowed &= mask[bisect_right(xs,left[t]-need[t])]
            if not allowed:
                break
        return allowed
    limit = list(map(int,limits))
    for h,y in enumerate(s):
        rem = [a-b for a,b in zip(limit,y)]
        for i,x in enumerate(f):
            gap = [a-b for a,b in zip(rem,x)]
            start = active(gap,smallest,(1<<n)-(1<<i))
            while start:
                bit = start&-start
                j = bit.bit_length()-1
                other = active(gap,f[j],start)
                while other:
                    last = other&-other
                    yield S[h],F[i],F[j],F[last.bit_length()-1]
                    other -= last
                start -= bit



def generators(C, mark, cap):
    # Internal swaps of identically displayed child shapes, away from the mark.
    moves = []
    def visit(t):
        if type(t) is int:
            return '.', (t,)
        a,l = visit(t[0])
        b,r = visit(t[1])
        if a==b and mark not in l+r:
            p = list(range(11))
            for i,j in zip(l,r):
                p[i],p[j] = j,i
            moves.append(p)
        return '('+a+b+')', l+r
    visit(C)
    O = orders(C)[:512]
    idx = {t:i for i,t in enumerate(O)}
    idx.update({t[::-1]:i for i,t in enumerate(O)})
    assert len(idx)==1024
    perm = []
    for p in moves:
        u = np.array([idx[tuple(p[v] for v in t)] for t in O])
        assert sorted(u)==list(range(512)) and np.array_equal(cap[u],cap)
        perm.append(u)
    return perm


class Family:
    def __init__(self, values, permutations):
        buf = b''.join(x.to_bytes(512,'little') for x in sorted(values))
        v = np.frombuffer(buf, dtype=np.uint8).reshape(-1,512)
        self.entries = v.astype(np.int16)
        self.small = self.entries.min(0)
        self.n = len(v)
        self.all = (1 << self.n)-1
        self.row = self.entries.tolist()
        keys = {p.tobytes():i for i,p in enumerate(v)}
        maps = [[keys[z.tobytes()] for z in v[:,g]] for g in permutations]
        reps,seen = [],set()
        for i in range(self.n):
            if i in seen:
                continue
            reps.append(i)
            seen.add(i)
            stack = [i]
            while stack:
                p = stack.pop()
                for perm in maps:
                    j = perm[p]
                    if j not in seen:
                        seen.add(j)
                        stack.append(j)
        self.first = self.entries[reps]
        self.masks = [None]*512

    def ceiling(self, j, a):
        if a<0:
            return 0
        if a>=55:
            return self.all
        if self.masks[j] is None:
            # One bit per distinct profile, in the order of the entries.
            v = self.entries[:,j].tolist()
            b = [0]*56
            for i,h in enumerate(v):
                b[h] |= 1 << i
            for k in range(55):
                b[k+1] |= b[k]
            self.masks[j] = b
        return self.masks[j][a]


def no_match(families, cap):
    # Choose the first position with the largest symmetry reduction.
    i = max(range(4),key=lambda j:families[j].n//len(families[j].first))
    A = families.pop(i)
    B,C,D = sorted(families,key=lambda t:t.n)
    cmin,dmin = C.small.tolist(),D.small.tolist()
    for a in A.first:
        room = cap-a-B.entries
        slack = room-C.small-D.small
        live = np.where((slack>=0).all(axis=1))[0]
        if not len(live):
            continue
        for t,priority in zip(room[live].tolist(),np.argsort(slack[live],axis=1).tolist()):
            cm,dm = C.all,D.all
            for j in priority[:64]:
                cm &= C.ceiling(j,t[j]-dmin[j])
                dm &= D.ceiling(j,t[j]-cmin[j])
                if not cm or not dm:
                    break
            while cm and dm:
                bit = cm & -cm
                c = C.row[bit.bit_length()-1]
                cm -= bit
                possible = dm
                for j in priority:
                    possible &= D.ceiling(j,t[j]-c[j])
                    if not possible:
                        break
                if possible:
                    return False
    return True


def full_test(dp,C,i,costs,back,w,classes,cap):
    short = 2047-(1<<i)
    groups,limit = aggregate(dp,short,costs,back,w,classes,cap)
    F,S = list(groups[-1]),list(groups[short])
    tuples = list(lift_tuples(F,S,limit))
    print('Survivors',len(F),len(S),len(tuples),flush=True)
    if not tuples:
        return 0
    perm = generators(C,i,cap)

    @cache
    def packed_cost(index):
        return int.from_bytes(costs[index].astype(np.uint8).tobytes(),'little')

    @cache
    def recover(m,u):
        if m.bit_count()==1:
            return {0}
        profiles = set()
        for p,h,q,g,z in groups[m][u]:
            w0 = packed_cost(z)
            for x in recover(p,h):
                y = w0+x
                profiles.update(y+r for r in recover(q,g))
        assert profiles
        return profiles

    @cache
    def pool(m,u):
        return Family(recover(m,u),perm)

    for t,a,b,c in tuples:
        lists = [pool(short,t),pool(2047,a),pool(2047,b),pool(2047,c)]
        assert no_match(lists,cap)
    pool.cache_clear()
    recover.cache_clear()
    packed_cost.cache_clear()
    return len(tuples)

def equality(dp):
    # Verify the complementary-slackness information at the two tight markings.
    t = parse('((((01)(23))((45)6))((78)(9a)))')
    code = '((((..)(..))((..).))((..)(..)))'
    y = orders(t)[:512]
    B = np.array([abs(2*o.index(4)-10) for o in y])
    weight = WEIGHTS[3,B//2]
    assert weight.sum()==3840
    # Form the eight order classes directly from the swaps.
    generators0 = generators(t,4,B)
    group = []
    seen = set()
    for i in range(512):
        if i in seen:
            continue
        cur = [i]
        seen.add(i)
        for j in cur:
            for q in generators0:
                v = q[j]
                if v not in seen:
                    cur.append(v)
                    seen.add(v)
        group.append(cur)
    assert list(map(len,group))==[64]*8
    assert [int(B[x[0]]) for x in group]==[2,0,0,2,10,8,8,6]

    signs = (1-2*((np.arange(512)[:,None]>>np.arange(10))&1)).astype(np.int16)
    d,_ = dp.prices(indexed(code))
    _,pick,back = np.unique(np.ascontiguousarray(d).view('V20').ravel(),
                            return_index=True,return_inverse=True)
    back = back.ravel()
    rows = np.abs(d[pick]@signs.T).astype(np.uint8)
    fee = (rows@weight)[back]
    low = dp.best(fee)
    assert low[-1]==48960 and low[2031]==41760
    moves = [[] for _ in range(2048)]
    for j,(a,b) in enumerate(zip(dp.p,dp.q)):
        if low[a]+low[b]+fee[j]==low[a+b]:
            moves[a+b].append((a,b,back[j]))

    @cache
    def profiles(mask):
        if mask.bit_count()==1:
            return Counter({0:1})
        result = Counter()
        for a,b,k in moves[mask]:
            h = int.from_bytes(rows[k].tobytes(),'little')
            for x,n in profiles(a).items():
                for z,m in profiles(b).items():
                    result[x+z+h] += n*m
        return result

    for cell,trees,number in [(2047,4096,2048),(2031,1024,480)]:
        profile = profiles(cell)
        assert sum(profile.values())==trees and len(profile)==number
        totals = Counter()
        for v in profile:
            p = np.frombuffer(v.to_bytes(512,'little'),dtype=np.uint8)
            totals[tuple(map(int,p[group].sum(1)))] += 1
        expected = Counter()
        if cell==2047:
            for l,q in product(range(4),range(2)):
                a = 512+128*l+48*q
                b = 560+128*l-48*q
                expected[a,b,b,a,1120-128*l-112*q,1008-128*l+112*q,
                         1248-128*l-128*q,1120-128*l+128*q] = 256
        else:
            for l in range(3):
                expected[(504+128*l,)*4+(888-128*l,)*4] = 160
        assert totals==expected
        print('Minimum-price grafts, profiles, classes',trees,number,len(totals))
    profiles.cache_clear()

    # All four-leaf minimum-sum profiles against the comb upper tree.
    x = [(0,1,2,3),(0,2,3,1),(0,1,3,2),(0,3,2,1)]
    assert set(x)==set(orders((0,(1,(2,3))))[:4])
    assert [abs(3-2*z.index(2)) for z in x]==[1,1,3,1]
    f = [four_profile(z,x) for z in grafts((0,1,2,3))]
    h = [four_profile(z,x) for z in grafts((0,1,3))]
    assert min(map(sum,f))==14 and min(map(sum,h))==8
    full = [(6,2,4,2),(4,4,2,4),(4,2,6,2),(2,4,4,4)]
    short = [(3,1,3,1),(1,3,1,3)]
    assert sorted(v for v in f if sum(v)==14)==sorted(full)
    assert sorted(v for v in h if sum(v)==8)==sorted(short)
    good = []
    for j,z in enumerate(short):
        for counts in product(range(11),repeat=4):
            if sum(counts)!=10:
                continue
            val = tuple(a+sum(n*p[i] for n,p in zip(counts,full)) for i,a in enumerate(z))
            if val==(41,41,25,41):
                good.append((j,counts))
    assert good==[(0,(0,9,0,1)),(1,(0,9,1,0)),(1,(1,8,0,1))]


PRICES = """((((((..)M).).)((..).))((..).)) 33 33 B 0 0 851064 2804189 5000000 0
((((((.M).)(..))(..))(..))(..)) 33 33 B 0 0 0 10000000 0 1478537
((((((.M).)(..))(..))(..))(..)) 39 31 B 0 3 0 0 0 10
((((((.M).).).)((..).))((..).)) 33 33 B 0 0 1811111 0 2500000 0
((((((.M).).).)((..).))((..).)) 39 31 B 0 5928708 642419 5069513 0 10000000
((((((.M).).).)((..).))((..).)) 41 25 B 0 6452033 1440888 5445178 0 10000000
(((((..)(.M)).)((..).))((..).)) 33 33 B 41384 0 2591087 0 4425435 10000000
(((((..)(.M)).)((..).))((..).)) 39 31 B 89286 3607143 0 0 500000 10000000
(((((..)(.M)).)((..).))((..).)) 41 25 O 70209796 31431417 21601044 99401254 0 0 0 0 0 0 0 0 19361263 0 0 0 0 0 0 0 0 0 78877142 0 29394029 100000000 0 0 0 0 0 60648539 0 47687000 0 0 0 0 0 0 89921686 0 82261367 37840927 0 0 0 0 0 17931743 0 0 0 0 0 0 99405873 0 0 0 0 75312886 32281947 0
(((((..)(.M)).)(..))((..)(..))) 33 33 O 40520298 0 0 0 100000000 0 0 0 57564743 0 0 0 0 0 0 37305674
(((((..)(.M)).)(..))((..)(..))) 39 31 O 40520298 0 0 0 100000000 0 0 0 57564743 0 0 0 0 0 0 37305674
(((((..)(.M)).)(..))((..)(..))) 41 25 O 100000000 0 0 0 42750288 0 17715648 60488221 54068256 0 60215211 0 59640744 0 0 53493790
(((((..)(.M)).).)(((..).)(..))) 41 25 B 10000000 0 1931597 5598152 5124830 2433952
(((((..).)(..))((.M).))((..).)) 41 25 B 2322443 0 2322443 0 0 5000000
(((((..).)(.M))((..).))((..).)) 33 33 B 0 0 4168523 0 0 10000000
(((((..).)(.M))((..).))((..).)) 39 31 B 0 0 4168523 0 0 10000000
(((((..).)(.M))((..).))((..).)) 41 25 O 0 0 0 271411 0 0 52007087 0 91473032 21235186 0 55129205 24643829 94643985 62378497 15513030 0 0 0 36300714 0 0 0 0 0 0 0 0 0 0 0 0 0 0 40531570 0 0 0 0 0 0 0 100000000 0 46193202 0 39412638 0 0 0 33428690 0 0 0 89613476 0 49984736 0 0 0 53284664 0 0 0
(((((..).)(.M))(..))((..)(..))) 33 33 B 0 0 0 7169811 0 10000000
(((((..).)(.M))(..))((..)(..))) 39 31 B 0 0 0 7169811 0 10000000
(((((..).)(.M))(..))((..)(..))) 41 25 B 2598716 4890099 0 7313752 0 10000000
(((((..).)(.M)).)(((..).)(..))) 41 25 B 2334020 0 0 8261709 9814720 10000000
(((((..).).)((..)M))(((..).).)) 41 25 O 0 79707906 100000000 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 2170785 0 28967532 31118141 0 0 0 0 0 0 39355366 0 59198909 58013031 0 0 26488352 16242288 0 24688302 0 50351653 38541022 40243049 0 17290961 75269193 10422019 0 0 0 13460966 0 47022647 0 1879688 39375426 0 0 0 0 0
(((((..).).)((..)M))((..)(..))) 41 25 O 0 0 81120665 0 66490401 52471587 0 0 14127627 10715284 70008311 84710893 100000000 0 76325128 41078310
(((((..).).)((.M).))(((..).).)) 33 33 B 0 0 0 0 0 1
(((((..).).)((.M).))(((..).).)) 39 31 B 0 0 0 0 0 1
(((((..).).)((.M).))(((..).).)) 41 25 O 0 0 10252505 0 0 0 0 0 0 0 0 0 90758374 0 0 42715289 0 100000000 0 5037277 71642515 23571660 68858524 0 43910405 0 88104156 13721377 0 34055075 0 62068985 0 0 55269247 31382240 2043439 0 0 0 0 0 0 0 0 0 0 21805403 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 47374529 0 0 56744369 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 52545554 4024515 0 0 0 0 0 42276727 35637916 0 0 0 0 0 0 0 0 0 0 0 0 0 0
(((((..).).)((.M).))(((..).).)) 43 21 B 0 10000000 0 0 7234848 6666667
(((((..).).)((.M).))((..)(..))) 33 33 B 0 0 0 0 0 1
(((((..).).)((.M).))((..)(..))) 41 25 O 8787346 0 0 0 84856473 25336848 29291154 80902168 0 0 0 97275923 0 0 0 0 0 0 0 100000000 0 0 0 0 14323374 0 0 0 0 0 0 0
(((((..).).).)(((..).)((.M).))) 41 25 B 0 0 3042169 0 0 10000000
(((((..).)M)((..).))(((..).).)) 39 31 B 0 1 0 0 0 1
(((((..).)M)((..).))(((..).).)) 41 25 B 0 1 0 0 0 1
(((((..).)M)(..))(((..).)(..))) 41 25 O 0 0 34378390 0 0 2505254 0 19704970 44033781 1970344 68924903 0 53975018 63254073 31004285 0 46322463 43589655 3516008 87323006 42734653 100000000 0 46027745 3749938 0 14237928 19487629 0 22038397 15363009 6128013
(((((..)M)(..))((..).))((..).)) 33 33 B 0 0 197971 0 0 400000
(((((..)M)(..))((..).))((..).)) 39 31 O 0 0 0 0 58969587 39234358 26914742 0 0 0 36222475 0 0 28202759 60698113 0 0 0 41631084 0 79123438 0 0 0 0 0 100000000 0 0 0 0 0
(((((..)M)(..))((..).))((..).)) 41 25 O 0 0 0 0 60092221 51124013 0 0 0 9701345 48629285 0 0 4201681 22761808 23483455 0 0 28299203 0 100000000 0 0 0 0 0 76920757 0 668807 0 0 0
(((((..)M)(..))((..).))((..).)) 43 21 B 0 0 4642857 5000000 0 0
(((((..)M)(..))(..))((..)(..))) 33 33 O 0 12500000 0 779877 0 8172232 0 0
(((((..)M)(..))(..))((..)(..))) 39 31 O 0 2 0 0 0 1 0 1
(((((..)M)(..))(..))((..)(..))) 41 25 O 0 100000000 60784314 0 65686275 14705882 0 80392157
(((((..)M)(..))(..))((..)(..))) 43 21 O 85646217 2574642 0 100000000 7608384 88710634 84539877 0
(((((..)M)(..)).)(((..)(..)).)) 41 25 B 0 0 1988967 0 3107322 5000000
(((((..)M)(..)).)(((..).)(..))) 41 25 B 0 1288411 3617220 0 4214489 10000000
(((((..)M).)((..).))(((..).).)) 33 33 B 2430258 1417611 0 0 0 5000000
(((((..)M).)((..).))(((..).).)) 39 31 B 7060634 877919 0 0 0 10000000
(((((..)M).)((..).))(((..).).)) 41 25 B 2430258 1417611 0 0 0 5000000
(((((..)M).)((..).))(((..).).)) 43 21 B 5786193 3220361 0 0 2024787 10000000
(((((..)M).)((..).))((..)(..))) 33 33 B 5349933 3991220 0 0 3332372 10000000
(((((..)M).)((..).))((..)(..))) 39 31 B 3428705 2183456 0 0 2259449 5000000
(((((..)M).)((..).))((..)(..))) 41 25 B 5342346 5068851 3017636 0 5480049 10000000
(((((..)M).)(..))(((..)(..)).)) 41 25 B 0 8682075 9700071 0 0 10000000
(((((..)M).)(..))(((..).)(..))) 39 31 B 0 125969 0 0 0 2000000
(((((..)M).)(..))(((..).)(..))) 41 25 O 0 0 0 0 47742090 64031664 100000000 55813226 35879566 49340611 7141501 0 0 59077446 64829333 4352985 14019459 0 0 0 7939171 0 84790545 43818737 0 0 0 89244761 45855656 0 0 45855656
(((((.M).)(..))((..).))((..).)) 33 33 B 0 0 4165721 0 0 10000000
(((((.M).)(..))((..).))((..).)) 39 31 O 61777127 41335835 74991881 0 0 0 0 0 0 0 0 0 0 0 0 0 4662642 70769372 26542061 32291207 0 0 0 0 0 0 0 0 24755525 0 0 0 0 100000000 0 0 0 0 0 0 0 0 42394970 0 0 0 73068423 48171989 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 59272117
(((((.M).)(..))((..).))((..).)) 41 25 O 45995629 67323567 49016081 57078699 0 0 0 0 0 0 0 0 0 0 0 0 0 7594191 1856836 0 79818748 0 33696024 0 0 46794904 32672320 13585893 0 0 0 0 0 67251291 0 0 0 12603290 0 0 0 0 0 9628323 0 0 0 81419776 0 76116474 0 0 0 29613860 0 0 0 0 0 20324678 0 35497129 0 100000000
(((((.M).)(..))((..).))((..).)) 43 21 B 0 647155 753641 0 0 2000000
(((((.M).)(..))(..))(((..).).)) 41 25 B 111111 4888889 2555556 0 0 10000000
(((((.M).)(..))(..))((..)(..))) 33 33 O 4 0 0 0 0 0 0 0 2 0 0 0 1 0 0 1
(((((.M).)(..))(..))((..)(..))) 39 31 O 4 0 0 0 0 0 0 0 2 0 0 0 1 0 0 1
(((((.M).)(..))(..))((..)(..))) 41 25 O 100000000 0 0 0 0 0 37895928 55898513 2327085 0 26551390 68018746 96897220 0 0 0
(((((.M).)(..))(..))((..)(..))) 43 21 O 0 0 23076923 100000000 98076923 0 25000000 0 86538462 0 36538462 0 23076923 0 0 100000000
(((((.M).)(..)).)(((..)(..)).)) 41 25 O 100000000 48529863 0 0 0 33670291 0 36548692 5109573 0 0 0 68230765 0 0 0 0 0 6461983 55243497 0 56738228 0 45077790 15848189 51373299 0 29973290 0 0 0 0
(((((.M).)(..)).)(((..).)(..))) 39 31 B 2995663 0 0 0 10000000 7527571
(((((.M).)(..)).)(((..).)(..))) 41 25 O 26097547 63279152 50325498 54341477 0 0 0 0 0 0 0 0 39676782 64145264 0 0 0 0 60503468 0 0 0 0 0 53556952 2894738 0 0 283830 0 0 0 0 0 0 29083976 77315647 0 1074954 0 0 0 0 0 20510558 0 0 29639706 0 21384873 0 50848165 0 0 0 22735824 0 43602816 0 0 6908027 0 0 100000000
(((((.M).).)((..).))(((..).).)) 33 33 B 0 1174427 0 0 0 10000000
(((((.M).).)((..).))(((..).).)) 39 31 B 3333333 0 0 0 0 10000000
(((((.M).).)((..).))(((..).).)) 41 25 O 86144482 48058404 26634174 50280937 30919365 79499010 100000000 4127354 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 30907407 0 0 0 0 0 33223029 0 36058486 0 0 0 0 52139171 0 0 0 0 0 0 0 0 0 63207235 0 0 0 0 0 0 42835205 0 0 0 0 0 54185467 0 0 0 0 0 4115293 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 11610789 0 0 0 0 0 0 0 0 0 0 36416959 27291150 0 0 0 0 0 0 0 0 0 3371802 0 0 0 0 0 0 55683378 0 0
(((((.M).).)((..).))(((..).).)) 43 21 B 0 9275362 0 0 10000000 7101449
(((((.M).).)((..).))((..)(..))) 33 33 B 0 3090909 0 0 0 10000000
(((((.M).).)((..).))((..)(..))) 39 31 B 0 3090909 0 0 0 10000000
(((((.M).).)((..).))((..)(..))) 41 25 B 0 1 0 0 0 4
(((((.M).).)(..))(((..)(..)).)) 41 25 O 100000000 79445029 0 0 0 0 0 0 65400805 0 4714939 10292222 0 33462001 0 47501734 3322442 0 0 88657866 0 0 0 81580256 41379195 10010391 11730010 50874305 68666803 0 0 0
(((((.M).).)(..))(((..).)(..))) 39 31 B 731763 0 0 315573 0 10000000
(((((.M).).)(..))(((..).)(..))) 41 25 O 39116967 100000000 76956181 87680915 0 0 0 0 0 0 0 0 25520130 0 0 0 50374225 0 0 45644567 0 10511428 3074790 0 56901825 0 8737456 0 34257586 0 0 0 0 0 0 0 0 52156197 9605010 30379511 0 0 0 0 0 26395683 33832321 90822875 0 0 0 0 48642963 47375830 0 0 1815387 10004589 0 57597488 67602077 0 0 27617556
((((..)(..))((..)M))(((..).).)) 41 25 O 0 100000000 0 77343436 0 81396138 0 0 89253235 7676920 0 0 90803308 0 30889558 40116552
((((..)(..))((..)M))((..)(..))) 33 33 B 0 0 0 0 0 1
((((..)(..))((..)M))((..)(..))) 39 31 B 0 0 0 0 0 1
((((..)(..))((..)M))((..)(..))) 41 25 O 50000000 0 21111111 28888889
((((..)(..))((..)M))((..)(..))) 43 21 O 50000000 0 21111111 28888889
((((..)(..))((.M).))(((..).).)) 33 33 B 0 0 0 0 0 1
((((..)(..))((.M).))(((..).).)) 41 25 O 84856473 25336848 29291154 80902168 0 0 0 0 0 100000000 97275923 14323374 0 0 0 0 0 0 0 0 0 0 0 8787346 0 0 0 0 0 0 0 0
((((..)(..))((.M).))((..)(..))) 33 33 B 0 0 0 0 0 1
((((..)(..))((.M).))((..)(..))) 39 31 B 0 0 0 0 0 1
((((..)(..))((.M).))((..)(..))) 41 25 O 73333333 0 100000000 0 0 0 0 26666667
((((..)(..))((.M).))((..)(..))) 43 21 O 42222222 0 100000000 0 0 0 29166667 28611111
((((..)(..))(..))(((..)M)(..))) 41 25 B 0 0 0 0 0 1
((((..)(..))(..))(((.M).)(..))) 41 25 B 0 0 0 1 0 2
((((..)(..))(.M))(((..)(..)).)) 41 25 B 0 0 0 0 0 1
((((..)(..))(.M))(((..).)(..))) 33 33 B 0 0 0 0 0 1
((((..)(..))(.M))(((..).)(..))) 41 25 B 0 2208259 0 0 0 10000000
((((..)(..))(.M))(((..).)(..))) 43 21 B 0 2208259 0 0 0 10000000
((((..)(..)).)(((..)(.M))(..))) 39 31 B 0 0 0 0 0 1
((((..)(..)).)(((..)(.M))(..))) 41 25 O 92031316 100000000 0 0 0 0 23470655 0 36785675 0 0 54426195 80994315 0 0 33252209
((((..)(..)).)(((..).)((..)M))) 33 33 B 0 0 0 0 0 1
((((..)(..)).)(((..).)((..)M))) 39 31 B 0 0 0 0 0 1
((((..)(..)).)(((..).)((..)M))) 41 25 B 2517857 0 0 0 0 10000000
((((..)(..)).)(((..).)((..)M))) 43 21 B 7 0 0 13 0 40
((((..)(..)).)(((..).)((.M).))) 33 33 B 0 0 0 0 0 1
((((..)(..)).)(((..).)((.M).))) 39 31 B 0 0 0 0 0 1
((((..)(..)).)(((..).)((.M).))) 41 25 O 80515474 53705369 82006799 100000000 0 0 0 0 50244029 30760250 0 0 14942123 0 0 0 0 0 8666456 26723137 0 0 5442241 20675252 30642651 7208624 0 0 0 0 20263394 32424028
((((..)(..)).)(((..).)((.M).))) 43 21 O 18121509 100000000 34226191 39494283 0 0 0 0 27216341 74337069 0 22590915 78066361 0 15801639 0 79920069 0 0 7973178 26756158 0 15833158 2314954 29684425 0 0 0 0 0 32158266 4789332
((((..)(.M))((..).))(((..).).)) 33 33 B 0 1204969 0 0 0 2000000
((((..)(.M))((..).))(((..).).)) 39 31 B 0 1204969 0 0 0 2000000
((((..)(.M))((..).))(((..).).)) 41 25 B 775558 2006463 0 0 0 5000000
((((..)(.M))((..).))((..)(..))) 33 33 B 0 5299861 0 0 0 10000000
((((..)(.M))((..).))((..)(..))) 39 31 B 0 5299861 0 0 0 10000000
((((..)(.M))((..).))((..)(..))) 41 25 O 96219130 100000000 0 0 0 0 0 0 59602328 0 19296390 0 46259372 0 0 77430311
((((..)(.M))((..).))((..)(..))) 43 21 B 3333333 3333333 3333333 0 0 10000000
((((..)(.M))(..))(((..).)(..))) 33 33 B 0 0 0 0 0 1
((((..)(.M))(..))(((..).)(..))) 39 31 B 103635 0 0 898022 0 5000000
((((..)(.M))(..))(((..).)(..))) 41 25 O 13234824 82427635 100000000 52199737 0 0 0 0 0 0 0 0 25396217 6221032 15808625 15808625 52369006 7516882 0 57031417 0 0 42973336 23926345 0 0 29942944 29942944 5609702 5609702 51987339 4187076
((((..)(.M))(..))(((..).)(..))) 43 21 O 39223496 42636290 0 0 33588254 0 74233328 100000000 15038281 35675057 0 0 0 0 44420292 5747357 0 8463846 75707465 12564288 0 66288601 0 59160615 48912277 24150195 0 0 23648151 59942988 0 0
((((..).)((..).))(((..).)(.M))) 41 25 B 0 0 0 0 0 1
((((..).)((..).))(((.M).)(..))) 41 25 B 0 0 465587 0 0 2500000
((((..).)((..)M))(((..).)(..))) 33 33 B 0 0 0 0 0 1
((((..).)((..)M))(((..).)(..))) 39 31 B 0 0 0 0 0 1
((((..).)((..)M))(((..).)(..))) 41 25 O 0 0 0 0 0 0 0 0 51295879 0 0 0 0 0 39732845 0 0 51795947 27338681 27229003 30468238 100000000 71559345 62050076 60693151 67781916 7283061 57565912 0 0 0 0
((((..).)((..)M))(((..).)(..))) 43 21 O 25633471 0 0 0 0 35238656 0 353565 29110194 3241014 0 0 0 0 100000000 13140837 0 77195050 0 63700648 61166765 73659399 25633471 73659399 0 63700648 3241014 67943430 0 0 61520330 13140837
((((..).)((.M).))(((..).)(..))) 33 33 B 0 0 0 0 0 1
((((..).)((.M).))(((..).)(..))) 39 31 B 0 0 0 0 0 1
((((..).)((.M).))(((..).)(..))) 41 25 O 39960071 15838228 77937259 60236407 7435171 88126720 77805510 100000000 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 11267149 0 2739159 8527990 28711318 0 0 0 0 0 0 0 14519193 39510274 19197046 25087610 5099923 0 29245070 38732674 0 35586235 0 0 0 0 1423429 0 0 0 0 0 548924 17569102 33461640 16382123
((((..).)((.M).))(((..).)(..))) 43 21 O 38540731 97034501 88621447 25169445 15676353 94472053 54892266 21274765 0 0 0 0 0 0 0 0 0 42362189 28167035 0 0 0 0 0 0 27056510 0 23791474 0 34718551 30267534 0 40425715 27556074 0 0 0 54988561 0 6514665 499563 0 97947329 17916685 0 27556074 34885263 72495996 0 0 100000000 46420064 93571631 30228099 27365410 0 0 0 9639389 0 0 98110524 0 0
"""

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    column_test()
    example()
    all_grids()
    equality(Splits())
    assert screen(Splits(), PRICES, full_test)==356
    print('Four by eleven with one hole, maximum minimum crossings 401')
```
