# A 1,792-leaf tanglegram with 800,082 unavoidable crossings

The two trees in [object.json](object.json) have **minimum 800,082** over
all child orders. Consequently $\gamma(1792)\ge 800082$. The interval
in [claim.json](claim.json) is for this one pair. The unrestricted maximum
remains open.

Relative to the 1,792-leaf construction in [gearashi's PR #1362](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1362),
two changes save six units of signed agreement, or three crossings.
The eight-row sections below also give sharp switching bounds for two
infinite families of widths. Those bounds are separate from the computation.

| Construction | 8 × 112 score | 16 × 56 score | Total signed maximum | Minimum crossings |
|---|---:|---:|---:|---:|
| #1362, larger witness | 250 | 196 | 4,578 | 800,079 |
| Change the eight-row panel | 248 | 196 | 4,576 | 800,080 |
| Change both panels | 248 | 192 | 4,572 | **800,082** |

## Reproduction

Run `python3 -I run.py` with assertions enabled, Python 3.12 and NumPy.
Allow a minute on one core and 2 GB of memory. The program reads no
files, uses no network, and requires neither search software nor a seed.
The first three JSON records are switching histograms, followed by two
controls and the new witness. The latter contains both Newick trees,
the identity matching, optimal orders, component sizes and scores. The
last line is `{"interval": ["800082", "800082"]}`.

For the nested pairs in `object.json`, strip the final semicolon of each
Newick string and change parentheses to square brackets. Leaves with equal
integer labels are matched. The repository's separate general-purpose
checker enumerates up to 32 leaves, so the 1,792-leaf cell and the proof
of the component calculation require maintainer review.

## The two trees

Label a 14 × 128 grid by $128i+j$, starting at zero. The left tree
groups rows according to `ROW_TREE`. The right tree recursively bisects
the ordered columns. Within column $j$ use `COLUMNS[j % 64]` on the row
indices. These words use hexadecimal digits to push a leaf and a dot to
join the last two stack entries in order. The row tree and column grafts
come from [brownjasonlee #1354](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1354),
building on [#1348](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1348).

Inside each left row, begin with the 128 labels in order. On a list of
length $2s$, take one $s$-bit mask. From pair $2k,2k+1$ send the entry
at position $2k+\mathrm{bit}_k$ to the first child and the other entry
to the second. Preserve pair order. Use one stream per $s$, consuming
masks in row order, first child before second. `make_pair` specifies all
seven streams.

* For $s=8$, use the words 0 through 127 in order, excluding
  3, 6, 9, 12, 50, 53, 56, 63, 74, 81, 84, 95, 97, 100, 111 and 122.
  I found this deletion set with a binary linear program bounding all
  128 sign sums at once.
* For $s=16$, use the Walsh rectangle with entry
  $(-1)^{\operatorname{popcount}(a\,\&\,b)}$. In bit order the rows $a$
  are 0, 1, 2, 3, 4, 5, 8, 9, 16, 17, 30, 31, 32, 34, 36, 39. Take
  columns $b$ in order from 0 through 63 except 0, 2, 4, 6, 32, 34,
  36, 38. Bit one denotes a negative sign. I searched spanning row
  sets in binary dimension six up to affine equivalence and tested
  deletions of affine three-dimensional flats. No optimality of this
  rectangle or completeness of the search is needed.

## Why the computed minimum is exact

Start with the displayed child orders. A sign at each fork keeps or
reverses its order. A pair of labels changes relative order on either
shore precisely when its lowest common ancestor on that shore is flipped.
For left children $U,V$ and right children $W,Z$, the corresponding
entry of the signed matrix is

$$
 A_{ij}=|U\cap W|\,|V\cap Z|-|U\cap Z|\,|V\cap W|.
$$

Each product counts one of the two order relations for pairs with these
ancestors. The unsigned sum of both products over all entries must be
$\binom{1792}{2}=1604736$. The program checks this. It counts
intersections as rectangles in the permutation of the two leaf orders
using a two-dimensional prefix sum. The two sign vectors $x,y$ give
agreements minus crossings equal to $x^T A y$.

The support graph has a vertex for each sign and an edge for each
nonzero entry. Its connected components share no signs, so their maxima
add. An isolated sign is irrelevant. In a component, transpose if needed
to put the shorter shore first. For fixed $x$ the exact optimum over
$y$ is $\sum_j |(x^T A)_j|$, attained by the column signs.

| Smaller × larger shore | Number of components | Maximum per component |
|---|---:|---:|
| 1 × 896 | 2 | 896 |
| 2 × 448 | 1 | 448 |
| 4 × 224 | 1 | 336 |
| 8 × 112 | 1 | 248 |
| 12 × 768 | 1 | 1,200 |
| 14 × 64 | 1 | 200 |
| 16 × 56 | 1 | 192 |
| 28 × 32 | 1 | 156 |

Global reversal fixes one sign without loss. Only the last block needs a
larger reduction. For each column $v$ form the coordinatewise product
$s=v\odot A_{:,0}$. The program checks that multiplying every column by
$s$ preserves the entire column multiset. Thus replacing $x$ by $s\odot x$
preserves the score, as does using $-s$. Across these actions, the
program checks all $2^6$ projections onto six selected coordinates occur.
For each $x$ there is therefore an action making all six positive. The
remaining $2^{22}$ assignments are all tested. In every block the free
signs are split between two tables and all pairs of rows are combined
in batches. No rounded bounds or heuristic pruning enter the maximum.

All matrix arithmetic is signed 64-bit integer arithmetic. Each prefix
count is at most 1,792, each raw product at most $1792^2$, and the sum
of the absolute entries of $A$ is at most 1,604,736 by the pair
partition. This also bounds absolute partial signed sums including
dot products. Python integers handle the masks and combinatorial counts.
The program checks a maximizing assignment, reconstructs both leaf
orders and independently counts inversions. Hence the exact minimum is

$$
 (1604736-4572)/2=800082.
$$

## Two sharp eight-row switching bounds

For any multiset of $w$ sign columns $m$ of height eight set
$T(x)=\sum_m |x\cdot m|$. Minimize $\max_x T(x)$ over all such multisets.
The minimum is **$248+280k$ for $w=112+128k$** and
**$126+280k$ for $w=56+128k$**, for every integer $k\ge0$.

Identify opposite sign vectors and choose representatives with eighth
coordinate positive. There are 128 classes. Each full set of columns
adds 280 to every score, by counting signs. The width-112 set above
and the width-56 set `HALF` of #1362 attain the two base values, as
`panel_checks` verifies. This proves the upper bounds.

For the converse subtract $k$ copies of every class from its multiplicity,
obtaining possibly signed **integer** weights $m(u)$ of total $w_0=112$
or $56$. Write $T$ below for the resulting score, shifted down by $280k$.
Its mean is $280w_0/128$. Every value is even. Modulo four a summand
$|x\cdot u|$ is 2 if the products of the eight coordinates of $x$ and
$u$ differ, and 0 otherwise. Since $w_0$ is even, $T$ has constant
residue modulo four.

Let $H$ sum over the eight neighbors obtained by flipping one coordinate,
and put $A=2I+H$ in this section only. For $f(x)=|x\cdot u|$, counting
flips gives $Af=8f+16\,\mathbf 1_{f=0}$. Thus for $d=(M-T)/4$,

$$
 Ad=10M/4-2T-4z,\qquad
 z(x)=\sum_{u:\,x\cdot u=0}m(u).
$$

At width 112 the mean is 245. A maximum below 248 must be $M=246$.
Then $d$ is nonnegative integral of mass 32. Every $Ad$ is nonnegative
and 3 modulo four. Its mass would be at least $3\cdot128$, whereas it
is $10\cdot32$. This is impossible.

At width 56 the mean is 122.5. A maximum below 126 must be $M=124$.
Now $d$ is nonnegative integral of mass 48 and $Ad$ is 2 modulo four.
Consequently $b=(Ad-2)/4$ is nonnegative integral of mass 56.

For $i\ne j$ put $r_{ij}=\sum_u m(u)u_i u_j$ and let
$e=\sum_u m(u)\prod_i u_i$. The sums of $|x\cdot u|$ against $x_i x_j$
and $\prod_i x_i$ over the 128 classes are respectively
$40u_i u_j$ and $-40\prod_i u_i$. This follows by replacing $x$ by
$x\odot u$ and counting signs, also checked in `panel_checks`.
These characters have eigenvalues 6 and $-6$ for $A$, by counting which
coordinate flips change them. Symmetry of $A$ gives

$$
 \sum_x b(x)x_i x_j=-15r_{ij},\qquad
 \sum_x b(x)\prod_i x_i=-15e.
$$

Since $b$ has mass 56, the even integers $r_{ij},e$ have magnitude at
most two. Also $e$ is a multiple of four, since $T$ is 0 modulo four
and the signed count of negative-product columns is even. Hence $e=0$.
Partition the eight rows by their products across the original columns.
Within a class $r_{ij}$ is divisible by four, so it vanishes. Across
classes it is 2 modulo four, hence $\pm2$. Subtracting full sets did
not change these pair sums. If both classes occur, take four rows in
the larger class and one in the other. In the inner product weighted by
$b$, the first four coordinate functions are orthogonal of squared
norm 56 and each has inner product of magnitude 30 with the fifth.
Bessel's inequality would give $4\cdot30^2\le56^2$, a contradiction.
Thus all $r_{ij}=0$.

Fix $x$. Let $h_j$ sum the shifted multiplicities at projective
distance $j$ from $x$, taking the smaller Hamming distance to $x$ and
$-x$. From $e=0$ and the zero pair sums we get

$$
 h_0+h_2+h_4=h_1+h_3=28,\qquad
 64h_0+36h_1+16h_2+4h_3=8\cdot56.
$$

The second equation expands $\sum_u m(u)(x\cdot u)^2$. Hence
$h_2=21-4h_0-2h_1$, $T=140-8h_0-4h_1$ and $z=h_4=7+3h_0+2h_1$.
Substitution gives $d=Am-4$ and $Ad=4m+2$. In particular $m=b\ge0$
even after the initial subtraction. The two identities give
$Hm=5-Hd/2\le5$. If $d(x)\ge3$, then each neighbor $y$ has
$Ad(y)\ge3$, forcing $m(y)\ge1$ and $Hm(x)\ge8$. So $d\le2$.
Finally,

$$
 \sum d^2=\sum m\,Ad-4\sum d=4\sum m^2+112-192\ge144,
$$

because $m$ is nonnegative integral of mass 56. This contradicts
$\sum d^2\le2\sum d=96$. This completes the proof for both widths.

## Credit

The grid and component approach follows [darbybailey-3](https://github.com/darbybailey/left-to-solve-biology/tree/981f0a6d1887cacadcfc5f6b5c7aaff451beeef8/evidence/tanglegram-maximum-crossing-number/darbybailey-3)
and [#184](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/184).
The masks and controls build on #1348, #1354 and #1362 as detailed
above, and the Walsh seed in [PengbiaoXuEPFL #1215](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1215).
The eight-row proof builds on the width-28 argument in #1354.
For the connection with switching see [Czabarka, Liu and Székely](https://doi.org/10.37236/12194).
