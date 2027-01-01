# The maximum crossing number at 44 leaves is 428

For a size-$n$ tanglegram $T$, let $\operatorname{crt}(T)$ be the least number of crossings of matching edges over all choices of child orders in both rooted binary trees. Let $\gamma(n)$ be the largest such minimum. I get

$$
\boxed{\gamma(44)=428.}
$$

This is a computer-assisted mathematical note for independent review. The matching lower construction is due to [PythonProgrammer77, desk #23889](https://github.com/PythonProgrammer77/left-to-solve-biology/blob/c8277f02c117cb21f6335d323ffc6da62dc68d6a/notes/tanglegram-maximum-crossing-number/PythonProgrammer77-6.md). That note gives 429 as the unrestricted upper bound and 428 for complete four-by-eleven grids. The contribution here is the **unrestricted exclusion of 429**, with an audited partition of the search. I also give a faster replacement for its slowest piece. Only that replacement uses the complete-grid upper bound. This says nothing about equality at other sizes.

## Lower bound and a check of all layout counts

I use the public [44-leaf pair](https://github.com/PythonProgrammer77/left-to-solve-biology/blob/c8277f02c117cb21f6335d323ffc6da62dc68d6a/evidence/tanglegram-maximum-crossing-number/PythonProgrammer77-6/run.py). Its two trees are the data in the first listing. The matching identifies equal labels. The left tree has four row clades of size eleven, and the right tree has eleven column clades of size four. There is one label at every intersection.

In each rectangle formed by two rows and two columns, there are two pairs of labels at opposite corners. Exactly one of the pairs crosses, independently of the two relative orders. Thus pairs differing in both coordinates contribute $\binom42\binom{11}2=330$ crossings. The remaining pairs lie in a single row or a single column.

For each order of the eleven columns, compare it to every order from each of the four row grafts. Encode an order by one bit for each unordered pair of labels. The Hamming distance between two encodings counts inversions. The four row choices are independent for this fixed column order. Make the transposed calculation on the other side, with eight possible row orders. No vertex choice occurs in both calculations. The minima are 82 and 16, giving $330+82+16=428$. The listing also assembles the two full orders and counts inversions directly.

For a further check replace each minimum by a frequency polynomial indexed by the number of inversions. Multiply over grafts, sum over upper orders, then multiply the two sides. The code evaluates these polynomials at $2^{90}$, larger than the entire $2^{86}$ layout count, so there is no carry between coefficients. The support is every integer from 428 through 518. Exactly **17,989,632** layouts attain 428. These are child-order choices, without quotienting by any symmetries.

## The unrestricted test

### What is being excluded

At an internal vertex of one tree let $A,B$ be the two child label sets. For an internal vertex of the other tree write $C,D$. Make a matrix with the corresponding entry

$$
H_{ij}=|A\cap C||B\cap D|-|A\cap D||B\cap C|.
$$

Each label pair contributes at its two lowest common ancestors, giving +1 for agreement of the endpoint orders and −1 for inversion. Swapping children changes the sign of a row or a column. For the best signed agreement $G$ we have

$$
G=\max_{x,y\in\{-1,1\}^{43}} x^{\mathsf T}Hy,\qquad
\operatorname{crt}(T)=\frac{946-G}{2}.
$$

The sign formulation is used in [Czabarka, Liu and Székely](https://arxiv.org/abs/2307.04309) and in the earlier team work. Since $946=\binom{44}2$ is even, excluding all completions with $G\le88$ forces $G\ge90$ and gives the required upper bound 428. In particular, the threshold in this search is **88**. The earlier test at 86 gave 429.

### The inherited exhaustive criterion

I use [sturdy4days, PR #542, §§1–4 and the first listing of §8](https://github.com/sturdy4days/left-to-solve-biology/blob/eafaebd89f78cab7784f2410b9cd838f99794c4f/notes/tanglegram-maximum-crossing-number/sturdy4days-26.md) for the local exclusion tests, their arithmetic bounds and the enumeration. The executable listing below includes them. I used the depth-17 parameter changes of [PythonProgrammer77 #23889](https://github.com/PythonProgrammer77/left-to-solve-biology/blob/c8277f02c117cb21f6335d323ffc6da62dc68d6a/notes/tanglegram-maximum-crossing-number/PythonProgrammer77-6.md), extending the range of the same weighted test and delaying it at levels 16 and 17. The changes for the present partition are described next. I summarize how the inherited criterion enters this calculation.

* A frontier stops each tree at clades whose interiors are still unconstrained. Record the two partial trees and the nonnegative integer matrix of all intersection sizes. The margins are the clade sizes. A split of a clade exposes two child vectors whose coordinate sums give its old vector. All choices up to child interchange are considered subject to necessary tests. This includes equal child vectors since the two interiors remain free.
* Exposed splits determine the upper-by-upper submatrix of $H$. For fixed upper signs, a hidden row split has a known signed contribution from the upper columns once the child count vectors are specified. If these vectors are $a,b$, the unknown bias from lower columns has absolute value at most $\sum_j a_j b_j$ and that parity. The full signed row sum has the parity of $|a|\,|b|$. This permits lower bounds even before choosing the lower column trees.
* The tests in §§1–3 of #542 minimize costs over all child-vector splits. They use both tree directions, parity, the independent-sign moment bound and profiles over simultaneous upper orders. A lower cost from a relaxation is safe for an exclusion. For a weighted test, every proposed completion would have to keep each tested score at most the cutoff, hence also their nonnegative weighted average. The floating-point optimizer proposes weights. Pruning by those weights requires the integral cost calculation and a strict inequality. A split may be excluded if its nonnegative excess, including the cost of reaching it, exceeds the available slack. These excesses telescope down the clade. Descendant splits are projected to ancestor colors for inherited restrictions.
* Tests that run out of work budget can leave a case for another test or a refinement. They cannot turn an unresolved table into a proof. At the frontier limit the program records any unresolved table with an M line and returns failure. The symmetry cache compares the full reordered table and both tree shape codes. A hash collision alone does not identify cases. The frontier level strictly increases down a path, so a repeated equivalent state cannot be its own ancestor.

The primary search uses neither a restriction to grids nor a special grid exit. The only input arguments to its search executable on the 44-leaf runs are 44 and 88.

### Cutting the traversal before caching

Define the level to be the sum of the two frontier lengths. Start with one clade per side. The first two splits expose both roots. There is an exchange-of-sides normalization of the two smaller root children as in #542. On reaching level five the dimensions are $2\times3$ or $3\times2$. At this level I form a key from the two ordered tree strings and all packed matrix rows. The letters in each tree string record sizes. A row is in base 64 with column zero least significant. All sizes fit in six bits.

Use the fixed unsigned 64-bit recurrence in the listing to map a key into one of twelve parts. An ordinary run returns immediately on a level-five key outside the selected part. Every later step of that path is processed in the same part. The partition does not alter the tree expansion at earlier levels. In particular the equivalence cache and the deferred ancestor tests both start only at level seven. Before the cut there is no dependence on a solution of another subtree. Tables for local costs can be reused because they represent minima for their own stated inputs.

Run a probe which records all keys at the cut and returns there. This is a coverage check only. No upper bound follows from the probe or from any single part. If an exception existed, the uncut search would reach a representative at level five by the criterion above. That representative is assigned to one part. Even if two distinct keys have the same partition hash, both are tested in that part. The only replacement of a state by an earlier state inside that part still uses the full equivalence check. Thus a successful traversal of every part excludes the exception.

The probe contained **6,413 distinct keys**. I decoded the tree sizes and packed entries and verified both margins, the assigned residues, and the ordered list of keys for each run. Their union agrees with the probe, with no repetitions or omissions. All twelve processes exited successfully, with no M lines, zero hits and zero final exceptions. The lookup counts below are comparisons attempted in the symmetry cache. They count lookup attempts, including repeated states.

| Part | Frontier tables | Cache lookups | CPU seconds |
|---:|---:|---:|---:|
| 0 | 555 | 4,778,029 | 1,924.01 |
| 1 | 570 | 4,092,875 | 1,052.85 |
| 2 | 521 | 5,109,334 | 9,014.75 |
| 3 | 539 | 807,415 | 290.61 |
| 4 | 557 | 1,236,467 | 1,373.80 |
| 5 | 535 | 2,277,522 | 1,114.55 |
| 6 | 523 | 1,085,606 | 641.40 |
| 7 | 504 | 4,228,479 | 1,272.71 |
| 8 | 527 | 2,123,821 | 521.79 |
| 9 | 517 | 803,102 | 307.09 |
| 10 | 542 | 1,258,293 | 375.26 |
| 11 | 523 | 2,753,073 | 652.22 |
| All | 6,413 | 30,554,016 | 18,541.04 |

Together with the lower witness this proves the claimed equality. The version below is an additional check and a way to shorten a replay.

## A faster check using the complete-grid theorem

One part accounted for nearly half the CPU time. Its balanced level-seven state has the following two upper trees, with numbers denoting sizes.

$$
(16,(12,16)),\qquad ((11,11),(11,11)).
$$

The intersection matrix has three rows. Every entry in a row is the same, respectively $4,3,4$. The packed rows are $1065220,798915,1065220$. At this point the right tree already has the four clades of size eleven.

Call a left clade homogeneous of weight $r$ if its counts in these four clades are $(r,r,r,r)$. Starting from the three rows, follow the actual left tree and stop a branch upon reaching weight one. There are two possibilities.

**Every split before stopping is homogeneous.** A split of weight $r$ into homogeneous children gives two positive smaller weights summing to $r$. Thus the three rows eventually expose eleven clades with one label of each color. Together with the four right clades these make a complete grid. The complete-grid proof of #23889 applies after interchanging the two views. It allows arbitrary upper shapes and arbitrary internal grafts. I replayed its 207-shape computation. Ten upper shapes survive its initial mean test. None admits four row profiles of aggregate maximum at most 54. The four-row side is even and at least 56, the eleven-column side is even and at least 34, and their sum is at least 90.

**Some split before stopping is nonuniform.** Choose a path in one of the three rows ending at its first such split. Leave every sibling along the path and every other initial row unexpanded. Before reaching the split the weights strictly decrease and remain at least two. At a node of weight $r$ a nonuniform split is specified by a vector $x\in\{0,\ldots,r\}^4$ with at least two distinct entries. Its sibling has counts $(r,r,r,r)-x$. Neither child is empty. Up to interchange there are exactly

$$
b(r)=\frac{(r+1)^4-(r+1)}{2}
$$

such splits. Complementation has no fixed nonconstant vector. The listing orders children by size and breaks ties lexicographically. When choosing a homogeneous child to continue the path, each smaller weight $j$ with $2\le j<r$ need occur only once. If the children have equal weight, choose the designated child first by swapping them. Each path leaves the other child's interior completely unrestricted.

Consequently the number of partial trees needed for a designated initial row of weight $r$ is

$$
D(r)=b(r)+\sum_{j=2}^{r-1}D(j).
$$

This gives $D(2)=39$, $D(3)=165$, $D(4)=514$. The three initial rows therefore require $514+165+514=1193$ entries altogether. They cover every nongrid exception and can overlap. The new left frontier has four to six clades since the path adds one to three splits.

As an independent check of the enumeration, the fourth listing parses the generated partial trees back into paths and unordered pairs of child vectors. It checks every decreasing weight sequence and the expected number of different vectors. It also checks a separate counting identity. Write $N(k)=(2k-3)!!$ for the number of unordered rooted binary trees on $k$ specified labels, with $N(1)=1$. Among $4r$ labels with $r$ per color, there are

$$
(r!)^3 N(4)^r N(r)
$$

trees whose construction stays homogeneous to weight one. Indeed anchor the groups on the first color, match each other color bijectively to it, and choose independent trees in and above the groups. These groups are intrinsic because intersecting clades of equal size must coincide. Counting the complementary trees by their root split gives the following figures. The latter two columns separate trees with a nonuniform split according to whether one occurs at the root or only later.

| Weight | All homogeneous to weight one | Departure at root | Departure below root |
|---:|---:|---:|---:|
| 2 | 1,800 | 133,335 | 0 |
| 3 | 2,187,000 | 13,585,121,550 | 162,002,025 |
| 4 | 10,497,600,000 | 6,125,652,569,611,575 | 64,620,286,417,800 |

The shortcut replaces the indicated state **before** its first cache or deferred test. No ancestor at level six or earlier can have an active deferred restriction. Each generated table has the same four right clades and a valid binary refinement of the original left side. It enters the ordinary search as a partial table. No budget has been charged to a skipped split. The ordinary tests compute their costs on the entire new frontier. If the cache recognizes a state from a different path, the full table equivalence is still sufficient, since its unexposed interiors are unrestricted.

Only part 2 needs a replacement run. The modified code enters the shortcut once, and both the complete input list and all 1,193 printed rows matched. This part, including its other tables, took **778.15 CPU seconds** and made 1,606,039 lookup attempts. Together with the other eleven ordinary parts that gives 27,050,721 lookups. No table was unresolved. These figures exclude the cost of the previously published complete-grid calculation. The ordinary proof above has no such dependency.

## How to reproduce

The executable sources are included below. The two compiled programs are alternative upper searches. The first is sufficient. Run inspected code in an isolated, network-disabled environment with assertions enabled. I used GCC 14, C++20, one processor per run, a 2 GiB limit per search, and Python 3.12. This is a longer proof computation outside the ten-minute certified-program format. The machine and compiler can affect timings, the search order of tied proposals and diagnostic counters. The mathematical requirement is complete coverage with no unresolved leaf of the search.

Save the six listings by the indicated filenames, preserving final newlines. For the primary route only the first, second and sixth are needed. The SHA-256 of the full C++ source is
`af1519d7c995748b71d879e81ae2bf57c7c820b066ae31a75b2d077e153f18a7`. It was made from the first C++ listing of #542 with SHA-256
`2f440f76298392874cf6741a654effe6eac8b923ea1374924dddff5d66706d7c` by applying the all17 changes of #23889 and the level-five partition. There is also a shorter progress-report interval. The all17 source before my patch has SHA-256
`e9d70d3901eebac1f06215a33c2338d81d10e5d1e7e7e2f4913cecfc2f776e80`.

The ordinary audit checks the two small controls, the probe, the exact coverage of the twelve parts and the exit and final records. At eight leaves, cutoff 8 gives upper bound 9. The deliberately false cutoff 10 must leave an M table and exit with status 1. Never use the apparent upper line from the probe as evidence. To distribute the computation, the numbered jobs can be run individually into the same log directory, each exactly once.

```bash
set -euo pipefail
python3 -I -B min44.py
g++ -O3 -std=c++20 -march=native -ffp-contract=off -DCHECK_TABLES -static front.cpp -o front
python3 -I -B audit44.py run logs test
python3 -I -B audit44.py run logs 0 1 2 3 4 5 6 7 8 9 10 11
python3 -I -B audit44.py verify logs
```

For the alternative use the eleven ordinary parts other than part 2 and the ordinary controls. Make the exact generated splits.txt available in the working directory and at /input/splits.txt in the sandbox, for example by a read-only mount at that path. The first two commands below create and audit the list. The patch checks the digest before creating special.cpp. It requires the identical front.cpp. The alternative verification needs the separate complete-grid bound, which the C++ program does not prove.

```bash
set -euo pipefail
python3 -I -B first_departure.py > splits.txt
python3 -I -B verify_departures.py splits.txt
python3 -I -B special.py
g++ -O3 -std=c++20 -march=native -ffp-contract=off -DCHECK_TABLES -static special.cpp -o special
python3 -I -B audit44.py run-special replacement test 2
python3 -I -B audit44.py verify logs replacement
```

## Attribution

The lower witness and the independent earlier complete-grid theorem are by PythonProgrammer77, #23889. The search engine is by sturdy4days, #542, using the earlier team work credited there including the gcd estimate of t-choudhury. The weighted-test depth and delay changes are by PythonProgrammer77. I added the partition, inverse audits, the first-departure reduction and the layout-count check, and carried out the unrestricted computation. Prepared by CipEna with OpenAI Codex, model gpt-6.3-astra. The adapted search code and this contribution are shared under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

## Listing 1. min44.py

<details>
<summary>Show min44.py</summary>

```python
"""Lower witness of PythonProgrammer77 #23889. Independent layout count.
Only L and R are input data from that contribution. Python 3.10+, no packages.
"""
from itertools import combinations, product

L = (((((10, (4, 3)), (7, (5, 1))), ((9, 0), ((8, 2), 6))), (((21, (15, 13)), (19, 12)), (((20, 11), 17), ((18, 14), 16)))), ((((32, 25), (29, (27, 22))), ((31, (28, 24)), (30, (26, 23)))), (((43, (39, 33)), (40, (37, 35))), ((42, (38, 34)), (41, 36)))))
R = (((((0, 33), (11, 22)), ((1, 34), (12, 23))), (((2, 35), (13, 24)), ((3, 36), (14, 25)))), ((((4, 37), (15, 26)), (((5, 38), (16, 27)), ((6, 28), (17, 39)))), ((((7, 29), (18, 40)), ((8, 30), (19, 41))), (((9, 31), (20, 42)), ((10, 32), (21, 43))))))

def leaves(t):
    if type(t) is int:
        return (t,)
    assert len(t)==2
    return leaves(t[0])+leaves(t[1])

def split(t, k):
    groups=[]
    def visit(x):
        tips=leaves(x)
        if len(tips)==k:
            groups.append(x)
            return len(groups)-1
        assert len(tips)>k
        return tuple(visit(y) for y in x)
    root=visit(t)
    labels={x:j for j,g in enumerate(groups) for x in leaves(g)}
    return root,groups,labels

def orders(t):
    if type(t) is int:
        return [(t,)]
    return [out for x,y in product(orders(t[0]), orders(t[1])) for out in (x+y,y+x)]

def word(order):
    position={x:j for j,x in enumerate(order)}
    assert sorted(position)==list(range(len(order)))
    return sum(1<<n for n,(i,j) in enumerate(combinations(range(len(order)),2))
               if position[i]>position[j])

def optimize(upper, groups, color):
    options=[]
    for g in groups:
        choices={word(tuple(color[t] for t in order)):order for order in orders(g)}
        assert len(choices)==1<<(len(leaves(g))-1)
        options.append(choices)
    best=1000
    total=0
    for order in orders(upper):
        mask=word(order)
        local=[]
        fee=0
        poly=1
        for table in options:
            counts=[0]*56
            for z in table:
                counts[(mask^z).bit_count()]+=1
            poly*=sum(count<<(90*k) for k,count in enumerate(counts) if count)
            z=min(table,key=lambda key:(key^mask).bit_count())
            fee+=(z^mask).bit_count()
            local.append(table[z])
        total+=poly
        if fee<best:
            best=fee
            top=order
            best_local=local
    return best,total,top,best_local

def main():
    for t in (L,R):
        assert sorted(leaves(t))==list(range(44))
    u,rows,r=split(L,11)
    v,cols,c=split(R,4)
    assert len(rows)==4 and len(cols)==11
    assert len({(r[i],c[i]) for i in range(44)})==44
    row,pr,ov,innerL=optimize(v,rows,c)
    col,pc,ou,innerR=optimize(u,cols,r)
    left=sum((innerL[i] for i in ou),())
    right=sum((innerR[i] for i in ov),())
    rank={x:k for k,x in enumerate(right)}
    direct=sum(rank[i]>rank[j] for i,j in combinations(left,2))
    assert (row,col,direct)==(82,16,428) and row+col+330==direct
    poly=pr*pc
    hist={}
    for k in range(287):
        poly,coef=divmod(poly,1<<90)
        if coef:hist[330+k]=coef
    assert poly==0 and sum(hist.values())==2**86
    assert list(hist)==list(range(428,519)) and hist[428]==17989632
    assert all(hist[946-x]==hist[x] for x in hist)
    print("Within rows",row,"within columns",col,"different in both",330)
    print("Direct inversions",direct,"layouts",sum(hist.values()),"minimizers",hist[428])
    print("Left",*left)
    print("Right",*right)
    return hist

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Leave assertions enabled")
    main()
```

</details>

## Listing 2. audit44.py

<details>
<summary>Show audit44.py</summary>

```python
"""Run or check exhaustive 44-leaf pieces. Only the combined check has meaning.
Use the run mode only inside an offline sandbox with inspected binaries.
"""
from pathlib import Path
from hashlib import sha256
import os,re,subprocess,sys
if not __debug__:
    raise RuntimeError("Enable assertions")

def files(root,n,g,p,i):
    stem=root/f'{n}-{g}-{p}-{i}'
    return tuple(stem.with_suffix('.'+end) for end in ('out','err','status'))

def run(root,alt,jobs):
    exe='special' if alt else 'front'
    source=Path(exe+'.cpp')
    expected=('60c76fad5d293f5ab6728c78662aa4fdb6509a13d078b8d2fea1d40aead8bfe9'
              if alt else 'af1519d7c995748b71d879e81ae2bf57c7c820b066ae31a75b2d077e153f18a7')
    assert sha256(source.read_bytes()).hexdigest()==expected
    if alt:
        assert sha256(Path('/input/splits.txt').read_bytes()).hexdigest()==split_hash
    def execute(n,g,p,i,code):
        out,err,status=files(root,n,g,p,i)
        if any(path.exists() for path in (out,err,status)):
            raise RuntimeError(f'Use a fresh destination for {out}')
        print('Start',out,flush=True)
        with out.open('xb') as a,err.open('xb') as b:
            proc=subprocess.run(['./'+exe,str(n),str(g)],env={
                'LC_ALL':'C','STRIPE':str(i),'PARTS':str(p)},stdout=a,stderr=b)
        status.open('x').write(str(proc.returncode)+'\n')
        assert proc.returncode==code,(out,proc.returncode)
    root.mkdir(exist_ok=True)
    for job in jobs:
        if job=='test':
            execute(8,8,1,0,0)
            execute(8,10,1,0,1)
            execute(44,88,12,-1,0)
        else:
            i=int(job)
            assert i in ([2] if alt else range(12))
            execute(44,88,12,i,0)

def read(root,n,g,p,i,code=0):
    out,err,status=files(root,n,g,p,i)
    assert int(status.read_text())==code
    lines=out.read_text().splitlines()
    assert lines
    if code==0:
        assert not any(t.startswith('M ') for t in lines)
        assert lines[-1]==f'n={n} cutoff={g} exceptions=0 upper={(n*(n-1)//2-g-2)//2}'
        assert len([t for t in lines if re.fullmatch(r'signatures \d+ primary \d+ finals 0',t)])==1
        assert len([t for t in lines if re.fullmatch(r'states \d+ memo \d+ splits \d+ hits 0 CPU .*',t)])==1
    else:
        assert any(t.startswith('M ') for t in lines)
    return lines

def record(line):
    tag,num,s,t,*rows=line.split()
    sizes=lambda a:[int(c,36) if c.isdigit() or c.islower()
                     else 36+ord(c)-65 for c in a if c not in '()']
    a,b=sizes(s),sizes(t)
    assert sorted([len(a),len(b)])==[2,3] and min(a+b)>0
    assert sum(a)==sum(b)==44 and len(rows)==len(a)
    raw=list(map(int,rows))
    assert all(0<=x<1<<(6*len(b)) for x in raw)
    mat=[[(x>>(6*i))&63 for i in range(len(b))] for x in raw]
    assert [sum(v) for v in mat]==a and [sum(v) for v in zip(*mat)]==b
    h=0
    for u in [*s.encode(),255,*t.encode(),*raw]:
        h=((h^u)*0x9e3779b97f4a7c15)&((1<<64)-1)
        h^=h>>31
    assert int(num)==h%12
    return int(num),(s,t,*raw)

def probe(root):
    read(root,8,8,1,0)
    read(root,8,10,1,0,1)
    raw=read(root,44,88,12,-1)
    found=[record(t) for t in raw if t.startswith('piece ')]
    assert len(found)==len(set(found))==6413
    return found

split_hash='6bd204097231a4ca7b09c06d35ac367995da5c8c469b4d2a514e68773d42a976'
def verify(root,alt=None):
    census=probe(root)
    if alt:
        assert census==probe(alt)
    lookups=0
    visited=set()
    for i in range(12):
        special=bool(alt and i==2)
        lines=read(alt if special else root,44,88,12,i)
        got=[record(t) for t in lines if t.startswith('piece ')]
        assert got==[r for r in census if r[0]==i]
        assert not visited.intersection(got)
        visited.update(got)
        stat,=[s for s in lines if re.fullmatch(r'repeats \d+ of \d+',s)]
        lookups+=int(stat.split()[-1])
        departures=[t for t in lines if t.startswith('departure ')]
        if not special:
            assert not departures
        else:
            raw=Path('splits.txt').read_bytes()
            assert sha256(raw).hexdigest()==split_hash
            expected=[]
            for j,t in enumerate(raw.decode().splitlines()[1:]):
                s,k,*row=t.split()
                assert int(k)==len(row)
                expected.append(' '.join(['departure',str(j),s,*row]))
            assert departures==expected and len(expected)==1193
            a='complete grid separately, first departures 1193'
            b='departures complete 1193'
            assert lines.count(a)==lines.count(b)==1
            start,stop=lines.index(a),lines.index(b)
            assert start<stop and departures==[t for t in lines[start:stop] if t.startswith('departure ')]
            assert [t for t in lines[:start] if t.startswith('piece ')][-1]=='piece 2 (g(cg)) (mm) 520 390 520'
        print('Piece',i,len(got),'tables',stat)
    assert visited==set(census)
    print('All 6413 tables accounted for. Lookups',lookups)
    print('Requires the separate complete-grid proof.' if alt else 'Unrestricted search completed.')

if __name__=='__main__':
    mode,folder,*rest=sys.argv[1:]
    if mode in ('run','run-special') and rest:
        run(Path(folder),mode=='run-special',rest)
    elif mode=='verify' and len(rest)<=1:
        verify(Path(folder),Path(rest[0]) if rest else None)
    else:
        raise SystemExit('Choose run, run-special or verify')
```

</details>

## Listing 3. first_departure.py

<details>
<summary>Show first_departure.py</summary>

```python
"""First nonconstant split below one of three homogeneous four-color rows.
A tree is a four-tuple of counts at a terminal, or a pair at a branch.
We keep both possibilities for following the larger or smaller child.
"""
from itertools import product
from math import prod
from collections import Counter

alphabet='0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'

def leaves(t):
    if len(t)==4:
        return [t]
    return leaves(t[0])+leaves(t[1])

def code(t):
    if len(t)==4:
        return alphabet[sum(t)]
    return '('+code(t[0])+code(t[1])+')'

def row(t):
    return sum(z<<(6*k) for k,z in enumerate(t))

def same(k):
    return (k,)*4

def deviations(r):
    assert 2<=r<=4
    for x in product(range(r+1),repeat=4):
        if len(set(x))==1:
            continue
        y=tuple(r-a for a in x)
        if (sum(x),x)<(sum(y),y):
            yield x,y
    for j in range(2,r):
        other=same(r-j)
        for deeper in deviations(j):
            yield (deeper,other) if 2*j<=r else (other,deeper)

def rows():
    for focus,r in enumerate([4,3,4]):
        for h in deviations(r):
            a,b,c=[h if j==focus else same(s) for j,s in enumerate([4,3,4])]
            yield a,(b,c)

def lines():
    seen=set()
    for tree in rows():
        v=leaves(tree)
        assert 4<=len(v)<=6
        assert list(map(sum,zip(*v)))==[11]*4
        assert sum(len(set(t))>1 for t in v)==2
        name=code(tree)
        item=(name,len(v),*map(row,v))
        assert item not in seen
        seen.add(item)
        yield ' '.join(map(str,item))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    data=list(lines())
    sizes=[sum(1 for _ in deviations(r)) for r in range(2,5)]
    assert sizes==[39,165,514] and len(data)==1193
    print(len(data))
    print(*data,sep='\n')
```

</details>

## Listing 4. verify_departures.py

<details>
<summary>Show verify_departures.py</summary>

```python
"""Audit the proposed 44-leaf switch using only the passive root list.
No compiled search code is needed to check this part of the proof.
"""
from pathlib import Path
from itertools import combinations,product
from collections import Counter
from math import factorial,comb,prod
from hashlib import sha256
import sys

def decode(text,words):
    # Nodes are (counts,children) with an empty child list for a tip.
    p=iter(text)
    q=iter(words)
    def walk():
        t=next(p)
        if t=='(':
            left=walk()
            right=walk()
            assert next(p)==')'
            counts=tuple(a+b for a,b in zip(left[0],right[0]))
            assert sum(left[0])<=sum(right[0])
            return counts,(left,right)
        size=int(t,36)
        w=next(q)
        assert 0<=w<2**24
        counts=tuple(w>>(6*i)&63 for i in range(4))
        assert size==sum(counts)>0
        return counts,()
    tree=walk()
    assert next(p,None) is None and next(q,None) is None
    return tree

def classify(line):
    text,num,*words=line.split()
    assert 4<=int(num)==len(words)<=6
    full,(L,R)=decode(text,list(map(int,words)))
    assert full==(11,11,11,11)
    sub=(L,*R[1])
    assert [x[0] for x in sub]==[(4,)*4,(3,)*4,(4,)*4]
    i,=[i for i,x in enumerate(sub) if x[1]]
    t=sub[i]
    seq=[]
    while True:
        assert len(set(t[0]))==1 and 2<=t[0][0]<=4
        seq.append(t[0][0])
        a,b=t[1]
        if len(set(a[0]))!=1:
            assert len(set(b[0]))!=1 and not a[1] and not b[1]
            return i,tuple(seq),min(a[0],b[0])
        assert len(set(b[0]))==1 and bool(a[1])!=bool(b[1])
        t=a if a[1] else b

def all_trees(n):
    assert n>=1
    return prod(range(1,2*n-2,2))

def grid(k):
    # Match three other colors to one anchor color, choose the binary
    # tree in each group and connect the k groups by a binary tree.
    return factorial(k)**3 * all_trees(4)**k * all_trees(k)

def count_splits(k,words):
    n=4*k
    direct=0
    for x in words:
        d=sum(x)
        direct+=prod(comb(k,i) for i in x)*all_trees(d)*all_trees(n-d)
    later=0
    uniform=0
    for j in range(1,k):
        ways=comb(k,j)**4
        total=all_trees(4*j)*all_trees(n-4*j)
        both=grid(j)*grid(k-j)
        later+=ways*(total-both)
        uniform+=ways*both
    assert uniform==2*grid(k)
    assert 2*direct+later+uniform==2*all_trees(n)
    print('Weights',k,'root departure',direct,'later',later//2,'all grid',grid(k),'total',all_trees(n))

def audit(raw):
    text=raw.decode('ascii').splitlines()
    rows=[classify(c) for c in text[1:]]
    assert len(set(rows))==len(rows)==int(text[0])==1193
    actual=Counter((i,seq) for i,seq,x in rows)
    expected={}
    for i,start in enumerate((4,3,4)):
        path=list(range(start-1,1,-1))
        for length in range(len(path)+1):
            for tail in combinations(path,length):
                seq=(start,)+tail
                k=seq[-1]
                expected[i,seq]=((k+1)**4-k-1)//2
    assert actual==expected
    for k in (2,3,4):
        words={x for i,p,x in rows if p[-1]==k}
        assert len(words)==((k+1)**4-k-1)//2
        for u in product(range(k+1),repeat=4):
            if len(set(u))>1:
                assert min(u,tuple(k-x for x in u)) in words
        count_splits(k,words)
    for i in range(3):
        print('Focal block',i,'paths',sum(j==i for j,p in expected),
              'rows',sum(j==i for j,p,x in rows))
    print('Distinct entries',len(rows),sha256(raw).hexdigest())
    return len(rows)

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    raw=Path(sys.argv[1]).read_bytes()
    audit(raw)
    lines=raw.splitlines(keepends=True)
    for bad in (lines[:-1],lines[:1]+[lines[3]]+lines[2:],lines[:-1]+[lines[-1].replace(b' ',b' 99999 ',1)]):
        try:
            audit(b''.join(bad))
        except (AssertionError,StopIteration):
            continue
        raise RuntimeError('bad list accepted')
    print('All three damaged-list controls rejected')
```

</details>

## Listing 5. special.py

<details>
<summary>Show special.py</summary>

```python
"""Use the prior proof for the 4-by-11 grid and test all first departures.
Only for the pinned 44/88 partition search. Code based on #542 and #23889.
CC BY-SA 4.0. Build in the isolated compiler environment.
"""
from pathlib import Path
from hashlib import sha256

rows=Path('splits.txt')
assert sha256(rows.read_bytes()).hexdigest()=='6bd204097231a4ca7b09c06d35ac367995da5c8c469b4d2a514e68773d42a976'
path=Path('front.cpp')
assert sha256(path.read_bytes()).hexdigest()=='af1519d7c995748b71d879e81ae2bf57c7c820b066ae31a75b2d077e153f18a7'
src=path.read_text()
mark='    ++nodes;'
assert src.count(mark)==1
src=src.replace(mark,r'''    // Switch enumeration strictly before storing a cache entry at level 7.
    if(n==44 && cut==88 && s=="(g(cg))" && t=="((bb)(bb))"
       && m.rows[0]==1065220 && m.rows[1]==798915 && m.rows[2]==1065220){
        assert(!enforcing && !refined && a.m==3 && b.m==4);
        for(int k=0;k<=7;++k)assert(!parents[k]);
        ifstream data("/input/splits.txt");
        int number;
        data>>number;
        assert(data && number==1193);
        cout<<"complete grid separately, first departures "<<number<<endl;
        for(int k=0;k<number;++k){
            int len;
            string coarse;
            data>>coarse>>len;
            assert(data && len>=4 && len<=6);
            Matrix v{};
            cout<<"departure "<<k<<" "<<coarse;
            for(int u=0;u<len;++u){
                data>>v.rows[u];
                assert(data && (v.rows[u]>>24)==0);
                cout<<" "<<v.rows[u];
                for(int j=0;j<4;++j)v.cols[j]|=one(u)*cell(v.rows[u],j);
            }
            cout<<endl;
            assert(form(coarse).m==len);
            for(int j=0;j<4;++j)assert(sz(v.cols[j])==11);
            expand(coarse,t,v,false);
        }
        string extraRow;
        assert(!(data>>extraRow));
        cout<<"departures complete "<<number<<endl;
        return;
    }
    ++nodes;''')
assert sha256(src.encode()).hexdigest()=='60c76fad5d293f5ab6728c78662aa4fdb6509a13d078b8d2fea1d40aead8bfe9'
Path('special.cpp').open('x').write(src)
print('departure source',sha256(src.encode()).hexdigest())
```

</details>

## Listing 6. front.cpp

<details>
<summary>Show front.cpp</summary>

```cpp
// Upper bounds for the tanglegram crossing number.
// By sturdy4days with Codex (gpt-6.3-astra). CC BY-SA 4.0.
// Input: n and the largest score to exclude, both integers.
// The optional third argument grid42 at 42 83 tests the complement
// of the complete six by seven grids, up to interchanging the trees.
// A zero exit with the final upper bound requires exhaustive coverage.
// A remaining case is printed as an M line and prevents success.
// Floating point proposes weights only. Every rejection is checked in integers.
#ifdef NDEBUG
#error This calculation requires assertions enabled.
#endif
#include <bits/stdc++.h>
using namespace std;
static_assert(CHAR_BIT == 8 && sizeof(int) == 4 && sizeof(size_t) >= 8);
using Mask = uint64_t;
using I = int64_t;
constexpr int B = 10, D = 1 << (B - 2), w = 6;
constexpr I unit = 1LL << 44;
int n, cut;
constexpr int priceLimit = 20;

// A count vector has up to ten base-64 digits in physical block order.
constexpr Mask one(int i) {
    return Mask(1) << (w * i);
}
constexpr Mask cell(Mask m, int i) {
    return (m >> (w * i)) & 63;
}
int sz(Mask m) {
    int a = 0;
    while (m) {
        a += m & 63;
        m >>= w;
    }
    return a;
}
int extra(Mask m) {
    int a = 0;
    while (m) {
        int z = m & 63;
        a += (z * (z - 1)) / 2;
        m >>= w;
    }
    return a;
}
int sum(Mask v, unsigned set) {
    int s = 0;
    while (set) {
        s += cell(v, __builtin_ctz(set));
        set &= set - 1;
    }
    return s;
}
int choose(int a) {
    return a * (a - 1) / 2;
}
using Vec = array<Mask, B>;
using List = array<int, B>;
using Signs = array<int, D>;
I shifted[45][544], freeprice[45];
int simple[45][45];
struct Split {
    int a, b;
    int det(Mask x, Mask y) const { return sum(x, a) * sum(y, b) - sum(x, b) * sum(y, a); }
};

// shifted[j][i] is E|i + sum of j independent signs| in units of 2^-44.
// The size-only price uses the gcd estimate with a single opposite block.
void setup() {
    for (int i = 0; i < 544; i++)
        shifted[0][i] = unit * i;
    for (int j = 1; j <= n; j++)
        for (int i = 0; i + j < 544; i++) {
            I s = shifted[j - 1][i + 1] + shifted[j - 1][abs(i - 1)];
            assert(s % 2 == 0);
            shifted[j][i] = s / 2;
        }
    for (int i = 0; i <= n; i++)
        for (int j = 0; i + j <= n; j++)
            simple[i][j] = i + j - gcd(i, j);
    for (int j = 2; j <= n; j++) {
        freeprice[j] = 1000 * unit;
        for (int i = 1; 2 * i <= j; i++)
            freeprice[j] =
                min(freeprice[j], freeprice[i] + freeprice[j - i] + shifted[simple[i][j - i]][0]);
    }
}

// Minima of X, discounted X and the all-sign lower bound (5).
// Different entries are allowed to come from different completions.
struct Weight {
    I x, d, r, joint;
    Weight operator+(const Weight &q) const { return {x + q.x, d + q.d, r + q.r, joint + q.joint}; }
    void take(Weight q) {
        x = min(x, q.x);
        d = min(d, q.d);
        r = min(r, q.r);
        joint = min(joint, q.joint);
    }
};
long long computed = 0, lines = 0;
map<string, unordered_map<Mask, Weight>> prices;

// An upper tree with a positive size at each leaf. Its string uses
// 1..9, a..z and A..I for sizes 1..44, and parentheses for binary vertices.
// Prices can be shared across size labels for the same upper shape.
// Each price query carries its own full color count vector.
struct Form {
    vector<Split> split;
    List sizes{};
    int m = 0, parity = 0, mass = 0;
    int z = 1;
    Mask all = 0;

    unordered_map<Mask, Weight> *memo;
    unsigned read(const char *&s) {
        if (*s != '(') {
            assert(isalnum(*s));
            int x = isdigit(*s) ? (*s - '0') : (isupper(*s) ? 36 + *s - 'A' : *s - 'a' + 10);
            s++;
            assert(x > 0 && m < B);
            sizes[m] = x;
            mass += choose(x);
            parity += x / 2;
            all += one(m) * x;
            return 1u << m++;
        }
        ++s;
        int a = read(s), b = read(s);
        assert(*s == ')');
        s++;
        split.push_back({a, b});
        return a | b;
    }
    Form(string text) {
        const char *s = text.c_str();
        auto id = read(s);
        assert(!*s && sz(all) == n && id == (1u << m) - 1);
        z = 1 << max(0, m - 2);
        for (auto &c : text)
            if (isalnum(c))
                c = '.';
        memo = &prices[text];
        assert(int(split.size()) == m - 1);
    }
    void terms(List &v, Mask a, Mask b) const {
        for (int i = 0; i < m - 1; i++)
            v[i] = split[i].det(a, b);
    }

    // List signed sums, omitting zero coefficients and fixing one nonzero sign.
    // Only absolute moments are needed.
    int signedSums(const List &coeff, Signs &f) const {
        int k = 1;
        f[0] = 0;
        for (int i = 0; i < m - 1; i++) {
            int v = abs(coeff[i]);
            if (!v)
                continue;
            if (k == 1 && !f[0]) {
                f[0] = v;
                continue;
            }
            for (int j = 0; j < k; j++) {
                f[k + j] = f[j] - v;
                f[j] += v;
            }
            k += k;
        }
        assert(k <= z);
        return k;
    }

    // coeff lists the known upper determinants. dd is the number of
    // same-cell contributions and h is the unit count in (5).
    Weight evaluate(const List &coeff, Mask a, Mask b) const {
        int dd = 0, h = 0, sa = 0, sb = 0;
        while (a || b) {
            int i = a & 63, j = b & 63;
            dd += i * j;
            h += simple[i][j];
            sa += i;
            sb += j;
            a >>= w;
            b >>= w;
        }
        int parity = sa * sb & 1;
        Signs f;
        int len = signedSums(coeff, f);
        I x = 0, d = 0, r = 0;
        for (int j = 0; j < len; j++) {
            int v = abs(f[j]);
            assert(h <= n - 1 && v + h < 544);
            x += v;
            d += max(v - dd, parity);
            r += shifted[h][v];
        }
        assert(r % len == 0);
        return {x * (unit / len), d * (unit / len), r / len, (x + d) * (unit / len)};
    }
    Weight price(Mask a, Mask b) const {
        List coeff;
        terms(coeff, a, b);
        return evaluate(coeff, a, b);
    }

    // Count down lexicographically, highest digit first. Borrow from the
    // lowest nonzero digit and restore all lower digits to their maxima.
    // Stop at the symmetry midpoint. The last case adds equal halves
    // exactly when every digit is even.
    template <class F> static void subsets(Mask m, F &&f) {
        assert(m > 0);
        Mask u = m;
        int visits = 0;
        while (u) {
            Mask rem = u, v = 1;
            while (!(rem & 63)) {
                v <<= w;
                rem >>= w;
            }
            u = u - v + (m & (v - 1));
            if (u <= m - u)
                break;
            visits++;
            f(u, m - u);
        }
        // Equal halves are allowed.
        if ((m & ((one(B) - 1) / 63)) == 0) {
            visits++;
            f(m / 2, m / 2);
        }
        int count = 1;
        for (auto x = m; x; x >>= w)
            count *= 1 + (x & 63);
        assert(visits == (count - 1) / 2);
    }

    // Minimize over hidden binary splits of v into two nonempty vectors.
    Weight best(Mask v) {
        int k = sz(v);
        if (k < 2)
            return {0, 0, 0, 0};
        if (k > priceLimit)
            return {0, 0, freeprice[k], 0};
        auto [it, fresh] = memo->try_emplace(v);
        auto &r = it->second;
        if (fresh) {
            computed++;
            r = {1000 * unit, 1000 * unit, 1000 * unit, 2000 * unit};
            subsets(v, [&](Mask a, Mask b) {
                lines++;
                r.take(best(a) + best(b) + price(a, b));
            });
            assert(r.x <= unit * choose(k) && r.r <= unit * choose(k) && r.d <= unit * choose(k));
        }
        return r;
    }
};
struct Matrix {
    Vec rows{}, cols{};
};
struct Totals {
    List H[B]{};
    I x = 0, d = 0, r = 0, h = 0, joint = 0, paired = 0, exact = -1;
    int mass = 0;
};
long long stage[12][12][20]{};
int roundup(I v, int p) {
    int r = (v + unit - 1) / unit;
    return r + ((r ^ p) & 1);
}

// For one direction compute the upper matrix and the three independent
// lower bounds. Apply (1), (5) and the bound from single rows.
bool amounts(const Form &A, Form &Bx, const Vec &M, Totals &y, long long *count) {
    int p = A.m - 1, q = Bx.m - 1;
    for (int i = p - 1; i >= 0; i--) {
        auto [l, r] = A.split[i];
        Mask a = 0, b = 0;
        while (l) {
            a += M[__builtin_ctz(l)];
            l &= l - 1;
        }
        while (r) {
            b += M[__builtin_ctz(r)];
            r &= r - 1;
        }
        Bx.terms(y.H[i], a, b);
        int z = 0;
        for (int j = 0; j < q; j++)
            z += abs(y.H[i][j]);
        if (z + max(A.parity, Bx.parity) > cut)
            return false;
        auto e = Bx.evaluate(y.H[i], a, b);
        y.r += e.r;
        y.h += e.x;
    }
    count[0]++;
    for (int i = 0; i < A.m; i++) {
        auto e = Bx.best(M[i]);
        y.x += e.x;
        y.joint += e.joint;
        y.d += e.d;
        y.r += e.r;
    }
    if (y.r > cut * unit || y.h + y.x > (cut - Bx.parity) * unit)
        return false;
    count[1]++;
    return true;
}
int sign_sums(const Form &A, const Form &Bx, const Totals &x) {
    int hi = 0;
    for (int i = 0; i < Bx.z; i++) {
        int k = 0;
        for (int j = 0; j < A.m - 1; j++) {
            int q = 0;
            for (int s = 0; s < Bx.m - 1; s++)
                q += (i >> s & 1) ? x.H[j][s] : -x.H[j][s];
            k += abs(q);
        }
        hi = max(hi, k);
    }
    return hi;
}

// Match distinct upper coordinates for (4). A descending subset loop
// ensures that the current row is used at most once.
int aligned(const Form &A, const Form &Bx, const Totals &x) {
    int g[1 << (B - 1)]{};
    int q = Bx.m - 1;
    for (int k = 0; k < A.m - 1; k++)
        for (int m = (1 << q) - 1; m > 0; m--)
            for (int t = m; t; t &= t - 1) {
                int v = __builtin_ctz(t);
                g[m] = max(g[m], abs(x.H[k][v]) + g[m ^ (1 << v)]);
            }
    return g[(1 << q) - 1];
}

namespace profiles {
I coupling(const Form &, const Form &, const Totals &);
bool expensive(const Form &, const Form &, const Totals &, I, I &);
} // namespace profiles
// Check a partial table before extending it. The layer counters
// record work only. No intermediate count is needed for correctness.
bool valid(Form &A, Form &U, const Matrix &m, Totals &x, Totals &y) {
    auto out = stage[A.m][U.m];
    out[0]++;
    if (!amounts(A, U, m.rows, x, out + 1))
        return false;
    if (!amounts(U, A, m.cols, y, out + 3))
        return false;
    int r = 0;
    for (int i = 0; i < A.m; i++)
        r += extra(m.rows[i]);
    if (roundup(x.x, A.mass - r) + roundup(y.x, U.mass - r) > cut)
        return false;
    out[5]++;

    // Number of disjoint pairs in cells, for the strengthened parity bound.
    int lost = 0;
    for (int i = 0; i < A.m; i++) {
        auto w = m.rows[i];
        while (w) {
            lost += int(w & 63) / 2;
            w >>= 6;
        }
    }
    assert(lost <= r && lost <= min(A.parity, U.parity));
    const int cap = cut - A.parity - U.parity + lost;
    for (int i = 0; i < A.m - 1; i++) {
        int w = 0;
        for (int j = 0; j < U.m - 1; j++)
            w += abs(x.H[i][j]);
        if (w > cap)
            return false;
    }
    if ((U.z <= A.z ? sign_sums(A, U, x) : sign_sums(U, A, y)) > cap)
        return false;
    out[6]++;
    x.mass = A.mass - r;
    y.mass = U.mass - r;
    I lim = cut * unit - max({x.x + y.d, y.x + x.d, (x.joint + y.joint) / 2});
    if (lim < 0)
        return false;
    // When either one-sided mean is already small enough no
    // uniform coupling can beat the remaining allowance.
    if (min(x.h, y.h) > lim) {

        if (A.m + U.m < 8) {
            x.paired = (U.m <= A.m ? aligned(A, U, x) : aligned(U, A, y)) * unit;
            if (x.paired > lim)
                return false;
        } else {
            if (profiles::expensive(A, U, x, lim, x.paired))
                return false;
            x.exact = x.paired;
        }
    }
    if (!x.paired && A.m + U.m <= 12)
        x.paired = (U.m <= A.m ? aligned(A, U, x) : aligned(U, A, y)) * unit;
    if (x.paired > lim)
        return false;
    out[7]++;
    return true;
}

string label(int x) {
    return string(1, x <= 9 ? '0' + x : x >= 36 ? 'A' + x - 36 : 'a' + x - 10);
}
long long hits = 0, primary = 0, grids = 0;
bool grid42 = false;
void report() {
    for (int i = 1; i <= B; i++)
        for (int j = 1; j <= B; j++)
            if (stage[i][j][0]) {
                cout << "layer " << i << "x" << j;
                for (int s = 0; s < 8; s++)
                    cout << " " << stage[i][j][s];
                cout << endl;
            }
    long long total = 0;
    for (int i = 1; i <= B; i++)
        for (int j = 1; j <= B; j++)
            total += stage[i][j][0];
    cout << "states " << total << " memo " << computed << " splits " << lines << " hits " << hits
         << " CPU " << double(clock()) / CLOCKS_PER_SEC << endl;
}
// For small frontiers enumerate joint distributions and test profile caps.
namespace profiles {
constexpr int Z = 256;
using Cost = array<array<int, Z>, Z>;
int value(const List &h, int mask, int len) {
    int v = 0;
    for (int i = 0; i < len; i++)
        v += (mask >> i & 1) ? h[i] : -h[i];
    return v;
}

// A permutation of repeated sign lists can be stored using buckets.
// Give each sign vector of the shorter list exactly n/m partners.
// Capacitated Hungarian algorithm. The lower bound needs only feasibility.
// c[i][j] is the value of assigning item i to bucket j. u,v are
// potentials for the costs -c. The insertion starts at a free item.
int quota(const Cost &c, int n, int m) {
    assert(m > 0 && n >= m && n <= Z && n % m == 0);
    if (m == 1) {
        int r = 0;
        for (int i = 0; i < n; i++)
            r += c[i][0];
        return r;
    }
    const int d = n / m;
    int count[Z]{}, belong[Z], which[Z], members[Z];
    I u[Z]{}, v[Z]{};
    const I huge = 100000;
    for (int i = 0; i < n; i++) {
        I slack[Z], delta = 0;
        int prev[Z], seen[Z], order[Z], used = 0;
        belong[i] = -1;
        for (int j = 0; j < m; j++) {
            slack[j] = -c[i][j] - v[j];
            prev[j] = i;
            seen[j] = 0;
        }
        // A visited full bucket gives access to all its d items.
        int b = 0;
        while (true) {
            I small = huge;
            for (int j = 0; j < m; j++)
                if (!seen[j] && (slack[j] < small || (slack[j] == small && count[j] < count[b]))) {
                    small = slack[j];
                    b = j;
                }
            assert(-huge < small && small < huge);
            delta = small;
            if (count[b] < d)
                break;
            seen[b] = 1;
            order[used++] = b;
            for (int k = 0; k < d; k++) {
                int a = members[d * b + k];
                for (int j = 0; j < m; j++)
                    if (!seen[j]) {
                        I w = delta - c[a][j] - u[a] - v[j];
                        if (w < slack[j])
                            slack[j] = w, prev[j] = a;
                    }
            }
        }
        u[i] = delta;
        for (int j = 0; j < used; j++) {
            int x = order[j];
            I change = delta - slack[x];
            v[x] -= change;
            for (int k = 0; k < d; k++)
                u[members[x * d + k]] += change;
        }
        // Backtrack along the augmenting path. The free slot moves
        // from the final bucket to the new item through its predecessors.
        int pos = b * d + count[b]++;
        for (int hops = 0;; hops++) {
            assert(hops < m);
            assert(b >= 0 && b < m);
            int k = prev[b];
            assert(k >= 0 && k <= i && pos >= 0 && pos < n);
            int next = belong[k];
            members[pos] = k;
            belong[k] = b;
            if (next == -1) {
                which[k] = pos;
                break;
            }
            b = next;
            swap(pos, which[k]);
        }
    }
    // Recompute the sum from assignments and verify every capacity.
    int score = 0;
    int verify[Z]{};
    for (int i = 0; i < n; i++) {
        int b = belong[i];
        assert(0 <= b && b < m);
        verify[b]++;
        score += c[i][b];

        for (int j = 0; j < m; j++)
            assert(u[i] + v[j] <= -c[i][j]);
        assert(u[i] + v[b] == -c[i][b]);
    }
    for (int j = 0; j < m; j++)
        assert(verify[j] == d);
    return score;
}

// Construct the rectangular table of absolute upper scores. Columns
// are the less numerous signs. Fix the last sign if the list is nonempty.
I coupling(const Form &A, const Form &U, const Totals &x) {
    assert(A.z >= U.z && A.z <= Z);
    Cost P;
    for (int j = 0; j < U.z; j++) {
        List h;
        for (int i = 0; i < A.m - 1; i++)
            h[i] = value(x.H[i], j, U.m - 1);
        int f[Z];
        f[0] = A.m <= 1 ? 0 : -h[A.m - 2];
        for (int k = 0; k < A.m - 2; k++) {
            for (int i = 0; i < (1 << k); i++) {
                f[i + (1 << k)] = f[i] + h[k];
                f[i] -= h[k];
            }
        }
        for (int i = 0; i < A.z; i++) {
            P[i][j] = abs(f[i]);
#ifdef CHECK_TABLES
            assert(P[i][j] == abs(value(h, i, A.m - 1)));
#endif
        }
    }
    return quota(P, A.z, U.z) * (unit / A.z);
}

// A pair of profiles at the actual number Z of sign representatives.
// The largest profiled block has nine leaves. With n <= 44, a sum of
// complete block scores, including discounted scores, is at most 4n <= 176.
template <int Z> struct Point {
    array<unsigned char, Z> plain{}, disc{};
    auto operator<=>(const Point &) const = default;
    int sum(bool d) const {
        auto &v = d ? disc : plain;
        return accumulate(v.begin(), v.end(), 0);
    }

    void add(const Point &b) {
        for (int i = 0; i < Z; i++) {
            plain[i] += b.plain[i];
            disc[i] += b.disc[i];
        }
    }
    void subtract(const Point &b) {
        for (int i = 0; i < Z; i++) {
            assert(plain[i] >= b.plain[i] && disc[i] >= b.disc[i]);
            plain[i] -= b.plain[i];
            disc[i] -= b.disc[i];
        }
    }
    bool fits(const Point &limit) const {
        unsigned char failed = 0;
        for (int i = 0; i < Z; i++)
            failed |= (plain[i] > limit.plain[i]) | (disc[i] > limit.disc[i]);
        return failed == 0;
    }
};
// A budget is only a reason to continue the search with a finer split.
// Anything left unresolved at the end makes the program fail.
struct Full {};
struct Early {};
long long attempt = 1000000000LL;
long long queries = 0, passes = 0, skips = 0, pruned = 0, baseline = 0;
long long elements = 0, combinations = 0, filtered[6]{}, npairs = 0;
template <int Z> struct Bag {
    using P = Point<Z>;
    struct Item {
        const P *pt;
        int a, d;
    };
    struct Local {
        P low;
        int a, d;
        vector<Item> choices;
    };
    const Form &t;
    // A cache shared only by trees with the same upper topology.
    // Release entire tables only between calls to create().
    struct Stored {
        vector<P> points;
        Local stats;
    };
    using Cache = map<Mask, Stored>;
    inline static map<const void *, Cache, less<const void *>> blocks;
    inline static size_t usage = 0;
    Cache &saved;
    vector<Local> parts;
    int lowA = 0, lowD = 0;
    P floor{};
    Bag(const Form &f) : t(f), saved(blocks[f.memo]) { assert(f.z == Z); }

    // One pair of score lists per colored tree, merging equal pairs.
    const vector<P> &block(Mask s) {
        auto [it, fresh] = saved.try_emplace(s);
        auto &out = it->second.points;
        if (!fresh)
            return out;
        assert(sz(s) >= 1 && sz(s) <= 9);
        if (sz(s) == 1) {
            out.push_back({});
            return out;
        }
        Form::subsets(s, [&](Mask a, Mask b) {
            List h;
            t.terms(h, a, b);
            int d = extra(s) - extra(a) - extra(b), par = sz(a) * sz(b) % 2;
            P term;
            for (int j = 0; j < Z; j++) {
                int w = abs(value(h, j, t.m - 1));
                term.plain[j] = w;
                term.disc[j] = max(w - d, par);
            }
            auto &x = block(a);
            auto &y = block(b);
            for (auto q : x) {
                q.add(term);
                for (auto &v : y) {
                    P w = q;
                    w.add(v);
                    out.push_back(w);
                }
            }
        });
        sort(out.begin(), out.end());
        out.erase(unique(out.begin(), out.end()), out.end());
        // Replacement by a componentwise smaller pair preserves all
        // upper limits. Testing just the first 64 suffices as a speedup.
        // Ties in the sorting key are ordered by their original index.
#ifndef KEEP_DOMINATED
        if (Z <= 64 && out.size() >= 2) {
            vector<pair<int, int>> order;
            for (int i = 0; i < (int)out.size(); i++)
                order.emplace_back(out[i].sum(false) + out[i].sum(true), i);
            sort(order.begin(), order.end());
            vector<P> kept;
            for (auto [val, i] : order) {
                bool discard = false;
                for (size_t j = 0; j < min<size_t>(kept.size(), 64); j++) {
                    if (kept[j].fits(out[i])) {
                        discard = true;
                        break;
                    }
                }
                if (discard)
                    pruned++;
                else
                    kept.push_back(out[i]);
            }
            out.swap(kept);
        }
#endif
        elements += out.size();
        usage += out.capacity() * sizeof(P) + 96;
        return out;
    }

    // Before summing the blocks, find the separate coordinate and total
    // minima in each. These lower bounds apply to every possible choice.
    void collect(const Vec &s, int count) {
        for (int i = 0; i < count; i++) {
            auto &pool = block(s[i]);
            auto &p = saved.at(s[i]).stats;
            if (p.choices.empty()) {
                p.choices.reserve(pool.size());
                p.low.plain.fill(255);
                p.low.disc.fill(255);
                p.a = 100000;
                p.d = 100000;
                for (auto &q : pool) {
                    for (int j = 0; j < Z; j++) {
                        p.low.plain[j] = min(p.low.plain[j], q.plain[j]);
                        p.low.disc[j] = min(p.low.disc[j], q.disc[j]);
                    }
                    int a = q.sum(false), d = q.sum(true);
                    p.a = min(p.a, a);
                    p.d = min(p.d, d);
                    p.choices.push_back({&q, a, d});
                }
                sort(p.choices.begin(), p.choices.end(), [](auto &a, auto &b) { return a.a < b.a; });
                usage += p.choices.capacity() * sizeof(Item) + sizeof(Local);
            }
            lowA += p.a;
            lowD += p.d;
            floor.add(p.low);
            parts.push_back(p);
        }
    }

    // Keep one pair of lists per distinct partial sum. For a candidate
    // add the lower bounds of all blocks still missing.
    vector<P> combine(int plain, int disc, P limits) {
        if (lowA > plain || lowD > disc || !floor.fits(limits))
            return {};
        for (int pass = 0; pass < 3; pass++) {
            bool changed = false;
            for (auto &p : parts) {
                auto guard = limits;
                guard.subtract(floor);
                guard.add(p.low);
                size_t pruned = erase_if(p.choices, [&](auto &u) {
                    return u.a - p.a > plain - lowA || u.d - p.d > disc - lowD || !u.pt->fits(guard);
                });
                if (p.choices.empty())
                    return {};
                if (pruned) {
                    lowA -= p.a;
                    lowD -= p.d;
                    floor.subtract(p.low);
                    p.a = p.d = 100000;
                    p.low.plain.fill(255);
                    p.low.disc.fill(255);
                    for (auto &u : p.choices) {
                        p.a = min(p.a, u.a);
                        p.d = min(p.d, u.d);
                        for (int j = 0; j < Z; j++) {
                            p.low.plain[j] = min(p.low.plain[j], u.pt->plain[j]);
                            p.low.disc[j] = min(p.low.disc[j], u.pt->disc[j]);
                        }
                    }
                    lowA += p.a;
                    lowD += p.d;
                    floor.add(p.low);
                    if (lowA > plain || lowD > disc || !floor.fits(limits))
                        return {};
                    changed = true;
                }
            }
            if (!changed)
                break;
        }

        sort(parts.begin(), parts.end(),
             [](auto &a, auto &b) { return a.choices.size() < b.choices.size(); });
        vector<P> cur(1);
        for (auto &part : parts) {
            lowA -= part.a;
            lowD -= part.d;
            floor.subtract(part.low);
            P guard = limits;
            guard.subtract(floor);
            vector<P> next;
            for (auto &x : cur) {
                int a = plain - lowA - x.sum(false), d = disc - lowD - x.sum(true);
                for (auto &y : part.choices) {
                    if (y.a > a)
                        break;
                    if (y.d > d)
                        continue;
                    combinations++;
                    if (combinations - baseline > attempt ||
                        (attempt <= 30000000 && next.size() > 50000))
                        throw Early{};
                    if (combinations - baseline > 30000000 || next.size() > min(1900000, 15000000 / Z))
                        throw Full{};
                    auto v = x;
                    v.add(*y.pt);
                    if (v.fits(guard))
                        next.push_back(v);
                }
            }
            sort(next.begin(), next.end());
            next.erase(unique(next.begin(), next.end()), next.end());
            cur.swap(next);
            if (cur.empty())
                break;
        }
        return cur;
    }
};
// A bit in a row of words represents a single second-side profile pair.
// A row specifies a coordinate and an inclusive upper limit. Prefix
// unions give the sets of points meeting those limits.
template <int Z> struct Filter {
    const vector<Point<Z>> &p;
    int count;
    using Word = uint64_t;
    vector<Word> words;
    vector<int> size;
    int width;
    Filter(const vector<Point<Z>> &v) : p(v) {
        assert(!p.empty() && p.size() <= 2000000);
        count = int(p.size());
        width = (count + 63) / 64;
        size.assign((cut + 1) * Z * 2, 0);
        words.assign(size.size() * width, 0);
        for (int j = 0; j < 2 * Z; j++) {
            for (int k = 0; k < count; k++) {
                int x = j < Z ? p[k].plain[j] : p[k].disc[j - Z];
                int idx = (cut + 1) * j + x;
                assert(x <= cut);
                words[idx * width + k / 64] |= Word(1) << (k % 64);
                size[idx]++;
            }
            for (int i = 1; i <= cut; i++) {
                int idx = (cut + 1) * j + i;
                for (int k = 0; k < width; k++)
                    words[idx * width + k] |= words[(idx - 1) * width + k];
                size[idx] += size[idx - 1];
            }
        }
    }
    bool any(const Point<Z> &q) {
        int idx[2 * Z], n = 0;
        for (int i = 0; i < 2 * Z; i++) {
            int j = (cut + 1) * i + (i < Z ? q.plain[i] : q.disc[i - Z]);
            if (!size[j])
                return false;
            if (size[j] == count)
                continue;
            idx[n] = j;
            if (size[j] < size[idx[0]])
                swap(idx[n], idx[0]);
            n++;
        }
        npairs++;
        for (int k = 0; k < width; k++) {
            Word w = ~Word(0);
            for (int i = 0; i < n && w; i++)
                w &= words[idx[i] * width + k];
            if (w)
                return true;
        }
        return false;
    }
};
template <int Z>
vector<Point<Z>> create(const Form &t, const Vec &s, int n, I a, I d, const int *x, const int *y) {
    Point<Z> p;
    for (int i = 0; i < Z; i++) {
        if (x[i] < 0 || y[i] < 0)
            return {};
        p.plain[i] = x[i];
        p.disc[i] = y[i];
    }
    if (Bag<Z>::usage > 64000000) {
        Bag<Z>::blocks.clear();
        Bag<Z>::usage = 0;
    }
    Bag<Z> bag(t);
    bag.collect(s, n);
    return bag.combine(a / (unit / Z), d / (unit / Z), p);
}
template <class F> auto sized(int z, F f) {
    switch (z) {
    case 1:
        return f.template operator()<1>();
    case 2:
        return f.template operator()<2>();
    case 4:
        return f.template operator()<4>();
    case 8:
        return f.template operator()<8>();
    case 16:
        return f.template operator()<16>();
    case 32:
        return f.template operator()<32>();
    case 64:
        return f.template operator()<64>();
    case 256:
        return f.template operator()<256>();
    case 128:
        return f.template operator()<128>();
    default:
        abort();
    }
}

// Build the absolute upper scores, use (4), then check the lists.
// Declining the list test always retains a possible exception.
// Compress the P matrix only. Two words with identical restrictions
// on the active coordinates up to a global sign give the same row or
// column of |x H y|. Each class has the same size. A profile still
// has entries on all its words.
struct Representatives {
    int member[Z]{}, word[Z]{}, count = 0;
    Representatives(int n, unsigned mask) {
        int where[Z];
        fill_n(where, Z, -1);
        unsigned top = mask ? bit_floor(mask) : 0;
        for (int i = 0; i < n; i++) {
            unsigned x = i & mask;
            if (x & top)
                x ^= mask;
            assert(x < unsigned(n));
            if (where[x] < 0) {
                word[count] = x;
                where[x] = count++;
            }
            member[i] = where[x];
        }
        assert(count == (1 << max(0, popcount(mask) - 1)));
        int totals[Z]{};
        for (int i = 0; i < n; i++)
            ++totals[member[i]];
        for (int i = 0; i < count; i++)
            assert(totals[i] == n / count);
    }
};
bool feasible(Form &A, Form &U, const Matrix &m, bool early = false, I *remember = nullptr) {
    baseline = combinations;
    assert(A.z <= Z && U.z <= Z);
    for (int a : A.sizes)
        if (a > 9)
            return true;
    for (int b : U.sizes)
        if (b > 9 && !early)
            return true;
    Totals x, y;
    long long tmp[2] = {};
    assert(amounts(A, U, m.rows, x, tmp) && amounts(U, A, m.cols, y, tmp));
    int r = 0;
    for (int i = 0; i < A.m; i++)
        r += extra(m.rows[i]);
    unsigned rm = 0, cm = 0;
    for (int i = 0; i < A.m - 1; i++)
        for (int j = 0; j < U.m - 1; j++)
            if (x.H[i][j]) {
                rm |= 1u << i;
                cm |= 1u << j;
            }
    Representatives M(A.z, rm), N(U.z, cm);
    int a = M.count, b = N.count;
    Cost P;
    int px[Z]{}, py[Z]{};
    I sx[Z]{};
    for (int j = 0; j < b; j++) {
        List h{};
        for (int t = 0; t < A.m - 1; t++)
            h[t] = value(x.H[t], N.word[j], U.m - 1);
        for (int i = 0; i < a; i++) {
            int v = abs(value(h, M.word[i], A.m - 1));
            assert(v <= cut);
            P[i][j] = v;
            px[j] = max(px[j], v);
            py[i] = max(py[i], v);
            sx[j] += v * (unit / a);
        }
    }
    I g;
    if (remember && *remember >= 0)
        g = *remember;
    else if (a >= b)
        g = quota(P, a, b) * (unit / a);
    else {
        Cost transpose;
        for (int j = 0; j < b; j++)
            for (int i = 0; i < a; i++)
                transpose[j][i] = P[i][j];
        g = quota(transpose, b, a) * (unit / b);
    }
    if (remember)
        *remember = g;
#ifdef CHECK_REP
    for (int j = 0; j < U.z; j++)
        for (int i = 0; i < A.z; i++) {
            List h{};
            for (int r = 0; r < A.m - 1; r++)
                h[r] = value(x.H[r], j, U.m - 1);
            assert(abs(value(h, i, A.m - 1)) == P[M.member[i]][N.member[j]]);
        }
    assert(g == (A.z >= U.z ? coupling(A, U, x) : coupling(U, A, y)));
#endif
    if (g + max({x.d + y.x, x.x + y.d, (x.joint + y.joint) / 2}) > unit * cut) {
        filtered[0]++;
        return false;
    }
    int tx = cut - roundup(y.x, U.mass - r), ty = cut - roundup(x.x, A.mass - r);
    int lx[Z], ly[Z], dx[Z], dy[Z];
    for (int i = 0; i < A.z; i++) {
        ly[i] = min(ty, cut - A.parity - py[M.member[i]]);
        dy[i] = cut;
    }
    for (int j = 0; j < U.z; j++) {
        int k = N.member[j];
        I lo = unit * cut - sx[k] - y.d, ld = unit * cut - sx[k] - y.x;
        if (min(lo, ld) < 0)
            return false;
        lx[j] = min({int(lo / unit), tx, cut - U.parity - px[k]});
        dx[j] = int(ld / unit);
    }
    vector<unsigned char> L;
    sized(U.z, [&]<int Q>() {
        auto pool = create<Q>(U, m.rows, A.m, unit * cut - g - y.d, unit * cut - g - y.x, lx, dx);
        L.reserve(pool.size() * 2 * Q);
        for (auto &u : pool) {
            L.insert(L.end(), u.plain.begin(), u.plain.end());
            L.insert(L.end(), u.disc.begin(), u.disc.end());
        }
        return true;
    });
    if (L.empty()) {
        filtered[1]++;
        return false;
    }
    // For every first-side pair, derive the joint limits on both
    // second-side lists. Keep only limits with admissible means.
    // The early test needs only one such pair. In the full test, use
    // the coordinate maxima of the surviving limits to build the
    // opposite list, then test each pair of limits simultaneously.
    int top[Z]{}, discounted[Z]{};
    I upper = 0, reduced = 0;
    vector<unsigned char> caps;
    for (size_t z = 0; z < L.size(); z += U.z * 2) {
        auto u = L.data() + z;
        int h = *max_element(u, u + U.z);
        I avg = 0, discount = 0;
        int ux[Z]{}, ud[Z]{};
        for (int j = 0; j < U.z; j++) {
            int k = N.member[j];
            ux[k] = max(ux[k], int(u[j]));
            ud[k] = max(ud[k], int(u[U.z + j]));
        }
        int shortA[Z], shortD[Z];
        for (int i = 0; i < a; i++) {
            int c = cut - h, d = cut;
            for (int j = 0; j < b; j++) {
                c = min(c, cut - P[i][j] - ud[j]);
                d = min(d, cut - P[i][j] - ux[j]);
            }
            c -= (c ^ (U.mass - r)) & 1;
            d -= (d ^ U.mass) & 1;
            if (c < 0 || d < U.parity) {
                avg = -1;
                break;
            }
            avg += c * (unit / a);
            discount += d * (unit / a);
            shortA[i] = c;
            shortD[i] = d;
        }
        if (avg < y.x || discount < y.d || avg + discount < y.joint)
            continue;
        if (early) {
            passes++;
            return true;
        }
        if (attempt <= 30000000 && caps.size() > 500000)
            throw Early{};
        if (caps.size() > 30000000)
            throw Full{};
        for (int i = 0; i < A.z; i++) {
            int cx = shortA[M.member[i]], cd = shortD[M.member[i]];
            top[i] = max(top[i], cx);
            discounted[i] = max(discounted[i], cd);
        }
        upper = max(upper, avg);
        reduced = max(reduced, discount);
        for (int i = 0; i < A.z; i++)
            caps.push_back(shortA[M.member[i]]);
        for (int i = 0; i < A.z; i++)
            caps.push_back(shortD[M.member[i]]);
    }
    if (caps.empty())
        return false;
    for (int i = 0; i < A.z; i++) {
        ly[i] = min(ly[i], top[i]);
        dy[i] = min(dy[i], discounted[i]);
    }
    return sized(A.z, [&]<int Q>() {
        auto R = create<Q>(A, m.cols, U.m, min(upper, unit * cut - g - x.d),
                           min(reduced, unit * cut - g - x.x), ly, dy);
        if (R.empty()) {
            filtered[2]++;
            return false;
        }
        Filter<Q> index(R);
        for (size_t z = 0; z < caps.size(); z += 2 * Q) {
            Point<Q> lim;
            copy_n(caps.data() + z, Q, lim.plain.begin());
            copy_n(caps.data() + z + Q, Q, lim.disc.begin());
            if (index.any(lim)) {
                filtered[4]++;
                return true;
            }
        }
        filtered[3]++;
        return false;
    });
}
void report() {
    cout << "early " << queries << " possible " << passes << " skips " << skips << " pruned " << pruned
         << endl;
    cout << "profiles " << elements << " combinations " << combinations << " pairs " << npairs
         << " discarded";
    for (int i = 0; i < 4; i++)
        cout << " " << filtered[i];
    cout << " kept " << filtered[4] << endl;
}
} // namespace profiles

// Enumerate all pairs of size-labelled upper trees.
// Ignore all-zero rows and columns in the upper matrix for the coupling.
// Uniform signs in those positions can be supplied independently. If the
// entire matrix is zero, the coupling value is zero. Keep one sign fixed
// on either active side and restore independent global reversals.
namespace profiles {
long long easy = 0, hard = 0;
bool expensive(const Form &a, const Form &b, const Totals &x, I room, I &floor) {
    if (room < 0)
        return true;
    unsigned rr = 0, cc = 0;
    for (int i = 0; i < a.m - 1; i++)
        for (int j = 0; j < b.m - 1; j++)
            if (x.H[i][j]) {
                rr |= 1u << i;
                cc |= 1u << j;
            }
    if (!rr)
        return false;
    int r = __builtin_popcount(rr), c = __builtin_popcount(cc);
    bool trans = r < c;
    if (trans) {
        swap(rr, cc);
        swap(r, c);
    }
    int rows = 1 << (r - 1), cols = 1 << (c - 1);
    List H[B]{};
    int u = 0;
    for (unsigned i = rr; i; i &= i - 1) {
        int v = 0;
        int p = __builtin_ctz(i);
        for (unsigned j = cc; j; j &= j - 1) {
            int q = __builtin_ctz(j);
            H[u][v++] = trans ? x.H[q][p] : x.H[p][q];
        }
        ++u;
    }
    Cost P;
    int remaining[Z], penalty[Z]{};
    fill_n(remaining, cols, rows / cols);
    int target = int(room / (unit / rows));
    int greedy = 0;
    for (int i = 0; i < rows; i++) {
        int f[Z];
        List w{};
        for (int t = 0; t < r; t++) {
            int eps = (i >> t & 1) ? 1 : -1;
            for (int j = 0; j < c; j++)
                w[j] += eps * H[t][j];
        }
        f[0] = -w[c - 1];
        for (int k = 0; k < c - 1; k++)
            for (int j = 0; j < (1 << k); j++) {
                f[j + (1 << k)] = f[j] + w[k];
                f[j] -= w[k];
            }
        int best = -1;
        for (int j = 0; j < cols; j++) {
            P[i][j] = abs(f[j]);
            best = max(best, P[i][j] - penalty[j]);
        }
#ifdef CHECK_SIGNS
        // Cross-check every compressed entry with the defining double sum.
        for (int j = 0; j < cols; j++) {
            int k = 0;
            for (int p = 0; p < r; p++)
                for (int q = 0; q < c; q++)
                    k += (i >> p & 1 ? 1 : -1) * (j >> q & 1 ? 1 : -1) * H[p][q];
            assert(abs(k) == P[i][j]);
        }
#endif
        // Every choice consumes at most the available quota of a bucket.
        // Unassigned rows can always use the remaining slots
        // and cannot lower the sum, since entries are nonnegative.
        int j = 0;
        while (j < cols && (P[i][j] != best || penalty[j]))
            ++j;
        assert(j < cols && remaining[j] > 0);
        if (!--remaining[j])
            penalty[j] = 10000;
        greedy += P[i][j];
        assert(greedy >= 0 && greedy <= rows * choose(n));
        if (greedy > target) {
            ++easy;
            return true;
        }
    }
    ++hard;
    for (int j = 0; j < cols; j++)
        assert(!remaining[j]);
    int sum = quota(P, rows, cols);
    floor = sum * (unit / rows);
    return sum > target;
}
} // namespace profiles

constexpr int threshold = 7;

map<string, unique_ptr<Form>> cache;
Form &form(const string &s) {
    auto [it, fresh] = cache.try_emplace(s);
    if (fresh)
        it->second = make_unique<Form>(s);
    return *it->second;
}
int largest(const Form &a) {
    return max_element(a.sizes.begin(), a.sizes.begin() + a.m) - a.sizes.begin();
}
// With both sides small we use the full paired-list test instead.
// Larger blocks go first to the ordinary splitting routine.
bool check(Form &p, Form &q, const Matrix &v, I *remember = nullptr) {
    const int k = p.sizes[largest(p)];
    if (k > 9 || (k == 9 && q.m > 6) || (k == 8 && q.m > 7))
        return true;
    profiles::queries++;
    try {
        return profiles::feasible(p, q, v, true, remember);
    } catch (const profiles::Full &) {
        profiles::skips++;
        return true;
    }
}

long long survived = 0;
set<pair<string, string>> endshapes;
int atindex(string s, int i) {
    for (int j = 0; j < int(s.size()); j++)
        if (isalnum(s[j]) && !(i--))
            return j;
    abort();
}
// Precompute the exact new contribution on the split side.
struct Move {
    Mask child;
    I r, mean, disc, joint;
};
using Moves = vector<Move>;
using Handle = shared_ptr<const Moves>;
map<const void *, unordered_map<Mask, Handle>, less<const void *>> choices;
size_t liveMoves = 0;
long long listsCleared = 0;
Handle moves(Mask v, Form &t) {
    // A cache eviction forgets a computed list. Every edge remains
    // available and current iterators own a separate reference.
    if (liveMoves >= 6000000) {
        choices.clear();
        liveMoves = 0;
        ++listsCleared;
    }
    auto [it, ok] = choices[t.memo].try_emplace(v);
    if (ok) {
        auto values = make_shared<Moves>();
        Form::subsets(v, [&](Mask a, Mask b) {
            Weight c = t.best(a) + t.best(b) + t.price(a, b);
            values->push_back({a, c.r, c.x, c.d, c.joint});
        });
        sort(values->begin(), values->end(), [](const auto &a, const auto &b) { return a.r < b.r; });
        liveMoves += values->capacity();
        it->second = values;
    }
    return it->second;
}
// Memoize complete pairs of frontier shapes and cell counts. A match
// is exact, after reordering children at some upper vertices. No sorting
// of unrelated leaves. Collisions only discard an old cache entry.
namespace samecase {
struct Entry {
    Mask shape;
    Vec rows;
    bool operator==(const Entry &) const = default;
};
constexpr size_t capacity = 1 << 20;
vector<Entry> bank(capacity);
long long found = 0, tried = 0;

// Reorder the leaves by child interchanges only. The preorder code
// has a one at each internal vertex and a zero at each leaf. A leading
// sentinel one records the length. perm gives old indices in new order.
Mask order(const Form &t, const Vec &colors, List &perm) {
    Mask code[B]{};
    for (int j = 0; j < t.m; j++)
        perm[j] = j;
    for (auto [x, y] : t.split) {
        int a = __builtin_ctz(x), b = __builtin_ctz(y);
        int p = __builtin_popcount(x), q = __builtin_popcount(y);
        assert(a + p == b && b + q <= t.m);
        Mask u = code[a], v = code[b];
        bool flip = p > q || (p == q && u > v);
        if (p == q && u == v) {
            for (int j = 0; j < p; j++) {
                auto left = colors[perm[a + j]], right = colors[perm[b + j]];
                if (left != right) {
                    flip = left > right;
                    break;
                }
            }
        }
        if (flip) {
            rotate(perm.begin() + a, perm.begin() + b, perm.begin() + b + q);
            swap(u, v);
            swap(p, q);
        }
        code[a] = (Mask(1) << (2 * (p + q) - 2)) | (u << (2 * q - 1)) | v;
    }
    return (Mask(1) << (2 * t.m - 1)) | code[0];
}
Vec remap(const Vec &v, int nr, int nc, const List &perm) {
    Vec u{};
    for (int i = 0; i < nr; i++)
        for (int j = 0; j < nc; j++)
            u[i] |= one(j) * cell(v[i], perm[j]);
    return u;
}
bool covered(const Form &a, const Form &b, const Matrix &m) {
    if (a.m + b.m < 7)
        return false;
    ++tried;
    List I{}, J{};
    order(b, m.cols, J);
    auto u = remap(m.rows, a.m, b.m, J);
    Mask x = order(a, u, I);
    auto v = remap(m.cols, b.m, a.m, I);
    Mask y = order(b, v, J);
    u = remap(m.rows, a.m, b.m, J);
    x = order(a, u, I);
    Entry now{(x << 20) | y, {}};
    Mask h = now.shape;
    for (int j = 0; j < a.m; j++) {
        now.rows[j] = u[I[j]];
        h = (h ^ now.rows[j]) * 0x9e3779b97f4a7c15ULL;
    }
    auto &saved = bank[h >> 44];
    // The sum of the two frontier sizes increases strictly on
    // descent. An earlier equal entry therefore cannot be an ancestor.
    if (saved == now) {
        ++found;
        return true;
    }
    saved = now;
    return false;
}
} // namespace samecase

// A nonuniform coupling test. Search for an integer-weighted sum of
// (3) in either direction and (2) at any pair of sign words. The
// floating-point search suggests weights only. Every rejection uses the
// integral dynamic program, with no finiteness assumption on the search.
// At a descendant, each split can also be read in the colors of any
// earlier frontier. A necessary condition from the earlier table is
// still necessary. Reassemble two adjacent colors when passing the
// corresponding step on the other tree.
using Law = vector<pair<Mask, Mask>>;
struct Rules {
    bool left;
    int slot;
    Law side[2];
    bool active = false;
    Mask parent = 0, chosen = 0;
};
Rules law[21];
long long screened = 0, allowed = 0;
int enforcing = 0;
Mask contract(Mask v, int k) {
    assert(0 <= k && k + 1 < B);
    Mask x =
        (v & (one(k) - 1)) + one(k) * (cell(v, k) + cell(v, k + 1)) + ((v & ~(one(k + 2) - 1)) >> w);
    assert(sz(x) == sz(v));
    return x;
}
bool legal(int depth, bool left, Mask parent, Mask child) {
    if (!enforcing)
        return true;
    ++screened;
    int todo = enforcing;
    for (int d = depth; d >= 7 && todo; d--) {
        auto &r = law[d];
        if (d < depth && r.left != left) {
            parent = contract(parent, r.slot);
            child = contract(child, r.slot);
        }
        if (r.active) {
            --todo;
            auto &a = r.side[left ? 0 : 1];
            if (!binary_search(a.begin(), a.end(), pair{parent, max(child, parent - child)}))
                return false;
        }
    }
    // When a deferred test runs at an ancestor, deeper rules may also
    // be active. They say nothing about other children of that ancestor.
    if (todo) {
        for (int d = depth + 1; d <= 20; d++)
            todo -= int(law[d].active);
        assert(todo == 0);
    }
    ++allowed;
    return true;
}

// A nonuniform coupling test. Search for an integer-weighted sum of
// (3) in either direction and (2) at any pair of sign words. The
// floating-point search suggests weights only. Every rejection uses the
// integral dynamic program, with no finiteness assumption on the search.
namespace median {
using Route = array<int, 3>;
using Vector = vector<int>;
using Row = vector<double>;
long long calls = 0, decisions = 0, trials = 0, pivots = 0;
long long loaded = 0, failed = 0, stopped = 0, costs = 0;
constexpr int scale = 1 << 18;
struct Limit {};
struct Empty {};

struct Oracle {
    // All splits of each color vector. For each split two children and
    // a cost at every word of the opposite top. Equal fee vectors may share storage.
    int depth;
    bool left;
    struct Edge {
        int a, b, h;
        Mask split;
    };
    const Form &t;
    vector<int> first{0, 0}, top, path;
    vector<Edge> edges;
    vector<unsigned char> prices;
    vector<signed char> signed_price;
    Vector delta;
    // Every retained completion with G<=cut must fit this budget.
    // Each edge cost in excess of the minimum at its parent is >=0.
    // They telescope to the total excess. Find a cheapest downward path
    // from any block and discard edges that no such path can afford.
    Vector done, active;
    void trim(const Vector &fee, int slack) {
        assert(0 <= slack && slack <= 2 * scale * 96);
        Vector gap(path.size(), slack + 1);
        for (int v : top)
            gap[v] = 0;
        for (int i = int(path.size()) - 1; i > 0; i--) {
            if (gap[i] > slack)
                continue;
            for (int j = first[i]; j < first[i + 1]; j++) {
                auto &[a, b, h, leftChild] = edges[j];
                int r = done[a] + done[b] + fee[h] - done[i];
                assert(r >= 0);
                int cost = gap[i] + r;
                if (cost > slack)
                    h = -1;
                else {
                    gap[a] = min(gap[a], cost);
                    gap[b] = min(gap[b], cost);
                }
            }
        }
        int p = 0;
        vector<unsigned char> used(index.size());
        active.clear();
        for (int i = 1; i < int(path.size()); i++) {
            int begin = first[i];
            first[i] = p;
            if (gap[i] > slack)
                continue;
            for (int j = begin; j < first[i + 1]; j++) {
                auto [a, b, h, leftChild] = edges[j];
                if (h < 0)
                    continue;
                edges[p++] = edges[j];
                if (!used[h]) {
                    active.push_back(h);
                    used[h] = 1;
                }
            }
            assert(p > first[i]);
        }
        first.back() = p;
        edges.resize(p);
    }

    void collect(int v, Vector &all) const {
        if (!v)
            return;
        auto [a, b, h, leftChild] = edges[path[v]];
        all.push_back(h);
        collect(a, all);
        collect(b, all);
    }
    void record(Law &law) {
        assert(law.empty());
        for (auto [v, i] : memo)
            if (i > 0) {
                for (int k = first[i]; k < first[i + 1]; k++) {
                    Mask a = edges[k].split;
                    assert(a >= v - a);
                    law.emplace_back(v, a);
                }
            }
        sort(law.begin(), law.end());
        assert(law.size() == edges.size());
    }
    int optimize(const Vector &fee, Vector &all) {
        done.resize(path.size());
        for (int i = 1; i < int(path.size()); i++) {
            if (first[i] == first[i + 1])
                continue;
            int c = INT_MAX;
            for (int k = first[i]; k < first[i + 1]; k++) {
                auto [a, b, h, leftChild] = edges[k];
                int v = done[a] + done[b] + fee[h];
                if (v < c) {
                    path[i] = k;
                    c = v;
                }
            }
            done[i] = c;
        }
        int answer = 0;
        all.clear();
        for (int j : top) {
            answer += done[j];
            collect(j, all);
        }
        return answer;
    }
    unordered_map<Mask, int> memo;
    using Key = array<int, B + 1>;
    struct Hash {
        size_t operator()(const Key &a) const {
            size_t h = 1;
            for (auto i : a)
                h = h * 137 + i;
            return h;
        }
    };
    unordered_map<Key, int, Hash> index;
    int width;
    int split(Mask a, Mask b) {
        List h{};
        t.terms(h, a, b);
        int d = extra(a + b) - extra(a) - extra(b);
        int k = sz(a) * sz(b);
        Key f{};
        copy_n(h.begin(), t.m - 1, f.begin());
        for (int v : h)
            if (v) {
                if (v < 0)
                    for (int &x : f)
                        x = -x;
                break;
            }
        f[B - 1] = d;
        f[B] = k & 1;
        auto [at, newfee] = index.try_emplace(f, index.size());
        if (newfee) {
            size_t init = prices.size();
            if (init > 16000000)
                throw Limit{};
            prices.resize(init + width);
            delta.push_back(d);
            for (int j = 0; j < t.z; j++) {
                int signed_v = profiles::value(h, j, t.m - 1);
                signed_price.push_back(signed_v);
                int a0 = abs(signed_v);
                int a1 = max(a0 - d, k & 1);
                assert(a0 <= k && a1 <= k && k <= 81);
                prices[init + j] = a0;
                prices[init + t.z + j] = a1;
            }
        }
        return at->second;
    }
    int make(Mask v) {
        int k = sz(v);
        if (k == 1)
            return 0;
        if (k > 18)
            throw Limit{};
        auto it = memo.find(v);
        if (it != memo.end())
            return it->second;
        vector<Edge> list;
        Form::subsets(v, [&](Mask a, Mask b) {
            if (!legal(depth, left, v, a))
                return;
            int u = make(a);
            if (u < 0)
                return;
            int w = make(b);
            if (w < 0)
                return;
            list.push_back({u, w, split(a, b), a});
        });
        if (list.empty()) {
            memo.emplace(v, -1);
            return -1;
        }
        if (edges.size() + list.size() > 350000)
            throw Limit{};
        int id = int(first.size()) - 1;
        edges.insert(edges.end(), list.begin(), list.end());
        first.push_back(int(edges.size()));
        memo.emplace(v, id);
        return id;
    }
    Oracle(const Form &t, const Vec &rows, int nrows, bool left)
        : depth(t.m + nrows), left(left), t(t), width(t.z * 2) {
        for (int j = 0; j < nrows; j++)
            top.push_back(make(rows[j]));
        if (*min_element(top.begin(), top.end()) < 0)
            throw Empty{};
        path.resize(first.size() - 1);
        active.resize(index.size());
        iota(active.begin(), active.end(), 0);
        loaded += edges.size();
        costs += index.size();
        assert(prices.size() == index.size() * width);
    }
};

// Only a heuristic for finding weights. The variables are probabilities
// and two lower bounds on the corresponding weighted sums for X and Y.
// Each new minimizing tree list supplies another linear inequality.
struct Guess {
    int m = 0, n;
    vector<Row> rows, original;
    Row reduced;
    Vector selected, basic, free_ids;
    int steps = 0;
    double goal = 0;
    static constexpr double tol = 1e-8;
    Guess(int k, const Vector &initial)
        : m(int(initial.size()) + 2), n(k + 2), reduced(m), selected(n), free_ids(initial) {
        free_ids.push_back(n - 2);
        free_ids.push_back(n - 1);
        for (int j : free_ids) {
            assert(j >= 0 && j < n && !selected[j]);
            selected[j] = 1;
        }
        reduced[m - 1] = reduced[m - 2] = 1;
        Row start(n, 1);
        start[n - 1] = start[n - 2] = 0;
        feed(start, 1);
    }
    void feed(const Row &coef, double rhs) {
        assert(int(coef.size()) == n);
        Row t(m + 1);
        for (int k = 0; k < m; k++) {
            int idx = free_ids[k];
            if (idx < n)
                t[k] = coef[idx];
        }
        t[m] = rhs;
        for (int i = 0; i < int(rows.size()); i++) {
            int idx = basic[i];
            if (idx >= n || !coef[idx])
                continue;
            double h = coef[idx];
            for (int j = 0; j <= m; j++)
                t[j] -= h * rows[i][j];
        }
        basic.push_back(n + int(basic.size()));
        original.push_back(coef);
        rows.push_back(move(t));
    }
    // Omitted plays are still available. Price them using the existing
    // slack columns. Adding one preserves primal feasibility.
    bool grow() {
        if (n == m)
            return false;
        Row price(n);
        for (int j = 0; j < m; j++) {
            int a = free_ids[j] - n;
            if (a < 0)
                continue;
            double h = reduced[j];
            for (int k = 0; k < n - 2; k++)
                price[k] += h * original[a][k];
        }
        vector<pair<double, int>> list;
        for (int k = 0; k < n - 2; k++)
            if (!selected[k] && price[k] > tol && isfinite(price[k]))
                list.emplace_back(-price[k], k);
        if (list.empty())
            return false;
        int entries = min<int>(min(32, 4 + m / 12), list.size());
        partial_sort(list.begin(), list.begin() + entries, list.end());
        for (int z = 0; z < entries; z++) {
            auto [cost, k] = list[z];
            for (int r = 0; r < int(rows.size()); r++) {
                double t = basic[r] >= n ? original[basic[r] - n][k] : 0;
                for (int j = 0; j < m; j++)
                    if (free_ids[j] >= n)
                        t += rows[r][j] * original[free_ids[j] - n][k];
                rows[r].push_back(rows[r][m]);
                rows[r][m] = t;
            }
            free_ids.push_back(k);
            reduced.push_back(-cost);
            selected[k] = 1;
            ++m;
        }
        return true;
    }
    void pivot(int r, int e) {
        if (++steps > 30000)
            throw Limit{};
        ++pivots;
        auto &a = rows[r];
        double u = 1.0 / a[e];
        for (double &x : a)
            x *= u;
        a[e] = u;
        for (auto &row : rows)
            if (&row != &a && row[e]) {
                double t = row[e];
                for (int j = 0; j <= m; j++)
                    row[j] -= t * a[j];
                row[e] = -t * u;
            }
        double t = reduced[e];
        for (int j = 0; j < m; j++)
            reduced[j] -= t * a[j];
        reduced[e] = -t * u;
        goal += t * a[m];
        swap(basic[r], free_ids[e]);
    }
    void initial() {
        for (;;) {
            int e = int(max_element(reduced.begin(), reduced.begin() + m) - reduced.begin());
            if (reduced[e] <= tol)
                break;
            int r = -1;
            double best = 1e100;
            for (int i = 0; i < int(rows.size()); i++) {
                const auto &a = rows[i];
                if (a[e] > tol && a[m] / a[e] < best) {
                    best = a[m] / a[e];
                    r = i;
                }
            }
            if (r < 0)
                throw Limit{};
            pivot(r, e);
        }
    }
    Row solve() {
        for (;;) {
            int r = -1;
            double d = -tol;
            for (int j = 0; j < int(rows.size()); j++)
                if (rows[j][m] < d) {
                    r = j;
                    d = rows[j][m];
                }
            if (r < 0)
                break;
            int e = -1;
            double best = 1e100;
            auto &a = rows[r];
            for (int j = 0; j < m; j++)
                if (a[j] < -tol && reduced[j] / a[j] < best) {
                    e = j;
                    best = reduced[j] / a[j];
                }
            if (e < 0)
                throw Limit{};
            pivot(r, e);
        }
        while (goal <= cut + 1e-6 && grow())
            initial();
        Row out(n);
        for (int i = 0; i < int(rows.size()); i++)
            if (basic[i] < n)
                out[basic[i]] = rows[i][m];
        return out;
    }
};

// For a fixed upper word x, freeze the hidden right signs attaining Y(x).
// Each row split therefore has a single unknown bias whenever x is used,
// no matter which y is chosen. Optimize its contribution over all biases
// with known range and parity. Apply the corresponding test for a fixed y.
struct Play {
    int i, j, side, sign, p;
};
struct Face {
    Oracle &oracle;
    int side, groups, width;
    struct Data {
        int group, word, sign;
    };
    vector<Data> cols;
    struct Atom {
        int y, sgn, w;
    };
    vector<vector<Atom>> cond;
    Vector simple, live, best, fee, picks;
    Face(Oracle &oracle, const vector<Play> &options, int side, int r)
        : oracle(oracle), side(side), groups(r), width(oracle.t.z), cond(groups), simple(width),
          best(groups), fee(oracle.index.size()) {
        for (auto [i, j, id, s, z] : options) {
            int group = side ? j : i, word = side ? i : j;
            assert(word < width && group < groups);
            cols.push_back({id == side ? group : -1, word, s});
        }
    }
    // Find the minimum of a weighted sum of absolute values on
    // -d,-d+2,...,d. For the fixed row, all arguments have a common
    // parity. We may search the integers explicitly.
    int price(int h, bool details) {
        int d = oracle.delta[h];
        auto *v = &oracle.signed_price[h * width];
        int cost = 0;
        for (int i = 0; i < width; i++)
            cost += abs(v[i]) * simple[i];
        for (int i : live) {
            auto &V = cond[i];
            int ans = INT_MAX, g = 0;
            if (V.size() == 1) {
                auto e = V[0];
                int a = -e.sgn * v[e.y];
                g = clamp(a, -d, d);
                g -= ((d + g) & 1);
                ans = e.w * abs(a - g);
            } else {
                int pre = INT_MIN, post = INT_MAX;
                for (auto [y, sgn, w] : V) {
                    int a = clamp(-sgn * v[y], -d, d);
                    pre = max(a, pre);
                    post = min(a, post);
                }
                for (int j = post - ((post + d) & 1); j <= pre + ((pre + d) & 1); j += 2) {
                    int z = 0;
                    for (auto [y, sgn, w] : V)
                        z += w * abs(sgn * v[y] + j);
                    if (z >= ans)
                        break;
                    ans = z;
                    g = j;
                }
            }
#ifdef CHECK_PRICES
            for (int u = -d; u <= d; u += 2) {
                int z = 0;
                for (auto [y, sgn, w] : V)
                    z += w * abs(sgn * v[y] + u);
                assert(z >= ans);
            }
#endif
            if (details)
                best[i] = g;
            cost += ans;
        }
        return cost;
    }
    int plain(const Vector &w, Vector &out) {
        Vector weights(2 * width), detail(2 * width);
        for (int j = 0; j < int(cols.size()); j++) {
            auto [i, y, s] = cols[j];
            weights[y + (i >= 0 ? width : 0)] += w[j];
        }
        auto *z = oracle.prices.data();
        for (int h : oracle.active) {
            auto *row = z + (2 * width) * h;
            int v = 0;
            for (int j = 0; j < 2 * width; j++)
                v += row[j] * weights[j];
            fee[h] = v;
        }
        int cost = oracle.optimize(fee, picks);
        for (int h : picks) {
            auto *row = z + (2 * width) * h;
            for (int j = 0; j < 2 * width; j++)
                detail[j] += row[j];
        }
        out.resize(cols.size());
        for (int j = 0; j < int(cols.size()); j++) {
            auto [i, y, s] = cols[j];
            out[j] = detail[y + (i >= 0 ? width : 0)];
        }
        assert(inner_product(w.begin(), w.end(), out.begin(), 0LL) == cost);
        return cost;
    }
    int query(const Vector &w, Vector &out, bool sharp) {
        assert(w.size() == cols.size());
        assert(*min_element(w.begin(), w.end()) >= 0 &&
               accumulate(w.begin(), w.end(), 0LL) <= 2 * scale);
        if (!sharp)
            return plain(w, out);
        fill(simple.begin(), simple.end(), 0);
        for (auto &z : cond)
            z.clear();
        for (int j = 0; j < int(cols.size()); j++)
            if (w[j]) {
                auto [i, y, s] = cols[j];
                if (i < 0)
                    simple[y] += w[j];
                else
                    cond[i].push_back({y, s, w[j]});
            }
        live.clear();
        for (int i = 0; i < groups; i++)
            if (!cond[i].empty())
                live.push_back(i);
        for (int i : oracle.active)
            fee[i] = price(i, false);
        int total = oracle.optimize(fee, picks);
        out.assign(cols.size(), 0);
        for (int h : picks) {
            int d = oracle.delta[h];
            fill(best.begin(), best.end(), d & 1);
            int c = price(h, true);
            assert(c == fee[h]);
            auto *v = &oracle.signed_price[h * width];
            for (int i = 0; i < groups; i++)
                assert(abs(best[i]) <= d && ((d + best[i]) % 2 == 0));
            for (int j = 0; j < int(cols.size()); j++) {
                auto [i, y, s] = cols[j];
                out[j] += abs(s * v[y] + (i < 0 ? 0 : best[i]));
            }
        }
        assert(inner_product(w.begin(), w.end(), out.begin(), 0LL) == total);
        return total;
    }
};
long long dim[21][4]{};
bool attack(const Form &A, const Form &U, const Matrix &m, const Totals &x, int effort, bool sharp,
            bool show = false) {
    int depth = A.m + U.m;
    ++dim[depth][0];
    ++calls;
    try {
        if (depth > 17 || max(A.sizes[largest(A)], U.sizes[largest(U)]) > 18)
            throw Limit{};
        Oracle X(U, m.rows, A.m, true), Y(A, m.cols, U.m, false);
        int p = A.z, q = U.z;
        vector<Play> game;
        for (int j = 0; j < q; j++) {
            List h{};
            for (int u = 0; u < A.m - 1; u++)
                h[u] = profiles::value(x.H[u], j, U.m - 1);
            for (int i = 0; i < p; i++) {
                int z = profiles::value(h, i, A.m - 1);
                int s = z < 0 ? -1 : 1;
                game.push_back({i, j, 0, s, abs(z)});
                game.push_back({i, j, 1, s, abs(z)});
                if (sharp && abs(z) <= 6) {
                    game.push_back({i, j, 0, -s, -abs(z)});
                    game.push_back({i, j, 1, -s, -abs(z)});
                }
                game.push_back({i, j, 2, 1, 0});
            }
        }
        int k = int(game.size());
        Vector seed;
        if (k <= 100) {
            seed.resize(k);
            iota(seed.begin(), seed.end(), 0);
        } else {
            Vector top(p + q, -1);
            for (int r = 0; r < k; r++)
                if (!game[r].side) {
                    auto v = game[r];
                    for (int u : {v.i, p + v.j})
                        if (top[u] < 0 || game[top[u]].p < v.p)
                            top[u] = r;
                }
            for (int r : top) {
                assert(r >= 0);
                seed.push_back(r);
                seed.push_back(r + 1);
            }
            sort(seed.begin(), seed.end());
            seed.erase(unique(seed.begin(), seed.end()), seed.end());
        }
        Face f(X, game, 0, p), g(Y, game, 1, q);
        Vector w(k), a, b;
        int steps = 0, total = 0;
        long long best = 0;
        auto size = [&]() { return X.edges.size() + Y.edges.size(); };
        auto original = size();
        for (int cycle = 0; cycle < 5 && total < effort; cycle++) {
            auto size0 = size();
            Guess guess(k, seed);
            auto offer = [&](int id, const Vector &v) {
                Row c(k + 2);
                for (int r = 0; r < k; r++)
                    c[r] = -v[r] - (id ? 0 : game[r].p);
                c[k + id] = 1;
                guess.feed(c, 0);
            };
            for (int r = 0; r < 2; r++) {
                for (int i = 0; i < k; i++)
                    w[i] = game[i].side == r && game[i].p >= 0;
                f.query(w, a, sharp);
                g.query(w, b, sharp);
                offer(0, a);
                offer(1, b);
            }
            guess.initial();
            long long localbest = 0;
            for (int step = 0; total < effort; step++) {
                ++trials;
                ++total;
                if (!sharp && guess.steps > 3600)
                    throw Limit{};
                auto plan = guess.solve();
                if (!(plan[k] + plan[k + 1] > cut + 1e-7))
                    break;
                long long z0 = 0, den = 0;
                for (int r = 0; r < k; r++) {
                    if (!(plan[r] >= -0.001 && plan[r] <= 1.001))
                        throw Limit{};
                    w[r] = max(0, int(plan[r] * scale + 0.5));
                    den += w[r];
                    if (den > 2 * scale)
                        throw Limit{};
                    z0 += w[r] * game[r].p;
                }
                if (!den)
                    break;
                long long ax = f.query(w, a, sharp) + z0, by = g.query(w, b, sharp);
                best = max(best, (ax + by) * 100000 / den);
                if (ax + by > cut * den) {
                    ++decisions;
                    ++dim[depth][1];
                    if (show)
                        cout << "proven " << total << " round " << cycle << " keep " << size() << "/"
                             << original << " best " << double(best) / 100000 << " support "
                             << count_if(w.begin(), w.end(), [](int v) { return v > 0; }) << " edges "
                             << X.edges.size() + Y.edges.size() << " prices "
                             << X.index.size() + Y.index.size() << " pivots " << guess.steps << endl;
                    return true;
                }
                if ((ax + by) * 100000 / den >= localbest - 150000) {
                    localbest = max(localbest, (ax + by) * 100000 / den);
                    int slack = int(cut * den - ax - by);
                    X.trim(f.fee, slack);
                    Y.trim(g.fee, slack);
                }
                bool left = plan[k] * den - ax > 0.00001, right = plan[k + 1] * den - by > 0.00001;
                if (!left && !right)
                    break;
                if (left)
                    offer(0, a);
                if (right)
                    offer(1, b);
            }
            steps += guess.steps;
            if (size() * 100 >= size0 * 98)
                break;
        }
        if (show)
            cout << "kept bound " << double(best) / 100000 << " pivots " << steps << " n " << total
                 << " keep " << size() << "/" << original << endl;
        if (size() * 10 < original * 9) {
            auto &r = law[depth];
            if (r.active) {
                for (auto &s : r.side)
                    s.clear();
                --enforcing;
            }
            X.record(r.side[0]);
            Y.record(r.side[1]);
            r.active = true;
            ++enforcing;
        }
        ++failed;
        ++dim[depth][2];
    } catch (const Empty &) {
        ++decisions;
        ++dim[depth][1];
        return true;
    } catch (const Limit &) {
        ++stopped;
        ++dim[depth][3];
        if (show)
            cout << "cut short" << endl;
    }
    return false;
}
void report() {
    cout << "actions " << calls << " proved " << decisions << " tried " << trials << " pivots "
         << pivots << " splits " << loaded << " fees " << costs << " failed " << failed
         << " interrupted " << stopped << endl;
    for (int d = 0; d <= 20; d++)
        if (dim[d][0])
            cout << "level " << d << " " << dim[d][0] << " " << dim[d][1] << " " << dim[d][2] << " "
                 << dim[d][3] << endl;
}
} // namespace median
// Add one constraint at a time. At each step take an exact best response
// to the previous choices on both sides, then choose a constraint doing
// well against the cumulative responses. The only rejection is from a
// direct sum of valid inequalities, using integer DP minima.
namespace duel {
using median::Oracle;
using median::Vector;
using profiles::value;
long long calls = 0, wins = 0, attempts = 0;
struct Mix {
    Oracle data;
    Vector price, selected;
    int width;
    Vector profile;
    Mix(const Form &f, const Vec &m, int n, bool left)
        : data(f, m, n, left), price(data.index.size()), width(2 * f.z), profile(width) {}
    int choose(int j, int weight) {
        for (int h = 0; h < int(price.size()); h++)
            price[h] += weight * data.prices[width * h + j];
        return data.optimize(price, selected);
    }
    void aggregate(int weight) {
        for (int h : selected) {
            auto p = data.prices.data() + width * h;
            for (int i = 0; i < width; i++)
                profile[i] += weight * p[i];
        }
    }
};
bool test(const Form &a, const Form &b, const Matrix &m, const Totals &x, int steps,
          bool show = false) {
    ++calls;
    assert(steps <= 256 && a.z <= 256 && b.z <= 256);
    try {
        Mix X(b, m.rows, a.m, true), Y(a, m.cols, b.m, false);
        int p = a.z, q = b.z;
        bool simple = a.mass == x.mass;
        unsigned rm = 0, cm = 0;
        for (int i = 0; i < a.m - 1; i++)
            for (int j = 0; j < b.m - 1; j++)
                if (x.H[i][j]) {
                    rm |= 1u << i;
                    cm |= 1u << j;
                }
        profiles::Representatives M(p, rm), N(q, cm);
        Vector P(M.count * N.count);
        for (int j = 0; j < N.count; j++) {
            List h{};
            for (int r = 0; r < a.m - 1; r++)
                h[r] = value(x.H[r], N.word[j], b.m - 1);
            for (int i = 0; i < M.count; i++) {
                int v = abs(value(h, M.word[i], a.m - 1));
                assert(v <= cut);
                P[i * N.count + j] = v;
            }
        }
        int payoff = 0, total = 0;
        double best = 0;
        for (int t = 0; t < steps; t++) {
            ++attempts;
            int xi = 0, yi = 0, z = 0, score = -1;
            int A[512], B[512];
            fill_n(A, 2 * M.count, -1);
            fill_n(B, 2 * N.count, -1);
            auto &f = X.profile, &g = Y.profile;
            auto collect = [](const auto &T, int q, const Vector &cost, int *res) {
                for (int i = 0; i < 2 * q; i++) {
                    int &v = res[T.member[i % q] + (i >= q ? T.count : 0)];
                    if (v < 0 || cost[v] < cost[i])
                        v = i;
                }
            };
            collect(M, p, g, A);
            collect(N, q, f, B);
            int cx = 0, cy = 0;
            if (!simple) {
                cx = int(max_element(f.begin(), f.begin() + q) - f.begin());
                cy = int(max_element(g.begin(), g.begin() + p) - g.begin());
                score = f[cx] + g[cy];
                xi = cx;
                yi = cy;
            }
            for (int i = 0; i < M.count; i++) {
                for (int j = 0; j < N.count; j++) {
                    int v = P[i * N.count + j];
                    int bonus = max(1, total) * v;
                    int m1 = f[B[j]] + g[A[i + (simple ? 0 : M.count)]] + bonus;
                    if (m1 > score) {
                        score = m1;
                        xi = B[j];
                        yi = A[i + (simple ? 0 : M.count)];
                        z = v;
                    }
                    if (!simple) {
                        int m2 = f[B[j + N.count]] + g[A[i]] + bonus;
                        if (m2 > score) {
                            score = m2;
                            xi = B[j + N.count];
                            yi = A[i];
                            z = v;
                        }
                    }
                }
            }
            // Check the selected inequality directly from the original signs.
            int row = yi % p, col = xi % q;
            if (yi >= p || xi >= q || z) {
                assert((yi < p || xi < q) && (yi >= p || xi >= q || simple));
                List direct{};
                for (int i = 0; i < a.m - 1; i++)
                    direct[i] = value(x.H[i], col, b.m - 1);
                assert(z == abs(value(direct, row, a.m - 1)));
            }
            int wt = t + 1;
            int l = X.choose(xi, wt), r = Y.choose(yi, wt);
            payoff += wt * z;
            total += wt;
            best = max(best, double(l + r + payoff) / total);
            if (l + r + payoff > cut * total) {
                if (show)
                    cout << "duel success " << (t + 1) << " " << best << " " << l + r + payoff << " / "
                         << total << endl;
                ++wins;
                return true;
            }
            X.aggregate(wt);
            Y.aggregate(wt);
        }
        if (show)
            cout << "duel failed " << best << endl;
    } catch (const median::Empty &) {
        ++wins;
        return true;
    } catch (const median::Limit &) {
    }
    return false;
}
} // namespace duel

constexpr int delay2 = 5500, maxd = 17;
long long nodes = 0;
long long energy() {
    return nodes + profiles::easy + 30 * profiles::hard + profiles::combinations / 55 +
           profiles::elements / 6;
}
constexpr int delay = 3000, effort = 116;
struct Won {
    int depth;
};
struct Frame {
    const Form &a, &b;
    const Matrix &v;
    const Totals &x;
    long long ready;
    bool basic = false;
    Frame(const Form &a, const Form &b, const Matrix &v, const Totals &x) : a(a), b(b), v(v), x(x) {
        int k = a.m + b.m;
        ready = energy() + (k>=16 ? 9000 : delay) * (k <= 10 ? 1 : k <= 12 ? 2 : 4);
    }
};
Frame *parents[21]{};
long long reportAt = 100000;
struct Cut {
    int depth;
};
long long returned = 0;
void revised(int root, int next) {
    if (!law[root].active)
        return;
    for (int d = root; d < next; d++) {
        auto &f = law[d];
        assert(f.parent > f.chosen && f.chosen > 0);
        if (!legal(d, f.left, f.parent, f.chosen)) {
            ++returned;
            throw Cut{d};
        }
    }
}
void inspect(int next, bool urgent = false) {
    long long now = energy();
    for (int i = 7; i <= 17; i++) {
        if (!parents[i] || (!urgent && now < parents[i]->ready))
            continue;
        Frame &f = *parents[i];
        auto &[a, b, v, x, stamp, basic] = f;

        if (!basic) {
            basic = true;
            stamp = now + delay2 * (i <= 10 ? 1 : i == 11 ? 2 : i == 12 ? 4 : i == 13 ? 6 : 9);
            if (median::attack(a, b, v, x, effort, false))
                throw Won{i};
            if (i > maxd)
                parents[i] = nullptr;
            revised(i, next);
            if (!urgent || i > maxd)
                continue;
        }
        parents[i] = nullptr;
        bool done = median::attack(a, b, v, x, 540, true);
        if (done)
            throw Won{i};
        revised(i, next);
    }
}
struct Hold {
    int d;
    Hold(Frame &f) : d(f.a.m + f.b.m) {
        assert(!parents[d]);
        int k = max(f.a.sizes[largest(f.a)], f.b.sizes[largest(f.b)]);
        if (d >= 7 && d <= 17 && k <= 16)
            parents[d] = &f;
    }
    ~Hold() {
        if (law[d].active) {
            law[d].active = false;
            --enforcing;
            for (auto &item : law[d].side)
                item.clear();
        }
        parents[d] = nullptr;
    }
};

// Split a largest block up to the small-block test, then refine
// only when needed. The transpose is handled by exchanging views.
// Every allocation to the two children is visited up to exchange.
void expand(const string &s, const string &t, const Matrix &m, bool refined = false) {
    Form &a = form(s), &b = form(t);
    // Split at total frontier size five, before every cache and deferred test.
    if (a.m + b.m == 5) {
        assert((a.m == 2 && b.m == 3) || (a.m == 3 && b.m == 2));
        static const int index = stoi(getenv("STRIPE"));
        static const int parts = stoi(getenv("PARTS"));
        assert(0 < parts && parts <= 4096 && index >= -1 && index < parts);
        uint64_t h=0;
        auto mix=[&](uint64_t z) {
            h=(h^z)*0x9e3779b97f4a7c15ULL;
            h^=h>>31;
        };
        for(unsigned char x:s)mix(x);
        mix(255);
        for(unsigned char x:t)mix(x);
        for(int i=0;i<a.m;++i)mix(m.rows[i]);
        int piece=int(h%parts);
        if(index!=-1 && piece!=index) return;
        cout<<"piece "<<piece<<" "<<s<<" "<<t;
        for(int i=0;i<a.m;++i)cout<<" "<<m.rows[i];
        cout<<endl;
        if(index==-1)return;
    }
    ++nodes;
    if ((nodes & 2047) == 0 || (a.m + b.m >= 11 && (nodes & 63) == 0)) {
        inspect(a.m + b.m);
        if (nodes >= reportAt) {
            reportAt = nodes + 100000;
            cout << "visited " << nodes << " passed " << survived << " seconds "
                 << double(clock()) / CLOCKS_PER_SEC << " moves " << liveMoves << " resets "
                 << listsCleared << " tables " << cache.size() << " memo " << computed << endl;
        }
    }
// A row and a column encode the same cell in two different words.
#ifdef CHECK_TABLES
    for (int j = 0; j < b.m; j++)
        assert(sz(m.cols[j]) == b.sizes[j]);
    for (int i = 0; i < a.m; i++) {
        assert(sz(m.rows[i]) == a.sizes[i]);
        for (int j = 0; j < b.m; j++)
            assert(cell(m.rows[i], j) == cell(m.cols[j], i));
    }
#endif
    // Exchange the trees so the smaller of the two short root children is first.
#ifndef BOTH_ORDERS
    if (a.m == 2 && b.m == 2 && a.sizes[0] > b.sizes[0])
        return;
#endif
#ifndef NO_CACHE
    if (samecase::covered(a, b, m))
        return;
#endif
    Totals A0, U0;
    if (grid42 && a.m * b.m == 42) {
        bool full = true;
        for (int i = 0; i < a.m; i++)
            for (int j = 0; j < b.m; j++)
                if (cell(m.rows[i], j) != 1)
                    full = false;
        if (full) {
            ++grids;
            return;
        }
    }
    if (!valid(a, b, m, A0, U0))
        return;
    survived++;
    int j0 = largest(a), j1 = largest(b);
    bool left = a.sizes[j0] >= b.sizes[j1];
    int i = left ? j0 : j1;
    int totalSize = left ? a.sizes[i] : b.sizes[i];
    // An early test may view the table in either orientation. The
    // other frontier can still contain large blocks.
    if (totalSize <= 9 && a.m + b.m >= 10)
        inspect(a.m + b.m);
    bool both = totalSize <= threshold;
    bool tried = false;
    int eq = a.m + b.m;
    profiles::attempt = (both && eq >= 12) ? 85000LL : 1000000000LL;
    if (!both) {
        if (!check(a, b, m, &A0.exact) || !check(b, a, Matrix{m.cols, m.rows}, &A0.exact))
            return;
    }
    if (both) {
        // Start with the longer frontier. On a work limit the opposite
        // direction can still exclude. Two limits retain the table.
        bool rev = b.m > a.m;
        for (int r = 0; r < 2; r++) {
            try {
                bool ok = rev ? profiles::feasible(b, a, Matrix{m.cols, m.rows}, false, &A0.exact)
                              : profiles::feasible(a, b, m, false, &A0.exact);
                if (!ok)
                    return;
                break;
            } catch (const profiles::Early &) {
                assert(!tried);
                tried = true;
                profiles::attempt = 1000000000LL;
                if (duel::test(a, b, m, A0, eq >= 16 ? 60 : 36))
                    return;
                --r;
                continue;
            } catch (const profiles::Full &) {
                profiles::skips++;
                rev = !rev;
            }
        }
        if (!refined)
            primary++;
        // Break a block containing a repeated cell. The priority affects
        // order and time only. Never discard a case on this basis.
        int weight = -1000;
        i = -1;
        for (int j = 0; j < a.m; j++) {
            int v = extra(m.rows[j]);
            if (!v || a.m >= B)
                continue;
            int w = v * 10 - 7 * a.sizes[j] - 2 * a.m;
            if (w > weight)
                weight = w, i = j, left = true;
        }
        for (int j = 0; j < b.m; j++) {
            int v = extra(m.cols[j]);
            if (!v || b.m >= B)
                continue;
            int w = v * 10 - 7 * b.sizes[j] - 2 * b.m;
            if (w > weight)
                weight = w, i = j, left = false;
        }
        refined = true;
        if (i >= 0)
            totalSize = left ? a.sizes[i] : b.sizes[i];
    }
    if (i >= 0 && (left ? a.m : b.m) == B && (left ? b.m : a.m) < B) {
        left = !left;
        i = left ? j0 : j1;
        totalSize = left ? a.sizes[i] : b.sizes[i];
        if (totalSize < 2)
            i = -1;
    }
    int p = left ? a.m : b.m, q = left ? b.m : a.m;
    // A table left unresolved for any reason invalidates the exclusion.
    if (i < 0 || p == B) {
        if (duel::test(a, b, m, A0, 256))
            return;
        inspect(a.m + b.m, true);
        ++hits;
        cout << "M " << s << " " << t;
        int R = 0;
        for (int k = 0; k < a.m; k++) {
            R += extra(m.rows[k]);
            cout << " ";
            for (int j = 0; j < b.m; j++)
                cout << label(cell(m.rows[k], j));
        }
        cout << " R " << R << endl;
        endshapes.emplace(s, t);
        return;
    }
    auto &f = left ? s : t;
    int at = atindex(f, i);
    auto &rows = left ? m.rows : m.cols;
    auto &cols = left ? m.cols : m.rows;
    Matrix child;
    auto &x = left ? child.rows : child.cols;
    auto &y = left ? child.cols : child.rows;
    Mask total = rows[i];
    assert(sz(total) == totalSize);
    for (int r = 0; r < p + 1; r++)
        if (r != i && r != i + 1)
            x[r] = rows[r - (r > i)];
    Mask mask = one(i) - 1;
    Vec tmp;
    for (int j = 0; j < q; j++)
        tmp[j] = (cols[j] & mask) + ((cols[j] & ~(one(i + 1) - 1)) << w);
    int depth = a.m + b.m;
    law[depth].left = left;
    law[depth].slot = i;
    auto emit = [&](Mask z) {
        if (!legal(depth, left, total, z))
            return;
        int first = sz(z);
        if (2 * first > totalSize) {
            first = totalSize - first;
            z = total - z;
        }
        x[i] = z;
        x[i + 1] = total - z;
        for (int j = 0; j < q; j++)
            y[j] = tmp[j] + one(i) * cell(z, j) + one(i + 1) * cell(total - z, j);
        string h =
            f.substr(0, at) + "(" + label(first) + label(totalSize - first) + ")" + f.substr(at + 1);
        law[depth].parent = total;
        law[depth].chosen = z;
        try {
            if (left)
                expand(h, t, child, refined);
            else
                expand(s, h, child, refined);
        } catch (const Cut &c) {
            if (c.depth != depth)
                throw;
        }
    };

    // In the split direction the opposite geometry does not change.
    // Subtract the old price and see how much is left for this split and
    // its two new blocks. Both comparisons are necessary. The first cost
    // is sorted, so once it is over budget we can stop scanning.
    auto &o = left ? b : a;
    auto &z = left ? A0 : U0;
    auto e = o.best(total);
    I limit = unit * cut - z.r + e.r;
    const Totals &other = left ? U0 : A0;
    int cap = cut - roundup(other.x, other.mass);
    cap -= (cap ^ z.mass) & 1;
    I budget = cut * unit - A0.paired;
    I mean = min({(cut - o.parity) * unit - z.h, budget - other.d, cap * unit}) - z.x + e.x;
    I disc = budget - other.x - z.d + e.d;
    I joint = 2 * budget - other.joint - z.joint + e.joint;

    Frame frame(a, b, m, A0);
    Hold keep(frame);
    try {
        auto options = moves(total, o);
        for (const auto &a : *options) {
            if (a.r > limit)
                break;
            if (a.mean <= mean && a.disc <= disc && a.joint <= joint)
                emit(a.child);
        }
    } catch (const Won &w) {
        if (w.depth != a.m + b.m)
            throw;
    }
}

int main(int argc, char **argv) {
    if (argc != 3 && (argc != 4 || string(argv[3]) != "grid42")) {
        cerr << "Expected a leaf count and a score cutoff." << endl;
        return 2;
    }
    n = stoi(argv[1]);
    cut = stoi(argv[2]);
    grid42 = argc == 4;
    assert(!grid42 || (n == 42 && cut == 83));
    assert(n >= 3 && n <= 44 && threshold >= 2 && threshold <= 7 && cut >= 0 && cut <= 96);
    assert((choose(n) - cut) % 2 == 0);
    setup();

    Matrix m;
    m.rows[0] = m.cols[0] = n;
    expand(label(n), label(n), m, false);
    cout << "duels " << duel::calls << " won " << duel::wins << " steps " << duel::attempts << endl;
    cout << "repeats " << samecase::found << " of " << samecase::tried << endl;
    report();
    profiles::report();
    cout << "signatures " << cache.size() << " primary " << primary << " finals " << endshapes.size()
         << endl;
    for (auto &[x, y] : endshapes)
        cout << "group " << x << " " << y << endl;
    cout << "greedy " << profiles::easy << " exact " << profiles::hard << endl;
    median::report();
    cout << "screened " << screened << " passed " << allowed << " returned " << returned << endl;
    assert(enforcing == 0 && !law[20].active && nodes > 0);
    if (hits) {
        cerr << "Unresolved tables: " << hits << endl;
        return 1;
    }
    cout << "resets " << listsCleared << endl;
    if (grid42) {
        cout << "n=42 cutoff=83 exceptions=0 apart from complete 6x7 grids, stopped at " << grids
             << endl;
        return 0;
    }
    cout << "n=" << n << " cutoff=" << cut << " exceptions=" << hits
         << " upper=" << (choose(n) - cut - 2) / 2 << endl;
}
```

</details>
