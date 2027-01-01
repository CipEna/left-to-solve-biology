# A degree count for the short-perimeter bound on square lattice animals

For $n$ occupied unit squares forming an edge-connected set, let $P$ count **edges** between occupied and vacant squares. Count translations only. Write $F$ for the number of fair queries in the maximum-priority exploration used in [mrcoven94-17, PR 971](https://github.com/mrcoven94/left-to-solve-biology/blob/b4a393df30db1311d9cd69954f7c093208da4dcb/evidence/klarner-constant-lattice-animals/mrcoven94-17/README.md).

**The new estimate is $3F\le n+P+7$.** The earlier estimate charged a block of high-priority sites using its area and edge count. I also count its vertices with four neighbors inside the block. Each such vertex incurs a loss because none of its neighbors was processed before the block began.

For $1/2\le s$ with $s^2+s\le1$, let $A_\rho(n)$ count animals with $P\le\rho n$. Then
$$
 \limsup_{n\to\infty} A_\rho(n)^{1/n}
 \ \le\ (2/s^2)^{(1+\rho)/3}.
$$
The proof of this estimate is independent of transfer matrices. I give the exact scalar consequences for three previously proposed weighted estimates below. Those consequences depend on the respective large-perimeter inputs.

## Exploration and blocks

Translate the lexicographically first occupied site to the origin and label it occupied. Among the labelled but unprocessed occupied sites, take a site $u$ with the largest number $m$ of processed neighbors. Break ties lexicographically. Query each unlabelled neighbor once, in fixed direction order, then mark $u$ processed. We know all neighbors of a processed site.

At a query $u+d$, if there is a processed $u+f$ with $f$ perpendicular to $d$, predict the known label of $u+d+f$, choosing the first such $f$ by a fixed rule. Without such a neighbor this is a fair query. There are at most four at the origin. At $m=1$ only the direction opposite the processed neighbor can be fair. At $m\ge2$ there are none.

Let $B$ be a maximal consecutive block processed with $m\ge2$, and $b=|B|$. It has an immediate predecessor $w$ with $m=1$. Indeed, immediately after processing the origin every queued site has only one processed neighbor. Just **before** processing $w$, every site of $B$ has either zero or one processed neighbor. A site with two would already have been labelled and had higher priority than $w$.

Write $e$ for the number of internal edges of $B$. Define
* $k$ as the number of neighbors of $w$ in $B$ with one processed neighbor just before $w$,
* $t$ as the number of sites of $B$ not adjacent to $w$ with zero processed neighbors then, and
* $i$ as the number of sites with four neighbors in $B$.

We have $t\ge i$. Each internal edge is charged at its later endpoint. A neighbor of $w$ that had no prior processed neighbor gets its first one from $w$. Thus
$$
 Z_B=\sum_{u\in B}(m(u)-1)=e+k-t. \tag{1}
$$

Let $d_B(x)$ be the degree of $x$ within $B$ and put
$$
 c=\sum_{x\in B}\max(0,3-d_B(x)).
$$
For $b\ge2$ one has $c\ge4$, even if $B$ is disconnected. For each of the four sign choices, select a vertex maximizing $\pm x_1\pm x_2$. It lacks the two neighbors in the directions of increase. A degree-two vertex can be selected at most once since at most one pair of directions can be missing. A degree-one vertex can be selected at most twice, one possibility for each missing perpendicular pair. A degree-zero vertex can be selected at most three times, since maximizing all four functions would force every point of $B$ to coincide with it. Higher degrees cannot be selected. Summing gives the claim.

Counting degrees and using (1),
$$
 2e=3b+i-c,\qquad 2Z_B=3b+i-c+2k-2t\le 3b-4+2k-i.
$$
If $k\le2$ this is at most $3b$. If $k=3$, the predecessor had one processed neighbor and three others already labelled. It made no query, so one can count $b+1$ lost fair opportunities. Then $2Z_B\le3(b+1)$. No larger $k$ is possible. For $b=1$ its sole site had at most one earlier processed neighbor before $w$, so $Z_B\le1$ directly.

Distinct blocks have distinct predecessors, all outside the blocks. Each internal edge of the animal is counted exactly once among the processed-neighbor counts. There are $2n-P/2$ internal edges, and every noninitial site has $m\ge1$. Therefore
$$
 \sum_B Z_B=n+1-P/2,\qquad
 F\le n+3-\frac23(n+1-P/2)=\frac{n+P+7}{3}.
$$

## From bits to growth

As in the small-perimeter exploration of [PR 416](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/416) and PR 971, give each fair answer probability $1/2$. For a prediction, assign probability $s$ to a correct copy and $1-s$ to an error. The stopping rule is deterministic from the answers. Connectivity ensures the animal is recovered, so complete transcripts are prefix-free.

Write $V$ for the number of distinct vacant neighbors and $M$ for prediction errors. A vacancy adjacent to $j$ occupied sites receives at most $j-1$ error charges. If first queried in error, both the current site and the occupied diagonal site used as predictor were already known. When a known vacancy makes a wrong prediction, the query reveals a new occupied neighbor, distinct from all previously known ones. Thus $M\le P-V$. The number of queries is $N=n+V-1$.

Since $1-s\ge s^2$, each transcript has probability at least
$$
 2^{-F}s^{N-F-M}(1-s)^M\ \ge\
 (2s)^{-F}s^{N+M}\ \ge\
 s^{-1}(2s)^{-7/3}\,(s^2/2)^{(n+P)/3}.
$$
Sum over $P\le\rho n$ and take upper exponential rates. This proves the stated short-perimeter bound.

## Coupling to previous strip estimates

For a large-perimeter input assume
$$
 0<K<1,\quad J>0,\qquad
 \sum_A J^{|A|/15}K^{-P(A)/60}<\infty . \tag{2}
$$
The sum is over fixed animals. For $P>\rho n$ this bounds the growth rate above by $J^{-1/15}K^{\rho/60}$. This is the weighted conclusion used in the 16-row strip arguments. No change to a seam price or to the recursion within that proof is needed. The perimeter split is chosen **after** the two separate estimates.

In each row below use the arrays $h,v,z$ of the corresponding reference, $B=\prod h_i\prod v_i$, $J=\beta B\prod z_i$ and $K=QB$. The products in the script include every reflected entry with its actual multiplicity.

| Input for (2) | $\beta$ | $Q$ | $\rho$ | Strict upper consequence |
|---|---:|---:|---:|---:|
| [mrcoven94-1, merged source](https://github.com/lefttosolve-bio/left-to-solve-biology/blob/2803a88b05544691d6e5d373c021e94cb54abca1/evidence/klarner-constant-lattice-animals/mrcoven94-1/README.md) | 0.29089 | 1.14636 | 1.582583823701 | 4.158759428248 |
| [mrcoven94-17](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/971) | 0.291154 | 1.11012 | 1.580697321324 | 4.154432082274 |
| [Jasmin25-1](https://github.com/Jasmin25/left-to-solve-biology/blob/cff0ba23402313998d089f19173de272045be042/evidence/klarner-constant-lattice-animals/Jasmin25-1/README.md) | 0.291154 | 1.109828 | 1.580684775006 | 4.154403318030 |

These are alternative applications. Each row assumes the corresponding weighted strip estimate, which is stronger than simply knowing the numerical upper endpoint in the reference. In particular, the final two rows rely on work under review. The short-perimeter inequality and the following arithmetic can be checked separately from those inputs.

For all three rows let $s=0.6180339887498948$. For the listed $U$ the two tests are
$$
 3\log U-(1+\rho)\log 2+2(1+\rho)\log s>0,
 \qquad 60\log U+4\log J-\rho\log K>0 .
$$
They imply that both upper exponential rates are strictly below $U$. The upper rate of the sum is bounded by their maximum.

I used exact rationals throughout the final tests. For $1\le x\le2$, set $y=(x-1)/(x+1)$. In $2\sum_{j\ge0}y^{2j+1}/(2j+1)$ the remainder after the first 25 terms is at most $2y^{51}/(51(1-y^2))$. Scaling by powers of two handles other positive arguments. For a negative coefficient I bound the logarithm of the reciprocal from below. The smallest of the six lower margins exceeds $7.6\cdot10^{-13}$.

## What the checks cover

The interval calculation uses only Python's standard library. Run it with assertions enabled. The three strict upper comparisons do not require taking any large rational powers with a trillion-digit exponent.

The Lean 4.36.0 block imports only Std. It proves the bound on the degree sum for any list containing at least two distinct sites, using all four diagonal supports. For a block, the premise called fresh counts the $t$ sites of (1). The code then derives the loss and fair-query bounds **from the explicitly stated counting identities**. The interpretation of those identities in the priority exploration, the coding argument and the earlier strip estimates are outside that formalization.

The C++17 control enumerates the fixed shapes of each size through twelve by growing an untried boundary and forbidding earlier siblings. Each animal is translated by its first site. For any connected target, include the next candidate if and only if it belongs to the target. This is the unique branch leading to it. I used both increasing and decreasing lexicographic tie orders, kept the query order fixed, and checked the local block identities, vacancy charges, global perimeter identity and final inequality. The test covers 1,382,554 traversals, 16,081,520 processed sites and 777,455 priority blocks. The longest tested block has only five sites, which is why the proof uses arbitrary diagonal maximizers instead of extrapolating this enumeration.

Save the three code blocks as `balance.py`, `BlockDegree.lean` and `turns.cpp` in a fresh directory. The expected results are three pairs of positive margins, three axiom reports restricted to the standard axioms, a successful kernel replay and the traversal totals just given.

```sh
set -eu
python3 -I -B balance.py
LEAN_PATH=. lean -j1 -DwarningAsError=true -o BlockDegree.olean BlockDegree.lean
LEAN_PATH=. leanchecker -v BlockDegree
g++ -O3 -std=c++17 -Wall -Wextra turns.cpp -o turns
./turns
```

Credit for the exploration, the copy rule and the strip framework goes to the contributors to [PR 400](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/400), [PR 416](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/416) and [PR 971](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/971). The latest input row is from Jasmin25 in PR 1572. This note supplies the degree and priority-block improvement, the new perimeter splits and the independent checks. Prepared by CipEna with OpenAI Codex, model gpt-6.3-astra.

### Scalar comparisons

```python
"""Verify a better perimeter split with exact rational logarithm intervals.
This program assumes the stated large-perimeter inequality for J and K.
It makes no numerical floating-point comparisons.
"""
from fractions import Fraction as F
from math import prod
if not __debug__:raise RuntimeError('Enable assertions')
def log_series(x):
    y=(x-1)/(x+1)
    assert 0<=y<=F(1,3)
    # 2 atanh(y) with an upper bound on the tail after 25 terms.
    term=2*y;lo=F(0)
    for j in range(25):
        lo+=term/(2*j+1)
        term*=y*y
    return lo,lo+term/(51*(1-y*y))
def log_lower(x):
    x=F(x);assert x>0
    delta=0
    while x<1:delta-=1;x*=2
    while x>2:delta+=1;x/=2
    return log_series(x)[0]+delta*log_series(F(2))[int(delta<0)]
def check(terms):
    bound=sum(abs(a)*log_lower(x if a>=0 else 1/x) for a,x in terms)
    assert bound>0
    return (10**18*bound)//1
def vec(raw):
    return [F(x,10**7) for x in raw]
h=vec([8930000,9690000,10040000,10220000,10310000,10360000,10380000])
v=vec([9490000,10050000,10360000,10520000,10610000,10650000,10670000])
z=vec([2672568,2427533,2374036,2345332,2329495,2320700,2319210])
B=prod(h)**2*F(782,1000)**2*prod(v[:-1])**2*v[-1]
J=F(291154,10**6)*B*prod(z)**2
s=F(6180339887498948,10**16)
assert F(1,2)<=s and s*s+s<=1
def test(Q,rho,U,J=J):
    K=B*Q
    assert 0<K<1
    one=check([(3,U),(-(1+rho),F(2)),(2*(1+rho),s)])
    two=check([(60,U),(4,J),(-rho,K)])
    print('Q',Q,'rho',rho,'U',U,'log margins at least',one,two,'per 1e18')
if __name__=='__main__':
    first=J*F(290890,291154)*F(2316875,2319210)**2
    test(F(114636,10**5),F(1582583823701,10**12),F(4158759428248,10**12),first)
    test(F(111012,10**5),F(1580697321324,10**12),F(4154432082274,10**12))
    test(F(1109828,10**6),F(1580684775006,10**12),F(415440331803,10**11))
```

### Finite degree and budget lemmas

```lean
import Std

/- The finite degree bound in the short-perimeter argument.
   No connectedness assumption is used for this inequality. -/
namespace CipEna
open Classical
noncomputable section
abbrev Site := Int × Int

def bit (p : Prop) : Nat := if p then 1 else 0
def tally (B : List Site) (f : Site → Nat) := (B.map f).sum
def top (B : List Site) (f : Site → Int) (v : Site) := ∀ u ∈ B, f u ≤ f v
def ne (v : Site) := v.1 + v.2
def nw (v : Site) := -v.1 + v.2
def se (v : Site) := v.1 - v.2
def sw (v : Site) := -v.1 - v.2
def east (v : Site) : Site := (v.1+1,v.2)
def west (v : Site) : Site := (v.1-1,v.2)
def north (v : Site) : Site := (v.1,v.2+1)
def south (v : Site) : Site := (v.1,v.2-1)

def degree (B : List Site) (v : Site) :=
  bit (east v ∈ B) + bit (west v ∈ B) + bit (north v ∈ B) + bit (south v ∈ B)
def corners (B : List Site) (v : Site) :=
  bit (top B ne v) + bit (top B nw v) + bit (top B se v) + bit (top B sw v)
def full (B : List Site) (v : Site) := bit (degree B v = 4)

theorem finite_max (B : List Site) (f : Site → Int) (some : B ≠ []) :
    ∃ v ∈ B, top B f v := by
  induction B with
  | nil => exact (some rfl).elim
  | cons a B ih =>
    by_cases h : B = []
    · subst B
      exact ⟨a,by simp,by simp [top]⟩
    obtain ⟨b,k,u⟩ := ih h
    by_cases cmp : f a ≤ f b
    · refine ⟨b, .tail _ k, ?_⟩
      intro x hx
      rcases List.mem_cons.mp hx with rfl|r
      · exact cmp
      exact u x r
    refine ⟨a, .head _, ?_⟩
    intro x hx
    rcases List.mem_cons.mp hx with rfl|r
    · exact Int.le_refl _
    have := u x r
    omega

theorem positive {B : List Site} {v : Site} {f : Site → Nat}
    (m : v ∈ B) (h : 1 ≤ f v) : 1 ≤ tally B f := by
  induction B with
  | nil => exact (List.not_mem_nil m).elim
  | cons a B ih =>
    have eq : tally (a::B) f = f a + tally B f := by simp [tally]
    rw [eq]
    rcases List.mem_cons.mp m with rfl|r
    · omega
    have := ih r
    omega

theorem one_extreme (B : List Site) (f : Site → Int) (some : B ≠ []) :
    1 ≤ tally B (fun v => bit (top B f v)) := by
  obtain ⟨v,m,h⟩ := finite_max B f some
  exact positive m (by simp [bit,h])

theorem four_extremes (B : List Site) (some : B ≠ []) : 4 ≤ tally B (corners B) := by
  have distribute (L : List Site) :
      tally L (corners B) =
      tally L (fun v => bit (top B ne v)) + tally L (fun v => bit (top B nw v)) +
      tally L (fun v => bit (top B se v)) + tally L (fun v => bit (top B sw v)) := by
    induction L with
    | nil => rfl
    | cons a L ih =>
      simp only [tally,List.map_cons,List.sum_cons,corners] at ih ⊢
      omega
  rw [distribute]
  have a := one_extreme B ne some
  have b := one_extreme B nw some
  have c := one_extreme B se some
  have d := one_extreme B sw some
  omega

theorem local_bound {B : List Site} {a b : Site}
    (ha : a ∈ B) (hb : b ∈ B) (ab : a ≠ b) (v : Site) :
    degree B v + corners B v ≤ 3 + full B v := by
  have p (h : top B ne v) : east v ∉ B ∧ north v ∉ B := by
    constructor <;> intro H <;> have u := h _ H <;> simp [ne,east,north] at u <;> omega
  have q (h : top B nw v) : west v ∉ B ∧ north v ∉ B := by
    constructor <;> intro H <;> have u := h _ H <;> simp [nw,west,north] at u <;> omega
  have r (h : top B se v) : east v ∉ B ∧ south v ∉ B := by
    constructor <;> intro H <;> have u := h _ H <;> simp [se,east,south] at u <;> omega
  have s (h : top B sw v) : west v ∉ B ∧ south v ∉ B := by
    constructor <;> intro H <;> have u := h _ H <;> simp [sw,west,south] at u <;> omega
  have impossible (x : top B ne v) (y : top B nw v) (z : top B se v)
      (w : top B sw v) : False := by
    have x₁ := x a ha
    have y₁ := y a ha
    have z₁ := z a ha
    have w₁ := w a ha
    have x₂ := x b hb
    have y₂ := y b hb
    have z₂ := z b hb
    have w₂ := w b hb
    simp only [ne,nw,se,sw] at x₁ y₁ z₁ w₁ x₂ y₂ z₂ w₂
    apply ab
    exact Prod.ext (by omega) (by omega)
  unfold full degree corners bit
  grind

theorem total_local {B : List Site} {a b : Site}
    (ha : a ∈ B) (hb : b ∈ B) (ab : a ≠ b) (T : List Site) :
    tally T (degree B) + tally T (corners B) ≤ 3*T.length + tally T (full B) := by
  induction T with
  | nil => exact Nat.le_refl _
  | cons v T h =>
    have u := local_bound ha hb ab v
    simp only [tally,List.map_cons,List.sum_cons,List.length_cons] at h ⊢
    omega

theorem degree_bound {B : List Site} {a b : Site}
    (ha : a ∈ B) (hb : b ∈ B) (ab : a ≠ b) :
    tally B (degree B) + 4 ≤ 3*B.length + tally B (full B) := by
  have some : B ≠ [] := by intro h; subst B; exact (List.not_mem_nil ha).elim
  have x := total_local ha hb ab B
  have y := four_extremes B some
  omega

/-- Abstract data of one block. The exploration identities are stated as
    premises. No probabilistic or transfer-matrix claim is hidden here. -/
structure Run where
  cells : List Site
  fresh : Nat
  k : Nat
  excess : Nat

def Run.ok (b : Run) : Prop :=
  b.cells.Nodup ∧ b.cells ≠ [] ∧ b.k ≤ 3 ∧
  (b.cells.length = 1 → b.excess ≤ 1) ∧
  tally b.cells (full b.cells) ≤ b.fresh ∧
  2*b.excess + 2*b.fresh = tally b.cells (degree b.cells) + 2*b.k

def Run.lost (b : Run) := b.cells.length + bit (b.k=3)

theorem run_bound (b : Run) (p : b.ok) : 2*b.excess ≤ 3*b.lost := by
  obtain ⟨nd,nz,k,one,interior,edge⟩ := p
  by_cases h : b.cells.length = 1
  · have := one h
    unfold Run.lost
    omega
  have pair : ∃ x ∈ b.cells, ∃ y ∈ b.cells, x ≠ y := by
    cases eq : b.cells with
    | nil => exact (nz eq).elim
    | cons a l =>
      cases l with
      | nil => exact (h (by simp [eq])).elim
      | cons c t =>
        rw [eq] at nd
        exact ⟨a,.head _,c,.tail _ (.head _),
          fun u => (List.nodup_cons.mp nd).1 (List.mem_cons.mpr (.inl u))⟩
  obtain ⟨x,hx,y,hy,ne⟩ := pair
  have bound := degree_bound hx hy ne
  unfold Run.lost bit
  split <;> omega

theorem sum_bound (bs : List Run) (p : ∀ b ∈ bs, b.ok) :
    2*(bs.map Run.excess).sum ≤ 3*(bs.map Run.lost).sum := by
  induction bs with
  | nil => exact Nat.le_refl _
  | cons a bs ih =>
    have h := ih (fun b v => p b (.tail _ v))
    have u := run_bound a (p a (.head _))
    simp only [List.map_cons,List.sum_cons]
    omega

theorem fair_bound (bs : List Run) (p : ∀ b ∈ bs, b.ok) (n P F : Nat)
    (budget : F + (bs.map Run.lost).sum ≤ n + 3)
    (perimeter : 2*(bs.map Run.excess).sum + P = 2*(n+1)) :
    3*F ≤ n+P+7 := by
  have := sum_bound bs p
  omega

end
end CipEna

#print axioms CipEna.degree_bound
#print axioms CipEna.run_bound
#print axioms CipEna.fair_bound
```

### Exploration control

```cpp
// Controls for the priority exploration inequality on fixed polyominoes.
// The canonical translation has lexicographically first cell at the origin.
// Enumerate via an untried frontier, and check both orientations of ties.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
#ifdef NDEBUG
#error Enable assertions
#endif
using namespace std;
constexpr int top=12, side=2*top+7, N=side*side, O=N/2;
constexpr int del[4]={1,side,-1,-side};
bool occupied[N],blocked[N];
struct Mark {int known=0,done=0;};
long long shapes[top+1]{},claimed=0,steps=0,errors=0,trials=0,tight=0;
int largest=0;
void simulate(int n,int orientation){
    Mark mark[N]{};
    int order[top]{},m[top]{},query[top]{};
    int q[4*top],width=1; q[0]=O;
    int fair=0,P=0,V=0,M=0;
    mark[O].known=1;
    for(int j=0;j<n;j++){
        int b=-1,p=-1;
        for(int l=0;l<width;l++){
            int x=q[l],score=0;
            for(int e:del)score+=mark[x+e].done;
            if(score>b||(score==b&&orientation*x<orientation*q[p])){p=l;b=score;}
        }
        assert(b>=int(j>0));
        int x=order[j]=q[p];q[p]=q[--width];
        m[j]=b;
        for(int h=0;h<4;h++){
            int u=x+del[h];
            P+=!occupied[u];
            if(mark[u].known)continue;
            mark[u].known=1;
            if(occupied[u])q[width++]=u;else V++;
            int flank=0;
            for(int e:{del[(h+1)%4],del[(h+3)%4]})
                if(mark[x+e].done){flank=e;break;}
            if(!flank){query[j]++;fair++;}
            else{
                int corner=u+flank;
                assert(mark[corner].known);
                M+=occupied[corner]!=occupied[u];
            }
        }
        mark[x].done=1;
        assert(query[j]<=(b==0?4:b==1?1:0));
    }
    assert(!width&&M<=P-V);
    int Z=0,loss=0;
    for(int l=1;l<n;){
        if(m[l]<2){l++;continue;}
        assert(l>=2&&m[l-1]==1);
        int r=l;
        while(r<n&&m[r]>=2)r++;
        int w=order[l-1],k=0,t=0,edges=0,extra=0,shortage=0,full=0;
        for(int j=l;j<r;j++){
            int x=order[j],prior=0,adj=0,internal=0;
            for(int e:del){
                int y=x+e;
                prior+=find(order,order+l-1,y)!=order+l-1;
                adj+=y==w;
                internal+=find(order+l,order+r,y)!=order+r;
            }
            assert(prior<=1&&adj<=1);
            k+=prior&&adj;
            t+=!adj&&!prior;
            full+=internal==4;
            shortage+=max(0,3-internal);
            edges+=internal;
            extra+=m[j]-1;
        }
        int b=r-l;
        assert(b==1||shortage>=4);
        assert(2*extra==edges+2*k-2*t&&t>=full);
        assert(k<=3&&(k<3||!query[l-1]));
        assert(2*extra<=3*(b+(k==3)));
        if(2*extra==3*(b+(k==3)))tight++;
        loss+=b+(k==3);Z+=extra;
        largest=max(largest,b);l=r;claimed++;
    }
    assert(2*Z==2*(n+1)-P&&fair<=n+3-loss);
    assert(3*fair<=n+P+7);
    errors+=M;trials++;steps+=n;
}
void grow(int n,vector<int> open){
    vector<int> taken;
    while(!open.empty()){
        int x=open.back();open.pop_back();
        assert(!occupied[x]&&!blocked[x]&&x>=O);
        occupied[x]=true;
        int k=n+1;
        shapes[k]++;
        for(int tie:{1,-1})simulate(k,tie);
        if(k<top){
            vector<int> choices=open;
            for(int e:del){
                int y=x+e;
                if(y>=O&&!occupied[y]&&!blocked[y]&&find(choices.begin(),choices.end(),y)==choices.end())
                    choices.push_back(y);
            }
            grow(k,choices);
        }
        occupied[x]=false;
        blocked[x]=true;taken.push_back(x);
    }
    for(int u:taken)blocked[u]=false;
}
int main(){
    grow(0,{O});
    const int expected[]={0,1,2,6,19,63,216,760,2725,9910,36446,135268,505861};
    for(int n=1;n<=top;n++){
        assert(shapes[n]==expected[n]);cout<<n<<" "<<shapes[n]<<'\n';
    }
    cout<<"Traversals "<<trials<<" steps "<<steps<<" blocks "<<claimed<<" largest "<<largest
        <<" errors "<<errors<<" equality "<<tight<<endl;
}
```
