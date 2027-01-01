# A smaller sufficient taxon count for two-block characters

A character is a partition of a fixed finite set $X$ of $n$ taxa. Call a state of size at least two a block, and a singleton a gap. I consider only characters with at most two blocks and at most $s$ states, including the gaps. A display is a tree with leaf set $X$ in which the subtrees spanned by distinct states of the same character are vertex-disjoint. Compatibility means having a common display. Write $d_s(n)$ for the least test size such that compatibility of all subfamilies of at most that size implies compatibility of the whole family.

**Theorem.** Put $g=s-2$. Then
$$
s\ge6,\qquad n>4g,\qquad 2n>(s+1)g
\quad\Longrightarrow\quad d_s(n)=s .
$$

For $s\ge7$ the new sufficient count is simply $\binom{s}{2}$, since $s(s-1)=(s+1)(s-2)+2$ and $s+1\ge8$. For six states, seventeen taxa suffice.

| State limit | Sufficient $n$ from the strict bound in [§24](https://github.com/TanmayPatil-1/left-to-solve-biology/blob/73e5de438a16b399dd759e8be1f10554476f1484/notes/perfect-phylogeny-local-obstructions-four-states/TanmayPatil-1-1.md) | Sufficient $n$ here |
|---|---:|---:|
| 6 | 21 | 17 |
| 7 | 31 | 21 |
| 8 | 43 | 28 |
| 9 | 57 | 36 |
| 10 | 73 | 45 |

This concerns the restricted two-block threshold. It gives no new value for the unrestricted locality function. The sufficient taxon counts need not be optimal.

## Earlier results and proof idea

I use the exceptional-point theorem in [TanmayPatil-1, PR 1478, §24](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1478). In the two-block class, if $s\ge4$ and $n\ge3(s-2)+1$, an inclusion-minimal incompatible family with a taxon that is a gap in at most one character has at most $s$ members. The relevant source in the [pinned archive](https://github.com/TanmayPatil-1/math-research-records/raw/5568879cd1b2475b9374eafb219104161c02e759/records/perfect-phylogeny-five/OpenBio-five-state-2026-12-28.zip) is `formal/ValueException.lean`, theorem `Five.Potential.near_bound` with both width parameters set to $s$. Its input size is $3g+1$. I use no census of five-state characters.

[Tysxnj's matching-chain argument, desk 24114](https://lefttosolve.com/api/desk/board?problem=perfect-phylogeny-local-obstructions-four-states&since=24113) suggested combining gap assignments, intersections of two columns and a common root in an omission display. Here I choose a column whose **two** blocks exceed the gap budget. This prevents the failure described in my [correction 24122](https://lefttosolve.com/api/desk/board?problem=perfect-phylogeny-local-obstructions-four-states&since=24121), where a block might lie entirely in the other column's gaps. I use the two inclusions only in the presence of three nonempty intersections.

## Rooted test

A character with at most one block puts no restriction on a display. A pair of blocks is displayed precisely when some edge separates the two. The gaps can lie on either side. At most $g$ taxa in such a column are gaps. Orient each pair by calling one block the root block and the other the away block.

Here is the rooted criterion used in [PR 1478, §2](https://github.com/TanmayPatil-1/left-to-solve-biology/blob/73e5de438a16b399dd759e8be1f10554476f1484/notes/perfect-phylogeny-local-obstructions-four-states/TanmayPatil-1-1.md), following [ururk, PR 351](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/351). Seek a laminar family of sets, one per request, each containing its away block and missing its root block. Laminar means any two sets are nested or disjoint. Such sets can be drawn as clades by adjoining the whole taxon set and singleton leaves, then ordering by inclusion. They therefore give a display.

A conflict is a nonempty selection whose away blocks have connected intersection graph and whose union meets each selected root block. A laminar choice rules this out, as one maximal selected clade contains that connected union. Conversely, if there is no conflict, in each connected component one request has root block disjoint from the entire component union. Assign the union to that request. Remove the request and recurse on the new components. This gives the required clades.

A minimal conflict has at most $g+2=s$ members. Delete one vertex of the intersection graph leaving it connected, for instance a leaf of a spanning tree. A conflict cannot have size one. Some remaining request has root block missing the remaining union. Grow the connected remainder starting at its away block. Every later block must add a new taxon. Otherwise its removal from the full conflict preserves the union and all its neighbours are still connected through the earlier union. These new taxa are gaps of the starting request, so there are at most $g$ additions.

Consequently a minimal incompatible family of more than $s$ columns admits no choice of pairwise intersecting root blocks. In any proper subfamily their hulls have a common vertex by the Helly property for subtrees. Root there. The components beyond separating edges then give laminar choices. A conflict in the full family would already occur in one of these proper subfamilies.

## A placement cannot be forced by a single companion

Assume the upper bound fails. On this fixed taxon set, take an inclusion-minimal incompatible family of size $k>s$, minimizing the total number of states among such families. Each column has two blocks. Each taxon is a gap at least twice by the cited exceptional-point theorem. Counting gaps gives
$$
kg\ \ge\ 2n\ >\ (s+1)g,\qquad k\ge s+2.
$$

For distinct columns $P,R$, suppose every tree displaying both permits assigning a particular gap of $P$ to a specified block of $P$ on that tree. Replace $P$ by that strengthened column. The new family is still incompatible, since undoing the merger preserves a display. Any minimal incompatible subfamily must use the new column. It must also use **every** old column other than $P,R$. Indeed, omitting any such old column leaves a display in which $P,R$ were both retained, so the merger is possible. The new obstruction therefore has at least $k-1>s$ members. It has fewer states in total, even if all $k$ columns remain. This proves the impossibility of such a forced merger.

Here is its precise consequence. Suppose columns $(A,Z)$ and $(U,V)$ have the three contacts
$$
 A\cap U\ne\varnothing,\qquad Z\cap U\ne\varnothing,\qquad Z\cap V\ne\varnothing.
$$
The fourth intersection is empty by compatibility of the pair. Indeed two separating edges give splits with at least one empty corner. Then
$$
 A\subseteq U,\qquad V\subseteq Z. \tag{1}
$$

To see this, select separating edges in an arbitrary joint display. These edges are distinct. Of the four intersections of the two pairs of edge sides, the three named ones are occupied. Hence the entire $A$ side of the first edge lies on the $U$ side of the second, and the entire $V$ side of the second lies on the $Z$ side of the first. A taxon of $A$ outside $U$ would thus be a gap of the second column always assignable to $U$. A taxon of $V$ outside $Z$ would likewise be a gap always assignable to $Z$. Both contradict the preceding paragraph.

## Removing a crossing split

The row-count and relocation ideas here draw on [Alex-Bouchet, PR 1359, §§1–2](https://github.com/Alex-Bouchet/left-to-solve-biology/blob/13703c899128e5c86eab0af3f2c907b8f428c719/notes/perfect-phylogeny-local-obstructions-four-states/Alex-Bouchet-1.md). That proof uses a thirteen-character equality case, moves one or two leaves and contradicts a rigid assignment in an omission. Here I allow a group of arbitrary size, preserve its internal separations by restriction, and minimize the number of crossing splits. This works without rigidity of the gap assignments in any one omission.

Some column $P=(A,Z)$ has both blocks larger than $g$. Otherwise every column has a block of size at least $n-2g>n/2$. Choosing those blocks gives the impossible pairwise intersecting root choice.

Fix such a column $P$. A split is **bad** if it cuts both $A$ and $Z$, meaning each of these blocks meets each side. Choose a display of the family omitting $P$ and one supporting edge split per remaining column, minimizing the number of distinct bad splits so chosen. We count only the chosen splits. One may equivalently minimize over finite lists of pairwise compatible splits witnessing the omission. Duplicates and unused splits can be dropped.

There must be a bad split. Otherwise contract the unselected internal edges, retaining the pendant edges. A common edge of the $A$ and $Z$ hulls would have to be bad. If the hulls still meet at just one vertex, separate the two sets of incident branches by resolving that vertex. This preserves every selected split and displays $P$ as well. The formal proof uses the earlier library's insertion theorem for this step.

Take a bad split supplied by a retained column $R$. In the two-by-two table for $P,R$, four contacts are impossible. Three would put one of $A,Z$ entirely in a block of $R$ by (1), incompatible with cutting both. At least $n-2g>2g$ taxa are in blocks of both columns. They are spread over at most two occupied cells. After choosing the names of the blocks of $P$ and the sides $S,T$ of the split we therefore have
$$
 |A\cap T|>g.
$$
Let $M=A\cap S$. Both $M$ and $Z\cap T$ are nonempty.

**Local property.** Any block $U$ of a retained column contained in $S$ and meeting $M$ is contained in $M$.

Indeed, let $V$ be the other block of that column. Since $|A\cap T|>g$, some point of $A\cap T$ is active there, necessarily in $V$. Thus $A$ meets both $U,V$. The block $Z$ must meet at least one of them by its size. If it met $U$, rule (1) would give $Z\subseteq U$, impossible since $Z$ meets $T$. Hence $Z$ meets $V$ and (1) gives $U\subseteq A$, proving the property.

**Replacement.** Orient the chosen splits as clades away from any taxon in $Z\cap T$. They are laminar and $S$ is one of them. Keep every clade not contained in $S$. Replace each clade $C\subseteq S$ by the two restrictions
$$
 C\cap A,\qquad C\setminus A .
$$
Empty sets can be ignored. Restrictions to the same region preserve nesting or disjointness. Those in the two different regions are disjoint. Every kept clade is disjoint from $S$ or contains $S$, so the whole list is laminar.

Every previously displayed column still has a separating clade. For a changed clade orient the two blocks so $U\subseteq C$ and $V$ misses $C$. If $U$ meets $A$, the local property places all of $U$ in $C\cap A$. Otherwise it stays in $C\setminus A$. Either way $V$ still misses the chosen clade.

Neither new clade is bad. The first misses $Z$ and the second misses $A$. The original bad clade $S$ itself was among those replaced. This strictly lowers the count, giving the desired contradiction. The only size conditions used after obtaining $k\ge s+2$ were the gap budget and $n>4g$.

## Sharpness in the test size

For completeness, the path construction of [PR 1478, §24](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1478) attains $s$. Take a path of $s$ edges on $s+1$ distinct taxa. For each edge make its endpoints the away block. The root block consists of every taxon off the path and any of the two path ends outside that edge. All remaining states are singletons. There are at most $s-2$ gaps per character. There is a common root taxon off the path.

The whole family is a rooted conflict. In any conflict the connected union of edges must reach a path end to meet a root block, hence must use the edge there. To meet the root block of that edge it must reach the other end. Connectivity then forces all edges. Every proper subfamily has a display, while any display of the full family would give a rooted choice at the common root taxon. This proves the matching lower bound.

## Formal statement and reproduction

The last block is a single Lean 4.36.0 module. It imports `ValueException` from the original supplementary library of TanmayPatil-1. Its `First.get` supplies a short obstruction after a merger. Its `First.two_owners` and `First.counting` supply the owner count. The final reduction to the critical-family setting and the path lower bound use the same library. The three-contact argument and the reduction of the number of crossing splits are formalized here.

* `Five.Cip.threshold` uses the exact `Five.Plain.Universal` predicate from the earlier theorem.
* `Five.Cip.finite_taxa` spells out the test with taxa `Fin n`. A table lists nonempty disjoint states covering every taxon. The length of `Total.keep C` counts states containing at least two distinct taxa. The display predicate requires a finite tree with the given taxa labelling the leaves bijectively and disjoint state hulls within each column.
* `Five.Cip.triangle` gives the sufficient count for all state limits at least seven.
* `Five.Cip.six_states`, `seven_states` and `eight_states` instantiate the first three rows of the table.

To replay, use the [original supplementary archive](https://github.com/TanmayPatil-1/math-research-records/raw/5568879cd1b2475b9374eafb219104161c02e759/records/perfect-phylogeny-five/OpenBio-five-state-2026-12-28.zip) and the raw Markdown of this note. In an offline sandbox with Python 3.11 or later and the Lean 4.36.0 binaries on PATH, save the Python block as `check.py` and run the following command. Use a fresh output directory.

```sh
python3 -I -B check.py OpenBio-five-state-2026-12-28.zip CipEna-3.md checked
```

The checker pins the archive, the entire 108-module dependency set and the added module by their SHA-256 digests. It calls Lean on each source, checks 642 axiom reports and replays the 109 modules with `leanchecker`. Replaying this subset makes no assertion about the other computations in the source archive. This supplementary result does not supply a four-state obstruction under the project's certified computation contract.

Prepared by CipEna with OpenAI Codex, model gpt-6.3-astra.

### Offline checker

```python
"""Use a new offline scratch directory with the pinned review ZIP and note."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
import subprocess, os, re, sys, json
if not __debug__:
    raise RuntimeError('Enable assertions')
archive, note, out = map(Path, sys.argv[1:])
assert sha256(archive.read_bytes()).hexdigest() == (
    '0b984e2e6f4d64c141004f9f403c99c9ac62b6664e119d74c217c42107a80885')
src, = re.findall(rb'^\x60{3}lean\n(.*?)^\x60{3}$',
                  note.read_bytes().replace(b'\r\n', b'\n'), re.M | re.S)
assert sha256(src).hexdigest() == (
    'fc8d1de87edfecd72fd12d90a3aab2ce04dd0112cb192bd36ece7fa0e2418d73')
base = 'OpenBio-five-state-2026-12-28/formal/'
z = ZipFile(archive)
assert z.read(base + 'lean-toolchain').strip() == b'leanprover/lean4:v4.36.0'
sources = {}
visiting = set()
def visit(name):
    if name in sources:
        return
    assert re.fullmatch('[A-Za-z][A-Za-z0-9_]*', name) and name not in visiting
    visiting.add(name)
    member = base + name + '.lean'
    assert z.namelist().count(member) == 1
    assert z.getinfo(member).file_size < 200000
    body = z.read(member)
    for dep in re.findall('^import (.+)$', body.decode(), re.M):
        if dep not in ('Init','Std'):
            visit(dep)
    sources[name] = body
    visiting.remove(name)
visit('ValueException')
assert len(sources) == 108
payload = b''.join(n.encode()+b'\0'+sources[n]+b'\0' for n in sorted(sources))
assert sha256(payload).hexdigest() == (
    '39b6d2ccc25b68ab19514ba38042226d2dabf3b436beba2521036807c83b61c2')
sources['BridgeFinal'] = src
out.mkdir()
os.chdir(out)
os.environ.update(LEAN_PATH=str(Path.cwd()), LEAN_NUM_THREADS='1')
assert '4.36.0' in subprocess.check_output(['lean','--version'],text=True)
reports = 0
for name,body in sources.items():
    target = name+'.lean'
    Path(target).open('xb').write(body)
    log = subprocess.check_output(
        ['lean','-j1','-DwarningAsError=true','--json','-o',name+'.olean',target],
        text=True,stderr=subprocess.STDOUT)
    expected = re.findall(r'^#print axioms (\S+)$',body.decode(),re.M)
    found = []
    for line in log.splitlines():
        msg = json.loads(line)
        assert msg['severity'] == 'information'
        result = msg['data']
        a = re.fullmatch(r"'([^']+)' depends on axioms:\s*\[([^\]]*)\]\s*",result)
        b = re.fullmatch(r"'([^']+)' does not depend on any axioms\s*",result)
        assert a or b, result
        if a:
            assert {v.strip() for v in a[2].split(',')} <= {
                'propext','Classical.choice','Quot.sound'}
        found.append((a or b)[1])
        if name == 'BridgeFinal':
            print(result)
    for short,full in zip(expected,found,strict=True):
        assert short == full or full.endswith('.'+short)
    reports += len(found)
assert reports == 625+17
for name in sources:
    log = subprocess.check_output(
        ['leanchecker','-v',name],text=True,stderr=subprocess.STDOUT)
    assert 'replaying '+name in log
print('Kernel replay', len(sources), 'modules,', reports, 'axiom reports')
```

### Lean proof

```lean
import ValueException

/- Supplement by CipEna to TanmayPatil-1, PR 1478, Chapter 24.
   Uses the original Lean 4.36.0 definitions and previously proved lemmas.
   The main new theorem is Five.Cip.threshold. -/

/- Standalone supplement on two-block characters by CipEna.
Uses TanmayPatil-1, PR 1478, formal/Conflicts.lean and its definitions. -/
namespace Five.Cip
open Classical
noncomputable section

variable {α : Type} {D : List (Part α)} {A B U V S T : Part α} {r : α}

def rev (S : Part α) : Part α := fun x => ¬ S x
theorem invol (S : Part α) : rev (rev S) = S := by
  funext x
  exact propext Classical.not_not

def Side (D : List (Part α)) (S : Part α) := S ∈ D ∨ rev S ∈ D
def Edge (D : List (Part α)) (A B : Part α) :=
  ∃ S, Side D S ∧ Within A S ∧ ¬ Meets B S

theorem Side.flip (s : Side D S) : Side D (rev S) := by
  unfold Side
  rw [invol]
  exact Or.symm s

theorem Edge.flip (u : Edge D A B) : Edge D B A := by
  obtain ⟨S,h,k,l⟩ := u
  exact ⟨rev S,h.flip,fun x b s => l ⟨x,b,s⟩,fun ⟨x,a,e⟩ => e (k x a)⟩

theorem sep_edge (h : Separates D A B) : Edge D A B := by
  obtain ⟨S,h,k,l⟩ := h
  exact ⟨S,.inl h,k,l⟩

theorem as_sep (h : Edge D A B) : Separates D A B ∨ Separates D B A := by
  obtain ⟨S,h|h,k,l⟩ := h
  · exact .inl ⟨S,h,k,l⟩
  · exact .inr ⟨rev S,h,fun x b s => l ⟨x,b,s⟩,fun ⟨x,a,e⟩ => e (k x a)⟩

theorem from_display {C : Column α} (d : Displays D C)
    (a : A ∈ C) (b : B ∈ C) (ne : A ≠ B) : Edge D A B := by
  rcases d A a B b ne with p|p
  · exact sep_edge p
  exact (sep_edge p).flip

theorem display {C : Column α} (only : ∀ T ∈ C, T = A ∨ T = B)
    (edge : Edge D A B) : Displays D C := by
  intro X h Y k ne
  rcases only X h with rfl | rfl <;> rcases only Y k with rfl | rfl
  · exact (ne rfl).elim
  · exact as_sep edge
  · exact as_sep edge.flip
  exact (ne rfl).elim

def Four (S T : Part α) :=
  Meets S T ∧ Meets S (rev T) ∧ Meets (rev S) T ∧ Meets (rev S) (rev T)

theorem Four.flip_r (p : Four S T) : Four S (rev T) := by
  unfold Four
  rw [invol]
  exact ⟨p.2.1,p.1,p.2.2.2,p.2.2.1⟩
theorem Four.flip_l (p : Four S T) : Four (rev S) T := by
  unfold Four
  rw [invol]
  exact ⟨p.2.2.1,p.2.2.2,p.1,p.2.1⟩
theorem Four.not_nested (p : Four S T) (k : Nested S T) : False := by
  obtain ⟨⟨x,s,t⟩,⟨y,a,b⟩,⟨z,c,d⟩,_⟩ := p
  rcases k with k|k|k
  · exact b (k y a)
  · exact c (k z d)
  exact k ⟨x,s,t⟩

theorem no_four (lam : Laminar D) (s : Side D S) (t : Side D T) : ¬ Four S T := by
  intro p
  rcases s with s|s <;> rcases t with t|t
  · exact p.not_nested (lam _ s _ t)
  · exact p.flip_r.not_nested (lam _ s _ t)
  · exact p.flip_l.not_nested (lam _ s _ t)
  exact p.flip_r.flip_l.not_nested (lam _ s _ t)

theorem nested (h : ¬ Four S T) (r : Meets (rev S) (rev T)) : Nested S T := by
  by_cases ss : Within S T
  · exact .inl ss
  by_cases tt : Within T S
  · exact .inr (.inl tt)
  refine .inr (.inr (fun u => h ⟨u,?_,?_,r⟩))
  · exact byContradiction fun miss => ss fun x a => byContradiction fun b => miss ⟨x,a,b⟩
  exact byContradiction fun miss => tt fun x b => byContradiction fun a => miss ⟨x,a,b⟩

end
end Five.Cip

/- Turning a list of edge cuts into a rooted display.
   All clades here are subsets of the original taxon set. -/
namespace Five.Cip
open Classical
noncomputable section
variable {α : Type} {D : List (Part α)} {A Z U V S T : Part α} {r : α}

def face (r : α) (S : Part α) : Part α := if S r then rev S else S

theorem face_side (r : α) (h : S ∈ D) : Side D (face r S) := by
  by_cases e : S r
  · simp only [face,e,↓reduceIte]
    exact Side.flip (.inl h)
  simp only [face,e,↓reduceIte]
  exact .inl h

theorem face_off (r : α) (S : Part α) : ¬ face r S r := by
  by_cases e : S r <;> simp [face,rev,e]

theorem face_list (r : α) (l : Laminar D) :
    Laminar (D.map (face r)) ∧ Rooted r (D.map (face r)) := by
  constructor
  · intro P pi Q qi
    obtain ⟨S,s,rfl⟩ := List.mem_map.mp pi
    obtain ⟨T,t,rfl⟩ := List.mem_map.mp qi
    exact nested (no_four l (face_side r s) (face_side r t))
      ⟨r,face_off _ _,face_off _ _⟩
  intro P p
  obtain ⟨S,_,rfl⟩ := List.mem_map.mp p
  exact face_off _ _

theorem face_mem (r : α) (s : S ∈ D) : Side (D.map (face r)) S := by
  have h : face r S ∈ D.map (face r) := List.mem_map.mpr ⟨S,s,rfl⟩
  by_cases e : S r
  · simp only [face,e,↓reduceIte] at h
    exact .inr h
  simp only [face,e,↓reduceIte] at h
  exact .inl h

theorem Side.transport (r : α) (s : Side D S) : Side (D.map (face r)) S := by
  rcases s with h|h
  · exact face_mem r h
  have q := (face_mem r h).flip
  rwa [invol] at q

theorem Edge.transport (r : α) (h : Edge D A Z) : Edge (D.map (face r)) A Z := by
  obtain ⟨S,s,m,k⟩ := h
  exact ⟨S,s.transport r,m,k⟩

theorem unrooted {F : Family α} (r : α) (l : Laminar D)
    (good : ∀ C ∈ F, Displays D C) : Compatible r F := by
  obtain ⟨lam,root⟩ := face_list r l
  refine ⟨_,lam,root,?_⟩
  intro C c X a Y b ne
  exact as_sep ((from_display (good C c) a b ne).transport r)

/-- The three contacts pin the empty fourth corner for whole sides
    of the separating edges in every joint display. -/
theorem pinned_corner (l : Laminar D)
    (s : Side D S) (t : Side D T) (ain : Within A S) (zout : ¬ Meets Z S)
    (vin : Within V T) (uout : ¬ Meets U T)
    (au : Meets A U) (zu : Meets Z U) (zv : Meets Z V) : ¬ Meets S T := by
  obtain ⟨x,a,u⟩ := au
  obtain ⟨y,z,u'⟩ := zu
  obtain ⟨w,z',v⟩ := zv
  intro hit
  apply no_four l s t
  exact ⟨hit,⟨x,ain x a,fun h => uout ⟨x,u,h⟩⟩,
    ⟨w,fun h => zout ⟨w,z',h⟩,vin w v⟩,⟨y,fun h => zout ⟨y,z,h⟩,fun h => uout ⟨y,u',h⟩⟩⟩

def restrictTo (W P : Part α) : Part α := fun x => W x ∧ P x

theorem clipping {W : Part α} (h : Nested S T) :
    Nested (restrictTo W S) (restrictTo W T) := by
  rcases h with h|h|h
  · exact .inl (fun x p => ⟨p.1,h x p.2⟩)
  · exact .inr (.inl (fun x p => ⟨p.1,h x p.2⟩))
  exact .inr (.inr (fun ⟨x,s,t⟩ => h ⟨x,s.2,t.2⟩))

end
end Five.Cip

/- Intersect oriented sides with opposite shores, then add the joining cut. -/
namespace Five.Cip
open Classical
noncomputable section
variable {α : Type} {D : List (Part α)} {A Z U V S T W : Part α}
  {left right : Part α → Prop}

def fragments (D : List (Part α)) (W : Part α) (p : Part α → Prop) :=
  ((D ++ D.map rev).filter (fun x => decide (p x))).map (restrictTo W)

theorem in_fragments {p : Part α → Prop} :
    S ∈ fragments D W p ↔ ∃ X, Side D X ∧ p X ∧ S = restrictTo W X := by
  constructor
  · intro h
    obtain ⟨X,a,rfl⟩ := List.mem_map.mp h
    obtain ⟨b,c⟩ := List.mem_filter.mp a
    refine ⟨X,?_,of_decide_eq_true c,rfl⟩
    rcases List.mem_append.mp b with b|b
    · exact .inl b
    obtain ⟨Y,y,rfl⟩ := List.mem_map.mp b
    exact Side.flip (.inl y)
  rintro ⟨X,b,p,rfl⟩
  refine List.mem_map.mpr ⟨X,List.mem_filter.mpr ⟨List.mem_append.mpr ?_,decide_eq_true p⟩,rfl⟩
  rcases b with b|b
  · exact .inl b
  exact .inr (List.mem_map.mpr ⟨rev X,b,invol X⟩)

def CommonOutside (p : Part α → Prop) :=
  ∀ S T, p S → p T → Meets (rev S) (rev T)

theorem fragments_lam {p : Part α → Prop} (W : Part α) (l : Laminar D)
    (root : CommonOutside p) : Laminar (fragments D W p) := by
  intro X hx Y hy
  obtain ⟨S,s,x,rfl⟩ := in_fragments.mp hx
  obtain ⟨T,t,y,rfl⟩ := in_fragments.mp hy
  exact clipping (nested (no_four l s t) (root S T x y))


end
end Five.Cip

/- Sizes are computed on the same enumeration in every column. -/
namespace Five.Cip
open Classical Low Coverage
noncomputable section
variable {α : Type} {T : List α} {A B Z U V S : Part α} {g : Nat}

def size (T : List α) (P : Part α) : Nat :=
  (T.filter (fun x => decide (P x))).length

theorem add_head (x : α) (T : List α) (P : Part α) :
    size (x :: T) P = size T P + if P x then 1 else 0 := by
  by_cases h : P x <;> simp [size,h]

theorem size_le (h : Within A B) (T : List α) : size T A ≤ size T B := by
  induction T with
  | nil => exact Nat.le_refl _
  | cons x ts ih =>
    rw [add_head, add_head]
    have p := h x
    by_cases ha : A x
    · simp only [ha,p ha,↓reduceIte]
      omega
    simp only [ha,↓reduceIte]
    omega

theorem add_disjoint (T : List α) (d : ¬ Meets A B) (a : Within A Z) (b : Within B Z) :
    size T A + size T B ≤ size T Z := by
  induction T with
  | nil => exact Nat.le_refl _
  | cons x ts ih =>
    rw [add_head,add_head,add_head]
    by_cases h : A x
    · have k : ¬ B x := fun u => d ⟨x,h,u⟩
      simp only [h,k,a x h,↓reduceIte]
      omega
    by_cases h' : B x
    · simp only [h,h',b x h',↓reduceIte]
      omega
    simp only [h,h',↓reduceIte]
    omega

theorem size_split (T : List α) (P Q : Part α) :
    size T P = size T (restrictTo P Q) + size T (restrictTo P (rev Q)) := by
  induction T with
  | nil => rfl
  | cons x ts ih =>
    rw [add_head,add_head,add_head,ih]
    by_cases p : P x <;> by_cases q : Q x <;>
      simp only [restrictTo,rev,p,q,and_true,and_false,not_false_eq_true,not_true,↓reduceIte] <;> omega

theorem size_total (T : List α) (A : Part α) :
    size T A + size T (rev A) = T.length := by
  induction T with
  | nil => rfl
  | cons x ts ih =>
    rw [add_head,add_head,List.length_cons]
    by_cases h : A x <;> simp only [rev,h,not_false_eq_true,not_true,↓reduceIte] <;> omega

theorem two_large (T : List α) (h : T.length < size T A + size T B) : Meets A B := by
  apply Classical.byContradiction
  intro bad
  have le := size_le (show Within B (rev A) from fun x b a => bad ⟨x,a,b⟩) T
  have := size_total T A
  omega

def blanks (A B : Part α) : Part α := fun x => ¬ A x ∧ ¬ B x

theorem sum_parts (T : List α) (d : ¬ Meets A B) :
    size T A + size T B + size T (blanks A B) = T.length := by
  have z : restrictTo (rev A) B = B := by
    funext x
    exact propext ⟨fun h => h.2,fun b => ⟨fun a => d ⟨x,a,b⟩,b⟩⟩
  have cut := size_split T (rev A) B
  rw [z] at cut
  change size T (rev A) = size T B + size T (blanks A B) at cut
  have := size_total T A
  omega

theorem contained_gaps (miss : ¬ Meets Z A) (miss' : ¬ Meets Z B) :
    Within Z (blanks A B) :=
  fun x z => ⟨fun a => miss ⟨x,z,a⟩,fun b => miss' ⟨x,z,b⟩⟩

theorem slice_disjoint (T : List α) (Z : Part α) (dis : ¬ Meets A B) :
    size T (restrictTo Z A) + size T (restrictTo Z B) ≤ size T Z := by
  exact add_disjoint T (fun ⟨x,a,b⟩ => dis ⟨x,a.2,b.2⟩)
    (fun _ h => h.1) (fun _ h => h.1)

end
end Five.Cip

namespace Five.Cip
open Classical Low Coverage TwoWays Weight
noncomputable section
variable {α : Type} {T : List α} {A B Z U V : Part α}
  {g w : Nat} {P Q : Column α} {F : Family α} {x : α}

structure Duo (T : List α) (g : Nat) (P : Column α) (A B : Part α) : Prop where
  only : Only P A B
  ne : A ≠ B
  sep : ¬ Meets A B
  liveA : ∃ x, A x
  liveB : ∃ x, B x
  spare : size T (blanks A B) ≤ g

theorem Duo.flip (d : Duo T g P A B) : Duo T g P B A :=
  ⟨fun X => (d.only X).trans or_comm,Ne.symm d.ne,fun h => d.sep h.flip,
    d.liveB,d.liveA,by
      have h : blanks B A = blanks A B := by funext t; exact propext and_comm
      rw [h]
      exact d.spare⟩

theorem Duo.a (d : Duo T g P A B) : A ∈ P := (d.only _).mpr (.inl rfl)
theorem Duo.b (d : Duo T g P A B) : B ∈ P := (d.only _).mpr (.inr rfl)

theorem Duo.edge {D : List (Part α)} (d : Duo T g P A B) (h : Displays D P) :
    Edge D A B := from_display h d.a d.b d.ne

theorem Duo.showIn {D : List (Part α)} (d : Duo T g P A B) (h : Edge D A B) :
    Displays D P := display (fun X x => (d.only X).mp x) h

theorem Duo.gap (d : Duo T g P A B) : Gap P x ↔ blanks A B x := by
  refine ⟨fun s => ⟨s A d.a,s B d.b⟩,?_⟩
  intro b Q q
  rcases (d.only Q).mp q with rfl|rfl
  · exact b.1
  exact b.2

theorem Duo.hits (d : Duo T g P A B) (large : g < size T Z) : Meets Z A ∨ Meets Z B := by
  apply byContradiction
  intro no
  have sub := contained_gaps (A:=A) (B:=B) (Z:=Z) (fun h => no (.inl h)) (fun h => no (.inr h))
  exact Nat.not_le_of_lt large (Nat.le_trans (size_le sub T) d.spare)

theorem Duo.lower (d : Duo T g P A B) : T.length ≤ size T A + size T B + g := by
  have h := sum_parts T d.sep
  have k := d.spare
  omega

theorem duo_of (e : Enumerates T) (lim : Limit w F) (o : Ordinary F)
    (p : P ∈ F) : ∃ A B, Duo T (w - 2) P A B := by
  obtain ⟨A,B,rfl⟩ := TwoWays.two (o _ p)
  obtain ⟨⟨⟨proper,ok⟩,dis,_⟩,arity⟩ := lim _ p
  have a : A ∈ [A,B] := .head _
  have b : B ∈ [A,B] := by simp
  have ne : A ≠ B := by simpa using proper
  refine ⟨A,B,(fun X => by simp),ne,dis A a B b ne,ok _ a,ok _ b,?_⟩
  have k := (arity_iff e).mp arity
  have eq : (fun x => Gap [A,B] x) = blanks A B := by
    funext x
    simp [Gap,blanks]
  change 2 + size T (fun x => Gap [A,B] x) ≤ w at k
  rw [eq] at k
  omega

end
end Five.Cip

/- Cutset.need and First.get are from TanmayPatil-1, ValueFirst.lean.
   They refer to the assignment of a singleton to a block of a given column.
   We use an obstruction longer than the state cap by at least two. -/
namespace Five.Cip
open Classical Low Coverage TwoWays Weight Potential Reattach
noncomputable section
variable {α : Type} {T : List α} {A Z U V : Part α} {x r : α}
  {g w : Nat} {P Q : Column α} {F : Family α}

theorem length_room (m : First w r T F) (large : (w+1)*(w-2) < 2*T.length) :
    w+2 ≤ F.length := by
  have count := m.counting m.two_owners
  apply byContradiction
  intro small
  have cap := Nat.mul_le_mul_left (w-2) (show F.length ≤ w+1 by omega)
  rw [Nat.mul_comm (w+1) (w-2)] at large
  omega

theorem cannot_force (m : First w r T F) (room : w+2 ≤ F.length)
    (p : P ∈ F) (q : Q ∈ F) (h : Gap P x) (z : Z ∈ P)
    (force : ∀ D, Laminar D → Displays D P → Displays D Q → Displays D (assign x Z P)) :
    False := by
  obtain ⟨J,u,len⟩ := m.get p h z
  have sub : F ⊆ P :: Q :: J := by
    intro C c
    by_cases ep : C = P
    · exact List.mem_cons.mpr (.inl ep)
    by_cases eq : C = Q
    · exact .tail _ (List.mem_cons.mpr (.inl eq))
    obtain ⟨D,l,t,d⟩ := m.drop c
    have dp := d P ((List.mem_erase_of_ne (Ne.symm ep)).mpr p)
    have dq := d Q ((List.mem_erase_of_ne (Ne.symm eq)).mpr q)
    exact .tail _ (.tail _ (u.need l t d (force D l dp dq)))
  have n := m.nd.length_le_of_subset sub
  rw [List.length_cons,List.length_cons] at n
  omega

theorem corner_edge (a : Duo T g P A Z) (b : Duo T g Q U V)
    (au : Meets A U) (zu : Meets Z U) (zv : Meets Z V)
    {D : List (Part α)} (l : Laminar D) (p : Displays D P) (q : Displays D Q)
    (v : V x) : Edge D A (fun y => Z y ∨ y = x) := by
  obtain ⟨S,s,ai,zo⟩ := a.edge p
  obtain ⟨R,t,vi,uo⟩ := b.flip.edge q
  have dis := pinned_corner l s t ai zo vi uo au zu zv
  refine ⟨S,s,ai,?_⟩
  rintro ⟨y,z|rfl,m⟩
  · exact zo ⟨y,z,m⟩
  exact dis ⟨_,m,vi _ v⟩

theorem forced_inclusion (m : First w r T F) (room : w+2 ≤ F.length)
    (p : P ∈ F) (q : Q ∈ F)
    (a : Duo T g P A Z) (b : Duo T g Q U V)
    (au : Meets A U) (zu : Meets Z U) (zv : Meets Z V) : Within V Z := by
  intro x v
  apply byContradiction
  intro z
  have ax : ¬ A x := by
    have sub : [P,Q] ⊆ F := by
      intro C c
      simp only [List.mem_cons,List.not_mem_nil,or_false] at c
      rcases c with rfl|rfl
      · exact p
      exact q
    obtain ⟨D,l,_,d⟩ := m.short sub (by have k := m.width; simp; omega)
    have e := corner_edge a b au zu zv l (d P (.head _)) (d Q (by simp)) v
    obtain ⟨S,_,ai,out⟩ := e
    exact fun h => out ⟨x,.inr rfl,ai x h⟩
  apply cannot_force m room p q (a.gap.mpr ⟨ax,z⟩) a.b
  intro D l dp dq
  apply display _ (corner_edge a b au zu zv l dp dq v)
  intro Y y
  obtain ⟨X,t,rfl⟩ := List.mem_map.mp y
  rcases (a.only X).mp t with eq|eq
  · subst X
    exact .inl (put_other x a.ne)
  subst X
  exact .inr (put_self x Z)

theorem contacts (m : First w r T F) (room : w+2 ≤ F.length)
    (p : P ∈ F) (q : Q ∈ F) (a : Duo T g P A Z) (b : Duo T g Q U V)
    (au : Meets A U) (zu : Meets Z U) (zv : Meets Z V) :
    Within A U ∧ Within V Z :=
  ⟨forced_inclusion m room q p b.flip a.flip zv.flip zu.flip au.flip,
    forced_inclusion m room p q a b au zu zv⟩

end
end Five.Cip

/- Pick a pivot with both blocks wider than the gap bound.
   The short witness is the connected growth lemma of PR 1478. -/
namespace Five.Cip
open Classical Low Coverage Growth TwoWays Weight Potential
noncomputable section
variable {α : Type} {T : List α} {r : α} {w g : Nat} {P : Column α}
  {F : Family α} {tasks : Tasks α}

theorem oriented_free {D : List (Part α)} (l : Laminar D)
    (outside : ∀ t ∈ tasks, ∀ u ∈ tasks, Meets t.avoid u.avoid)
    (cuts : ∀ t ∈ tasks, Edge D t.block t.avoid) : Free tasks := by
  let use : Part α → Prop := fun S => ∃ t ∈ tasks, t.served S
  have same : CommonOutside use := by
    rintro S R ⟨t,i,_,a⟩ ⟨u,j,_,b⟩
    obtain ⟨x,h,k⟩ := outside t i u j
    exact ⟨x,fun f => a ⟨x,h,f⟩,fun f => b ⟨x,k,f⟩⟩
  let X : Part α := fun _ => True
  apply free_of_serves (fragments_lam X l same)
  intro t i
  obtain ⟨S,s,a,b⟩ := cuts t i
  refine ⟨restrictTo X S, in_fragments.mpr ⟨S,s,⟨t,i,a,b⟩,rfl⟩,?_,?_⟩
  · exact fun x h => ⟨True.intro,a x h⟩
  exact fun ⟨x,h,k⟩ => b ⟨x,h,k.2⟩

def Chosen (T : List α) (g : Nat) (P : Column α) (t : Request α) :=
  Duo T g P t.block t.avoid ∧ T.length < 2 * size T t.avoid

theorem not_all (m : First w r T F) (pick : Column α → Request α)
    (sel : ∀ P ∈ F, Chosen T (w-2) P (pick P)) : False := by
  have bad : ¬ Free (F.map pick) := by
    intro h
    obtain ⟨D,l,s⟩ := (conflict_criterion _).mpr h
    apply m.obs.1
    apply unrooted r l
    intro P p
    obtain ⟨S,t,b,a⟩ := s _ (List.mem_map.mpr ⟨P,p,rfl⟩)
    exact (sel P p).1.showIn ⟨S,.inl t,b,a⟩
  obtain ⟨L,sub,c⟩ := Growth.select bad
  have extract (t : Request α) : ∃ P : Column α, t ∈ L → P ∈ F ∧ pick P = t := by
    by_cases h : t ∈ L
    · obtain ⟨P,p,e⟩ := List.mem_map.mp (sub h)
      exact ⟨P,fun _ => ⟨p,e⟩⟩
    exact ⟨[],fun k => (h k).elim⟩
  let col := fun t => (extract t).choose
  have prop (t) (p : t ∈ L) : Chosen T (w-2) (col t) t := by
    obtain ⟨k,e⟩ := (extract t).choose_spec p
    exact Eq.mp (congrArg (Chosen T (w-2) (col t)) e) (sel _ k)
  have cap : ∀ t ∈ L, GapBound t (w-2) := by
    intro t p
    refine ⟨T.filter (fun x => decide (blanks t.block t.avoid x)),(prop t p).1.spare,?_⟩
    exact fun x a b => List.mem_filter.mpr ⟨m.enum.2 x,decide_eq_true ⟨a,b⟩⟩
  have len : (L.map col).length ≤ w := by
    rw [List.length_map]
    have h := Growth.bound c cap
    have := m.width
    omega
  have hsub : L.map col ⊆ F := by
    intro P p
    obtain ⟨t,k,rfl⟩ := List.mem_map.mp p
    exact ((extract t).choose_spec k).1
  obtain ⟨D,l,_,d⟩ := m.short hsub len
  apply c.1
  apply oriented_free l
  · intro t p u q
    have h := (prop t p).2
    have k := (prop u q).2
    exact two_large T (by omega)
  intro t p
  exact (prop t p).1.edge (d _ (List.mem_map.mpr ⟨t,p,rfl⟩))

theorem pivot (m : First w r T F) (wide : 4*(w-2) < T.length) :
    ∃ P ∈ F, ∃ A Z, Duo T (w-2) P A Z ∧ w-2 < size T A ∧ w-2 < size T Z := by
  apply byContradiction
  intro none
  have exists_pick (P : Column α) : ∃ t : Request α, P ∈ F → Chosen T (w-2) P t := by
    by_cases p : P ∈ F
    · obtain ⟨A,B,d⟩ := duo_of m.enum m.allowed m.ord p
      have sum := d.lower
      have bound := m.width
      by_cases a : w-2 < size T A
      · have b : size T B ≤ w-2 :=
          Nat.le_of_not_lt (fun h => none ⟨P,p,A,B,d,a,h⟩)
        exact ⟨⟨B,A⟩,fun _ => ⟨d.flip,show T.length < 2*size T A by omega⟩⟩
      exact ⟨⟨A,B⟩,fun _ => ⟨d,show T.length < 2*size T B by omega⟩⟩
    exact ⟨⟨fun _ => True, fun _ => False⟩,fun h => (p h).elim⟩
  exact not_all m (fun P => (exists_pick P).choose) (fun P => (exists_pick P).choose_spec)

end
end Five.Cip

/- The relocation idea in Alex-Bouchet, PR 1359, §2 suggests minimizing
   a different quantity. Count the displayed splits that cut both blocks.
   Here the clades may be reoriented independently before comparing counts. -/
namespace Five.Cip
open Classical Low Coverage TwoWays Weight Potential
noncomputable section
variable {α : Type} {T : List α} {x r : α} {g w : Nat} {P Q : Column α}
  {F : Family α} {A Z U V S R : Part α} {D : List (Part α)}

def divided (A S : Part α) := Meets A S ∧ Meets A (rev S)
def both (A Z S : Part α) := divided A S ∧ divided Z S
def cost (A Z : Part α) (D : List (Part α)) := size D (both A Z)

theorem div_iff : divided A S ↔ Cuts S A := by
  constructor
  · rintro ⟨k,x,a,b⟩
    exact ⟨k,fun sub => b (sub x a)⟩
  rintro ⟨k,h⟩
  exact ⟨k,byContradiction fun miss => h (fun x a => byContradiction fun b => miss ⟨x,a,b⟩)⟩

theorem both.flip (b : both A Z S) : both A Z (rev S) := by
  unfold both divided
  rw [invol]
  exact ⟨⟨b.1.2,b.1.1⟩,⟨b.2.2,b.2.1⟩⟩

theorem both.swap (b : both A Z S) : both Z A S := ⟨b.2,b.1⟩

theorem swap_cost (D : List (Part α)) (A Z : Part α) : cost Z A D = cost A Z D := by
  have eq : both Z A = both A Z := by
    funext X
    exact propext ⟨both.swap,both.swap⟩
  unfold cost
  rw [eq]

theorem face_cost (D : List (Part α)) (A Z : Part α) (r : α) :
    cost A Z (D.map (face r)) = cost A Z D := by
  unfold cost
  induction D with
  | nil => rfl
  | cons X D ih =>
    have eq : both A Z (face r X) ↔ both A Z X := by
      by_cases off : X r
      · simp only [face,off,↓reduceIte]
        exact ⟨fun p => by have h := p.flip; rwa [invol] at h,both.flip⟩
      simp [face,off]
    rw [List.map_cons,add_head,add_head,ih]
    simp only [eq]

def View (F : Family α) (D : List (Part α)) :=
  Laminar D ∧ ∀ Q ∈ F, Displays D Q

theorem View.turn (h : View F D) (x : α) : View F (D.map (face x)) := by
  refine ⟨(face_list x h.1).1,?_⟩
  intro C c U a V b ne
  exact as_sep ((from_display (h.2 C c) a b ne).transport x)

theorem obstructed (m : First w r T F) (p : P ∈ F) (d : Duo T g P A Z)
    (h : View (F.erase P) D) : ∃ S ∈ D, both A Z S := by
  apply byContradiction
  intro none
  have no (X) (i : X ∈ D.map (face r)) : ¬ both A Z X := by
    obtain ⟨S,t,rfl⟩ := List.mem_map.mp i
    intro b
    rcases face_side r t with yes|yes
    · exact none ⟨_,yes,b⟩
    exact none ⟨_,yes,b.flip⟩
  have fit : Respects (D.map (face r)) P := by
    intro S s X x Y y u v
    rcases (d.only X).mp x with rfl|rfl <;> rcases (d.only Y).mp y with rfl|rfl
    · rfl
    · exact (no S s ⟨div_iff.mpr u,div_iff.mpr v⟩).elim
    · exact (no S s ⟨div_iff.mpr v,div_iff.mpr u⟩).elim
    rfl
  obtain ⟨l,t⟩ := face_list r h.1
  obtain ⟨E,sub,a,b,c⟩ := (insertion l t (m.allowed _ p).1.2.1).mpr fit
  apply m.obs.1
  refine ⟨E,a,b,?_⟩
  intro Q q
  by_cases same : Q = P
  · exact same.symm ▸ c
  exact Displays.mono sub ((h.turn r).2 Q ((List.mem_erase_of_ne same).mpr q))

end
end Five.Cip

/- A useful split crossing both blocks has a large corner as soon as n>4g.
   The only forced inclusions used below have three actual block contacts. -/
namespace Five.Cip
open Classical Low Coverage TwoWays Weight Potential
noncomputable section
variable {α : Type} {T : List α} {x r : α} {g w : Nat} {P Q : Column α}
  {F : Family α} {A Z U V S R : Part α} {D : List (Part α)}

theorem only_one (m : First w r T F) (room : w+2 ≤ F.length)
    (p : P ∈ F) (q : Q ∈ F) (a : Duo T g P A Z) (b : Duo T g Q U V)
    (large : g < size T Z) (inside : Within U S) (outside : ¬ Meets V S)
    (cut : divided Z S) : ¬ Meets A U ∨ ¬ Meets A V := by
  apply byContradiction
  intro no
  have u : Meets A U := byContradiction fun h => no (.inl h)
  have v : Meets A V := byContradiction fun h => no (.inr h)
  rcases b.hits large with h|h
  · have forced := (contacts m room p q a.flip b h u v).1
    obtain ⟨x,z,s⟩ := cut.2
    exact s (inside x (forced x z))
  have forced := (contacts m room p q a.flip b.flip h v u).1
  obtain ⟨x,z,s⟩ := cut.1
  exact outside ⟨x,forced x z,s⟩

theorem price (T : List α) (inside : Within U S) (outside : ¬ Meets V S)
    (opt : ¬ Meets A U ∨ ¬ Meets A V)
    (u : size T (restrictTo A S) ≤ g) (v : size T (restrictTo A (rev S)) ≤ g) :
    size T A ≤ g + size T (restrictTo (blanks U V) A) := by
  have eq := size_split T A S
  rcases opt with h|h
  · have inc : Within (restrictTo A S) (restrictTo (blanks U V) A) :=
      fun x hit => ⟨⟨fun b => h ⟨x,hit.1,b⟩,fun b => outside ⟨x,b,hit.2⟩⟩,hit.1⟩
    have l := size_le inc T
    omega
  have inc : Within (restrictTo A (rev S)) (restrictTo (blanks U V) A) :=
    fun x hit => ⟨⟨fun b => hit.2 (inside x b),fun b => h ⟨x,hit.1,b⟩⟩,hit.1⟩
  have l := size_le inc T
  omega

theorem wide_corner (m : First w r T F) (room : w+2 ≤ F.length)
    (width : 4*g < T.length) (p : P ∈ F) (q : Q ∈ F)
    (a : Duo T g P A Z) (b : Duo T g Q U V)
    (ba : g < size T A) (bz : g < size T Z) (h : both A Z S)
    (inside : Within U S) (outside : ¬ Meets V S) :
    g < size T (restrictTo A S) ∨ g < size T (restrictTo A (rev S)) ∨
    g < size T (restrictTo Z S) ∨ g < size T (restrictTo Z (rev S)) := by
  apply byContradiction
  intro none
  have lo := price T inside outside (only_one m room p q a b bz inside outside h.2)
    (g:=g) (Nat.le_of_not_lt (fun k => none (.inl k)))
    (Nat.le_of_not_lt (fun k => none (.inr (.inl k))))
  have hi := price T inside outside (only_one m room p q a.flip b ba inside outside h.1)
    (g:=g) (Nat.le_of_not_lt (fun k => none (.inr (.inr (.inl k)))))
    (Nat.le_of_not_lt (fun k => none (.inr (.inr (.inr k)))))
  have cap := b.spare
  have total := a.lower
  have split := slice_disjoint T (blanks U V) a.sep
  omega

/-- A retained block on the other side cannot mix the moving group
    and its complement within that side. -/
theorem local_purity (m : First w r T F) (room : w+2 ≤ F.length)
    (p : P ∈ F) (q : Q ∈ F) (a : Duo T g P A Z) (b : Duo T g Q U V)
    (bz : g < size T Z) (outZ : Meets Z (rev S))
    (big : g < size T (restrictTo A (rev S))) (small : Within U S)
    (hit : Meets A U) : Within U A := by
  have av : Meets A V := by
    rcases b.hits big with h|h
    · obtain ⟨x,k,u⟩ := h
      exact (k.2 (small x u)).elim
    obtain ⟨x,k,v⟩ := h
    exact ⟨x,k.1,v⟩
  rcases b.hits bz with zu|zv
  · have force := (contacts m room p q a.flip b zu hit av).1
    obtain ⟨x,z,nt⟩ := outZ
    exact (nt (small x (force x z))).elim
  exact (contacts m room p q a.flip b.flip zv av hit).2

end
end Five.Cip

/- Elementary arithmetic on lists of cuts. Unsupported edges may be
   discarded without losing the display of the remaining columns. -/
namespace Five.Cip
open Classical Low Coverage TwoWays Weight Potential
noncomputable section
variable {α : Type} {T : List α} {r : α} {g w : Nat} {P Q : Column α}
  {F : Family α} {A Z U V S R : Part α} {D : List (Part α)}

theorem append_cost (A Z : Part α) (D E : List (Part α)) :
    cost A Z (D ++ E) = cost A Z D + cost A Z E := by
  simp [cost,size]

theorem cost_le (A Z : Part α) {D E : List (Part α)} (sub : D.Sublist E) :
    cost A Z D ≤ cost A Z E :=
  (sub.filter (fun t => decide (both A Z t))).length_le

theorem cost_drop {p : Part α → Bool} (i : S ∈ D) (h : both A Z S) (no : p S = false) :
    cost A Z (D.filter p) < cost A Z D := by
  obtain ⟨L,K,rfl⟩ := List.append_of_mem i
  rw [List.filter_append,List.filter_cons_of_neg (by simp [no]),append_cost,append_cost]
  have lo : cost A Z (L.filter p) ≤ cost A Z L := cost_le A Z List.filter_sublist
  have hi : cost A Z (K.filter p) ≤ cost A Z K := cost_le A Z List.filter_sublist
  have more : cost A Z (S :: K) = cost A Z K + 1 := by
    unfold cost
    rw [add_head]
    simp [h]
  omega

def Useful (F : Family α) (T : List α) (g : Nat) (S : Part α) :=
  ∃ Q ∈ F, ∃ U V, Duo T g Q U V ∧ Within U S ∧ ¬ Meets V S

def cleaned (D : List (Part α)) (F : Family α) (T : List α) (g : Nat) :=
  D.filter (fun S => decide (Useful F T g S))

theorem useful_sub {X : Family α}
    (sub : X ⊆ F) (m : First w r T F) (h : View X D) : View X (cleaned D X T (w-2)) := by
  constructor
  · have inc : cleaned D X T (w-2) ⊆ D := List.filter_sublist.subset
    exact fun _ a _ b => h.1 _ (inc a) _ (inc b)
  intro C c
  obtain ⟨U,V,b⟩ := duo_of m.enum m.allowed m.ord (sub c)
  have stay {L R : Part α} (d : Duo T (w-2) C L R) (sep : Separates D L R) :
      Edge (cleaned D X T (w-2)) L R := by
    obtain ⟨S,s,li,ro⟩ := sep
    have k : Useful X T (w-2) S := ⟨C,c,L,R,d,li,ro⟩
    exact ⟨S,.inl (List.mem_filter.mpr ⟨s,decide_eq_true k⟩),li,ro⟩
  rcases h.2 C c U b.a V b.b b.ne with sep|sep
  · exact b.showIn (stay b sep)
  exact b.flip.showIn (stay b.flip sep)

end
end Five.Cip

/- Replace clades within S by their two restrictions. Keep all other
   clades. These statements use laminarity and require no leaf count. -/
namespace Five.Cip
open Classical
noncomputable section
variable {α : Type} {A Z S R X Y B : Part α} {D : List (Part α)}

def above (D : List (Part α)) (S : Part α) :=
  D.filter (fun X => decide (¬ Within X S))
def below (D : List (Part α)) (S A : Part α) :=
  (D.filter (fun X => decide (Within X S))).map (restrictTo A)
def move (D : List (Part α)) (S A : Part α) :=
  above D S ++ (below D S A ++ below D S (rev A))

theorem at_top : X ∈ above D S ↔ X ∈ D ∧ ¬ Within X S := by
  simp [above]

theorem at_bottom : X ∈ below D S A ↔
    ∃ Y ∈ D, Within Y S ∧ restrictTo A Y = X := by
  simp [below,and_assoc]

theorem inherited (h : X ∈ below D S A) : Within X S ∧ Within X A := by
  obtain ⟨Y,_,s,rfl⟩ := at_bottom.mp h
  exact ⟨fun t p => s t p.2,fun _ p => p.1⟩

theorem top_bottom (l : Laminar D) (s : S ∈ D) (x : X ∈ above D S)
    (y : Y ∈ below D S A) : Nested X Y := by
  obtain ⟨m,n⟩ := at_top.mp x
  have sub := (inherited y).1
  rcases (l X m S s).resolve_left n with u|u
  · exact .inr (.inl (sub.trans u))
  exact .inr (.inr (fun ⟨t,a,b⟩ => u ⟨t,a,sub t b⟩))

theorem low_low (l : Laminar D) (x : X ∈ below D S A) (y : Y ∈ below D S A) :
    Nested X Y := by
  obtain ⟨U,u,_,rfl⟩ := at_bottom.mp x
  obtain ⟨V,v,_,rfl⟩ := at_bottom.mp y
  exact clipping (l U u V v)

theorem cross_low (x : X ∈ below D S A) (y : Y ∈ below D S (rev A)) : Nested X Y :=
  .inr (.inr (fun ⟨t,a,b⟩ => (inherited y).2 t b ((inherited x).2 t a)))

theorem lam_move (l : Laminar D) (s : S ∈ D) (A : Part α) : Laminar (move D S A) := by
  intro X x Y y
  simp only [move,List.mem_append] at x y
  rcases x with x|x|x <;> rcases y with y|y|y
  · exact l X (at_top.mp x).1 Y (at_top.mp y).1
  · exact top_bottom l s x y
  · exact top_bottom l s x y
  · exact (top_bottom l s y x).sym
  · exact low_low l x y
  · exact cross_low x y
  · exact (top_bottom l s y x).sym
  · exact (cross_low y x).sym
  exact low_low l x y

theorem cost_empty (h : ∀ X ∈ D, ¬ both A Z X) : cost A Z D = 0 := by
  unfold cost
  induction D with
  | nil => rfl
  | cons X xs ih =>
    have ex := h X (.head _)
    have sub := ih (fun Y y => h Y (.tail _ y))
    rw [add_head,sub]
    simp [ex]

theorem cheaper (sep : ¬ Meets A Z) (s : S ∈ D) (d : both A Z S) : cost A Z (move D S A) < cost A Z D := by
  have low : cost A Z (below D S A) = 0 := by
    -- This part is entirely in A, so it cannot touch the disjoint block Z.
    apply cost_empty
    intro X x b
    obtain ⟨t,z,y⟩ := b.2.1
    exact sep ⟨t,(inherited x).2 t y,z⟩
  have rest : cost A Z (below D S (rev A)) = 0 := by
    apply cost_empty
    intro X x b
    obtain ⟨t,a,y⟩ := b.1.1
    exact (inherited x).2 t y a
  rw [move,append_cost,append_cost,low,rest,Nat.add_zero]
  exact cost_drop s d (by simp [Within.refl])

end
end Five.Cip

/- No purity assumption on arbitrary subsets. Purity is derived only
   for an actual retained block inside the chosen side. -/
namespace Five.Cip
open Classical Low Coverage TwoWays Weight Potential
noncomputable section
variable {α : Type} {T : List α} {r x : α} {g w : Nat} {P Q : Column α}
  {F : Family α} {A Z U V S B : Part α} {D : List (Part α)}

theorem keep_sep (m : First w r T F) (room : w+2 ≤ F.length)
    (p : P ∈ F) (q : Q ∈ F) (a : Duo T g P A Z) (b : Duo T g Q U V)
    (bz : g < size T Z) (outZ : Meets Z (rev S))
    (big : g < size T (restrictTo A (rev S))) (old : Separates D U V) :
    Edge (move D S A) U V := by
  obtain ⟨X,x,ux,vx⟩ := old
  by_cases sub : Within X S
  · have lift (C : Part α) (pick : C = A ∨ C = rev A)
        (uc : Within U C) : Edge (move D S A) U V := by
      have yes : restrictTo C X ∈ below D S C := at_bottom.mpr ⟨X,x,sub,rfl⟩
      have h : restrictTo C X ∈ move D S A := by
        apply List.mem_append.mpr
        right
        apply List.mem_append.mpr
        rcases pick with rfl|rfl
        · exact .inl yes
        exact .inr yes
      exact ⟨_,.inl h,fun t y => ⟨uc t y,ux t y⟩,fun ⟨t,y,k⟩ => vx ⟨t,y,k.2⟩⟩
    by_cases hit : Meets A U
    · exact lift A (.inl rfl) (local_purity m room p q a b bz outZ big (ux.trans sub) hit)
    exact lift (rev A) (.inr rfl) (fun t y z => hit ⟨t,z,y⟩)
  have kept : X ∈ above D S := at_top.mpr ⟨x,sub⟩
  exact ⟨X,.inl (List.mem_append.mpr (.inl kept)),ux,vx⟩

theorem relocated (m : First w r T F) (room : w+2 ≤ F.length)
    (p : P ∈ F) (a : Duo T (w-2) P A Z)
    (bz : w-2 < size T Z) (outZ : Meets Z (rev S))
    (big : w-2 < size T (restrictTo A (rev S))) (s : S ∈ D)
    (h : View (F.erase P) D) : View (F.erase P) (move D S A) := by
  refine ⟨lam_move h.1 s A,?_⟩
  intro C c
  have q : C ∈ F := List.erase_subset c
  obtain ⟨U,V,b⟩ := duo_of m.enum m.allowed m.ord q
  rcases h.2 C c U b.a V b.b b.ne with d|d
  · exact b.showIn (keep_sep m room p q a b bz outZ big d)
  exact b.flip.showIn (keep_sep m room p q a b.flip bz outZ big d)

theorem face_has (x : α) (s : Side D S) (out : ¬ S x) : S ∈ D.map (face x) := by
  rcases s with s|s
  · exact List.mem_map.mpr ⟨S,s,by simp [face,out]⟩
  have h : rev S x := out
  exact List.mem_map.mpr ⟨rev S,s,by simp only [face,h,↓reduceIte,invol]⟩

def Best (F : Family α) (A Z : Part α) (D : List (Part α)) :=
  View F D ∧ ∀ E, View F E → cost A Z D ≤ cost A Z E

theorem Best.swap (d : Best F A Z D) : Best F Z A D := by
  refine ⟨d.1,fun E h => ?_⟩
  rw [swap_cost,swap_cost E A Z]
  exact d.2 E h

theorem forbid (m : First w r T F) (room : w+2 ≤ F.length)
    (p : P ∈ F) (a : Duo T (w-2) P A Z)
    (bz : w-2 < size T Z) (b : Best (F.erase P) A Z D)
    (s : Side D S) (d : both A Z S)
    (big : w-2 < size T (restrictTo A (rev S))) : False := by
  obtain ⟨x,_,out⟩ := d.2.2
  have inD := face_has x s out
  have alt := relocated m room p a bz d.2.2 big inD (b.1.turn x)
  have lo := b.2 _ alt
  have less := cheaper a.sep inD d
  rw [face_cost] at less
  exact (Nat.not_le_of_lt less) lo

end
end Five.Cip

namespace Five.Cip
open Classical Low Coverage TwoWays Weight Potential
noncomputable section
variable {α : Type} {T : List α} {r : α} {w : Nat}
  {F : Family α} {A Z S : Part α} {D : List (Part α)}

theorem good_side (m : First w r T F) (room : w+2 ≤ F.length)
    {P : Column α} (p : P ∈ F) (a : Duo T (w-2) P A Z) (bz : w-2 < size T Z)
    (b : Best (F.erase P) A Z D) (s : S ∈ D) (d : both A Z S) :
    size T (restrictTo A S) ≤ w-2 ∧ size T (restrictTo A (rev S)) ≤ w-2 := by
  constructor
  · apply Nat.le_of_not_lt
    intro big
    apply forbid m room p a bz b (Side.flip (.inl s)) d.flip
    rwa [invol]
  exact Nat.le_of_not_lt (forbid m room p a bz b (.inl s) d)

theorem exclude_wide (m : First w r T F) (width : 4*(w-2) < T.length)
    (big : (w+1)*(w-2) < 2*T.length) : False := by
  have room := length_room m big
  obtain ⟨P,p,A,Z,a,ba,bz⟩ := pivot m width
  obtain ⟨D,l,_,d⟩ := m.drop p
  obtain ⟨L,h,minimal⟩ := Poly.min_index (cost A Z) (View (F.erase P)) ⟨D,l,d⟩
  let K := cleaned L (F.erase P) T (w-2)
  have ok : View (F.erase P) K := useful_sub List.erase_subset m h
  have low : cost A Z K ≤ cost A Z L := cost_le A Z List.filter_sublist
  have best : Best (F.erase P) A Z K :=
    ⟨ok,fun E e => Nat.le_trans low (minimal E e)⟩
  obtain ⟨S,s,c⟩ := obstructed m p a ok
  have used : Useful (F.erase P) T (w-2) S := of_decide_eq_true (List.mem_filter.mp s).2
  obtain ⟨Q,q,U,V,b,inside,outside⟩ := used
  have corner := wide_corner m room width p (List.erase_subset q) a b ba bz c inside outside
  have x := good_side m room p a bz best s c
  have y := good_side m room p a.flip ba best.swap s c.swap
  omega

end
end Five.Cip

/- The setup, score minimization, passage between columns and partitions,
   and the lower construction use the API of TanmayPatil-1, PR 1478.
   The contradiction at the new count is Five.Cip.exclude_wide. -/
namespace Five.Cip
open Classical Low Coverage TwoWays Weight Total Plain Unrooted Potential
noncomputable section
variable {α : Type} {T : List α} {r : α} {w d : Nat} {F : Family α}

theorem obstruction_bound (e : Enumerates T) (cap : 6 ≤ w)
    (wide : 4*(w-2) < T.length) (big : (w+1)*(w-2) < 2*T.length)
    (l : Limit w F) (o : Ordinary F) (b : Obstruction r F) : F.length ≤ w := by
  apply Nat.le_of_not_lt
  intro more
  let defeats := fun L : Family α =>
    Limit w L ∧ Ordinary L ∧ Obstruction r L ∧ w < L.length
  have exists_bad : ∃ L, defeats L := ⟨F,l,o,b,more⟩
  obtain ⟨L,h,minimal⟩ := Poly.min_index (score T) defeats exists_bad
  obtain ⟨legal,two,bad,long⟩ := h
  apply exclude_wide (T:=T) (F:=L) (w:=w) (r:=r) _ wide big
  refine ⟨e,by omega,by omega,legal,two,bad,long,?_⟩
  intro R cheaper ok small contrary
  exact Nat.le_of_not_lt fun larger =>
    (Nat.not_le_of_lt cheaper) (minimal R ⟨ok,small,contrary,larger⟩)

theorem threshold (e : Enumerates T) (cap : 6 ≤ w)
    (wide : 4*(w-2) < T.length) (big : (w+1)*(w-2) < 2*T.length) :
    Plain.Universal α w d ↔ w ≤ d := by
  constructor
  · intro universal
    have base : Anchored α w d := fun F a b _ h => universal F a b h
    have lower := Plain.necessary e (by omega) (by omega) base
    omega
  intro enough X legal small localTest
  obtain ⟨root,_⟩ := List.exists_mem_of_length_pos (show 0 < T.length by omega)
  refine (keep_equiv e.2 legal root).mpr ?_
  apply byContradiction
  intro no
  obtain ⟨L,sub,bad⟩ := Total.extract no
  have count := obstruction_bound e cap wide big ((limit_keep legal).sub sub)
    (to_ordinary small sub bad) bad
  have works := reduced_local root e legal localTest sub (Nat.le_trans count enough)
  exact bad.1 works

end
end Five.Cip

namespace Five.Cip
variable {α : Type} {T : List α} {d : Nat}

theorem six_states (e : Low.Enumerates T) (n : 17 ≤ T.length) :
    Plain.Universal α 6 d ↔ 6 ≤ d :=
  threshold e (by decide) (by omega) (by omega)

theorem seven_states (e : Low.Enumerates T) (n : 21 ≤ T.length) :
    Plain.Universal α 7 d ↔ 7 ≤ d :=
  threshold e (by decide) (by omega) (by omega)

theorem eight_states (e : Low.Enumerates T) (n : 28 ≤ T.length) :
    Plain.Universal α 8 d ↔ 8 ≤ d :=
  threshold e (by decide) (by omega) (by omega)

/-- For seven or more states the sufficient taxon count is binomial(s,2). -/
theorem triangle {s : Nat} (e : Low.Enumerates T) (cap : 7 ≤ s)
    (n : s*(s-1) ≤ 2*T.length) : Plain.Universal α s d ↔ s ≤ d := by
  have eq : (s+1)*(s-2)+2 = s*(s-1) := by
    have t : s-1 = s-2+1 := by omega
    rw [t,Nat.add_mul,Nat.one_mul,Nat.mul_add,Nat.mul_one]
    omega
  have p := Nat.mul_le_mul_right (s-2) (show 8 ≤ s+1 by omega)
  exact threshold e (by omega) (by omega) (by omega)

/-- Explicit ground set and test on families of actual partitions. -/
theorem finite_taxa {s n d : Nat} (cap : 6 ≤ s)
    (wide : 4*(s-2) < n) (many : (s+1)*(s-2) < 2*n) :
    (∀ F : Family (Fin n), Total.Table s F →
      (∀ C ∈ F, (Total.keep C).length ≤ 2) →
      (∀ H ⊆ F, H.length ≤ d → Unrooted.Phylogeny H) →
      Unrooted.Phylogeny F) ↔ s ≤ d := by
  have e : Low.Enumerates (List.finRange n) := ⟨List.nodup_finRange _,List.mem_finRange⟩
  exact threshold e cap (by simpa using wide) (by simpa using many)

end Five.Cip

#print axioms Five.Cip.length_room
#print axioms Five.Cip.cannot_force
#print axioms Five.Cip.contacts
#print axioms Five.Cip.pivot
#print axioms Five.Cip.obstructed
#print axioms Five.Cip.wide_corner
#print axioms Five.Cip.local_purity
#print axioms Five.Cip.cheaper
#print axioms Five.Cip.relocated
#print axioms Five.Cip.exclude_wide
#print axioms Five.Cip.obstruction_bound
#print axioms Five.Cip.threshold
#print axioms Five.Cip.six_states
#print axioms Five.Cip.seven_states
#print axioms Five.Cip.eight_states
#print axioms Five.Cip.triangle
#print axioms Five.Cip.finite_taxa
```
