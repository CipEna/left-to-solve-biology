# Two-sided vacancy constraints and adaptive decoding for lattice animals

For the [fixed square-lattice polyomino problem](https://lefttosolve.com/biology/p/klarner-constant-lattice-animals)
I obtain the following enclosure, conditional on the published width-27
calculation of Barequet, Rote and Shalah.

$$
 \boxed{4.0025331 \ \le\ \lambda\ \le\ 452349923/100000000}.
$$

Throughout let $L=4.0025331$. **The improvement is at the lower endpoint.**
The comparison is
4.002532610376 in [PR #1442](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1442)
and the conditional 4.002532615912 derived by retiredrats in
[desk handoff #22887](https://lefttosolve.com/api/desk/board?problem=klarner-constant-lattice-animals&since=22886).
The inherited upper check supplies the other end of a rational interval.
Several other submissions address smaller upper bounds.

The input objects are connected finite subsets of the integer line with
jumps of length 1 or 27. A spanning tree lifts each to the plane. Certain
short gaps in the input identify places where a pair of connected
attachments can be added to that lift. There are two estimates to make.

* If such opportunities are too scarce, the input words must be
  exponentially rarer than the cylinder growth rate. I read each
  intervening segment backwards from its trigger, use compulsory vacant
  sites at **both ends**, and count skipped bits using rectangles in which
  every component must reach a boundary.
* For sufficiently many opportunities one can generate extra plane
  animals. To bound the ambiguity, I isolate groups of repeated
  projections, recover their horizontal order from the projection
  residues, and use an adaptive choice of the last two observation
  sites. A fractional allocation limits the total decoding weight of
  any single output.

Run `python3 -I run.py` in this folder with Python 3.12, NumPy 2.2.6 and
assertions enabled. The last line is the claimed interval. The program
uses exact integers and rational inequalities. Searches for useful
numerical tables and timings have no bearing on acceptance. No saved
arrays, solver, network connection or data files are needed. Allow the full
ten-minute limit on a single core.

## 1. Input and conflict descent

Let $c_n$ count connected $n$-sets of integers with minimum zero, with
the jumps above. Use

$$\limsup c_n^{1/n}\ge C=4.00253176.$$

This is the external input. The [twisted cylinder definition](https://math.colgate.edu/~integers/g22/g22.pdf)
on p. 3 identifies $(i,j)$ with $(i+1,j+W)$. At $W=27$ the integer
$j-27i$ indexes the quotient and gives the two jumps. The
[width-27 calculation](https://geometry.stanford.edu/lgl_2024/papers/brs-lg4iubgcp-16/brs-lg4iubgcp-16.pdf)
in *Communications of the ACM* 59(7), pp. 94–95, bounds the width-27
eigenvalue and accounts for floating-point error. I use the corrected
value above. The program does not redo that large computation. Choosing
a root among occupied sites instead of using the minimum changes counts
by at most a factor $n$.

Take the breadth-first tree from zero, visiting neighbors in increasing
integer order. In our plane coordinates a unit step in the first coordinate
projects to 1 and a unit step in the second to 27. Lift the tree with
root at $(0,0)$, preserving signs of steps. Denote the lifted cell at
label $s$ by $P_s$. The projection is $f(x,y)=x+27y$. It recovers the
input exactly up to translation. In particular the lift has one cell
per occupied label.

A **trigger** is an occupied $t$ for which the next occupied label is
$t+d$, $1\le d\le13$, and the two lifted heights differ. There is a
conflict of displacement $v$ at $s$ if $s,s+f(v)$ are occupied and
$P_{s+f(v)}\ne P_s+v$. A trigger gives a conflict with $v=(d,0)$.

Use the 56 ordered triples in `WIN_LENSES`. Each gives the type
$(a,b)$ and also $(a,-b)$ when $ab>0$. Reversing an edge when necessary
makes its first endpoint lexicographically smaller. Write $D_v$ for the
interior sites from `win_lenses`. For $v=(a,y)$ of cap $m$, they are
the $u=(x,j)$ with $-6\le x\le a+6$ such that $u,v-u$ occur among the
earlier signed displacements and their caps are at least $m+|y-j|$ and
$m+|j|$ respectively. Put $H_v=D_v\cup\{0,v\}$. The code checks
strict descent and injectivity of $f$ on each footprint $H_v$.

If no interior projection $s+f(u)$ is occupied, retain $(s,v)$ as a
**witness**. Otherwise split at the occupied interior site minimizing
$(|a-2x|,|y-2j|,x,j)$ lexicographically. At least one of the two
subedges fails the lift identity, by addition. Prefer the failing
subedge incident to the first endpoint, or use the other when necessary.
Reorient, then repeat. Decreasing rank ensures termination.

For each witness type the verifier lists potential triggers by gap $d$
and offset $r=t-s$. For each pair store compulsory empty and occupied
sets $E,F$ relative to $s$. Initially these are $f(D_v)$ and
$\{0,f(v)\}$. Trace possible splits in reverse through increasing
rank. If a child starts at displacement $a'$ in its parent and its
anchor offset is $p$, the parent's anchor offset is $p-f(a')$. Both
parent endpoints were occupied. Every interior site earlier than the
split was vacant. Add those restrictions and reject a contradiction.
Intersect the two kinds of masks separately at multiple arrivals to a
state. This loses information safely. For a horizontal trigger impose
the intervening vacancies only on its output record. The verifier checks
offsets stay within the finite bit representation. Induction shows that
the true trigger record survives. In particular any pair of records for
one witness must agree wherever both specify occupancy.

## 2. Segments without internal triggers

Write $R=98/25$, $z=1/R$ and $A=1+z$. An input symbol 1, meaning an
occupied projection, weighs $z$. Every gap is at most 27 by connectivity.
A segment is a consecutive part of the occupied list with no trigger
between successive elements inside it. Its first and last elements are
occupied. The flanking gaps refer to the previous and next occupied
elements of the whole word. Use 1 at a missing end.

We scan the segment **backwards**, starting at its last occupied label
$t$ and increasing the scan coordinate $t-s'$ as the physical label
$s'$ decreases. The near gap is $d$, from the trigger at $t$. The far
gap is $g$, leading into this segment in ordinary word order. The same
jump geometry holds in either direction.

Group consecutive occupied sites of equal lifted height within the
segment. Between two successive blocks the gap is $14+i$ with
$0\le i<14$. No jump crosses two such gaps. Place successive blocks in
successive formal rows with vertical contacts 27 labels apart. This
represents every tree edge inside the segment. In a block with first
and last positions $p,q$ and flanking gaps $a,b$, every interior site
in

$$ [p+27-a,\ q-27+b] $$

is occupied. Otherwise a tree edge crossing that vacancy could reach
neither exterior and would be a vertical edge inside one equal-height
block. For $r_a=\max(0,26-a)$, only $r_a+r_b$ interior positions need
be left free. Thus a single block has total weight at most
$z A^{r_a+r_b}/(1-z)$, by summing over lengths and requiring both ends.

### Continuations

This is the two-payment row transfer of
[#1311](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1311)
with the external-contact correction of
[#1323](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1323)
and the subsequent implementation in #1351, #1405 and #1442.

For a first block ending at $q$ before gap $14+i$, only positions
$q-w+1,\ldots,q$ with $w=14-i$ can reach the next row. Wire all its
occupied suffix cells together. A frontier records 14 positions in
four-bit fields, newest first, with each nonzero field giving the
one-based index of the newest representative of its component. Adjacent
occupied sites in a completed row are connected. Components cannot
interlace, by planarity on the processed side. The catalogue enumerates
these noncrossing partitions of runs.

Skipping $i$ positions to start a row drops the oldest entries, inserting
vacancies. At stage $j<14$ the next position is $q+14+j$. Its possible
vertical contact is the oldest entry and its horizontal contact is the
newest if $j>0$. Occupancy joins the incident components. Require the
first position after a chosen gap occupied. A forgotten component with
no remaining representative cannot rejoin the input, so the transfer
disallows its loss. Beyond the fourteen positions the same step repeats
without the vertical contact. Restarting from an intermediate row requires
an occupied end and a representative in this row for each component.
This keeps all possible connected inputs. External contacts on the
first side are covered by the wiring below. At an early final-row stop,
unjoined components are allowed since the exterior can still reach
them. On scan completion no further exterior contact with the
penultimate row is possible.

An unrestricted final row pays one for stopping at an occupied position
before the end of the fourteen slots. The other payment at scan completion
is $1/(1-z)$ with the multiplier $A^{r_g}$ left outside. Indeed an
optional extension of length $m\ge1$ after position $q+27$ must end
occupied and has at most $\min(m-1,r_g)$ free bits. Summing the weighted
possibilities including $m=0$ gives $A^{r_g}/(1-z)$. Paying for the
zero extension even at a vacancy is an upper bound.

Each of the separate transfers has two unknown vectors, the
repeating stage and the sum over admissible gap choices at a restart.
The verifier rounds payments and multiplications by $z$ upward at
scale $10^8$. The backward sweep adds the vacancy continuation, $z$
times the occupied one and any permissible restart. It includes the
independent last-row option and then, separately, the option of skipping
another position. The first-gap price is taken **before** that last
addition. All coefficients are nonnegative. Iteration and extrapolation
only propose vectors. The program requires one entire new sweep to be
entrywise at most the proposed vectors. Monotonicity starting at zero
then bounds every finite continuation.

### A conditioned first block

For a trigger record with offset $r$, retain the guaranteed empty
positions at scan distances 15 through 26, as read from $E$. For a
collection of possible offsets, take their intersection. Call the
result $H$. In `limits` and `coeffs`, the word “mask” on the near side refers
to these twelve bits.

For each suffix width $w$, let $X$ be the occupied pattern read back
from $q$, with bit zero occupied. Its contribution includes
$z^{|X|}$. The following rules weight the first block for any of the
continuation vectors.

1. If the first block fits in the suffix, its length $b$ is the bit
   length of $X$. Its next row starts at $b+27-w$. Omit this term if
   that position lies in $H$. For the continuation only, fill and wire
   all slots at distances $b+d-1,\ldots,w-1$ from $q$ at no cost.
   These include every possible contact with the second row from before
   the segment. Such exterior points cannot reach the third row.
2. Otherwise let $m\ge1$ be the number of positions before the suffix.
   In coordinates starting at zero its first site is mandatory. Write
   $r_d=26-d$, $b'=\min(r_d,m-1)$ and $h'=|H\cap[1,b']|$.
   Pay $z^{m-b'} A^{b'-h'}$ for the prefix, setting all sites after
   $b'$ in that prefix occupied. The clearance interval ends at
   $m$, so if $m>r_d$ the first slot of the suffix must be occupied
   too. In all cases exclude any occupied suffix bit in $H$.
3. If the first hole beyond $r_d$ is $a$, only $m<a$ is possible.
   Otherwise the terms for $m\ge r_d+1$ have the same suffix restrictions
   and decrease geometrically. Sum them by multiplying the first such
   term by $1/(1-z)$.

`coeffs` and `evaluation` apply those rules by summing over submasks of
the allowed suffix slots. These sums use a common denominator
$98^{40}(98-25)10^8$, enough for 14 suffix sites, at most 26 prefix
positions, the geometric sum and the continuation scale.

### A conditioned far end

Information from the **previous** window can force holes at distances
from the far end back into this segment. `PATTERNS` gives triples
$(g_0,l,h)$, applicable if $g\ge g_0$, every distance $l,\ldots,h$ is
vacant, and $26-g_0<l\le h\le26$. For each triple run an additional
supersolution with these final-row payments.

* On stopping early after $j=1,\ldots,13$ regular slots, the end is
  $q+13+j$. An old-row point at distance $a\in[l,h]$ has zero-based
  frontier index $a-13$, when this is at least $j$. Require those
  fields vacant. The nearer positions of this band lie in the gap.
* On scan completion, an extension of $m\ge l$ is impossible since the
  forbidden site at distance $l$ would be in the forced part starting
  at $q+27$. For $0\le m<l$ the band intersects the scanned slots in
  indices $[l-m,h-m]\cap[0,13]$. Require them vacant. Pay 1 at $m=0$
  and $z^{m-u}A^u$ otherwise with $u=\min(m-1,26-g_0)$. If
  $m>26-g_0$, require the field for $q+27$ occupied too. This uses
  only necessary conditions.

**Padding correction.** At an early end in the second block, old slots
can include the artificially wired sites from the first block. The
vacancy test might reject a genuine word because of these fictitious
occupancies. Add an allowance to *every* conditioned calculation for all
two-block words where this can happen. Padding is nonempty only for
$b\le w-d$. An early second block has length at most $w-1$.
Even requiring only the initial site in each block gives total at most

$$
 \sum_{w=d+1}^{14}(A^{w-d}-1)(A^{w-1}-1).
$$

This covers every genuine word in the affected case once, which suffices for an upper bound. Later complete rows no longer contain those fictitious
slots. The scan-completion test sees only new-row slots and skipped
vacancies.

### Factoring adjacent window prices

For fixed $d,H$, denote the two first-block-weighted unrestricted values
by $e,b$ (early, long). Put $s=zA^{r_d}/(1-z)$,
$\beta=109/20$ and $J(g)=\beta+A^{r_g}$. Including the one-block
bound gives a segment price at most $e+(b+s)A^{r_g}$. Set

$$
 B(d,H)=\max_{v\in\{1,A^{25}\}}\frac{e+(b+s)v}{\beta+v}.
$$

The ratio is monotone or constant in $v$, hence $J(g)B(d,H)$ suffices.
For a conditioned terminal triple $\nu$, denote its first-block-weighted
value including the padding allowance by $e_\nu$. Compute

$$
 J_\nu=\max_{d,H}\frac{e_\nu+s A^{26-g_0}}{B(d,H)}.
$$

The maximum ranges over all the near-side prices used below, including
the ones for single offsets. The same $B$ now works with the smallest
of $J(g)$ and all applicable $J_\nu$. This is how one can use both
ends without assuming independence. All these factors are rounded
upward in units of $10^{-8}$. For any individual offset one may also
use the more general common-mask price. The reduced price adjoining
this segment depends only on the previous exit and its guarantees.

## 3. What is paid at each trigger

At a trigger $t$ of gap $d$ assigned to witness $(s,v)$, let $t'$ be
the last trigger of the **whole word** assigned to the same witness.
Take $k$ from `K_LAST` for the type of $v$. If $t'-t<k$, resume at
the first occupied position at least $t+k$ if present. Otherwise resume
at the occupied position immediately following $t'$. No witness can
be selected twice. The intervals $[t,t+k)$ for selected triggers are
pairwise disjoint.

A resuming step pays its near price $B$, the weight of occupied bits
strictly after $t$ and before resumption, and the factor $J$ for the
next segment. Denote the aggregate upper price for type $v$ by $W_v$.
Use the first trigger's gap and stored empty sites for $B$. If resuming
immediately after an assigned trigger of gap $g$, use its record at
relative positions $g+15,\ldots,g+26$ for the outgoing $J$ reduction.

### Skipped intervals and connected components

The price of $n$ unconstrained skipped positions is at most
$U_n/98^n$, where `tiles` produces integer numerators. To see the
improvement over $A^n$, lay out consecutive positions with stride 27
between rows. In a rectangular tile of width at most 27 any occupied
component that misses its boundary would be isolated from the rest of
the input. There is at least one occupied site outside the skipped
interval. Thus every such component must reach a side. Incomplete edge
contacts and the helical wrap are harmless because we give the entire
boundary free access to the exterior.

`strip_weights` weights a vacant site by 98 and an occupied site by 25.
Label 1 wires the boundary and other labels track unfinished internal
components. The scan joins the two already visited neighbors on occupancy,
or rejects the loss of the last representative of an internal component
on vacancy. On the final row all occupancies are wired. This counts
the required relaxation exactly. Single rows and widths 1 and 2 have
no interior. Rotating rectangles, splitting them by complete cuts,
leaving leftover cells unrestricted and concatenating disjoint
intervals give further upper bounds by multiplication. For $27h+r$
positions, the first $r$ columns have height $h+1$. Each tiling in
the minimum is a valid separate bound.

Each of the first and last 27 sites of an interval lies on the boundary
of its tile in every construction used, since a vertical neighbor of
the site in one direction is outside the interval. If $a$ distinct
sites there are forced vacant, divide the upper bound by $A^a$. Indeed
arbitrarily adding a subset of those boundary sites preserves validity
and multiplies the total weight by $A^a$, with no overlap between
different original patterns. The verifier rounds the resulting
numerator upward.

### Short case

For $d\ge k$, resumption in the short case is exactly $t+d$, so there
are no skipped bits. Otherwise put the origin at $x=t+d$ and
$m=k-d$. Enumerate the last occupied $j$ of $[0,m)$ with exit gap
$m-j\le g\le27$. Charge $z$ for position 0 and also $z$ for $j$ when
positive. Bound the $j-1$ intervening positions, when present, by
the rectangle calculation with common boundary holes. Multiply by
the unrestricted $J(g)$ and the common $B$.

Independently count with the trigger masks clipped to $[1,m+26]$
relative to $x$. The last bit and resumption bit must allow occupancy,
and no intervening bit between them may require occupancy. Before $j$,
an obligatory 1 costs $z$, an obligatory 0 costs 1 and a free bit costs
$A$. When several offsets induce the same clipped mask, use the smaller
of the sum of their individual near prices and the near price for their
union using only the common restrictions. Take the smaller total from
these two counting methods. Prematurely ending the latter sum when
it reaches the former bound is safe.

### Long case

Try the first and last offsets $r,u$ for the same witness with
gaps $d,g$, where $u\ge r+\max(d,k)$. Drop contradictory pairs. Set
$n=u-r-d$. Charge one $z$ for $n=0$. Otherwise charge $z^2$ for
the endpoints, and for the $n-1$ internal bits take the smaller of
the rectangle bound with the combined boundary holes and the product
of the per-bit prices from the combined masks. Multiply by the
individual near and exit prices and sum.

For each fixed $d,g,n$, also bound the **union** by one rectangle
calculation on the interior with only the common boundary holes, times
the same endpoint powers of $z$ and the common near and exit prices.
Take the minimum for each group. Every charged string determines the
relative locations of both ends of the skipped interval. Describing
its placement does not require transmitting an absolute witness anchor.

### Why the separate minima compose

Fix the code up to the start of the current segment. For a given
incoming guarantee, bound the cost of the remaining descriptions with
exactly $h$ resuming triggers by $J_{\rm in}$ times a uniform bound
$T_h$. Here $J_{\rm in}$ can include the best applicable terminal
reduction. Sum the costs **backwards**, starting with the terminal
case below. In any group of alternatives for the first window, replace
its remaining tail by $J_{\rm out} T_{h-1}$. Then the sum over the
segment ending at this trigger is at most $J_{\rm in} B$ for whichever
near restrictions that group guarantees. All other restrictions may
be dropped. Multiplying by the skipped string bound gives a bound for
the whole group, including its possible continuations.

We can therefore choose the cheaper bound for the group. The union
estimate uses the weaker common guarantees for both ends and counts
each admissible piece only once. The finer estimate sums the bounds
for the different offsets and can count one piece several times.
This argument also permits the discount in Section 6, which depends
only on the type for this step. There is no summation over unknown
absolute coordinates.

### Finite terminal cost

Each input has a deterministic description by these segments, gaps and
skipped strings. Extra choices in counting the descriptions only
increase the bound. In the short case with no resumption, the rest of
the word fits within $k$ positions of the last selected trigger.
This gives a bounded terminal factor by allowing all those positions
free and using an unrestricted segment price. A terminal segment
without a trigger also has a finite unrestricted price, using gap 1 at
a missing end. The initial factor, and replacing the last paid exit
factor by an unrestricted one if necessary, cost at most a fixed
multiplicative constant, since there are finitely many positive prices.
Only **resuming** triggers are used in the rest of the proof.

## 4. Fillings and recognizable clusters

A witness $(s,v)$ has footprint $s+f(H_v)$ on the integer line. Let
$D$ be the largest span of any footprint. Declare two selected witnesses
incompatible when the distance between their closed projection intervals
is at most $D$. We insert only at compatible subsets. This deliberately
pays for more exclusions than footprint intersection alone.

For an inserted witness choose two connected subsets $F_1,F_2$ of $H_v$.
They contain their respective anchors $0,v$ and have some common cell
$u$. Add to the original plane lift

$$
 P_s+(F_1\setminus\{0\}),\qquad
 (P_{s+f(v)}-v)+(F_2\setminus\{v\}).
$$

The offsets of these sheets differ by
$\Delta=P_{s+f(v)}-v-P_s\ne0$. Each new cell is distinct and added to
a connected set. In the interior this follows from projection
injectivity, vacancy and the nonzero difference. At either endpoint
the only possible extra cell is displaced from the original by
$\Delta$ or $-\Delta$. The size increase is $|F_1|+|F_2|-2$.
Projections with two cells are exactly $s+f(F_1\cap F_2)$.

Sort the doubled projections of an output. Split the list at consecutive
differences greater than $D$. Every group comes from exactly one
insertion. Different groups have disjoint projection intervals even
including the full footprints. Every $H_v$ has horizontal span at most
13, checked in `cluster_rows`. Hence for two doubled projections in the
same group, their horizontal difference in the local coordinates is the
unique integer in $[-13,13]$ congruent to their projection difference
modulo 27. Their vertical difference follows by subtraction and division
by 27. This works in every translate of the output.

There are three observation trees. In A and B the pivot $u$ must have
largest $f$ among the doubled sites of the group. In C it must have
largest $27x+y$, that is, farthest east with ties broken to the north.
All vertical coordinates here are in $[-4,4]$. Both rules give a unique
pivot. The decoder can find that projection **before** knowing the
witness displacement or anchor. Group separation makes the horizontal
rule possible.

### Observations and adaptive choice

At the pivot projection take the two plane cells in either order. Read
the specified neighboring sites at the same offsets from both. Sort
the resulting two bit masks numerically. To recover a prefix, truncate
both masks and sort again. For any proposed action the verifier checks
that every offset it uses from $u$ stays in $H_v$. Thus presence on
either sheet agrees exactly with the observed bit. At such a point
there are no cells from other insertions, and if the other sheet is
present it is displaced by the nonzero $\Delta$.

A and B use fixed groups of sites. C uses 4, 8, 10 and 12 sites, with
the locations specified by `STENCIL_C`. The last two sites depend on
the pair of twelve-bit masks. `filter_final_nodes` extracts the
distinct parent keys from all candidate final entries. In ascending
order, the corresponding hexadecimal digits of `CHOICE` select the pair of offsets
in `EXTRA`. A parent with no such key need never consult extra sites.
Only entries computed with the selected offsets survive at level five.
This lets the decoder sometimes test positions much farther west,
where the first sheet has to reach back toward its anchor. All earlier
levels have exactly the same offsets across proposals.

The gates in C permit extension from 8, 10 and 12 bits only if total
popcount is at most 12, 10 and 8 respectively. The program also stops
a proposal when its next complete group would leave the footprint.
It can sum small masses into their parents. Such an action needs only
the shorter observation, and stays usable even if the actual output
allows a longer observation.

### Why a history determines its input

Work in any fixed translate of the output. For each group a tree, pivot,
type $v$ and local site $u$ specify the translated witness anchor by
subtracting $f(u)$ from the pivot projection. Keep only histories with
the required separation and exactly one action per group. Inside an
indicated footprint retain its two endpoint projections, deleting the
interior. Keep all occupied projections outside these footprints. This
recovers the original word up to translation. Normalize at its minimum
and reconstruct its deterministic lift.

To identify the translation in the plane it suffices to know the cell
over a singly occupied original projection. If none exists, take any
processed footprint. The two endpoint fibers, after subtraction of the
respective original lifted cells, give the two sets
$\{\tau,\tau+\Delta\}$ and $\{\tau,\tau-\Delta\}$.
Their intersection is just the translation $\tau$. Subtracting the
lift leaves each added cell with a unique index by projection, and the
two possible sheet locations at that index differ. This recovers the
fillings. With no insertions the projection alone determines the input.
Consequently a specified history gives at most one input, subset and
set of fillings for any one output up to translation.

## 5. Certificate for the decoding weights

The filling transfer and prefix capacity machinery adapt the project
code in #1442 and its predecessors. Each entry in `CANDS_A`, `CANDS_B`
or `CANDS_C` specifies a type, pivot, endpoint convention, number of
extra tracked sites, division of the other sites and optional level
limit. C also names the observation variant. The selected list, prices
and exceptions were refitted for the new word bounds. The finite checks
do not assume they are optimal.

For each type, pivot and observation the verifier lower-bounds
$\sum L^{-(|F_1|+|F_2|-2)}$ over the specified fillings. The required
endpoint and pivot in each sheet are mandatory. The opposite endpoint
may be allowed if its order is at most the pivot's. An interior site of
higher order may occur on at most one sheet. A subset of those sites
is assigned to just one sheet in advance. For other high sites the
first sheet records inclusion and the second sheet forbids exactly
those selected in the first when the two sums are contracted.
Observed high sites also undergo the disjointness test, including any
high bits subsequently removed from the observation. Restricting
the filling choices only lowers their contribution.

The single-sheet calculation sweeps a rectangle one column at a time.
The frontier stores components of the chosen sites. An occupied point
joins its already visited axial neighbors. Closing one component with
others still represented is forbidden. Closing the only component
can end the word if no further occupied site is required. Initial
empty columns and trailing empty columns have one representation each.
At an interior cut multiply the two tables on the same frontier state.
Every accepted word has a unique sequence of frontier states.
The observation and shared-site bits fix the other table indices.
The deterministic scan counts each admissible cell set at most once.

A gated group uses the first applicable stop. For interior pivots
each sheet must contain an axial neighbor, as its two required sites
are distinct. Thus if one sheet already reaches a gate's threshold
the combined count will exceed it. The preliminary single-sheet
truncation uses this fact and keeps any high-site restrictions needed
at the subsequent joint test. Equal unordered mask pairs are summed
only after testing compatibility.

The capacity for each observation tree starts at $2^{48}$ at every
first-level node. At each node use at most one proposal per type,
choosing the largest certified integer mass there. The default rule
compares the highest local price times mass with the sum of the child
values. A strict local win spends the full remaining capacity there.
Ties with descent favor descent. An edit replaces the choice by
explicit fractional allocations, each rounded down from the incoming
capacity. The verifier checks total expenditure and passes the unspent
remainder to **each** child. Thus along the path for any observed
output the sum spent is at most $2^{48}$. It is immaterial whether an
applicable action would ultimately lead to a valid history.

Mix the three trees in proportions `SHARE` divided by $10^{12}$.
Their total is one. For type $i$ the program sums integer mass times
allocated capacity, applies its tree's proportion and rounds down the
resulting activity $a_i$ to units of $2^{-40}$. Thus the sum of relative
generating weights times decoding weights for an insertion of this type
is at least $a_i$. If a filling can use multiple actions, keep those
action labels in the history. Along the observed path their weights
are charged separately. For any single output, summing over all
histories gives weight at most one, by multiplication over the
recognizable groups. Conversely, for a compatible subset, observations
used by a valid action on one insertion are unaffected by choices at the
others. Hence the lower weights multiply too.

## 6. Incompatible insertions and the lower bound

For a fixed input, give each resuming trigger activity $a_i$ according
to its witness type. Write $Z$ for the sum of products of activities
over compatible subsets, including the empty one. By the last section
this input contributes at least $L^{-n} Z$ to the weighted output
count, and no output is overpaid.

Use the randomized ordering argument of retiredrats, desk #22887, with
a larger exclusion region for the new decoder. Choose a uniform integer
threshold from 1 through 10,000. Place vertices whose `ORDER` number is
below the threshold first, with a uniformly random order within each
of the two groups. For distinct vertices of types $j,i$, the probability
that the former is earlier equals

$$ p_{ji}=\frac{10000+u_i-u_j}{20000} $$

where $u_i$ is the table entry. Add the vertices in this order. If
the earlier incompatible neighbors of a type $i$ vertex have total
activity $Y$, the current subset sum increases by a factor of at least

$$ 1+a_i\exp(-Y). $$

Indeed the previous sum with those neighbors removed is at least
$\exp(-Y)$ times its previous value. Restoring a vertex of activity
$a$ can multiply a subset sum by at most $1+a$, by deleting the vertex
from every subset that contains it.

Here is the upper estimate for $\mathbb E Y$. Use coordinates relative
to the current anchor. For a type $i$ let $[l_i,r_i]$ span the projected
footprint and let $O_i$ be all possible trigger offsets in the ancestry
table. For an incompatible type $j$ the anchor must lie in

$$ [l_i-r_j-D,\ r_i-l_j+D]. $$

Add the range of $O_j$ to this interval to get the permitted trigger
starts, allowing every integer between the extremes. At each such start
$b$, offer an interval $[b,b+k_j)$ worth $p_{ji}a_j$. The actual trigger
intervals are disjoint. For a current start $t\in O_i$ bound the sum of
earlier-neighbor expectations by the maximum weight achievable on the
left of $t$ plus the maximum on the right of $t+k_i$. Take the largest
of these bounds over $t$. This is an upper bound $y_i$ even if an offered
interval could never occur or multiple offers refer to one witness.

The left recurrence takes the greater of the previous optimum and all
predecessor optima plus prices for intervals ending here. Reflecting
intervals gives the right recurrence. In `earliest` the batch length
is the shortest interval, so all predecessors are in earlier batches.
The running maximum within a batch accounts for unused positions.

The function $x\mapsto\log(1+a_i\exp(-x))$ is convex and decreasing.
The final sum $Z$ is independent of the order. Taking expectations of
the logarithmic increments and applying Jensen gives

$$\log Z \ \ge\ \sum_{\text{resuming triggers}}\log(1+a_i\exp(-y_i)).$$

For $0\le y_i<1$, put $v_i=a_i(1-y_i+y_i^2/2-y_i^3/6)$ and
$g_i=v_i/(1+v_i/2)$. Taylor's inequality for the exponential and
$\log(1+t)\ge t/(1+t/2)$ for $t\ge0$ give $\log Z\ge\sum g_i$.
The logarithmic inequality follows by differentiation.

### Final arithmetic

Use $\theta=62050$. The verifier checks

$$
 \sum_i W_i\exp(-\theta g_i) < 1,\qquad (L/C)^\theta < C/R.
$$

For the exponential check, sum the positive Taylor terms through degree
15 at $\theta g_i/1024$, round down to $160$ fractional bits, square
down ten times and invert. This is an upper bound for the negative
exponential. The second inequality uses rational powers with integer
exponent. Some reproducible intermediate values are

| Quantity | Result |
|---|---:|
| Witness types with positive activity | 95 |
| Proposals in A, B, C before filtering | 7, 18, 420 |
| Pairs of twelve-bit masks in the adaptive table | 40,106 |
| Smallest and largest $2^{40}a_i$ | 281,351,953 and 1,762,326,050 |
| Rounded-up upper bound on the discounted sum | 0.963106408 |

For the other check one even has $(L/C)^\theta<1.021<C/R$,
as one can verify by raising integers to the indicated power.

Choose $b$ strictly between $\log(L/C)$ and $\log(C/R)/\theta$.
For inputs with $\sum g_i<bn$, discount each resuming step by
$\exp(-\theta g_i)$. The product bound of Section 3 sums to at most
a fixed constant per possible number of steps, by the first inequality.
There are at most $n$ steps. Removing the discount and the weight $z^n$
bounds this set of inputs by a constant times
$(n+1)(R\exp(\theta b))^n$. Its exponential rate is strictly below $C$.

The remaining inputs therefore have limsup growth at least $C$. Their
respective contributions are at least $L^{-n}\exp(bn)$. Since
$C\exp(b)>L$, their weighted sum diverges. The ordinary fixed-animal
series must diverge at $1/L$ too, because the history weights received
by each output sum to at most one. The root test gives $\lambda\ge L$.

## 7. Arithmetic checks and provenance

In the sparse transfer the input cap is $\lfloor 2^{60}/98\rfloor$.
A step multiplies by 25 and adds 97 before floor division by 98.
The continuation sum uses at most two such input-sized terms, plus
restart and final payments. Even 14 gap choices of four terms each
fit below $2^{60}$. The extrapolation is separately guarded and all
supersolution comparisons use signed integers. Expressions for masks,
cleared denominators, rectangular counts and rational scores use Python
integers. For the interval scheduling the code checks the largest offer
times a bound on the length of any chain before doing 64-bit additions.

Each non-anchor cell of an attachment pays $8383297/2^{25}\le1/L$.
For two cells in a transfer step the square rounds down at the same
scale. Frontier states use four-bit fields, with empty and closed
cases treated separately. Each half-scan starts at scale $2^{34}$.
The input cap before a cell multiplication is below
$2^{62}/8383297$. Forward transition multiplicities are bounded and
backward steps have at most four labelled choices. Products of the two
half tables are shifted down until the largest possible dot product
is below $2^{62}$. The observable mask has at most 14 sites. Before
the joint mask contraction each term is reduced to at most 50 bits.
Only suffix bits past the first eight can be collapsed at an active
gated level, giving at most 64 terms per sum. The joint dot product
is separately guarded. An unordered pair has at most two orders.
The final class masses round down at scale $2^{40}$. The verifier checks
aggregate masses, parent roll-ups, total price bounds and capacity
transfers. The integer capacity products use Python integers.

For the upper endpoint `verify_upper_bound` reproduces the exact
17-variable supersolution of [PR #1381](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1381)
for [Bui, Section 4, Lemma 4 and Theorem 2](https://arxiv.org/pdf/2511.00461v2).
At $100000000/452349923$ all components are positive and strictly dominate
their respective right-hand sides. The recurrences have nonnegative
coefficients. Monotone iteration bounds the generating series by this
vector, giving the claimed ceiling.

### Credits

The starting point for the program is
[leoderuelle-1, #1442](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1442)
and [mcmorrod-web-3, #1405](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1405).
I retained and adapted their exact frontier, filling and capacity
verification code and the 17-variable upper check. The coalesced
three-tree approach and its earlier parameters come from
[#1345](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1345)
and [#1334](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1334).
The original projected bridge argument builds on
[#400](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/400),
[#478](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/478),
[#503](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/503)
and [#971](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/971).
For the conflict catalogue, two-sheet fillings, ancestry, external
contacts and observable decoding see
[#1311](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1311),
[#1318](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1318),
[#1323](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1323),
[#1331](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1331)
and [brownjasonlee-1, #1351](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1351),
including candidate #21229. The random-order estimate and the starting
order parameters come from retiredrats #22887. I independently
recomputed the two extreme prior scheduling totals, 6,076,437,394 and
26,153,546,696, before changing the exclusion rule.

For discovery I evaluated families of observation stencils, estimated
their prices with a smoothed optimization, solved smaller allocation
problems and selected integer policies. The choices are hints only.
The exact verifier recalculates the combinatorial masses and checks its
own inequalities from scratch.

Generated for CipEna with OpenAI Codex, model `gpt-6.3-astra`.
