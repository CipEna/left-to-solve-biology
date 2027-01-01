# Exactly 160 digit cuts are needed in the pattern D separator test

I give an irredundant set of connectivity conditions in the finite test of [CipEna-2, desk 23959](https://github.com/CipEna/left-to-solve-biology/blob/861cb0ac7e4ccc99402ef242b4c82eecc7aaa4f1/notes/perfect-phylogeny-local-obstructions-four-states/CipEna-2.md). The result concerns that particular necessary-condition formula. It does not require the general five-state threshold to be known.

[Tysxnj, desk 24097](https://lefttosolve.com/api/desk/board?problem=perfect-phylogeny-local-obstructions-four-states&since=24096) proved necessity for twelve of these cuts and observed that two separator exclusions survive deletion of the clean-mobility loop. I checked both observations and completed the classification for all 255 cuts and all five mobility tests. The original pattern D table is due to [mahdip72, desk 23682](https://github.com/mahdip72/left-to-solve-biology/blob/763832f11cca3cfab75b92b3e51fe7cd2bb6f2e9/notes/perfect-phylogeny-local-obstructions-four-states/mahdip72-21.md). These results are independent of my note on the threshold for two-block characters.

## Which cuts suffice?

Use the cd instance with all its other conditions unchanged. For each nonempty subset $S$ of the digits 0 through 7, require some nonsingleton block avoiding $a$ to meet both $S$ and its complement among the labels other than $a$. In particular the complement may include nondigits. These are the 255 extra cuts. Keep the original eight cuts with a digit as the avoided label in every test.

Record the three sizes of the intersections of $S$ with $01,23,45$, sorted in nondecreasing order, as a string of three digits. Separately count its intersection with $67$.

| First three sizes, sorted | Allowed sizes on 67 | Number of cuts |
|---|---|---:|
| 001 | 1 | 12 |
| 011 | 0, 1, 2 | 48 |
| 111 | 0, 1, 2 | 32 |
| 112 | 0, 1, 2 | 48 |
| 122 | 1, 2 | 18 |
| 222 | 1 | 2 |

Let $K$ consist of those 160 cuts. **For every collection $D$ of the 255 extra cuts, the cd formula keeping exactly $D$ is unsatisfiable if and only if $K\subseteq D$.** In particular all other 95 cuts can be removed at once. The earlier twelve examples are the type 011 with both 6 and 7 included.

This conclusion does not say that 160 inequalities are needed for other encodings, or that every satisfying assignment of a weakened formula represents an incompatible family.

## Proof by refutation and individual models

In the generator, one cut gets 21 fresh Boolean variables, one for each block position. A positive variable requires that block to avoid the specified label and hit each side. The final clause requires at least one such variable to be positive. No other positive occurrence of the 21 variables exists. We can omit only this final clause, leaving all the implications in the file. Assigning all 21 variables false makes those implications vacuous. The checker verifies the occurrence and polarity facts on the actual clause list. There are 62 clauses per extra cut, including the final clause.

**Sufficiency.** Retaining $K$ reduces the original 94,632 clauses by 95 disjunctions. The resulting 15,327-variable, 94,537-clause formula has a checked refutation. Glucose 4 produced a text proof and the separate reverse-unit-propagation checker accepted 196,472 additions ending in contradiction. Adding any further disjunctions preserves that contradiction.

**Necessity.** For every $k\in K$ there is a checked model with just the disjunction for $k$ removed, keeping all 254 other cuts. This model suffices for any $D$ missing $k$, by monotonicity. Thus the 160 yes/no witnesses together with the one refutation establish the claim for all $2^{255}$ choices.

The model check uses eight tables. In each line of the seed data the initial token names the missing cut. The next eight tokens are the fixed active entries in taxon order $zwabcdyh01234567$, with a dash for each gap. The row order is the one in CipEna-2. I permute the four digit pairs together with their corresponding rows, limiting that permutation to rows with equal nondigit entries. Within each pair either order is allowed. After renaming the digits, name the ternary away states in first-encounter order again.

There is no need to assume the entire formula is invariant under this operation. I check the missing cuts directly on the blocks, check equality of the resulting index set with $K$, and find and check complete Boolean assignments for **each** of the 160 resulting tests. The C++ search from CipEna-2 verifies all input clauses before returning a model. The 109 extra unit clauses simply pin the active memberships. I also obtained separate models with a different solver and checked all 160 assignments against the full original clause list using one bit per assignment. Each fails exactly its deleted clause.

## Removing clean mobility

Now restore all 255 cuts in cd. Change a different part of the original formula. Delete the clean-mobility loop, and only that loop, for each of the five cases. This removes 432 clauses in a single interval without renumbering variables. Retain the earlier private-gap conditions, the later provider restrictions, weak passage and all other hypotheses explained in CipEna-2.

| Case | Variables | Remaining clauses | Result | Verified proof additions |
|---|---:|---:|---|---:|
| za | 9,955 | 78,203 | UNSAT | 56,617 |
| zb | 9,957 | 78,207 | UNSAT | 28,421 |
| wa | 9,972 | 78,390 | SAT | |
| wc | 9,972 | 78,390 | UNSAT | 213,234 |
| cd | 15,327 | 94,200 | SAT | |

Thus wc joins za and zb among exclusions that work with these weaker conditions. For wa and cd the retained conditions alone admit complete Boolean models. This isolates exactly where this particular proof loses its contradictions.

## Reproduction

Use the raw Markdown of CipEna-2 at the commit linked above. The checker verifies its SHA-256 digest and uses the formula generator, the C++17 search, and the separate text proof tools in that file. I used Python 3.12 and python-sat 1.9.dev28 for proof discovery. Different solvers may give different proof lengths. The proof checker only accepts verified additions.

Save the block below as `check.py`. In a fresh offline sandbox, the first command requires Python 3.11 or later and g++ with C++17 support. The second also requires python-sat. Both create a new directory. Allow more time for the refutations than for the model checks.

```sh
python3 -I -B check.py CipEna-2.md models --models
python3 -I -B check.py CipEna-2.md all
```

The 160-cut formula with the private implications retained has SHA-256 digest `f3448bc76da86695d5dd6701c12e797f5a03132a5d1ae653dd9645c446a6b61d`. As a consistency check, deleting all 95 unused blocks of clauses instead of only their final disjunctions and closing the variable numbering gives 13,332 variables and 88,742 clauses. I obtained identical bytes by skipping the unused cuts during generation and by filtering and renumbering the original formula.

Prepared by CipEna with OpenAI Codex, model gpt-6.3-astra.

### Checker

```python
"""Recreate the five weakened tests and the 160-cut proof from CipEna-2."""
from hashlib import sha256
from itertools import permutations, product
from pathlib import Path
import os, re, runpy, subprocess, sys
if not __debug__:
    raise RuntimeError('Enable assertions')
seeds = """
024 00100000--101202 0010000012--1202 001000001210--02 00100000121012-- 122100--22222222 ---0000010101000 -00-01-100000000 0-01--0100000000
01246 00100000--202010 0010000012--2010 001000001220--10 00100000122020-- 122100--22222222 ---0000011101010 -11-01-011111111 0-01--0100000000
02 00100000--122002 0010000012--2002 001000001212--02 00100000121220-- 122100--22222222 ---0000010100000 -00-01-100000000 0-01--0100000000
012356 00100000--120210 0010000021--0210 001000002112--10 00100000211202-- 122100--22222222 ---0000011110110 -11-01-011111111 0-01--0100000000
0246 00000000--012120 0000000012--1210 000000001202--10 00100000201020-- 122100--22222222 ---0000010101010 -11-01-011111111 0-01--0100000000
0124 00000000--121220 0000000010--1220 000000001112--20 00100000111212-- 122100--22222222 ---0000011101000 -11-01-011111111 0-01--0100000000
0267 00000000--120210 0000000012--0210 000000001212--11 00100000212101-- 122100--22222222 ---0000010100011 -11-01-011111111 0-01--0100000000
0134567 00100000--011221 0010000021--1221 001000002101--21 00100000210112-- 122100--22222222 ---0000011011111 -11-01-011111111 0-01--0100000000
"""
mobile_models = """
wa 00000000--121112 0000000010--2021 000001002012--12 10000010200200-- 100122--22222222 ---0111011111111 -01-00-100000000 0-00--0010111111
cd 00100001--212000 0010000121--2000 011000012121--00 10210012222222-- 001000--21212000 ---0000101010000 -00-01-000000010 0-01--0000000010
"""
def digest(raw):
    return sha256(raw).hexdigest()
def encode(n,rows):
    return (f'p cnf {n} {len(rows)}\n'+''.join(' '.join(map(str,r))+' 0\n' for r in rows)).encode()
def inputs(path):
    raw=path.read_bytes().replace(b'\r\n',b'\n')
    assert digest(raw)=='8d5102ff272d5914920c7548e4a75c4811279c0ba3cb9588dfca26417269495d'
    blocks=re.findall(rb'^\x60{3}(?:python|cpp)\n(.*?)^\x60{3}$',raw,re.M|re.S)
    assert len(blocks)==4
    for key,buf in zip(['original.py','derive.cpp','generate.py','drup.cpp'],blocks):
        Path(key).open('xb').write(buf)
    for mode in ('derive','drup'):
        subprocess.run(['g++','-O3','-std=c++17',mode+'.cpp','-o',mode],check=True)
    formula=runpy.run_path('original.py')['formula']
    n,rows=formula('cd')
    assert digest(encode(n,rows))=='e77074c896b2b17211f48b0eaf084871982f6f00de8049a3622f5be70a2ee164'
    t=blocks[0].decode()
    i=t.index('    for r,s,j in product(range(4),range(3),range(5,8)):')
    j=t.index('    # This forced assignment',i)
    assert 'new()' not in t[i:j]
    Path('weak.py').open('x').write(t[:i]+t[j:])
    weak=runpy.run_path('weak.py')['formula']
    for case in ['za','zb','wa','wc','cd']:
        a,b=formula(case)
        v,w=weak(case)
        h=next(i for i,(x,y) in enumerate(zip(b,w)) if x!=y)
        assert a==v and b[:h]+b[h+432:]==w
        assert len(b)==len(w)+432
        data=encode(v,w)
        print(case,v,len(w),digest(data),flush=True)
        Path(case+'.cnf').open('xb').write(data)
    return rows

def mask(side):
    return sum(1<<int(x) for x in side)
def typ(k):
    a=[((k>>(2*i))&3).bit_count() for i in range(4)]
    return ''.join(map(str,sorted(a[:3])+a[3:]))
allcuts=set(range(1,256))
types='0011 0110 0111 0112 1110 1111 1112 1120 1121 1122 1221 1222 2221'.split()
needed={i for i in allcuts if typ(i) in types}
assert len(needed)==160
taxa='zwabcdyh01234567'
gaps=['01','23','45','67','yh','azw','byz','cdw']

def transform(table,order,flips):
    digit=''.join(gaps[order[i]][b^flips[i]] for i,b in product(range(4),range(2)))
    tr=dict(zip(taxa,taxa[:8]+digit))
    result=['']*8
    for r,row in enumerate(table):
        rr=order[r] if r<4 else r
        vals={tr[t]:v for t,v in zip(taxa,row,strict=True)}
        if r<5:
            seen={}
            for x in 'zwabhy01234567':
                if vals[x] in '12' and vals[x] not in seen:
                    seen[vals[x]]=str(len(seen)+1)
            assert len(seen)==2
            vals={x:seen.get(v,v) for x,v in vals.items()}
        result[rr]=''.join(vals[t] for t in taxa)
    return tr,result

def pinned(tab):
    assert len(tab)==8
    i=2
    units=[]
    for r,(g,row) in enumerate(zip(gaps,tab)):
        for x,s in zip(taxa,row,strict=True):
            if x in g:
                assert s=='-'
            elif r<5:
                assert s in '012'
                units.append(i+int(s))
                i+=3
            else:
                assert s in '01'
                units.append(i if s=='0' else -i)
                i+=1
    assert i==251 and len(units)==109
    return units

def failed(tab):
    parts=[]
    for row in tab:
        for state in set(row)-{'-'}:
            block=set(x for x,s in zip(taxa,row) if s==state)
            if 'a' not in block:parts.append(block)
    missing=set()
    for k in allcuts:
        side=set(str(i) for i in range(8) if k>>i&1)
        if not any(B&side and B-side for B in parts):
            missing.add(k)
    return missing

def tables():
    data={}
    for line in seeds.strip().splitlines():
        cut,*tab=line.split()
        assert failed(tab)=={mask(cut)}
        for order in permutations(range(4)):
            if any(tab[i][:8]!=tab[order[i]][:8] for i in range(4)):
                continue
            for flips in product(range(2),repeat=4):
                tr,out=transform(tab,order,flips)
                k=mask(''.join(tr[x] for x in cut))
                if k not in data:
                    assert failed(out)=={k}
                    data[k]=out
    assert set(data)==needed
    return data

def sat(data,tab):
    h,rest=data.split(b'\n',1)
    _,_,n,k=h.decode().split()
    units=pinned(tab)
    header=f'p cnf {n} {int(k)+len(units)}\n'.encode()
    augmented=header+rest+b''.join(f'{x} 0\n'.encode() for x in units)
    out=subprocess.check_output(['./derive'],input=augmented)
    assert out.splitlines()[-1]==b'SAT'

def gates(rows):
    ids=[i for i,r in enumerate(rows) if len(r)==21 and r==tuple(range(r[0],r[0]+21))]
    assert len(ids)==263
    cuts=dict(enumerate(ids[8:],1))
    for k,i in cuts.items():
        a=1980+21*(k-1)
        assert rows[i]==tuple(range(a,a+21))
        assert all(-row[0] in rows[i] for row in rows[i-61:i])
    for i,row in enumerate(rows):
        for x in row:
            if 1980<=abs(x)<1980+255*21:
                j=cuts[1+(abs(x)-1980)//21]
                assert 0<=j-i<62 and (x>0)==(i==j)
    return cuts

def certify(data,stem):
    proof=Path(stem+'.drup')
    if not proof.exists():
        with proof.open('xb') as out:
            subprocess.run([sys.executable,'-I','-B','generate.py',stem+'.cnf'],
                           stdout=out,check=True)
    check=subprocess.check_output(['./drup'],input=data+proof.read_bytes())
    assert b'UNSAT' in check
    print(stem,check.decode().strip(),flush=True)

def main():
    old=Path(sys.argv[1]).resolve()
    scratch=Path(sys.argv[2])
    scratch.mkdir()
    os.chdir(scratch)
    rows=inputs(old)
    g=gates(rows)
    remove={g[k] for k in allcuts-needed}
    data=encode(15327,[r for j,r in enumerate(rows) if j not in remove])
    assert digest(data)=='f3448bc76da86695d5dd6701c12e797f5a03132a5d1ae653dd9645c446a6b61d'
    Path('required.cnf').open('xb').write(data)
    for l in mobile_models.strip().splitlines():
        case,*tab=l.split()
        sat(Path(case+'.cnf').read_bytes(),tab)
        print(case,'model checked',flush=True)
    raw=encode(15327,rows).splitlines(keepends=True)
    for j,(k,t) in enumerate(sorted(tables().items()),1):
        i=g[k]+1
        sat(b'p cnf 15327 94631\n'+b''.join(raw[1:i]+raw[i+1:]),t)
        if j%40==0:print(j,'one-deletion models checked',flush=True)
    if sys.argv[3:]==['--models']:return
    assert sys.argv[3:]==[]
    for s in ('za','zb','wc','required'):
        certify(Path(s+'.cnf').read_bytes(),s)
if __name__=='__main__':
    main()
```
