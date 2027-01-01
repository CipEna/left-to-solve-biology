# A finite check of the five separator cases in pattern D

This is an independent check of the main implication of [mahdip72, desk #23682](https://github.com/mahdip72/left-to-solve-biology/blob/763832f11cca3cfab75b92b3e51fe7cd2bb6f2e9/notes/perfect-phylogeny-local-obstructions-four-states/mahdip72-21.md). It gives a different proof using simultaneous omission displays and a short test on a rooted conflict. I use two auxiliary hypotheses from the earlier analysis. I state their exact scope below. I do not assume the case analysis of #23682 or the conclusion of [my later note in PR #1566](https://github.com/CipEna/left-to-solve-biology/blob/3e378d27f022b1b0bd268bd30521722968c235f5/notes/perfect-phylogeny-local-obstructions-four-states/CipEna-1.md).

## Claim and hypotheses

Consider a family of partitions with at most five states per column. Every subfamily of at most seven columns has a display, but the whole family does not. Among such counterexamples minimize the number of columns, then the number of labels, then the total state count. Suppose the minimum has eight columns on the labels $z,w,a,b,c,d,y,h,0,1,2,3,4,5,6,7$. A gap is a singleton state. A block is a nonsingleton state. A label outside the gaps of a column is active in that column. A gap is private if the label is active in all other columns. Assume the following pattern.

| Columns | Blocks per column | Gap labels in order |
|---|---:|---|
| $T_0,T_1,T_2,T_3$ | 3 | $01,23,45,67$ |
| $H$ | 3 | $yh$ |
| $i,j,k$ | 2 | $azw,byz,cdw$ |

The four $T$ columns are clean. Each has two private gaps. The five three-block columns are ternaries. A complete label is active in every ternary. Its signature is the list of its five ternary block memberships. A binary separates a pair when the two labels are active and in different blocks in that column.

**Claim.** Under the hypotheses below, none of the following rows can occur. Each row requires its two labels to have the same signature and to be separated as shown. Other coincidences may occur freely in the test.

| Case | Private label $p$ | Companion $q$ | Owner $R$ of the private gap | Separator $J$ |
|---|---|---|---|---|
| za | $a$ | $z$ | $i$ | $k$ |
| zb | $b$ | $z$ | $j$ | $k$ |
| wa | $a$ | $w$ | $i$ | $j$ |
| wc | $c$ | $w$ | $k$ | $j$ |
| cd | $c$ | $d$ | $k$ | $j$ |

Here $J$ denotes a variable separator. In every row $p,q$ are gaps of $R$. The $wc$ row covers $wd$ by exchange of $c,d$.

I take the following two statements as hypotheses. They are the parts used from [mahdip72, #23629](https://github.com/mahdip72/left-to-solve-biology/blob/919bf81c0714e2539063bfdd6dfbd26ae94be85c/notes/perfect-phylogeny-local-obstructions-four-states/mahdip72-11.md), in particular “Weak passage at sixteen taxa” and “Result for seven columns”. The latter yields the clean mobility restriction as applied in [#23679](https://github.com/mahdip72/left-to-solve-biology/blob/3a7e7abb23a3de4147b72d674c84ea41e3a9c4a6/notes/perfect-phylogeny-local-obstructions-four-states/mahdip72-18.md).

1. **Clean mobility.** If one block in a clean ternary meets both blocks of a binary, a different block of that ternary containing a gap of the binary has no active label of the binary.
2. **Weak passage.** At the private label in the indicated pair, at least one of the two assignments of $p$ to a block of $R$ passes the weak test defined below.

For the conclusion about *all* repetitions in #23682, also take its earlier regularity hypothesis. If a complete label is a private gap, every complete label with the same signature belongs to the gap set of its owner. The only possible repetitions then involve $za,zb,wa,wc,wd,cd,zw$. For comparable gap sets at least one binary must separate an equal-signature pair, as proved below. The first five pairs can only be separated as in the table, so those coincidences are impossible. The last tested row excludes $j$ separating $cd$. Thus only $zw$ and $cd$ can repeat, and $i$ must separate $cd$ if it repeats. This implication uses no assumption that a repetition exists. The note gives no general bound on $f(5)$.

## Necessary conditions before the rooted test

A display has labels as leaves. The minimal subtrees spanning different states of one column must be vertex-disjoint. These are the state hulls. One can make internal labels into pendant copies, and a collection of disjoint hulls extends to connected state regions by growing them through unused vertices. A singleton leaf does not obstruct any block. In particular the **blocks alone** of a displayed column can be extended to partition the tree into connected regions, assigning gap leaves to blocks. Call this a completion. For two blocks the quotient is a single edge. For three blocks it is a path on three vertices. Retain the corresponding one or two original edge splits, choosing the middle block in the second case. The selected splits separate all blocks and the splits from different columns have an empty intersection among their four joint corners, as for any two edges of a tree.

Omission means dropping a column. Deletion means dropping a label. Every single omission and every single deletion displays.

* If the set of gap owners of $x$ is contained in that of $t$, some column must put $x,t$ in different blocks. Otherwise restore $t$ as a sibling of $x$ in a deletion display. In every column where $t$ is active, $x$ belongs to its block.
* For each label $x$, put a clique on every state avoiding $x$, on the vertex set of the other labels. This graph must be connected. If disconnected, display each component with $x$ by deletion minimality. Identify the separate copies of $x$ at a junction and keep one fresh pendant leaf there labelled $x$. In each column only the state of $x$ can meet several components. Its paths to the junction in each piece already belonged to that hull. This would give a full display.
* Thus for every tested cut of this graph, a block avoiding $x$ must meet both sides. For each digit $x$ test the side consisting of the other digit in its gap pair and $c,d,w,y,z$. In the $cd$ case additionally take $x=a$ and test every nonempty subset of the eight digits as one side. These cuts need not characterize connectedness. They are necessary and were chosen by inspecting relaxed tables.

### Two admission bounds

An omission admits a split or merger if some display after that omission realizes it. The following arguments use the private-merger method of [TanmayPatil-1 in #1478 §15](https://github.com/TanmayPatil-1/left-to-solve-biology/blob/73e5de438a16b399dd759e8be1f10554476f1484/notes/perfect-phylogeny-local-obstructions-four-states/TanmayPatil-1-1.md) and the elementary bounds also used in PR #1566.

A split with at least two labels on each side is admitted by at most six omissions. If exactly seven admit it, replace the column whose omission denies it by the full two-state split. All seven-column subfamilies display, but the whole fails, contradicting state minimality. If all eight admit it, at most one state in each column crosses the split. On either side replace the opposite side by one marker, assigning the crossing state if present and otherwise a new singleton. In the latter case some state has disappeared so the arity bound is preserved. Both marked restrictions are seven-local by restricting at the split in the eight displays. They have fewer labels, so both display. Join at their markers to obtain a full display.

For a private gap of column $r$, merging the gap into any specified block of $r$ is admitted by at most **five** retaining omissions. Suppose six admit it. All sets of at most six columns display after the merger, because a set containing $r$ misses at least one of those six omitted columns. Now the formerly private label $x$ has no gap.

Here is a useful elementary observation for any such gapless label, provided all sets of at most five columns display. Its graph of states avoiding $x$ is disconnected. Otherwise choose a largest connected component $C$ obtainable with at most five columns. It has at least two labels. Root a display of the chosen columns at $x$. Some clique spanning two descendant branches at the lowest common ancestor of $C$ uses that vertex. In this clique's column the state of $x$ cannot meet $C$, as its path would use the same vertex. All other states meeting $C$ are contained in $C$. They cover it with at most four classes. Also $C$ is proper because $x$ is gapless. Keep this column and at most three further columns joining the classes along a spanning tree. This connects $C$ with at most four columns. A fifth enlarges it, a contradiction.

Take a smallest component $P$ in the graph after merging. In each admitting omission, and on omitting $r$, glue the restrictions at $x$ as above to expose the split with side $P\cup\{x\}$. Restore $x$ as a singleton in $r$ if present. Both sides have at least two labels since $1\leq |P|\leq7$. Seven admissions contradict the split bound. This proves the private merger bound. For **any** gap, even a shared one, a fixed merger cannot be admitted in all seven retaining omissions, by state minimality.

### A forced assignment and the cost of losing a label

If one ternary block crosses a binary and another contains a private gap of the binary, the second block cannot meet an active binary label. Otherwise in all six joint omissions the binary edge separating its two blocks is used by the crossing hull. The other hull stays on the side of its active contact. This forces the private merger six times. For a clean row the clean mobility hypothesis allows us to use the same restriction for shared gaps.

Now use a row of the case table. In a ternary $T$, let the block containing $p,q$ be block 0. It crosses $J$, so neither other block can cross $J$. Suppose one of those other blocks contains a shared gap $x$ of $J$ and a $J$-active label $u$. The same path argument forces $x$ to the side of $u$ in every joint display. The forcing uses only $p,q,x,u$.

Omit $T$ and merge $x$ to this side in $J$. The resulting seven columns are incompatible. A display would give the seventh retaining omission for that merger, since we have six forced admissions. Every proper column subfamily displays. A subfamily without $J$ has no change, and any smaller one containing $J$ omits some third column whose omission forces the merger.

Restrict to a smallest label set on which these seven columns are incompatible. Only $p,q,u$ may have been lost. Deleting $x$ undoes the merger, and deleting any label outside $p,q,x,u$ gives a display by original label minimality in which all forcing witnesses remain. Both deletions would permit the reduced table to display. Every surviving label needs a gap by the gapless-label observation and gluing. Every column needs at least two blocks by column minimality. Each private gap $g$ of $T$ survives since it is distinct from $p,q,u$. It must gain a singleton at another ternary. No original binary can spare a block, and each remaining ternary can spare only one. Thus the private gaps of $T$ need **distinct** other ternaries in which their original blocks are contained in $\{g,p,q,u\}$. Test this requirement for each $u$ separately.

### Restoring a binary

In a display of an omission, contract every unselected internal edge, keeping all selected splits and all pendant edges. The retained characters still display because every two blocks of a column are separated by a selected edge. Suppose a binary to be added has no selected split dividing both its blocks. Its two hulls cannot share an edge. If they meet at one vertex, the incident directions used there are disjoint. Resolve that vertex by giving the directions of each hull their own vertex, joined to the old one. This preserves every old split and separates the hulls. Thus when a binary is omitted there must be some selected split dividing both its active blocks. See also the general refinement in [winsid96, #23820](https://github.com/winsid96/left-to-solve-biology/blob/540da45fe0fa757d19f9996302b8c4b59056b100/notes/perfect-phylogeny-local-obstructions-four-states/winsid96-1.md) and [Tysxnj, #23784](https://lefttosolve.com/api/desk/board?problem=perfect-phylogeny-local-obstructions-four-states&since=23783).

## The two rooted tests

Merge $p$ into either block of $R$ and root at the leaf $p$. Each column now has a root block containing $p$. Call every other block an away block. A requirement consists of a left set $L$ and a right set $D$. It asks for a rooted subtree containing all of $L$ and none of $D$. In the weak test take each away block as a left set with the root block less $p$ as its right set. For the full test order the two away blocks in each ternary and add its earlier away block to the right set of its later one.

A conflict is a nonempty selection of requirements whose left sets have connected intersection graph and whose left union meets every selected right set. Passing means there is no conflict. The argument justifying this criterion is included for clarity.

* If such a conflict exists, at the lowest common ancestor of the union, some left set spans different branches by connectivity. The subtree containing this left set must then contain the whole union, including a forbidden right contact.
* Conversely on a current subset of labels other than $p$, put a clique on each left set contained in the subset whose right set meets the subset. If there are at least two labels and this graph is connected, the contributing left sets form a conflict. Otherwise recurse in each component and attach the component trees to a common parent. Any still applicable left set stays in a single component. This satisfies its remaining requirements internally and excludes all right contacts outside the component. Single labels cause no obstruction. Add $p$ at the root.

A display gives a passing full test by taking the shallower top vertex of the two away hulls first, breaking ties arbitrarily. The subtree under the top of an away hull contains no member of the root block, since its path to $p$ would use that top vertex. The subtree under the later top similarly excludes the earlier block. Conversely, a tree satisfying the full test separates the root from each away hull and the earlier away hull from the later one. Each excluded block has all its labels outside the corresponding descendant subtree and so avoids its hull. Hence existence of a passing order is equivalent to display. The weak test alone is a necessary condition.

### The forced assignment in the omission of $J$

Choose a completion of any display omitting $J$. Call the original block of $R$ receiving $p$ in that completion $A$ and the other block $B$. The assignment to $A$ must fail weakly for the full family. Indeed, use the orders from this omission. Since the full family cannot display, there is a full conflict. It must use $J$ or it was already a conflict in the omission. Its left union therefore contains $q$. Every ternary root contains $q$, so the conflict remains valid even with every strengthening discarded.

By weak passage, assigning $p$ to $B$ passes weakly and **no** omission display of $J$ can give that assignment. This gives two necessary tests.

1. Discard the selected split of $R$ in that omission. Some other selected split must divide both $A$ and $B\cup\{p\}$ by the restoration argument. Since $A\cup\{p\}$ and $B$ already display, it cannot divide $B$ itself. It cuts $A$ and places $p$ opposite all of $B$.
2. Use the same away orders but change to $p$ in $B$. Some full conflict exists, and its union $V$ must miss the root of a selected ternary. Otherwise there would be a weak conflict. In particular $q\notin V$, so this conflict avoids $J$. It must include $R$ because every other applicable requirement is unchanged from a passing ordered system in the omission of $J$. Hence $A\subseteq V$ and $V$ meets $B$. Take a conflict minimal in its selected requirements. No selected ternary left set can be contained in $A$. Deleting it would preserve the union and connectivity since $A$ is selected.

For the second test we only ask for such a union, allowing **either** away block to use the other for a right contact. We need neither consistency of these potential orders nor connectivity of the chosen sets in the computation. Dropping both conditions relaxes the test, so a refutation still suffices.

## Translation to a finite formula

Each of the five input codes selects one row of the table. The clauses are necessary for any counterexample under the two hypotheses. They need not be sufficient.

* Variables start at 1, fixed true. A negative integer denotes negation. Each ternary membership has exactly one true indicator, and a binary uses opposite literals. The function named two requires some true entry even after deletion of any single position. This gives the block-size constraint and later enforces two avoidances. A variable from together may be selected only when both its arguments hold.
* For names, use 0 for each ternary block of $p,q$. Use the order of the two **case letters** to name sides of $J$. In each other binary use 0 on its first active label. The first such label is among the nondigits. For ternaries, consider the order $z,w,a,b,c,d,h,y$ excluding the two case letters, then the digits, skipping gaps. Name the first encountered away block 1. Sort the four clean rows by the two away indicators on each of these six nondigits. This is safe under simultaneous permutations of the digit pairs since these initial names and the keys depend only on nondigits. Assign the digit names after sorting and finish naming blocks seen only at digits.
* Intersection indicators are forced on actual contacts. The restrictions on crossing blocks, possible providers of new singletons and the chosen graph cuts apply to the original table. A positive cut witness must avoid the specified label and meet both sides.
* Fill gaps separately for each omission. Select the binary splits and the two nonmiddle sides of every ternary. For each pair from different columns require at least one empty joint corner when both are selected. In each omitted-binary test a witness must be selected and divide both original blocks.
* In the omission of the separator, equality of sides in $R$ defines $A$ and $B$. Select a signed split for test 1. In test 2, select requirements including the one for $R$. Force $V$ to be exactly their left union, avoiding $p,q$. Force the right contacts, allow the indicated relaxations, and require at least one selected ternary with a missed root. Require each selected ternary left set to extend outside $A$.
* Finally apply the merger bounds across the seven completions retaining any specified column. If an omission does not admit an assignment, no chosen completion there can have it.

## Reproduction

This is a mathematical proof note. It does not use the short interval-checking contract. There are two ways to check the finite step. Use assertions throughout in a network-disabled environment. Only the first two listings are needed for the standalone route.

* Save the first listing as **separators.py**. It prints a DIMACS formula for one selected row of the case table. The variable and clause counts are checked before output.
* Save the second as **derive.cpp**. This is a deterministic C++17 search with a separate reverse-unit-propagation check on each proposed addition. The checking object keeps its own clause list. It sets the negations of the proposed clause as assumptions, checks that unit propagation forces a contradiction, and only then accepts the clause. A checked empty clause proves inconsistency.
* Alternatively, use the third listing as **generate.py** to propose a text proof with Glucose 4 via python-sat. I used version 1.9.dev28. The fourth listing, **drup.cpp**, checks each addition by reverse unit propagation on the original input and already verified additions. Deletion hints can only discard available clauses. This second checker requires an empty clause at the end of the proof. It has no search code.

The solvers can use different search orders and produce different proof lengths. The input files must be identical. The local counts below are the numbers of checked additions including the contradiction.

| Case | Variables | Clauses | Standalone | Glucose 4 proof |
|---|---:|---:|---:|---:|
| za | 9,955 | 78,635 | 13,371 | 8,644 |
| zb | 9,957 | 78,639 | 9,170 | 11,895 |
| wa | 9,972 | 78,822 | 50,176 | 34,951 |
| wc | 9,972 | 78,822 | 46,244 | 38,515 |
| cd | 15,327 | 94,632 | 1,019,441 | 84,894 |

All five cases end in a checked contradiction on each route. The following SHA-256 digests fix the generator outputs including final newlines.

```text
165bf9beaf210de09b54852c653d3396203066f41ed87fb54dfc3b31e9766321  za.cnf
7a8e1c85c4cb3e89e1d088046f237b9567fa5d03516e4baf787d75edee3fee80  zb.cnf
53e2789cb1445986a27830bc5153f5eb3c5fafc4a062700e3913940e4bc13ff4  wa.cnf
f8a15f194a8ec3e3a5bf96496fc773559a3dfdfc5787e16385ff7d28aa1cc511  wc.cnf
e77074c896b2b17211f48b0eaf084871982f6f00de8049a3622f5be70a2ee164  cd.cnf
```

After extracting and inspecting the listings, the first route can be checked with the following commands.

```bash
set -euo pipefail
g++ -O3 -std=c++17 -Wall -Wextra derive.cpp -o derive
for pair in za zb wa wc cd
do
    python3 -I -B separators.py "$pair" > "$pair.cnf"
    sha256sum "$pair.cnf"
    ./derive < "$pair.cnf"
done
```

For the second route use those same five input files in an environment with python-sat available.

```bash
set -euo pipefail
g++ -O3 -std=c++17 -Wall -Wextra drup.cpp -o drup
for pair in za zb wa wc cd
do
    python3 -I -B generate.py "$pair.cnf" > "$pair.drup"
    cat "$pair.cnf" "$pair.drup" | ./drup
done
```

### Why test the extra cuts?

As a negative control I removed only the additional digit-subset cuts from the cd formula. The resulting 9,972-variable formula admits a satisfying assignment. One table I checked is shown below, in the column order used by the program. A dash denotes a separate singleton each time.

```text
zwabcdyh01234567
00000000--120210
0000000012--0120
000000001221--22
00100000122101--
122100--22222222
---0000001100011
-11-01-011111111
0-01--0100000000
```

The entire table displays on the following tree, as can be checked by tracing paths between leaves of each block.

```text
(z,((y,((d,(h,c)),b)),(((4,(7,((6,2),1))),(((5,3),0),a)),w)))
```

No state avoiding $a$ connects the digit set $1267$ to its complement outside $a$. This is one of the missing cuts. Thus even satisfying every other listed necessary condition need not give an obstruction.

### Credits and scope

The case table and original analytic claim are due to mahdip72 in #23682. I adapted my simultaneous omission code and the two checking programs from #1566. This check uses neither the exclusions of #1566 nor the conclusions of #23683 or #23687. Its two hypotheses are explicitly retained. Prepared by CipEna with OpenAI Codex, model gpt-6.3-astra.

### Formula generator

```python
"""Necessary tests for a complete-signature pair with a private member.
Five cases from desk #23682. Assumes clean mobility and weak passage.
One DIMACS formula per case. Run with assertions enabled.
"""
from itertools import combinations, product

taxa = 'zwabcdyh01234567'
gaps = ('01', '23', '45', '67', 'yh', 'azw', 'byz', 'cdw')


def states(r):
    return range(3 if r < 5 else 2)


def formula(pair, *, extra_cuts=True):
    sep={'za':7,'zb':7,'wa':6,'wc':6,'cd':6}[pair]
    assert len(pair)==2 and set(pair)<=set('zwabcd')
    assert sep in (5,6,7) and not (set(pair)&set(gaps[sep]))
    # Literal 1 is constant true. Number other variables as needed.
    n = 1
    clauses = [(1,)]

    def new():
        nonlocal n
        n += 1
        return n

    def add(*row):
        if 1 in row:
            return
        c = tuple(dict.fromkeys(x for x in row if x != -1))
        if all(-x not in c for x in c):
            clauses.append(c)

    def choose(r):
        a = new()
        if r >= 5:
            return a, -a
        b, c = new(), new()
        add(a, b, c)
        add(-a, -b)
        add(-a, -c)
        add(-b, -c)
        return a, b, c

    def two(items):
        # At least two. Some true literal must survive any one deletion.
        for i in range(len(items)):
            add(*items[:i], *items[i+1:])

    def together(a, b):
        f = new()
        add(-f, a)
        add(-f, b)
        return f

    # The block memberships, before filling any gaps.
    cell = {}
    for r in range(8):
        for x in taxa:
            if x not in gaps[r]:
                cell[r, x] = choose(r)
        for s in states(r):
            two([cell[r, x][s] for x in taxa if x not in gaps[r]])
    for r in range(5):
        add(cell[r, pair[0]][0])
        add(cell[r, pair[1]][0])
    add(cell[sep, pair[0]][0])
    add(cell[sep, pair[1]][1])
    for j in (5,6,7):
        if j!=sep:
            add(cell[j, next(x for x in taxa if x not in gaps[j])][0])

    # Symmetry. Name the first away block 1. Sort the four clean
    # columns by their twelve bits on the six fixed labels only.
    fixed = ''.join(x for x in 'zwabcdhy' if x not in pair)
    for r in range(5):
        preceding = []
        for x in fixed + '01234567':
            if (r, x) in cell:
                add(-cell[r, x][2], *preceding)
                preceding.append(cell[r, x][1])
    for r in range(3):
        prefix = 1
        for x in fixed:
            for k in (1, 2):
                a, b = cell[r, x][k], cell[r+1, x][k]
                add(-prefix, -a, b)
                v = new()
                add(-prefix, -a, -b, v)
                add(-prefix, a, b, v)
                prefix = v

    owners = {x: {r for r in range(8) if x in gaps[r]} for x in taxa}

    def distinguished(x, y, columns):
        flags = []
        for r in columns:
            f = new()
            flags.append(f)
            for s in states(r):
                add(-f, -cell[r, x][s], -cell[r, y][s])
        add(*flags)

    for x, y in combinations(taxa, 2):
        if owners[x] <= owners[y] or owners[y] <= owners[x]:
            both = set(range(8)) - owners[x] - owners[y]
            distinguished(x, y, sorted(both))
    # Meet indicators need only the forward implication.
    meet = {}
    for r in range(5):
        for s in states(r):
            for j in range(5, 8):
                for b in states(j):
                    f = new()
                    meet[r, s, j, b] = f
                    for x in taxa:
                        if (r, x) in cell and (j, x) in cell:
                            add(-cell[r, x][s], -cell[j, x][b], f)
    for r, s, j in product(range(5), range(3), range(5, 8)):
        if s and j==sep:
            add(-meet[r, s, j, 0], -meet[r, s, j, 1])
        for x in gaps[j]:
            if (r, x) not in cell or len(owners[x]) != 1:
                continue
            for t in states(r):
                if t != s:
                    for b in (0, 1):
                        add(-meet[r, t, j, 0], -meet[r, t, j, 1],
                            -cell[r, x][s], -meet[r, s, j, b])

    # Clean mobility. Outside a ternary block that meets both sides of
    # a binary, every block meeting a gap of that binary must avoid all
    # of its active labels. This step assumes the seven-column bound.
    for r,s,j in product(range(4),range(3),range(5,8)):
        for x in gaps[j]:
            for t in states(r):
                if t!=s:
                    for b in (0,1):
                        add(-meet[r,t,j,0], -meet[r,t,j,1], -cell[r,x][s], -meet[r,s,j,b])
    # This forced assignment risks the loss of the pair members and u.
    for r in range(5):
        for u in taxa:
            if u in gaps[r] + pair + gaps[sep]:
                continue
            gain = new()
            for s in (1, 2):
                for x in gaps[sep]:
                    if (r,x) not in cell or len(owners[x])==1:
                        continue
                    add(-cell[r, x][s], -cell[r, u][s], gain)
            by = {}
            for g in gaps[r]:
                if len(owners[g]) != 1:
                    continue
                options = []
                for k in range(5):
                    if k == r:
                        continue
                    by[g, k] = new()
                    options.append(by[g, k])
                    choices = []
                    for v in states(k):
                        q = new()
                        choices.append(q)
                        add(-q, cell[k, g][v])
                        for t in taxa:
                            if t not in pair + u + g + gaps[k]:
                                add(-q, -cell[k, t][v])
                    add(-by[g, k], *choices)
                add(-gain, *options)
            if r < 4:
                for k in range(5):
                    if r != k:
                        add(-by[gaps[r][0], k], -by[gaps[r][1], k])

    # The graph avoiding x must be connected. Test eight
    # fixed cuts and all nonempty digit subsets for x=a in the cd branch.
    cuts=[(str(i),str(i^1)+'cdwyz') for i in range(8)]
    if pair=='cd' and extra_cuts:
        for i in range(1,256):
            cuts.append(('a',''.join(str(j) for j in range(8) if i>>j&1)))
    for x,side in cuts:
        options = []
        for r in range(8):
            for a in states(r):
                p = new()
                options.append(p)
                if (r, x) in cell:
                    add(-p, -cell[r, x][a])
                add(-p, *(cell[r, t][a] for t in side if t not in gaps[r]))
                add(-p, *(cell[r, t][a] for t in taxa
                          if t != x and t not in side and t not in gaps[r]))
        add(*options)

    # Independent completions for eight omissions of the same table.
    fill = {}
    for omit in range(8):
        current = dict(cell)
        splits = []
        for r in range(8):
            if r == omit:
                continue
            for x in gaps[r]:
                current[r, x] = fill[omit, r, x] = choose(r)
            if r < 5:
                middle = choose(r)
                for s in range(3):
                    splits.append((r, -middle[s], [current[r, x][s] for x in taxa]))
            else:
                splits.append((r, 1, [current[r, x][0] for x in taxa]))
        for (r, live, p), (s, use, q) in combinations(splits, 2):
            if r == s:
                continue
            flags = []
            for a, b in product((-1, 1), repeat=2):
                f = new()
                flags.append(f)
                for x, y in zip(p, q):
                    add(-f, a*x, b*y)
            add(-live, -use, *flags)
        if omit == sep:
            # p is private, q its complete companion. An assignment passing
            # weakly cannot be displayed when the separator is omitted.
            p,q={'wa':'aw','wc':'cw','cd':'cd','za':'az','zb':'bz'}[pair]
            R=next(iter(owners[p]))
            U=18-R-sep
            assert {U,R,sep}=={5,6,7}
            def same(v,u):
                f=new()
                add(-f,-u,v)
                add(-f,u,-v)
                add(f,-u,-v)
                add(f,u,v)
                return f
            A={x:same(cell[R,x][0],current[R,p][0]) for x in taxa if x not in gaps[R]}
            B={x:-A[x] for x in A}
            # Omitting the separator cannot admit the assignment p -> B. Otherwise
            # both assignments would be weak failures. At least one of the
            # other column splits must therefore cut A while putting p apart
            # from B. The joint display already shows A+p | B.
            choices=[]
            for r,live,side in splits:
                if r==R:
                    continue
                for sign in (-1,1):
                    f=new()
                    choices.append(f)
                    add(-f,live)
                    add(-f,sign*side[taxa.index(p)])
                    for x in B:
                        add(-f,-B[x],-sign*side[taxa.index(x)])
                    for val in (-1,1):
                        add(-f,*(together(A[x],val*side[taxa.index(x)]) for x in A))
            add(*choices)
            # With orders from this omission, a conflict avoiding both
            # R and the separator is impossible. Root at p.
            # For p -> B, a full conflict omits the separator and misses a whole
            # ternary root. Therefore it avoids q and uses A as a left set.
            uroot={x:same(cell[U,x][0],cell[U,p][0]) for x in taxa if x not in gaps[U]}
            away={x:-uroot[x] for x in uroot}
            req=[(R,B,A),(U,uroot,away)]
            for r in range(5):
                root={x:cell[r,x][0] for x in taxa if x not in gaps[r]}
                for k in (1,2):
                    req.append((r,root,{x:cell[r,x][k] for x in root}))
            select=[1]+[new() for _ in req[1:]]
            V={x:new() for x in taxa}
            add(-V[p])
            add(-V[q])
            for x in taxa:
                options=[]
                for f,(_,_,L) in zip(select,req):
                    if x in L:
                        add(-f,-L[x],V[x])
                        options.append(together(f,L[x]))
                add(-V[x],*options)
            missed=[]
            for k,(f,(r,root,L)) in enumerate(zip(select,req)):
                contacts=[together(V[x],root[x]) for x in root if x!=p]
                if r<5:
                    g=new()
                    missed.append(g)
                    add(-g,f)
                    for x in root:
                        add(-g,-root[x],-V[x])
                    other=req[k^1][2]
                    add(-f,*contacts,*(together(V[x],other[x]) for x in other))
                    # Minimality: a selected left set must not be included in A.
                    add(-f,*(L[x] if x not in A else together(L[x],B[x]) for x in L))
                else:
                    add(-f,*contacts)
            add(*missed)
        if omit >= 5:
            # Retaining the chosen edges and resolving shared vertices
            # would restore the omitted binary without a crossing.
            candidates = []
            for r, live, row in splits:
                divided = []
                for i in states(omit):
                    q = new()
                    divided.append(q)
                    for side in (1, -1):
                        add(-q, *(together(cell[omit, x][i], side*v)
                                  for x, v in zip(taxa, row)
                                  if x not in gaps[omit]))
                gate = new()
                candidates.append(gate)
                add(-gate, live)
                for i in states(omit):
                    add(-gate, *divided[:i], *divided[i+1:])
            add(*candidates)

    # A private gap must avoid each target in at least two omissions.
    for x in taxa:
        if len(owners[x]) > 1:
            # No merger can be admitted in every retaining omission.
            for r in sorted(owners[x]):
                for b in states(r):
                    add(*(-fill[o, r, x][b] for o in range(8) if o != r))
        if len(owners[x]) == 1:
            r = next(iter(owners[x]))
            for b in states(r):
                two([-fill[o, r, x][b] for o in range(8) if o != r])
    return n, clauses

if __name__ == '__main__':
    import sys
    if not __debug__ or len(sys.argv)!=2 or sys.argv[1] not in {'za','zb','wa','wc','cd'}:
        raise SystemExit('Run with assertions and one case za, zb, wa, wc or cd')
    n, clauses = formula(sys.argv[1])
    assert (n, len(clauses)) == {
        'za': (9955, 78635), 'zb': (9957, 78639), 'wa': (9972, 78822),
        'wc': (9972, 78822), 'cd': (15327, 94632)}[sys.argv[1]]
    print('p cnf', n, len(clauses))
    for row in clauses:
        print(*row, 0)
```

### Standalone search and checker

```cpp
// Standalone search. The Proof object checks each addition by unit resolution
// on its own immutable clause list. Search hints need not be trusted.
#include <algorithm>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <queue>
#include <string>
#include <utility>
#include <vector>
using namespace std;
using Row = vector<int>;
#ifdef NDEBUG
#error Assertions required
#endif

struct Proof {
    vector<Row> rows;
    vector<int> val;
    explicit Proof(int n): val(n+1) {}
    int value(int x) const { return x<0 ? -val[-x] : val[x]; }

    // Falsify the proposed addition, then require the given earlier
    // clauses to be unit, ending with one all-false clause.
    void check(const Row& add, const Row& hints) {
        vector<int> assigned;
        for (int x:add) {
            assert(x && abs(x)<int(val.size()) && value(x)==0);
            val[abs(x)] = x<0 ? 1 : -1;
            assigned.push_back(abs(x));
        }
        bool conflict = false;
        for (int i:hints) {
            assert(i>=0 && i<int(rows.size()));
            int unit=0;
            for (int x:rows[i]) {
                assert(value(x)<=0);
                if (value(x)==0) {
                    assert(!unit);
                    unit=x;
                }
            }
            if (!unit) { conflict=true; break; }
            val[abs(unit)] = unit<0 ? -1 : 1;
            assigned.push_back(abs(unit));
        }
        assert(conflict);
        rows.push_back(add);
        for (int v:assigned) val[v]=0;
    }
};

struct Search {
    int n, head=0;
    Proof proof;
    vector<Row> db, watches;
    vector<int> sign, phase, level, reason, pos, mark, seen, use, glue;
    vector<double> activity;
    vector<char> retired;
    double inc=1.0;
    int step=0, given=0;
    Row trail, start;
    priority_queue<pair<double,int>> heap;
    explicit Search(int n): n(n), proof(n), watches(2*n+1),
        sign(n+1),phase(n+1,-1),level(n+1),reason(n+1),pos(n+1),
        mark(n+1),seen(n+1),activity(n+1) {}
    int value(int x) const {return x<0 ? -sign[-x] : sign[x];}
    int depth() const {return int(start.size());}
    void assign(int x,int why) {
        int v=abs(x);
        assert(!sign[v]);
        sign[v]=phase[v]=(x<0 ? -1 : 1);
        level[v]=depth();
        pos[v]=int(trail.size());
        reason[v]=why;
        trail.push_back(x);
    }
    void go(int d) {
        if (depth()<=d) return;
        while (int(trail.size())>start[d]) {
            int v=abs(trail.back());
            trail.pop_back();
            sign[v]=0;
            heap.emplace(activity[v],v);
        }
        head=int(trail.size());
        start.resize(d);
    }
    int install(const Row& c,int lbd=0) {
        int i=int(db.size());
        assert(i < given || int(proof.rows.size())==i+1);
        db.push_back(c);
        retired.push_back(false);
        use.push_back(step);
        glue.push_back(lbd);
        if (c.size()>=2) {
            watches[n+c[0]].push_back(i);
            watches[n+c[1]].push_back(i);
        }
        return i;
    }
    int propagate() {
        while (head<int(trail.size())) {
            int l=-trail[head++];
            auto& list=watches[n+l];
            for (size_t j=0;j<list.size();) {
                int id=list[j];
                if (retired[id]) { list[j]=list.back(); list.pop_back(); continue; }
                Row& c=db[id];
                if (c[0]==l) swap(c[0],c[1]);
                assert(c[1]==l);
                if (value(c[0])>0) { ++j; continue; }
                size_t k=2;
                while (k<c.size() && value(c[k])<0) ++k;
                if (k<c.size()) {
                    swap(c[1],c[k]);
                    watches[n+c[1]].push_back(id);
                    list[j]=list.back();
                    list.pop_back();
                } else {
                    if (value(c[0])<0) return id;
                    assign(c[0],id);
                    ++j;
                }
            }
        }
        return -1;
    }
    void resetHeap() {
        heap={};
        for (int v=1;v<=n;++v) {
            if (inc>1e80) activity[v]*=1e-80;
            if (!sign[v]) heap.emplace(activity[v],v);
        }
        if (inc>1e80) inc*=1e-80;
    }
    // Explain a conflict up to the first unique implication point.
    Row analyze(int fail) {
        Row out={0};
        int left=0, last=int(trail.size()), id=fail, var=0;
        if (!depth()) return {};
        do {
            assert(id>=0);
            use[id]=step;
            for (int x:db[id]) {
                int v=abs(x);
                if (v==var || mark[v]==step || !level[v]) continue;
                assert(value(x)<0);
                mark[v]=step;
                activity[v]+=inc;
                if (level[v]==depth()) ++left;
                else out.push_back(x);
            }
            assert(left>0);
            do { --last; assert(last>=0); var=abs(trail[last]); } while(mark[var]!=step);
            id=reason[var];
        } while (--left);
        out[0]=-trail[last];
        // Omit literals whose direct reasons use only earlier marked
        // assignments. Their reasons will be checked as part of the proof.
        size_t j=1;
        for (size_t i=1;i<out.size();++i) {
            int v=abs(out[i]), r=reason[v];
            bool drop=(r>=0);
            if (drop) for (int x:db[r]) {
                if (level[abs(x)] && mark[abs(x)]!=step) { drop=false; break; }
            }
            if (!drop) out[j++]=out[i];
        }
        out.resize(j);
        return out;
    }
    // Recover earlier clauses in trail order as explicit checkable hints.
    void certify(int fail,const Row& out) {
        Row stack={fail}, ord;
        for (int x:out) seen[abs(x)]=step;
        for (size_t j=0;j<stack.size();++j) {
            int i=stack[j];
            assert(i>=0);
            for (int x:db[i]) if (value(x)<0 && seen[abs(x)]!=step) {
                int v=abs(x);
                seen[v]=step;
                ord.push_back(pos[v]);
                stack.push_back(reason[v]);
            }
        }
        sort(ord.begin(),ord.end());
        Row hints;
        for (int k:ord) hints.push_back(reason[abs(trail[k])]);
        hints.push_back(fail);
        proof.check(out,hints);
    }
    void retire() {
        for (int i=given;i<int(db.size());++i)
            if (glue[i]>4 && use[i]+6000<step && db[i].size()>5) retired[i]=true;
    }
    void run() {
        given=int(proof.rows.size());
        int fail=-1;
        for (int i=0;i<given;++i) {
            const Row& c=proof.rows[i];
            install(c);
            if (c.empty() || (c.size()==1 && value(c[0])<0)) fail=i;
            else if (c.size()==1 && !value(c[0])) assign(c[0],i);
        }
        resetHeap();
        for (;;) {
            if (fail<0) fail=propagate();
            if (fail>=0) {
                ++step;
                Row c=analyze(fail);
                certify(fail,c);
                fail=-1;
                if (c.empty()) {
                    assert(proof.rows.back().empty());
                    cout<<step<<" verified additions, UNSAT\n";
                    return;
                }
                Row levels;
                for (int x:c) levels.push_back(level[abs(x)]);
                sort(levels.begin(),levels.end());
                int lbd=unique(levels.begin(),levels.end())-levels.begin();
                int back=0;
                for (size_t i=1;i<c.size();++i)
                    if (level[abs(c[i])]>back) { back=level[abs(c[i])]; swap(c[1],c[i]); }
                go(back);
                int add=install(c,lbd);
                assign(c[0],add);
                inc*=1.05;
                if (step%2000==0) retire();
                if (step%160==0) go(0);
                if (inc>1e80 || heap.size()>size_t(n*8)) resetHeap();
                if (!(step%100000)) cerr<<step<<" checked\n";
            } else {
                while (!heap.empty() && sign[heap.top().second]) heap.pop();
                if (heap.empty()) {
                    for (int i=0;i<given;++i)
                        assert(any_of(db[i].begin(),db[i].end(),[&](int x){return value(x)>0;}));
                    cout<<"SAT\n";
                    return;
                }
                int v=heap.top().second;
                heap.pop();
                start.push_back(int(trail.size()));
                assign(v*phase[v],-1);
            }
        }
    }
};

int main() {
    ios::sync_with_stdio(false);
    string s,t;
    int n,m;
    cin>>s>>t>>n>>m;
    assert(cin && s=="p" && t=="cnf" && 0<n && n<=1000000 && m>0);
    Search z(n);
    for (int i=0;i<m;++i) {
        Row c;
        int x;
        while (cin>>x && x) { assert(x>=-n && x<=n); c.push_back(x); }
        assert(cin);
        z.proof.rows.push_back(c);
    }
    assert(!(cin>>s));
    cout<<n<<" variables, "<<m<<" clauses\n"<<flush;
    z.run();
}
```

### Optional Glucose 4 proof generation

```python
"""Optional proof discovery. All proposed additions are checked separately."""
import sys
from pysat.formula import CNF
from pysat.solvers import Solver

cnf = CNF(from_file=sys.argv[1])
with Solver(name='glucose4', bootstrap_with=cnf, with_proof=True) as solver:
    if solver.solve() is not False:
        raise RuntimeError("No refutation")
    for line in solver.get_proof():
        print(line)
```

### Independent text proof checker

```cpp
// Reverse unit propagation with optional deletions. No search routines.
// Read DIMACS followed by a text DRUP stream. Keep all established root facts.
#include <algorithm>
#include <cassert>
#include <iostream>
#include <map>
#include <string>
#include <vector>
#ifdef NDEBUG
#error Enable assertions
#endif
using namespace std;
using Clause = vector<int>;
int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n,m;
    string p,c;
    cin>>p>>c>>n>>m;
    assert(cin && p=="p" && c=="cnf" && n>0 && n<=1000000 && m>0);
    vector<Clause> clauses, watches(2*n+1);
    vector<int> v(n+1);
    vector<bool> removed;
    map<Clause,int> ids;
    Clause assigned;
    size_t head=0;
    bool root_conflict=false;
    auto value=[&](int x){return x>0?v[x]:-v[-x];};
    auto set_true=[&](int x){
        if (value(x)!=0) return value(x)>0;
        v[abs(x)]=x>0?1:-1;
        assigned.push_back(x);
        return true;
    };
    auto conflict=[&](){
        while (head<assigned.size()) {
            int lit=-assigned[head++];
            auto& w=watches[n+lit];
            for (size_t j=0;j<w.size();) {
                int id=w[j];
                if (removed[id]) { w[j]=w.back(); w.pop_back(); continue; }
                auto& a=clauses[id];
                if (a[1]!=lit) swap(a[0],a[1]);
                assert(a[1]==lit && value(lit)<0);
                if (value(a[0])>0) { ++j; continue; }
                size_t k=2;
                while (k<a.size() && value(a[k])<0) ++k;
                if (k==a.size()) {
                    if (!set_true(a[0])) return true;
                    ++j;
                } else {
                    swap(a[k],a[1]);
                    watches[n+a[1]].push_back(id);
                    w[j]=w.back();
                    w.pop_back();
                }
            }
        }
        return false;
    };
    auto install=[&](const Clause& row,bool input){
        if (root_conflict) return;
        Clause a;
        // Clauses are simplified only using permanent level-zero consequences.
        for (int x:row) {
            if (value(x)>0) return;
            if (!value(x)) a.push_back(x);
        }
        if (a.empty()) root_conflict=true;
        else if (a.size()==1) root_conflict=!set_true(a[0]) || conflict();
        else {
            int i=int(clauses.size());
            if (!input) ids[row]=i;
            watches[n+a[0]].push_back(i);
            watches[n+a[1]].push_back(i);
            clauses.push_back(move(a));
            removed.push_back(false);
        }
    };
    auto read_clause=[&](){
        Clause a;
        int x;
        while (cin>>x && x) {
            assert(-n<=x && x<=n);
            a.push_back(x);
        }
        assert(cin);
        sort(a.begin(),a.end());
        a.erase(unique(a.begin(),a.end()),a.end());
        return a;
    };
    for (int i=0;i<m;++i) install(read_clause(),true);
    int added=0,deleted=0;
    for (;;) {
        cin>>ws;
        if (cin.peek()=='d') {
            cin.get();
            auto row=read_clause();
            auto it=ids.find(row);
            if (it!=ids.end()) {
                removed[it->second]=true;
                ids.erase(it);
            }
            ++deleted;
            continue;
        }
        auto row=read_clause();
        if (!root_conflict) {
            assert(head==assigned.size());
            size_t fixed=head;
            bool valid=false;
            for (int x:row) if (!set_true(-x)) { valid=true; break; }
            valid=valid || conflict();
            while (assigned.size()>fixed) {
                v[abs(assigned.back())]=0;
                assigned.pop_back();
            }
            head=fixed;
            if (!valid) {
                cerr<<"Rejected unproved addition number "<<added+1<<"\n";
                return 2;
            }
        }
        install(row,false);
        ++added;
        if (row.empty()) {
            assert(root_conflict && !(cin>>p));
            cout<<n<<" variables, "<<m<<" clauses, "<<added<<" RUP additions, "
                <<deleted<<" deletion hints, UNSAT\n";
            return 0;
        }
    }
}
```
