# Deferring projection in a four-letter longest common subsequence bound

*Mathematical note for the Left to Solve team, by CipEna with Codex. The probability model uses independent uniform letters.*

## Claim and scope

For two independent length-$n$ words with iid uniform letters from a four-element alphabet, let $L_n$ be the length of a longest common subsequence. Write $\gamma_4=\lim_n \mathbb E[L_n]/n$, which exists by superadditivity.

I obtain the strict upper bound
$$
 \boxed{\gamma_4 < \frac{16777853191491}{25000000000000}=0.67111412765964}.
$$

I defer the choice of a state representing the two prefixes until the outgoing arm label and one more operation are known. The state change must remain valid on each branch. The new certificate has twelve coordinates per arm label. The two passes used to select the projections give the following bounds.

| Pass | Strict cap $C$ at scale $10^{18}$ | Strict upper endpoint |
|---|---:|---:|
| First, 55 updates | 992343315772715989 | 0.67130462195982 |
| Second, 50 further updates after changing the projections | 992173554282240147 | 0.67111412765964 |

This is a mathematical note with a reproducible long computation. Both the proposal generation and the second prepared-data check exceed the project's 600-second program limit on this machine. I am not claiming a short certified replay or a determination of the exact constant.

## Why delay a choice?

The automaton of [knewberg, desk 23153](https://github.com/knewberg/left-to-solve-biology/tree/a1cc3a567ff7c0f85c32dc87c2bacece50cf59bf/evidence/chvatal-sankoff-dna-alphabet/knewberg-1) represents an updated pair of prefixes by a possibly weaker state. Several such states can represent the same prefixes. The usual choice picks one for an operation, before summing the costs of its continuations.

I allow the choice to depend first on the outgoing arm label, then also on the **following operation**. In brief, what would have been the smaller of two sums can be replaced by the sum of the smaller terms. For example, two choices with continuation masses $(2,7)$ and $(6,3)$ would each cost 9. With two classes and a separate choice for each, the cost is 5. One has to justify that the classes describe real continuations independently of the choice, and transport them correctly when the arms exchange or the symbols change names. The traceback below does both.

The reference calculation returned $0.67191031393792$ before rounding its claim to $0.671911$. I checked that earlier computation independently, including reconstructing its full set of transitions. As recorded on [desk 23797](https://lefttosolve.com/api/desk/board?problem=chvatal-sankoff-dna-alphabet&since=23796), the Python run exceeded the official time limit here. The proof below checks the necessary properties of the input directly and is independent of that earlier endpoint. The table layout, tie bits, prices and switches come from that reference implementation, which credits [PythonProgrammer77, PR 1503](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1503) and [mkahugu, PR 1469](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1469), among others.

## An exact traceback independent of the projection

All suffixes are listed newest letter first. A **single** appends one letter to one of the two arms (words), keeping the score. A **match** appends the same letter to both and increases the score by one. Arm numbers are 0 and 1.

Prefix each word by two copies of symbol 0. This adds two to the LCS length, since a common first letter can be taken first in an optimum. Starting at the two full padded words, keep an arm label. Run the following procedure backwards, down to the two padded prefixes.

* Delete one nonpadding head preserving the score whenever possible. If only one arm works, use it. If both work, put the three most recent letters of the labeled arm before the three of the other arm. Use the bit for that six-letter equality type. A one selects the labeled arm, a zero the other.
* After choosing a deletion on arm $i$, use the previous four letters of $i$ **including the letter being deleted**, followed by the three of the other arm, with any missing oldest positions filled by the padding symbol. The seven-letter switch table sets the new label to $i$ or $1-i$. This reset happens after the decision.
* When no single works, the ordinary prefix recurrence forces equal heads and a diagonal whose deletion costs one point. Remove both and preserve the label.

For the tables, replace distinct letters by $0,1,\ldots$ in order of first appearance, sort the resulting patterns lexicographically, and index from zero. The constants and the precise tests are given in the checker. They are the 187-bit tie table and 76 switches of the reference calculation. They are invariant to simultaneous alphabet permutation and equivariant to exchanging the arms. No optimality property of these choices is required.

If one arm is down to its two padding symbols, the score is two and the other arm may be shortened to padding. Thus reversal gives a forward sequence with exactly $L_n$ match steps. Trim the final run of singles, keeping the label at the cut. The zero-match case can use the empty path. Before any projection, the resulting physical sequence of symbols, operations, and labels is already fixed.

## Score information stored on each arm

At score $\ell$, keep some letters of an arm at selected positions $p_0,p_1,\ldots,p_{a-1}$ in decreasing order. The first two positions must be the actual newest two. A vector of successive drops, each zero or one, gives offsets $s_0=0$ and $s_{j+1}=s_j-d_j$. The assertion at position $p_j$ is that the prefix **strictly before** $p_j$, against the entire other word so far, has score at least $\ell+s_{j+1}$. Use the two unit drops on each arm at the root. For $j=0$ the bound with offset $s_0$ is for the whole prefix. For $j>0$ the bound with offset $s_j$ applies immediately before $p_{j-1}$.

Write $x_j$ for the letter at $p_j$. When the **other** arm receives $c$, the updated offsets relative to the old score can be taken as

$$
t_a=s_a,\qquad
t_j=\max(s_j,t_{j+1},s_{j+1}+[x_j=c])\quad (a-1\ge j\ge0).
$$

At index $j$ the three terms use the old subsequence, the updated shorter prefix, and a match at the selected position $p_j$ appended to a subsequence lying strictly before it. This works across gaps. In particular $t_0>0$ proves a gain on that single extension. The differences $t_j-t_{j+1}$ are again bits, since $t_{j+1}\ge s_{j+1}$ and $s_j-s_{j+1}\le1$.

For a single, exclude positive gain and keep the updated opposite drops. On the extended arm prepend a zero drop and the new letter. If the updated opposite first drop is zero, removing that opposite head also preserves the score. This certifies a tie. Such a head cannot be a padding head when the arm is down to padding, since shortening the two-symbol prefix would then leave length one. If a tie goes undetected, allowing the extra choice only increases the count. For a match, neither single extension may give a gain. Update each arm against the incoming opposite letter and prepend a unit drop with the new letter.

Each letter before the first unit drop is available after a full-score subsequence. Exclude a single if after it the union of the two sets of available letters is the whole alphabet. Otherwise stated, if this union were full, intervening singles would preserve these witnesses. At the next paid match its letter would already be available on at least one arm. Appending just to the other would give a gain, contradicting the forced diagonal. Trimming trailing singles is important for this exclusion.

## Admissible projections

An operation gives a raw pair of updated records. A replacement can discard selected positions and weaken bounds. Undo its recorded permutation and arm exchange. On each arm the replacement letters must have an order-preserving embedding into the raw letters, exact on the newest two positions. At each retained letter the replacement cumulative loss must be at least the raw cumulative loss through the corresponding letter. Keeping the same prefix witnesses proves the replacement assertions. A greedy embedding suffices for the check since loss is nondecreasing. All replacements are independently tested this way.

In addition to the selected positions, store the **actual third letter** on each arm. At the root both are dummy zeros. On an extended arm the old second becomes the new third, while on an unchanged arm the third stays. Transport both symbols through the renaming and exchange. This is enough to know four letters including an incoming one. The tie test for a single uses only the new head, the previous two on that arm, and the opposite three. The reset and price computations use the full information where necessary.

The checker first validates the reference table of base operations, then uses a direct graph search on pairs of third letters to build the state set. For a certified tie on an operation with no permissible outgoing label it omits the operation. A reset determines which source label to charge. It cannot itself make a move impossible for both source labels. In the new calculation a proposed different destination must be present with the appropriate pair of transported third letters. We may keep unused states.

## Conditioning on a following operation

Use one coordinate for each state, arm label $b$, and class. A class consists of a letter and one of three actions, namely a single on the labeled arm, a single on the opposite arm, or a match. Thus there are twelve classes. The physical label determines which arm the first two actions refer to.

Consider a forward operation at one state. Let $k$ be the label just after it in the current naming, hence the label just before the corresponding backward deletion. A match has $b=k$. For a single, $b$ must equal the reset of the deleted arm and $k$ must permit the deletion in case of an inferred tie. Charge only the class of this operation at $b$.

For **each** such $k$, sum over the twelve possible classes $a$ of the next operation relative to $k$, still in the current naming. Let the destination be any admissible projection depending on the state, operation, $k$ and $a$. Apply that projection's alphabet permutation to the letter in $a$. Its relative action does not change when the arms are exchanged, because the exchange also transports $k$. Charge the resulting single coordinate in the chosen destination. Count all terms with multiplicity, even if their destinations coincide.

To see coverage, follow the already determined physical path. Its current operation gives the source class. At a step, the outgoing label and next operation are known in physical coordinates, hence also in the current naming. Use that branch and transport the naming. This puts the represented prefixes in a valid state with exactly the correct class for the next step. There is no dependence of the physical next class on which projection will be selected. At the last step the choice of following class can be arbitrary. Conversely, a path with its individual edge choices decodes the consumed physical prefixes from the root by undoing successive renamings and arm exchanges. This proves the counting inequality even if two different histories could encode the same prefixes.

## The contraction and the uniform expectation

Fix the fifteen positive prices $b_q$ in the checker and $t=3324036/10^6$. The type $q$ of a newly appended letter uses it and its three predecessors on the same arm, newest first, padding missing positions with symbol zero. A single has weight $b_q$. A match, with respective types $q,q'$, has weight $t b_q b_{q'}$. Write $M$ for the resulting nonnegative matrix on state, label and class coordinates.

Round each operation weight up at scale $D=10^9$. Write $W$ for this integer matrix. For an integer vector $u$ with every entry positive, the checker computes

$$
C=\max_i\left(1+\left\lfloor \frac{D(Wu)_i}{u_i}\right\rfloor\right).
$$

Consequently with $h=D^2/C$ we have $hMu\le hWu/D<u$ entrywise. Since there are finitely many coordinates, there is a common factor strictly less than one bounding the ratios. Iteration and $u\ge\mathbf 1$ give a finite total mass of paths of all lengths for the scaled matrix $hM$, starting from the root and summing over its labels and classes.

Put $c_q=h b_q$ and $A=t/h$. Now a single has weight $c_q$ and a match has weight $A c_qc_{q'}$. The arithmetic check gives $A>1$ and $4\max c_q\le1$. For a fixed length $n$ and represented path, the numbers of letters in the arms' remaining tails are determined. Appending all possible unconsumed letters has total price at most one, by the latter inequality applied successively. The path has all $L_n$ paid matches. For each represented path, keep only those completions by tails that give rise to that path. The mass of these tails is bounded by the mass of all possible tails. Thus for a constant independent of $n$,

$$
\mathbb E\left[A^{L_n}\prod_{\text{all unpadded letters on both arms}}4c_q\right]\le C_0.
$$

Indeed the factors 4 cancel the probability of each word pair, and the remaining sum is bounded by the path mass. Overcounting a prefix does not affect this direction. By concavity of logarithm the expected log of the expression in brackets is bounded above. Apart from at most three boundary windows per word, a particular four-letter type occurs with probability $f_q/256$, where $f_q$ is its multiplicity among the 256 windows. Linearity of expectation suffices even for overlapping windows. Dividing by $n$ and taking the limit gives

$$
\gamma_4 \le \frac{\sum_q f_q\log(1/(4c_q))}{128\log A}.
$$

For rational $x\ge1$, let $z=(x-1)/(x+1)$. The sum of the first 38 terms of $2\sum_{i\ge0} z^{2i+1}/(2i+1)$ is a lower bound on $\log x$. The tail is at most $2z^{77}/(77(1-z^2))$. Use upper bounds in the numerator and a positive lower bound in the denominator. The last rounding is strictly upward on a $10^{-14}$ grid.

## Reading the certificate

The three binary inputs are only numeric witnesses. The verification of the inequality does not rely on the method used to find them.

* **Base.** The input holds the two recorded arms of each base state, a destination and naming for each of the twelve possible operations, and two older potential columns used to guide the search. The root and each raw operation, including every absence and tie flag, are checked. The older potential columns are discarded by the new checker. The ordered third-letter pairs are reconstructed by a queue from the padded root.
* **Projection choices.** In the order of state, ordered third-letter pair, symbol, operation and permitted outgoing physical label, read a twelve-bit change mask. For each set bit read a replacement destination and naming. A zero bit uses the reference destination for that operation. This encodes a separate choice for each following class. For every exception the checker rebuilds the raw update, checks the two embeddings, and checks membership of the transported pair of third letters in the destination.
* **Potential.** Every state has 24 positive coordinates. A bitmap selects the ones greater than 1. The checker stores prefix sums of their excess over 1, testing the range before casting. The sum over all following classes at a reference destination uses two prefix queries. Each change subtracts exactly one old coordinate and adds the chosen one. Symbol transport matters in both queries.

For a letter cost stored as $p/10^8$, the integer cost of a single is $10p$. The cost of a match is the ceiling of $3324036\,p p'/10^{13}$. The products, accumulated charges and quotient numerators use unsigned 128-bit integers. A fixed label and current class determine at most one operation, with at most two outgoing labels and twelve contributions per label. The verifier reads unsigned coordinates bounded by $2^{32}-1$. Operation costs are below $2^{28}$. Consequently even $24\cdot 2^{32}\cdot2^{28}D < 2^{95}$ suffices to bound the numerator before division. The checker tests stream lengths and asserts that the final cap fits in 64 bits. Use assertions throughout.

## Independent checks and reproduction

The first pass used 14,900,000 base states and 20,651,165 reachable ordered extensions. These give 495,627,960 positive coordinates. Both passes use all 176,468,754 expanded operations and 310,464,300 terms after the permitted outgoing labels are separated. The two choice streams have respectively 326,841,579 and 339,863,157 replacements of individual following classes. A single operation can have several such replacements. Both potentials have 233,157,743 entries different from one.

I rechecked the first pass with a simple checker and with the streaming checker below. They agree on the cap and its first attaining coordinate, 52,983,229, indexed from zero. On the second pass the streaming checker returned the cap in the opening table at coordinate 31,039,501. This check took 1,105.354 seconds on one logical CPU with a 2 GiB address-space limit and peak usage of 1,977,472 KiB. This time excludes hashing and generation. A separate series for the logarithms brackets the unrounded second ratio in an interval narrower than $10^{-25}$, with value approximately $0.67111412765963344$.

On a smaller fixture of 34,617 base states I also checked the twelve-class update against a separate scalar implementation, checked exact tracebacks on 237,362 paths and tested corrupted inputs. These are development checks. The proof relies on the mathematical argument and the integer inequality on the full instance.

### Obtaining the numerical proposal

Use a little-endian Linux system, Python 3.12, NumPy 2.2.6 for the base program, and a C++17 compiler with unsigned 128-bit arithmetic. Assertions must be enabled. The proposal stage needs several GiB of working space in addition to the prepared-data check. Allow at least 8 GB free storage for these files and additional space for the sandbox image. The runs here used GCC 14, and the largest proposal stage used about 9 GB of memory. Each full proposal pass took roughly an hour and a half on this host.

Use a fresh working directory. Save the listings below under their given names. Obtain [knewberg's pinned source](https://github.com/knewberg/left-to-solve-biology/blob/a1cc3a567ff7c0f85c32dc87c2bacece50cf59bf/evidence/chvatal-sankoff-dna-alphabet/knewberg-1/run.py) as `reference.py`. It is an Apache-2.0 program derived from PR 1503. The required SHA-256 is `564c65e580a2f15a4e9062ec91b747301555cefcb91a9a850ec8fa999be4e44b`. Review the source. Run the observed copy only inside the network-disabled project sandbox. The observation script inserts output of the retained keys, transitions and starting potentials, leaving the original computation in place. It sends the final interval line to standard error. The export script is an extended diagnostic using the [project image builder](https://github.com/lefttosolve-bio/left-to-solve-biology/blob/2803a88b05544691d6e5d373c021e94cb54abca1/tools/biology_run.sh).

The proposal generator attempts valid projections obtainable from the raw update by cropping and, optionally, removing an internal selected letter. It tries both arm orders when naming a pair. Given a guide vector, it takes a least-value permitted destination among those found for each outgoing label and following class. It then holds those choices fixed and iterates a rescaled integer matrix update, rounding upward and clipping into $[1,2^{31}-1]$. Only the final potential and selected destinations are checked. The list of choices need not be exhaustive, and no convergence assertion about these iterations is needed. The second pass reads the first pass's potential as its guide and chooses destinations afresh.

Set `BIOLOGY` to a trusted checkout of the biology repository with the project image builder. The export creates the `source` directory. Keep all input and output files in the working directory.

```bash
set -eu
bash export.sh reference.py "$BIOLOGY" source
g++ -O3 -march=native -std=c++17 propose.cpp -o propose
g++ -O3 -march=native -std=c++17 fast.cpp -o check
./propose 0 55 992100000 first < source/table
./propose 0 50 992100000 second first.values < source/table
sha256sum source/table first.arcs first.values second.arcs second.values
```

I obtained these SHA-256 digests.

```text
a2d2d6434a9513bb2b5a34df03f25aaa40e73c23fa9008cc8b9cbd4d5ae38dd1  source/table
4893e2e1305401980416cff2836d542892dcfb6c249e15153c22f3dff6b7bcfc  first.arcs
794f0c1de18192479828440743df39e2fe617921e83225a04b1b93190a723414  first.values
3b33df3c3847bae717c52d2bd329bd603daf755fce07afa5ab18fa0eff463a47  second.arcs
8fe61f967de02e01b9f3dffb192b191d454c3cdf02e539f65b5e34729d2748de  second.values
```

### Verifying the bound

The verifier takes the base table on standard input. It has no dependency on the proposal generator's dictionary, reduction search, policy decisions, normalizing denominators or old guide values. In particular, it validates the base operation masks directly. To speed up repeated replacements in one operation, the streaming checker reuses a validated target only when its entire packed destination and renaming agree. The cache is reset on each source and operation. A division is skipped only when the current numerator is below the incumbent cap times the positive denominator. It checks that cap against the unsigned 64-bit limit immediately after each update.

```bash
set -eu
./check first.arcs first.values < source/table
./check second.arcs second.values < source/table
```

Require both processes to finish normally with the counts above. The final integer in the check is $1+\lfloor D(Wu)_i/u_i\rfloor$ maximized over coordinates. In the printed phrase “in billionths” the first factor of a billion is already in $W$. The cap used below is at scale $10^{18}$. Use **the cap from the checker**, independently of what the proposal reported. For the recorded runs use the following commands.

```bash
python3 -I bound.py 992343315772715989
python3 -I bound.py 992173554282240147
python3 -I alternate_bound.py 992173554282240147 67111412765964
```

The last command uses $\log x=\sum_{j\ge1}(1-1/x)^j/j$, bounding the remainder after 192 terms by the corresponding geometric tail divided by 193. The two log checks compute the same strict rational endpoint on the stated grid.

The following source listings are part of this mathematical note. The external generator supplies only proposed numerical data. My C++ verifier and the projection search were written separately, using the parameters credited above.

### `observe.py`

```python
"""Add streaming observation points to the frozen program. Execute the result only in an offline sandbox."""
from pathlib import Path
from hashlib import sha256
import sys
raw=Path(sys.argv[1]).read_bytes()
assert sha256(raw).hexdigest()=='564c65e580a2f15a4e9062ec91b747301555cefcb91a9a850ec8fa999be4e44b'
s=raw.decode()
main='if __name__ == "__main__":'
assert s.count(main)==1
observe="""
def write_blocks(arr):
    for j in range(0,len(arr),16384):
        sys.stdout.buffer.write(arr[j:j+16384].tobytes())
    sys.stdout.buffer.flush()

"""
s=s.replace(main,observe+main)
s=s.replace('    data = [keys, hint]','''    import struct
    assert keys.dtype == np.uint64 and d.dtype == np.uint32 and d.shape==(len(keys),12)
    sys.stdout.buffer.write(struct.pack('<8sQQ',b'LCS4v1',len(keys),int(ROOT_KEY)))
    write_blocks(keys)
    write_blocks(d)
    data = [keys, hint]''')
s=s.replace('    answer = certify_q0(slabs, m, uA0, uA1, HI)','''    assert uA0.dtype==np.int32 and uA1.dtype==np.int32
    sys.stdout.buffer.write(struct.pack('<Q',m))
    write_blocks(uA0)
    write_blocks(uA1)
    answer = certify_q0(slabs, m, uA0, uA1, HI)''')
s=s.replace('    print(json.dumps({"interval": [str(LO), str(answer)]}))','    print(json.dumps({"interval": [str(LO), str(answer)]}), file=sys.stderr)')
assert s.count('write_blocks(')==5
Path(sys.argv[2]).open('x').write(s)
```

### `export.sh`

```bash
#!/usr/bin/env bash
# Supplementary trace on a pinned input, separate from the standard time test.
set -euo pipefail
umask 077
src=$(realpath "${1:?path to frozen program}")
project=$(realpath "${2:?trusted project checkout}")
out=${3:?new destination}
here=$(CDPATH='' cd -- "$(dirname -- "$0")" && pwd)
mkdir "$out"
out=$(realpath "$out")
python3 -I -B "$here/observe.py" "$src" "$out/run.py"
chmod 644 "$out/run.py"
image=$(bash "$project/tools/biology_run.sh" --build-image)
launch='import os,sys,resource
budget=2*1024**3
resource.setrlimit(resource.RLIMIT_AS,(budget,budget))
cores=sorted(os.sched_getaffinity(0))
os.sched_setaffinity(0,{cores[len(cores)//2]})
assert len(os.sched_getaffinity(0))==1
print("Supplementary export, 1 core, address space",budget,file=sys.stderr,flush=True)
os.execv(sys.executable,[sys.executable,"-I","run.py"])'
rc=0
start=$(date -u +%s)
timeout --kill-after=10 2430 docker run --rm --log-driver=none --network none --cpus 1 --memory 2g --memory-swap 2g \
  --pids-limit 128 --read-only --tmpfs /tmp:size=256m --cap-drop ALL --security-opt no-new-privileges \
  -e OMP_NUM_THREADS=1 -e OPENBLAS_NUM_THREADS=1 -e MKL_NUM_THREADS=1 -e NUMEXPR_NUM_THREADS=1 \
  -v "$out/run.py:/work/run.py:ro" -w /work "$image" timeout -k 5 2400 python -I -c "$launch" \
  > "$out/table" 2> "$out/stderr" || rc=$?
echo "Export, returned $rc after $(($(date -u +%s)-start)) seconds" | tee "$out/result"
wc -c "$out/table"
exit "$rc"
```

### `core.hpp`

```cpp
// Admission rules for four-letter prefixes. Compile once per executable.
// Symbol costs, tie bits and label switches are from knewberg, desk 23153.
// This reconstruction uses explicit prefix scores and a search on pairs.
#pragma once
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <map>
#include <numeric>
#include <set>
#include <string>
#include <vector>
#ifdef NDEBUG
#error Assertions required
#endif
using namespace std;
using U=uint32_t;
using W=uint64_t;
using Big=__uint128_t;
using Quad=array<int,4>;
const W unit=1000000000;
constexpr int w=10;
const U prices[]={19575084,18755588,17176774,16678442,16644921,17251897,16839434,16672712,17200365,16569017,16691211,16446132,15791460,15838722,15871243};
const set<int> flips={5,9,35,42,72,73,163,208,209,210,215,216,218,221,222,236,244,245,249,252,257,258,276,292,294,295,300,302,308,317,318,337,340,343,344,345,346,347,348,349,352,354,356,357,358,384,416,421,424,431,433,436,447,448,449,450,452,453,454,481,495,497,516,517,545,559,560,561,580,581,604,611,625,668,687,689};
const string tie_hex="8878000000058000800110580800000580000001807ddc";
vector<Quad> sigma,rho;
U singlePrice[256],matchPrice[256][256];
uint8_t accept[4096],resetTo[16384];

template<class T> void load(T *p,size_t n) {
    cin.read(reinterpret_cast<char*>(p),n*sizeof(T));
    assert(cin);
}
template<class T> T read1() {
    T x;
    load(&x,1);
    return x;
}

vector<int> patterns(int n,int cnt) {
    // Rank the restricted growth strings in lexical order.
    vector<vector<int>> codes;
    map<vector<int>,int> ids;
    for (U q=0;q<(1u<<(2*n));++q) {
        vector<int> a;
        map<U,int> name;
        U v=q;
        for (int i=0;i<n;++i) {
            int j=name.size();
            a.push_back(name.emplace(v%4,j).first->second);
            v/=4;
        }
        ids.emplace(a,0);
        codes.push_back(a);
    }
    int j=0;
    for(auto& v:ids) v.second=j++;
    assert(j==cnt);
    vector<int> kind;
    for(auto& v:codes) kind.push_back(ids.at(v));
    return kind;
}
void prepare() {
    Quad a={0,1,2,3};
    do {
        Quad b{};
        for(int i=0;i<4;++i) b[a[i]]=i;
        sigma.push_back(a);
        rho.push_back(b);
    } while (next_permutation(a.begin(),a.end()));
    vector<int> q4=patterns(4,15),q6=patterns(6,187),q7=patterns(7,715);
    auto chosen=[](int t) {
        int off=t/4;
        if(off>=int(tie_hex.size()))return false;
        char c=tie_hex[tie_hex.size()-1-off];
        int num=c<='9'?c-'0':c-'a'+10;
        return bool((num>>(t%4))&1);
    };
    int dead=0;
    for(int z=0;z<4096;++z) {
        int y=z/64+64*(z%64);
        accept[z]=chosen(q6[z])+2*(!chosen(q6[y]));
        dead+=accept[z]==0;
    }
    assert(dead==672 && flips.size()==76);
    for(int z=0;z<16384;++z) resetTo[z]=flips.count(q7[z]);
    for(int x=0;x<256;++x) {
        singlePrice[x]=10*prices[q4[x]];
        for(int y=0;y<256;++y) {
            Big prod=Big(3324036)*prices[q4[x]]*prices[q4[y]];
            constexpr W den=10000000000000ULL;
            matchPrice[x][y]=U((prod+den-1)/den);
        }
    }
}

struct Arm {
    U x,d;
    int len;
    U character(int i)const{return (x>>(2*i))&3;}
    int drop(int i)const{return (d>>i)&1;}
    Arm push(U c,bool add)const{return {4*x+c,2*d+add,len+1};}
    U freeSet()const{
        U out=0;
        for(int j=0;j<len && !drop(j);++j) out|=1u<<character(j);
        return out;
    }
    bool update(U c,Arm& child)const{
        int score[12]={},next[12];
        U delta=0;
        for(int j=0;j<len;++j) score[j+1]=score[j]-drop(j);
        next[len]=score[len];
        for(int j=len-1;j>=0;--j) {
            next[j]=max({score[j],next[j+1],score[j+1]+(character(j)==c)});
            int diff=next[j]-next[j+1];
            assert(diff==0 || diff==1);
            delta+=U(diff)<<j;
        }
        child={x,delta,len};
        return next[0]!=0;
    }
};
Arm decode(U a){
    U x=a>>w,d=a&1023,j=x;
    int len=0;
    while(j>1) {j>>=2;++len;}
    assert(j==1 && len>=2 && len<=10 && d<(1u<<len));
    return {x,d,len};
}
int project(const Arm& raw,const Arm& dst,const Quad& inv){
    assert(dst.len<=raw.len);
    int j=0,loss=0,allowed=0;
    bool changed=false;
    for (int i=0;i<dst.len;++i) {
        U c=inv[dst.character(i)];
        while(j<raw.len && raw.character(j)!=c) {
            loss+=raw.drop(j);
            ++j;
        }
        assert(j<raw.len && (i>=2 || i==j));
        loss+=raw.drop(j);
        allowed+=dst.drop(i);
        assert(loss<=allowed);
        changed|=(i!=j || loss!=allowed);
        ++j;
    }
    return changed;
}

struct Graph {
    U n,m,root=0;
    vector<W> key;
    vector<array<U,12>> edge;
    vector<int> value[2];
    vector<uint16_t> seen;
    vector<U> begin;
    void input() {
        char magic[8];
        load(magic,8);
        assert(string(magic,8)==string("LCS4v1\0\0",8));
        W n0=read1<W>(),start=read1<W>();
        assert(n0>0 && n0<=14900000);
        assert(start==(W(16387)<<32)+16387);
        n=n0;key.resize(n);edge.resize(n);
        load(key.data(),n);
        load(edge.data(),n);
        assert(count(key.begin(),key.end(),start)==1);
        root=find(key.begin(),key.end(),start)-key.begin();
        W m0=read1<W>();
        assert(m0>=1 && m0<(1u<<25));
        m=m0;
        for (auto& a:value) {
            a.resize(m+1);
            load(a.data(),m+1);
            assert(a[m]==0);
        }
        assert(cin.peek()==EOF);
        for(U i=0;i<m;++i) {
            int a=value[0][i],b=value[1][i];
            assert(a>0 && b>0 && W(a)+b<=(1u<<31)-1);
        }
    }
    void validate(){
        W total=0,changed=0;
        for(U i=0;i<n;++i) {
            Arm x=decode(key[i]>>32),y=decode(key[i]);
            for(U c=0;c<4;++c) {
                Arm xx,yy;
                bool gx=x.update(c,xx),gy=y.update(c,yy);
                for(U op=0;op<3;++op) {
                    U raw=edge[i][3*c+op],j=raw&0xffffff;
                    assert(j<=n);
                    Arm a=op==0?x.push(c,false):(op==2?xx.push(c,true):xx);
                    Arm b=op==1?y.push(c,false):(op==2?yy.push(c,true):yy);
                    bool ok=(!gx || op==0) && (!gy || op==1);
                    if(op!=2 && (a.freeSet()|b.freeSet())==15) ok=false;
                    if (!ok){assert(j==n);continue;}
                    assert(j<n);
                    bool tie=(op==0 && !b.drop(0)) || (op==1 && !a.drop(0));
                    U tr=(raw>>24)&63;
                    assert((raw>>30)==U(tie) && tr<48);
                    Arm v=decode(key[j]>>32),z=decode(key[j]);
                    if(tr>=24)swap(v,z);
                    changed+=project(a,v,sigma[tr%24])+project(b,z,sigma[tr%24]);
                    ++total;
                }
            }
        }
        cout<<"Base states "<<n<<" operations "<<total<<" non-prefix arms "<<changed<<endl;
    }
    template<class F> void walk(U i,U h,F emit)const{
        U x=((key[i]>>42)&15)+16*(h%4),y=((key[i]>>10)&15)+16*(h/4);
        for(U col=0;col<12;++col) {
            U v=edge[i][col],j=v&0xffffff;
            if(j==n)continue;
            U op=col%3,c=col/3,g=(v>>24)&63,sw=g/24;
            U arm=(op==1?y:x),opp=(op==1?x:y);
            U ways=3;
            if(v>>30)ways=accept[c+4*(arm%16)+64*opp];
            if(!ways)continue;
            auto& perm=rho[g%24];
            U u=perm[op==1?x/16:(x/4)%4];
            U t=perm[op==0?y/16:(y/4)%4];
            U nh=sw?t+4*u:u+4*t;
            emit(j,nh,op,sw,ways,c+4*arm,opp);
        }
    }
    void traverse(){
        // Explore full ordered pairs, never marginal masks.
        seen.assign(n,0);
        vector<U> q;
        q.reserve(m);
        auto insert=[&](U i,U h) {
            if(seen[i]&(1u<<h))return;
            assert(q.size()<m);
            seen[i]|=1u<<h;
            q.push_back(16*i+h);
        };
        insert(root,0);
        for(size_t k=0;k<q.size();++k) {
            U i=q[k]/16,h=q[k]%16;
            walk(i,h,[&](U j,U t,U,U,U,U,U){insert(j,t);});
        }
        assert(q.size()==m);
        begin.resize(n+1);
        for(U i=0;i<n;++i)begin[i+1]=begin[i]+__builtin_popcount(seen[i]);
        assert(begin[n]==m);
        cout<<"Directly reached "<<m<<" ordered-pair states"<<endl;
    }
};
```

### `propose.cpp`

```cpp
// Deterministic proposal generator. All emitted choices are checked separately.
// Usage: propose MODE STEPS INITIAL_DEN OUT_PREFIX [PREVIOUS.values] < base.bin
#include "core.hpp"
#include <cstdio>
#include <fstream>
struct Dictionary{
    vector<U> slot;
    const vector<W>& key;
    U n;
    int shift;
    explicit Dictionary(const vector<W>& K):key(K),n(K.size()){
        int bits=0;while((1u<<bits)<2*n)++bits;
        shift=64-bits;
        slot.assign(1u<<bits,n);
        for(U i=0;i<n;++i){
            U cell=hash(K[i]);
            while(slot[cell]!=n)cell=(cell+1)&(slot.size()-1);
            slot[cell]=i;
        }
    }
    U hash(W k)const{return (k*0x9E3779B97F4A7C15ULL)>>shift;}
    U find(W k)const{
        U q=hash(k);
        while(slot[q]!=n && key[slot[q]]!=k)q=(q+1)&(slot.size()-1);
        return slot[q];
    }
};

static U permId[256];
static void initPermutation(){
    for(U i=0;i<24;++i){
        auto p=rho[i];
        permId[p[0]+4*p[1]+16*p[2]+64*p[3]]=i;
    }
}
static pair<W,U> orient(const Arm& a,const Arm& b,U swap){
    int tag[4]={-1,-1,-1,-1};
    int count=0;
    auto color=[&](U c){if(tag[c]<0)tag[c]=count++;return U(tag[c]);};
    auto code=[&](Arm v){
        U x=1u<<(2*v.len);
        for(int i=0;i<v.len;i++)x|=color(v.character(i))<<(2*i);
        return (x<<w)+v.d;
    };
    W first=code(a);
    W second=code(b);
    for(U i=0;i<4;i++)color(i);
    U f=permId[tag[0]+4*tag[1]+16*tag[2]+64*tag[3]];
    return {(first<<32)+second,f+24*swap};
}
static pair<W,U> canonical(const Arm& a,const Arm& b){
    auto x=orient(a,b,0),y=orient(b,a,1);
    return min(x,y);
}
static inline U truncate(U x,int j){return x&((1u<<j)-1);}
static Arm trim(Arm a){
    while(a.len>2 && (a.len>10||a.drop(a.len-1))) {
        --a.len;
        a.x=truncate(a.x,2*a.len)+(1u<<(2*a.len));
        a.d=truncate(a.d,a.len);
    }
    return a;
}
template<class F> void reduce(Arm a,F add,int mode){
    if(a.len<=2)return;
    Arm b=a;
    --b.len;b.x=truncate(b.x,2*b.len)+(1u<<(2*b.len));b.d=truncate(b.d,b.len);
    add(trim(b));
    for(int i=2;i<a.len-1;++i){
        U f=1u<<i;
        int loss=a.drop(i)+a.drop(i+1);
        U shifted=(a.d&(f-1))|((a.d>>1)&~(f-1))|(a.d&f);
        if(loss>1){
            if(!(mode&2))continue;
            U avail=(f-1)&~a.d;
            if(!avail)continue;
            shifted|=1u<<(31-__builtin_clz(avail));
        }
        U x=(a.x&((1u<<(2*i))-1))|((a.x>>(2*i+2))<<(2*i));
        add(trim(Arm{x,shifted,a.len-1}));
    }
    if(mode&1){
        for(int i=0;i<a.len-1;++i)if(!a.drop(i)){
            // One more unit of loss, or move a later loss left.
            U f=a.d|(1u<<i);
            add(trim(Arm{a.x,f,a.len}));
            U k=a.d&~((2u<<i)-1);
            if(k)add(trim(Arm{a.x,f^(k&-k),a.len}));
        }
    }
}

constexpr U G=12;
struct Transition {
    U to[2][G],cost;
    uint8_t source[2];
};
U category(U c,U op,U label){
    if(G==1)return 0;
    if(G==2)return op==2;
    if(G==3)return op==2?2:op^label;
    if(G==4)return c;
    if(G==8)return 4*(op==2)+c;
    if(G==12)return 4*(op==2?2:op^label)+c;
    abort();
}
U map_group(U a,U r){return G<4?a:(a&~3u)+rho[r%24][a%4];}
struct Bundle {
    U n;
    vector<U> value,offset,target;
    vector<U> bases;
    vector<uint16_t> coeff;
    struct Corrections {
        using Chunk=vector<array<U,2>>;
        vector<Chunk> chunks;
        W len=0;
        W size()const{return len;}
        void push_back(array<U,2> v){
            if((len&1048575)==0){chunks.emplace_back();chunks.back().reserve(1048576);}
            ++len;chunks.back().push_back(v);
        }
        const array<U,2>& operator[](W i)const{return chunks[i>>20][i&1048575];}
    } changeset;
    U fee[135]={};
    string output;
    ofstream log;
    int priceClass(U op,U p,U other){
        auto x=type[p];
        if(op!=2)return x;
        auto y=type[p%4+4*other];
        return 15+max(x,y)*(max(x,y)+1)/2+min(x,y);
    }
    vector<int> type;
    W labels=0,changes=0,connections=0;
    void initialize(const Graph& g){
        n=g.m;value.resize(2*G*size_t(n));offset.resize(n+1);
        for(U i=0;i<g.n;++i){
            U row=g.begin[i];
            for(U m=g.seen[i];m;m&=m-1,++row){
                W a[2*G]={};
                g.walk(i,__builtin_ctz(m),[&](U j,U z,U op,U sw,U ways,U p,U other){
                    U k=g.begin[j]+__builtin_popcount(g.seen[j]&((1u<<z)-1));
                    for(U b=0;b<2;++b)if(op==2 || (ways>>(b^op)&1)) {
                        U label=op==2?b:op^resetTo[p+256*other];
                        U fee=op==2?matchPrice[p][p%4+4*other]:singlePrice[p];
                        U from=G*label+category(p%4,op,label);
                        a[from]+=W(fee)*g.value[b^sw][k];
                    }
                });
                for(U j=0;j<2*G;++j)value[2*G*row+j]=min<W>(1000000000,1+a[j]/2000000000);
            }
        }
    }
    void fill(const Graph& g,int mode){
        Dictionary dict(g.key);
        type=patterns(4,15);
        bases.reserve(size_t(n)*16);
        coeff.reserve(size_t(n)*16);

        if(!output.empty()) {
            log.open(output+".arcs.tmp",ios::binary);
            log.write("SELECT01",8);
            U groups=G;
            log.write((char*)&n,4);log.write((char*)&groups,4);
            assert(log);
        }
        for(U i=0;i<g.n;++i) {
            if(i%1000000==0)cout<<"base "<<i<<" connections "<<connections<<" changed "<<changes<<endl;
            if(!g.seen[i])continue;
            Arm x=decode(g.key[i]>>32),y=decode(g.key[i]);
            vector<U> options[12];
            for(U c=0;c<4;++c) {
                Arm xx,yy;x.update(c,xx);y.update(c,yy);
                for(U op=0;op<3;++op) {
                    U col=c*3+op,r=g.edge[i][col];if((r&0xffffff)==g.n) continue;
                    auto& list=options[col];list.push_back(r&0x3fffffff);
                    Arm u=op==0?x.push(c,false):(op==2?xx.push(c,true):xx);
                    Arm v=op==1?y.push(c,false):(op==2?yy.push(c,true):yy);
                    Arm a=trim(u),b=trim(v);
                    auto append=[&](Arm l,Arm m){
                        auto [k,p]=canonical(l,m);
                        U j=dict.find(k);
                        if(j==g.n || g.seen[j]==0)return false;
                        U key=j+(p<<24);
                        if(find(list.begin(),list.end(),key)!=list.end())return true;
                        Arm A=decode(g.key[j]>>32),B=decode(g.key[j]);
                        if(p>=24)swap(A,B);
                        project(u,A,sigma[p%24]);project(v,B,sigma[p%24]);
                        list.push_back(key);++connections;
                        return true;
                    };
                    bool direct=append(a,b);
                    if(direct && (mode&8))continue;
                    reduce(a,[&](Arm w){append(w,b);},mode);
                    reduce(b,[&](Arm w){append(a,w);},mode);
                    if(!direct && (mode&4))reduce(a,[&](Arm l){
                        reduce(b,[&](Arm r){append(l,r);},0);
                    },0);
                    if(!direct && (mode&16)) {
                        reduce(a,[&](Arm l){reduce(l,[&](Arm r){append(r,b);},0);},0);
                        reduce(b,[&](Arm l){reduce(l,[&](Arm r){append(a,r);},0);},0);
                    }
                }
            }
            U row=g.begin[i];
            for(U mm=g.seen[i];mm;mm&=mm-1,++row) {
                offset[row]=bases.size();U h=__builtin_ctz(mm);
                g.walk(i,h,[&](U j,U h2,U op,U sw,U ways,U p,U other){
                    U c=p%4,col=c*3+op;
                    auto& list=options[col];
                    U orig=g.begin[j]+__builtin_popcount(g.seen[j]&((1u<<h2)-1));
                    Transition t{};
                    t.cost=(op==2?matchPrice[p][c+4*other]:singlePrice[p]);
                    U initial[2][G], selected[2][G]={};
                    U initial_x=op==1?h%4:x.character(1),initial_y=op==0?h/4:y.character(1);
                    for(U b=0;b<2;++b){
                        if(op!=2 && !(ways>>(b^op)&1)){t.source[b]=255;continue;}
                        ++labels;
                        U label=op==2?b:op^resetTo[p+256*other];
                        t.source[b]=G*label+category(c,op,label);
                        for(U a=0;a<G;++a) {
                            auto dest=(2*orig+(b^sw))*G+map_group(a,list.front()>>24);
                            t.to[b][a]=initial[b][a]=dest;
                        }
                    }
                    for(size_t z=1;z<list.size();++z) {
                        U nxt=list[z]&0xffffff,r=list[z]>>24;
                        const auto& perm=rho[r%24];
                        U nx=perm[initial_x],ny=perm[initial_y],d=r<24?nx+4*ny:ny+4*nx;
                        if(!(g.seen[nxt]&(1u<<d)))continue;
                        U k=g.begin[nxt]+__builtin_popcount(g.seen[nxt]&((1u<<d)-1));
                        for(U b=0;b<2;++b)if(t.source[b]!=255)for(U a=0;a<G;++a){
                            U dest=(2*k+(b^(r/24)))*G+map_group(a,r);
                            U& out=t.to[b][a];
                            if(value[dest]<value[out]){out=dest;selected[b][a]=list[z];}
                        }
                    }
                    const U rate=priceClass(op,p,other);
                    assert(rate<135 && (!fee[rate] || fee[rate]==t.cost));
                    fee[rate]=t.cost;
                    for(U b=0;b<2;++b)if(t.source[b]!=255) {
                        U mask=0;
                        for(U a=0;a<G;++a)if(initial[b][a]!=t.to[b][a]){
                            mask|=1u<<a;
                            changeset.push_back({initial[b][a],t.to[b][a]});
                            ++changes;
                        }
                        if(!output.empty()){
                            uint16_t code=mask;
                            log.write((char*)&code,2);
                            for(U a=0;a<G;++a)if(mask>>a&1)log.write((char*)&selected[b][a],4);
                        }
                        U bas=2*orig+(b^sw);
                        assert(bas<(1u<<26));
                        bases.push_back(bas+(U(__builtin_popcount(mask))<<26));
                        coeff.push_back(t.source[b]*256+rate);
                    }
                });
            }
        }
        assert(bases.size()==labels && coeff.size()==labels && changes==changeset.size());
        offset[n]=bases.size();
        if(!output.empty()){
            log.close();assert(log);
            int rc=rename((output+".arcs.tmp").c_str(),(output+".arcs").c_str());assert(!rc);
        }
        cout<<"G "<<G<<" entries "<<bases.size()<<" labels "<<labels<<" changed "<<changes<<" alternatives "<<connections<<endl;
    }
    void loadValues(string path){
        ifstream f(path,ios::binary);
        char magic[8];f.read(magic,8);assert(f && string(magic,8)=="GROUPV01");
        U m=0,groups=0;f.read((char*)&m,4);f.read((char*)&groups,4);
        assert(f && m==n && groups==G);
        for(U i=0;i<n;++i){
            U mask=0;f.read((char*)&mask,4);
            assert(f && mask<(1u<<(2*G)));
            for(U r=0;r<2*G;++r){
                U& dst=value[2*G*i+r];
                dst=1;
                if(mask>>r&1)f.read((char*)&dst,4);
                assert(f && dst>0 && dst<=2147483647);
            }
        }
        assert(f.peek()==EOF);
    }
    void storeValues(U iter,W cap) {
        if(output.empty())return;
        ofstream f(output+".values.tmp",ios::binary);
        U groups=G;
        f.write("GROUPV01",8);
        f.write((char*)&n,4);f.write((char*)&groups,4);
        for(U i=0;i<n;++i){
            U mask=0;
            auto base=i*(2*G);
            for(U r=0;r<2*G;++r)if(value[base+r]!=1)mask|=1u<<r;
            f.write((char*)&mask,4);
            for(U r=0;r<2*G;++r)if(mask>>r&1)f.write((char*)&value[base+r],4);
        }
        f.close();assert(f);
        int rc=rename((output+".values.tmp").c_str(),(output+".values").c_str());assert(!rc);
        ofstream stats(output+".data");stats<<iter<<" "<<cap<<endl;
    }
    void solve(U last,U den){
        vector<U> sum(2*n);
        target.resize(value.size());
        for(U k=0;k<=last;++k){
            Big maxrow=0,mass=0,old=0;
            W z=0;U peak=0;
            for(U i=0;i<2*n;++i){
                W s=0;
                for(U a=0;a<G;++a)s+=value[i*G+a];
                assert(s>0 && s<1ULL<<32);
                sum[i]=s;old+=s;
            }
            for(U i=0;i<n;++i){
                Big income[2*G]={};
                for(U j=offset[i];j<offset[i+1];++j){
                    U b=bases[j],q=coeff[j];
                    W credit=sum[b&67108863];
                    for(U c=b>>26;c>0;--c) {
                        auto w=changeset[z++];
                        credit+=value[w[1]];
                        assert(credit>=value[w[0]]);
                        credit-=value[w[0]];
                    }
                    income[q>>8]+=Big(fee[q&255])*credit;
                }
                for(U r=0;r<2*G;++r){
                    U w=i*(2*G)+r;
                    mass+=income[r];
                    if(k==last || k%5==0)maxrow=max(maxrow,income[r]*unit/value[w]+1);
                    target[w]=max<Big>(1,min<Big>(2147483647,(income[r]+den-1)/den));
                    peak=max(peak,value[w]);
                }
            }
            assert(z==changeset.size());
            W mean=mass/old;
            den=(den+mean+1)/2;
            if(maxrow) {
                assert(maxrow<(Big(1)<<64));
                cout<<"iteration "<<k<<" mean "<<mean<<" cap "<<W(maxrow)<<" max "<<peak<<endl;
                if(k==last)storeValues(k,W(maxrow));
            }
            swap(value,target);
        }
    }
};
int main(int argc,char**argv){
    assert(argc>=5 && argc<=6);cin.tie(nullptr);ios::sync_with_stdio(false);
    prepare();initPermutation();
    Graph g;g.input();g.validate();g.traverse();
    Bundle s;s.output=argv[4];s.initialize(g);
    if(argc==6)s.loadValues(argv[5]);
    s.fill(g,atoi(argv[1]));g=Graph();
    s.solve(atoi(argv[2]),atoi(argv[3]));
}
```

### `fast.cpp`

```cpp
// Deterministic verification of a twelve-class lookahead cover.
// Input: the primitive base table on stdin, arcs and positive potentials as arguments.
#include "core.hpp"
#include <fstream>
constexpr U groups=12;
constexpr U width=2*groups;
#include <cstring>
// Refill only at a buffer boundary. Check any short read or trailing record.
struct Reader {
    ifstream stream;
    char bytes[131072];
    int at=0,limit=0;
    W length,remaining;
    explicit Reader(const char* path):stream(path,ios::binary|ios::ate){
        assert(stream && stream.tellg()>=0);
        length=remaining=W(stream.tellg());
        stream.seekg(0);assert(stream);
    }
    void refill(int need){
        assert(at>=0 && at<=limit && limit-at<need);
        limit-=at;
        memmove(bytes,bytes+at,limit);
        at=0;
        int n=int(min<W>(remaining,sizeof(bytes)-limit));
        assert(n+limit>=need);
        stream.read(bytes+limit,n);assert(stream);
        remaining-=n;limit+=n;
    }
    template<class T> inline T get(){
        if(at+int(sizeof(T))>limit)refill(sizeof(T));
        T t;
        memcpy(&t,bytes+at,sizeof(T));
        at+=sizeof(T);
        return t;
    }
    bool ended(){return at==limit && remaining==0 && stream.peek()==EOF;}
};
void header(Reader& f,const char* magic,U m){
    W h=f.get<W>();assert(memcmp(&h,magic,8)==0);
    U count=f.get<U>(),nclass=f.get<U>();
    assert(m==count && groups==nclass);
}
struct Witness {
    // Each missing coordinate equals one. Store prefix sums of excess over one.
    struct Row { U start,mask; };
    vector<Row> index;
    vector<U> sums;
    void readFile(const char* file,U m) {
        Reader f(file);
        W len=f.length;
        assert(len>=16+4*W(m) && len<=16+4*W(m)*(1+width) && len%4==0);
        header(f,"GROUPV01",m);
        index.resize(m);
        sums.resize((len-16)/4-m);
        U offset=0;
        for(U i=0;i<m;++i){
            U bits=f.get<U>();
            assert(bits<(1u<<width));
            index[i]={offset,bits};
            W sum=0;
            for(;bits;bits&=bits-1) {
                U x=f.get<U>();
                assert(x>1 && offset<sums.size());
                sum+=x-1;
                assert(sum<(W(1)<<32));
                sums[offset++]=U(sum);
            }
        }
        assert(offset==sums.size() && f.ended());
        cout<<"Nonunit entries "<<offset<<" of "<<W(m)*width<<endl;
    }
    U prefix(Row row,U bit) const{
        U before=row.mask & ((1u<<bit)-1);
        return before?sums[row.start+__builtin_popcount(before)-1]:0;
    }
    W total(U state,U label) const {
        Row row=index[state];
        U cut=prefix(row,groups);
        return W(groups)+(label?(prefix(row,width)-cut):cut);
    }
    W at(U state,U label,U part)const{
        Row row=index[state];U bit=groups*label+part;
        if(!(row.mask>>bit&1))return 1;
        U before=__builtin_popcount(row.mask&((1u<<bit)-1));
        return W(1)+sums[row.start+before]-(before?sums[row.start+before-1]:0);
    }
};
static U part(U arm,U letter,U label){
    return 4*(arm==2?2:arm^label)+letter;
}
static U renamed(U a,U rule){
    return 4*(a/4)+rho[rule%24][a%4];
}

int main(int argc,char**argv){
    assert(argc==3);
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    prepare();
    Graph g;
    g.input();g.validate();g.traverse();
    for(auto& a:g.value)vector<int>().swap(a);
    Witness proof;
    proof.readFile(argv[2],g.m);
    Reader arcs(argv[1]);
    header(arcs,"SELECT01",g.m);
    U row=0,binding=0;
    Big cap=0;
    W ops=0,terms=0,changed=0;
    for(U i=0;i<g.n;++i){
#ifdef AUDIT_PROGRESS
        if(!(i%1000000))cerr<<"Base "<<i<<" processed "<<terms<<" changed "<<changed<<endl;
#endif
        Arm x=decode(g.key[i]>>32),y=decode(g.key[i]);
        for(U bits=g.seen[i];bits;bits&=bits-1){
            U h=__builtin_ctz(bits);
            Big charge[width]={};
            g.walk(i,h,[&](U j,U h2,U op,U sw,U ways,U p,U other){
                ++ops;
                U c=p%4,rule=(g.edge[i][3*c+op]>>24)&63;
                U orig=g.begin[j]+__builtin_popcount(g.seen[j]&((1u<<h2)-1));
                assert(orig<g.m);
                U cost=op==2?matchPrice[p][c+4*other]:singlePrice[p];
                Arm rawX=x,rawY=y;
                bool updated=false;
                // Cache only within a single actual source, letter and operation.
                U last=~U(0),dest=0;
                for(U future=0;future<2;++future){
                    if(op!=2 && !(ways>>(op^future)&1))continue;
                    ++terms;
                    U in=op==2?future:op^resetTo[p+256*other];
                    U q=groups*in+part(op,c,in);
                    W contribution=proof.total(orig,future^sw);
                    U replacements=arcs.get<uint16_t>();
                    assert(replacements<(1u<<groups));
                    if(replacements && !updated){
                        updated=true;
                        if(op!=0){bool gain=x.update(c,rawX);assert(!gain);}
                        if(op!=1){bool gain=y.update(c,rawY);assert(!gain);}
                        if(op!=1)rawX=rawX.push(c,op==2);
                        if(op!=0)rawY=rawY.push(c,op==2);
                    }
                    for(;replacements;replacements&=replacements-1) {
                        ++changed;
                        U a=__builtin_ctz(replacements);
                        W minus=proof.at(orig,future^sw,renamed(a,rule));
                        assert(contribution>=minus);
                        contribution-=minus;
                        U item=arcs.get<U>(),t=item&0xffffff,r=item>>24;
                        assert(t<g.n && r<48);
                        if(last!=item){
                            last=item;
                            Arm first=decode(g.key[t]>>32),second=decode(g.key[t]);
                            if(r>=24)swap(first,second);
                            project(rawX,first,sigma[r%24]);
                            project(rawY,second,sigma[r%24]);
                            const auto& f=rho[r%24];
                            U qx=f[op==1?h%4:x.character(1)];
                            U qy=f[op==0?h/4:y.character(1)];
                            U k=r<24?qx+4*qy:qy+4*qx;
                            assert(g.seen[t]>>k&1);
                            dest=g.begin[t]+__builtin_popcount(g.seen[t]&((1u<<k)-1));
                            assert(dest<g.m);
                        }
                        contribution+=proof.at(dest,future^(r/24),renamed(a,r));
                    }
                    charge[q]+=Big(cost)*contribution;
                }
            });
            for(U k=0;k<width;++k) {
                U value=proof.at(row,k/groups,k%groups);
                Big numerator=charge[k]*unit;
                if(numerator>=cap*value){
                    cap=numerator/value+1;assert(cap<(Big(1)<<64));
                    binding=row*width+k;
                }
            }
            ++row;
        }
    }
    assert(row==g.m && arcs.ended() && cap<(Big(1)<<64));
    cout<<"Operations "<<ops<<" labeled transitions "<<terms<<" changed classes "<<changed<<endl;
    cout<<"Strict cap in billionths "<<W(cap)<<" attained at coordinate "<<binding<<endl;
}
```

### `bound.py`

```python
"""Convert either of the two-coordinate strict row caps into a rational LCS bound."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter
import sys

def pattern(w):
    names={}
    return tuple(names.setdefault(x,len(names)) for x in w)

def logbounds(z):
    assert isinstance(z,Q) and z>=1
    w=(z-1)/(z+1)
    t=2*w
    s=Q(0)
    for j in range(38):
        s+=t/(2*j+1)
        t*=w*w
    return s,s+t/(77*(1-w*w))

def rate(cap,prices=None,tilt=3324036):
    if prices is None:
        prices=[19575084,18755588,17176774,16678442,16644921,17251897,16839434,
                16672712,17200365,16569017,16691211,16446132,15791460,15838722,15871243]
    counts=Counter(pattern(w) for w in product(range(4),repeat=4))
    h=Q(10**18,cap)
    t=Q(tilt,10**6)/h
    c=[h*Q(x,10**8) for x in prices]
    if not (0<min(c) and 4*max(c)<=1 and t>1 and len(c)==len(counts)):
        raise ArithmeticError('invalid comparison')
    lhs=sum(counts[w]*logbounds(1/(4*b))[1] for w,b in zip(sorted(counts),c))
    rhs=128*logbounds(t)[0]
    scale=10**14
    out=Q((scale*lhs)//rhs+1,scale)
    if out*rhs<=lhs:raise ArithmeticError('inexact endpoint')
    return out
if __name__=='__main__':
    if not __debug__:raise SystemExit('Enable assertions')
    caps=[int(s) for s in sys.argv[1:]]
    assert caps and min(caps)>=1
    out=rate(max(caps))
    print('Strict rational upper',out,'numerator at scale 10^14',out*10**14)
```

### `alternate_bound.py`

```python
"""Independent rational sandwich using log(x) = sum (1-1/x)^k/k.
This intentionally uses a different series and a different count of types.
"""
from fractions import Fraction as F
from itertools import product
from decimal import Decimal, getcontext
from math import factorial
import sys

def check(cap, known):
    prices = (19575084,18755588,17176774,16678442,16644921,17251897,16839434,
              16672712,17200365,16569017,16691211,16446132,15791460,15838722,15871243)
    patterns=[t for t in product(range(4),repeat=4)
              if t[0]==0 and all(t[j]<=1+max(t[:j]) for j in (1,2,3))]
    weights=[factorial(4)//factorial(3-max(t)) for t in patterns]
    assert sum(weights)==256 and len(patterns)==15
    def series(x):
        p=1-1/x
        assert 0<=p<1
        n=192
        # Horner summation, reducing to a rational at each step.
        v=F(0)
        for i in range(n,0,-1):
            v=(v+F(1,i))*p
        return v,v+p**(n+1)/((n+1)*(1-p))
    h=F(10**18,cap)
    tilt=F(3324036,10**6)/h
    assert tilt>1 and 4*h*max(prices)<10**8
    d,e=series(tilt)
    brackets=[series(F(10**8,4*p)/h) for p in prices]
    a,b=[sum(w*t[r] for w,t in zip(weights,brackets)) for r in (0,1)]
    lower,upper=a/(128*e),b/(128*d)
    assert F(known-1,10**14)<=lower<=upper<F(known,10**14)
    getcontext().prec=23
    print('Logarithm ratio, lower approximation',Decimal(lower.numerator)/Decimal(lower.denominator))
    print('Rational width below 1e-25',upper-lower<F(1,10**25))
    print('Verified strict upper',F(known,10**14))
if __name__=='__main__':
    if not __debug__:raise SystemExit('Assertions required')
    check(*map(int,sys.argv[1:]))
```
