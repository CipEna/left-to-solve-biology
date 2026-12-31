# Where do the two fitter neighbors of an almost-maximal configuration occur?

This addresses the **Gaussian adjacent $K=1$** part of the [NK growth-constant problem](https://lefttosolve.com/biology/p/nk-model-uniform-local-maxima-growth-constant). The last line from `python3 -I run.py` reproduces a width-$10^{-399}$ enclosure of the peak probability constant $\lambda$. Its endpoints match [#488](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/488), [#1194](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1194) and [#1484](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/1484). The contribution here is the spacing law, the transition at the square-root scale and a finite-size probability, together with a calculation of their constants using the first two derivatives of a scalar resolvent.

Choose a fixed binary string on an $N$-site circle. At edge $i$ give each pair of bits an independent standard Gaussian score, with all edge tables independent. Add the edge scores. Let $D_N$ count sites at which flipping the bit raises the total score. The probability is over the tables. Equivalently one may draw the string independently and uniformly before conditioning. This sampling convention matters since it weights landscapes according to how many strings meet the condition.

For $N=100$, **conditional on exactly two improving sites**, the probability that they are neighbors on the circle lies strictly between $0.0392268342217205$ and $0.0392268342217206$. Two distinct uniformly sampled sites would give $2/99 \simeq 0.020202$. The proof below bounds the finite-size remainder explicitly. These are results for a random mathematical model.

## Results and replay

The following decimals are abbreviated. The first output line gives a width-$10^{-60}$ enclosure for each of the six extra quantities. They are for mathematical review. The repository comparator checks the final line against `claim.json`. The standalone computation uses Python 3.12 integers, no inputs or dependencies, and raises on a failed inequality even under `-O`.

| Quantity | Approximation | Meaning |
|---|---:|---|
| $\lambda$ | 0.570759188474843 | Probability growth constant. The mean peak count grows with base $2\lambda$. |
| $a$ | 0.888865801761459 | Squared overlap of the unit leading eigenfunction with the constant function |
| $\rho$ | 0.557339451926559 | First-order factor for each isolated improving site |
| $\Gamma$ | 0.878762582355325 | Cumulative pair correction |
| $g_1$ | 1.976199368113469 | Relative weight for consecutive improving sites |
| $g_2$ | 0.887217288224321 | Relative weight at spacing two |
| $p_{100}$ | 0.039226834221721 | Conditional adjacency probability on the 100-site circle |

Suppose $r=r(N)\ge0$ is integral and $r/\sqrt N\to t$ with $0\le t<\infty$. Then

$$
\frac{\Pr(D_N=r)}{\binom Nr\lambda^N\rho^r}\longrightarrow
  \exp(\Gamma t^2).
\tag{1}
$$

Consequently the expected number of strings with exactly $r$ fitter neighbors follows by multiplying the probability by $2^N$. For a fixed number of improving sites the exponential correction tends to one. At the square-root scale it persists.

Order the improving sites cyclically. Let $C_d$ count gaps of exactly $d$ steps to the next improving site, including the closing gap. With no sites set all counts to zero. Conditional on $D_N=r$, for each fixed $L$,

$$
(C_1,\ldots,C_L)\ \Longrightarrow\
\bigotimes_{d=1}^L {\rm Poisson}(t^2g_d).
\tag{2}
$$

Here $g_d>1$ at every odd spacing, $g_d<1$ at every even spacing, and $g_d\to1$ exponentially. The following arguments prove the formulas and specify what the computer certifies.

## Transfer operator and constants

For a fixed string let $X_i$ be its active table entry on edge $i$. Each flip uses two fresh independent entries. Even flips of adjacent bits use distinct entries in their shared table. Given the $X_i$, the flip comparisons are independent. A flip fails to improve with probability $K(x,y)=\Phi((x+y)/\sqrt2)$ at adjacent active scores $x,y$. This is the two-site transfer operator of [Hwang, Schmiegelt, Ferretti and Krug, section 3.2.3, Eqs. 43–44](https://arxiv.org/pdf/1708.06556#page=23), whose $k=2$ is the catalogue's $K=1$.

On standard Gaussian probability space write $e=1$, $J=e\otimes e$, $T$ for the integral operator with kernel $K$, and $U=J-T$. A specified pattern of improving sites has probability equal to the trace of the circular product with $U$ at these sites and $T$ everywhere else. For $N\ge2$ this follows by kernel composition and the Hilbert–Schmidt pairing. Both operators are symmetric with squared Hilbert–Schmidt norm $1/3$ since $K(X,Y)$ is uniform on $[0,1]$.

Below we locate an eigenvalue $\lambda>1/2$ of $T$. Its simplicity, dominance in modulus, and the bound $\|T/\lambda-P\|<q=0.153$ follow from
$\sum_{\nu\ne\lambda}\nu^2=1/3-\lambda^2<q^2\lambda^2$, with multiplicities understood. Here $P=f\otimes f$ for a unit eigenfunction $f$ chosen positive. Positivity follows by applying the Rayleigh quotient to $|f|$ and using the strictly positive kernel. In particular $|\Pr(D_N=0)/\lambda^N-1|\le q^N$.

Set

$$
a=\langle e,f\rangle^2,\quad h=e-\sqrt a f,\quad
\beta=\langle f,Uf\rangle=a-\lambda,\quad
\rho=\beta/\lambda,\quad A=T/\lambda,\quad B=U/\beta.
$$

The computation verifies $\beta>0$ and $\|B\|_{\rm HS}^2<4$. Put $R_j=A^j-P$ for $j\ge0$, so $R_0=I-P$ and $\|R_j\|\le q^j$. For $d\ge1$ define

$$
g_d=\langle f,B A^{d-1} B f\rangle
=1+\frac{a}{\beta^2}\langle h,A^{d-1}h\rangle,\qquad
\Gamma=\sum_{d\ge1}(g_d-1).
$$

Indeed $Bf=f+\sqrt a\,h/\beta$. Thus $|g_d-1|\le 4q^{d-1}$ and the sum converges absolutely. The first two values use $\langle h,h\rangle=1-a$ and $\langle h,Ah\rangle=1/(2\lambda)-a$.

**Alternating signs.** The transition operator $Mv=A(fv)/f$ is Markov with invariant probability $f^2\,d\mu$, where $\mu$ is standard Gaussian measure. If $x_2>x_1$, the ratio $K(x_2,y)/K(x_1,y)$ strictly decreases in $y$ by strict log concavity of $\Phi$. For the latter, $(\log\Phi)''=-\phi(s)[s\Phi(s)+\phi(s)]/\Phi(s)^2<0$ as the bracket is $\int_{-\infty}^s(s-v)\phi(v)\,dv$, with $\phi$ the normal density. Multiplication by $f(y)$ and row normalization preserve this ratio ordering. The two row densities therefore cross once and $M$ sends strictly increasing functions to strictly decreasing ones and conversely. The eigen-equation makes $f$ strictly increasing. Hence $v=h/f=1/f-\sqrt a$ is strictly decreasing, centered and square integrable under the invariant law. The integrals are finite by Cauchy–Schwarz after multiplication by $f$. The scalar $\langle h,A^jh\rangle$ equals the covariance of $v$ and $M^jv$ under that law. Using two independent draws to write the covariance as half the mean product of differences gives strict sign $(-1)^j$.

## Finite ring with two improving sites

For $1\le d<N$ the probability of exactly the specified two sites at clockwise distance $d$, divided by $\lambda^{N-2}\beta^2$, is

$$
W_d={\rm tr}(BA^{d-1}BA^{N-d-1})
=g_d+g_{N-d}-1+{\rm tr}(BR_{d-1}BR_{N-d-1}).
$$

The trace remainder has magnitude at most $4q^{N-2}$ by Hilbert–Schmidt Cauchy–Schwarz. At $N=100$ this gives $|W_1-g_1|\le 8q^{N-2}$. For the mean $\overline W$ over $d=1,\ldots,N-1$,

$$
|\overline W-1-2\Gamma/(N-1)|
\le 4q^{N-2}+\frac{8q^{N-1}}{(N-1)(1-q)}<8q^{N-2}.
$$

Counting oriented starts counts each pair twice. There are $N$ adjacent unordered pairs, giving $p_{100}=2W_1/((N-1)\overline W)$. The program includes both errors before performing the division.

## The square-root transition and gap counts

For $r\ge1$, choose a uniform $r$-subset of sites and mark one of its elements uniformly. Its circular gaps $(d_1,\ldots,d_r)$ are a **uniform positive composition** of $N$ since each ordered composition and starting site specify exactly one marked set. The probability of that pattern divided by $\lambda^N\rho^r$ equals

$$
W={\rm tr}\prod_{i=1}^r B A^{d_i-1}.
$$

For $0\le z_d\le1$ with $z_d=1$ for $d>L$, the expectation of $W\prod_i z_{d_i}$ over compositions is therefore the normalized left side of (1) with the event weighted by $\prod_{d\le L}z_d^{C_d}$.

Expand each $z_d A^{d-1}=P+E_d$ where $E_d=(z_d-1)P+z_dR_{d-1}$. Put $u_d=|z_d-1|+q^{d-1}$ and $V=\sum_d u_d<\infty$. In one expansion term select $m$ gap positions for $E_d$, using $P$ elsewhere.

* The term for $m=0$ equals one since $\langle f,Bf\rangle=1$. When the selected positions are pairwise nonconsecutive on the circle and $m<r$, the projectors factor the term into $\prod (z_dg_d-1)$ over selected gaps. Indeed each isolated gap gives $\langle f,B E_d B f\rangle$.
* For any selection with $m<r$, a block of $j$ consecutive selected positions between projectors contributes at most $2^{j+1}\prod u_d$. The bound for the whole term is $4^m\prod u_d$ over selected gaps since there are at most $m$ nonempty blocks. If $m=r\ge2$, use two factors in Hilbert–Schmidt norm and the others in operator norm, giving the same bound. For $r=1$, the one selected term eventually equals $\operatorname{tr}(B R_{N-1})$, of magnitude at most $2q^{N-1}$ by $\|R_k\|_{\rm HS}\le q^k$ for $k\ge1$.
* For $m<r$, specified values of the selected gaps with sum $s$ have probability

$$
\frac{\binom{N-s-1}{r-m-1}}{\binom{N-1}{r-1}}
\le\prod_{j=1}^{m}\frac{r-j}{N-j}
\le(r/N)^m
$$

with probability zero for impossible choices. The maximum occurs for $s=m$. Thus the whole absolute contribution at order $m<r$ is at most $(4V r^2/N)^m/m!$. The all-selected term tends to zero since $u_d\le c_L q^{d-1}$ for a fixed $c_L$, giving $(4c_L)^r q^{N-r}$ when $r\ge2$.

If $t=0$, the bounds prove convergence to one, including bounded $r$ and the no-site case by the peak trace. If $t>0$, for fixed $m$ and fixed gap values the probability above is asymptotic to $(r/N)^m$. Indeed the ratio to the probability at $s=m$ is a product of $s-m$ factors tending to one. Only $O_m(r^{m-1})$ selections contain a neighboring pair, so their total tends to zero. There are asymptotically $r^m/m!$ remaining selections. Dominated convergence first over lengths by $\prod 4u_d$ and then over orders by the factorial majorant gives the limit

$$
\exp\left(t^2\sum_{d\ge1}(z_dg_d-1)\right).
$$

At all $z_d=1$ this is (1). Dividing by that value yields the probability generating function of independent Poisson variables with means $t^2g_d$, proving (2).

## A scalar computation of the constants

Let $C=T-J/2$. This operator interchanges the even and odd subspaces under reflection. Its squared Hilbert–Schmidt norm is $1/3-1/4=1/12$. The two cross blocks are adjoints, giving $\|C\|\le 1/\sqrt{24}<1/4$. For $x>1/2$ set

$$
H(x)=\langle e,(x-C)^{-1}e\rangle,\qquad
H(x-s)=h_0(x)+h_1(x)s+h_2(x)s^2+\cdots .
$$

Here $h_j(x)=\langle e,(x-C)^{-j-1}e\rangle$. The rank-one perturbation has an eigenvalue at $x$ exactly when $H(x)=2$, with eigenfunction proportional to $(x-C)^{-1}e$. Also $H'=-h_1<0$. The program proves opposite signs of $H-2$ at the ends of an interval for $\lambda$ completely above $1/2$.

Write $h_j=h_j(\lambda)$. Normalization gives $a=4/h_1$. The resolvent of $T$ on $e$ is

$$
\langle e,(x-T)^{-1}e\rangle=\frac4{2-H(x)}-2
=\frac a{x-\lambda}+b+O(x-\lambda),\qquad b=\frac{4h_2}{h_1^2}-2.
$$

Projecting off $f$ shows $b=\langle h,(\lambda-T)^{-1}_{f^\perp}h\rangle$. The geometric series on this subspace proves $\Gamma=a\lambda b/\beta^2$. Thus just three scalar Taylor coefficients suffice for the entire sum over separations.

## Computing the Taylor coefficients with rigorous tails

### Scaled Hermite reduction

This section derives the representation used in [#488](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/488) and [#866](https://github.com/lefttosolve-bio/left-to-solve-biology/pull/866) to make the certificate self-contained. Conjugate from Gaussian measure to Lebesgue measure by multiplying by $w(x)=(2\pi)^{-1/4}\exp(-x^2/4)$. The constant $e$ now has coordinates of $w$. We use the same operator letters after conjugation.

Let $p=2-\sqrt3$, $z=p^2$, $\omega=\sqrt3/2$. Use the orthonormal Hermite functions
$\psi_j(x)=(\omega/\pi)^{1/4}\exp(-\omega x^2/2)H_j(\sqrt\omega x)/\sqrt{2^j j!}$
for the physicists' polynomials. The operator $L=\partial_x+x/2$ kills $w$ and acts as

$$
\sqrt{1-z}\,L\psi_j=\sqrt j\,\psi_{j-1}-p\sqrt{j+1}\,\psi_{j+1}.
$$

This follows by differentiating the generating function $\sum_j H_j(v)t^j/j!=\exp(2vt-t^2)$. The integral kernel of $LC$ is
$\exp(-(x^2+xy+y^2)/2)/(2\sqrt{2}\pi)$. Applying it to $\exp(-\omega y^2/2+2\sqrt\omega yt-t^2)$ by Gaussian integration gives

$$
D\exp\left(-x^2/2-t^2+\frac{(2\sqrt\omega t-x/2)^2}{2(1+\omega)}\right)
=D\exp(-\omega x^2/2+2\sqrt\omega x(-pt)-p^2t^2),
\qquad D=\sqrt{p/(2\pi)}.
$$

Derivatives near zero are dominated by a Gaussian times a polynomial with a reduced positive decay rate. Thus $LC\psi_j=D(-p)^j\psi_j$. Parity gives only even coordinates $u_i=\langle w,\psi_{2i}\rangle$ for $w$. Taking coefficients of $Lw=0$ gives $u_{i+1}/u_i=p\sqrt{(2i+1)/(2i+2)}$, with $u_0>0$. The binomial expansion of $(1-z)^{-1/2}$ then normalizes the vector.

Write $G_{ij}=\langle\psi_{2j+1},C\psi_{2i}\rangle$. Integration by parts against the even modes of $LC\psi_{2i}$ gives

$$
\sqrt{2j+1}\,G_{ij}-p\sqrt{2j}\,G_{i,j-1}=
\sqrt{1-z}\,D z^i\,\mathbf1_{i=j}
$$

with the second term absent for $j=0$. In particular the row vanishes for $j<i$. Starting with the diagonal and dividing by $u_i$ yields $G_{ij}=u_i v_j\mathbf1_{i\le j}$, where $v_{j+1}/v_j=p\sqrt{(2j+2)/(2j+3)}$. The reverse block is the transpose. Only the squared weights enter the program. With $a_i=u_i^2$ and $c_i=v_i^2$ they satisfy

$$
a_0=\sqrt{1-z},\quad c_0=a_0p/(2\pi),\qquad
a_{i+1}=z\,a_i\frac{2i+1}{2i+2},\quad c_{i+1}=z\,c_i\frac{2i+2}{2i+3}.
$$

### Resolvent recurrence

Keep the first $M=1024$ coordinates of each parity, using $C_M$ and $w_M$ for the compressions and zeros outside. To compute $H_M(t)=\langle w_M,(t-C_M)^{-1}w_M\rangle$ initialize $X_0=0,Y_0=1$ and use

$$
X_{i+1}=X_i+a_iY_i/t,\qquad
Y_{i+1}=Y_i-c_iX_{i+1}/t,\qquad H_M(t)=X_M/Y_M .
$$

Indeed the vector with even coordinates $u_iY_i/t$ and odd coordinates $v_iX_{i+1}/t$ maps under $t-C_M$ to $Y_M w_M$. This follows by summing the first recurrence over prefixes and the second over suffixes. Its inner product with $w_M$ is $X_M$. For $t>1/2$ invertibility and the nonzero initial even coordinate rule out $Y_M=0$. The program additionally checks positivity at division.

Substitute $t=x-s$ and truncate after $s^2$. For a polynomial $V$ the coefficients of $W=V/(x-s)$ obey $W_j=(V_j+W_{j-1})/x$, with $W_{-1}=0$. In `transfer` these are `zy` and `zx`. The final quotient uses coefficient matching in $Y_M H_M=X_M$. Higher terms cannot affect the coefficients retained.

### Compression error

Let $\epsilon=8^{-M/2}$. As $z<1/8$ and both weight sequences start below one and decrease by factors at most $z$, each tail sum is at most $8\epsilon^2/7$. Therefore $\|w-w_M\|\le2\epsilon$. The cross block loses only columns $j\ge M$, each of squared norm at most $c_j$ because $\sum_i a_i=1$. Hence $\|C-C_M\|\le\|C-C_M\|_{\rm HS}\le2\epsilon$ as well.

For $x>1/2$ both resolvents have norm below four. The resolvent identity bounds their difference by $2\epsilon\cdot4^2$. Telescoping the power $k=j+1\in\{1,2,3\}$ and changing both external vectors bounds the error in $h_j$ by

$$
\left(4\cdot4^k+2k\cdot4^{k+1}\right)\epsilon\le 2000\epsilon.
$$

This is a bound on the full Gaussian space, uniform in the root bracket. In particular an interval for a finite matrix alone is never used to certify the infinite operator.

### Rounding and checks

`Ball` stores closed intervals with integer endpoints in units of $1/S$ for $S=10^{440}$. Products use the extreme endpoint products. Division requires a positive denominator and chooses the extremizing denominator separately for each numerator endpoint. All operations round outwards by integer floor and ceiling. Square roots use integer square roots on the scaled radicands. Machin's identity $\pi=16\arctan(1/5)-4\arctan(1/239)$ and the alternating-series bound enclose $\pi$ to initialize the weights.

`propose` uses a rounded Newton iteration to choose a center. Correctness does not depend on its convergence. The proof checks the infinite-operator signs independently at both endpoints, then computes the Taylor coefficients on the **whole bracket**, adding the tail bounds before using them in further expressions. Each printed interval is required to fit between consecutive multiples of its decimal unit. The leading zero is omitted on decimals below one to meet the comparator's 400-character endpoint limit.

### Scope and credit

The scaled Hermite block and the two-variable recurrence build on mrcoven94's contributions #488 and #866. The Gaussian eigenvalue is also treated in magnusbjorklof's #1194. The question here concerns the positions of improving sites within a string, complementary to the landscape-level counts studied in astandrik's #1484. All files here are self-contained. The certificate covers the Gaussian two-site problem only. The analytic extensions require human review.
