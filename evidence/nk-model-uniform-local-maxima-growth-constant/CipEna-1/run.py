"""Rigorous Gaussian adjacent K=1 peak and near-peak constants.

Python 3.12, standard library only. No input files or stored digits of the
answer. See README.md for the operator, error bounds and scope of the claim.
"""

from dataclasses import dataclass
import json
from math import isqrt


S = 10**440
M = 1024
GUARD = 10**26  # the trial eigenvalue gets a radius of GUARD/S


def require(test, message):
    if not test:
        raise ArithmeticError(message)


@dataclass(frozen=True, slots=True)
class Ball:
    """The closed interval [lo/S,hi/S], with integer endpoints in scaled units."""

    lo: int
    hi: int

    def __post_init__(self):
        require(self.lo <= self.hi, "reversed interval")

    def __add__(self, b):
        return Ball(self.lo + b.lo, self.hi + b.hi)

    def __sub__(self, b):
        return Ball(self.lo - b.hi, self.hi - b.lo)

    def __mul__(self, b):
        if self.lo >= 0 and b.lo >= 0:
            return Ball(self.lo * b.lo // S, -(-self.hi * b.hi // S))
        p = (self.lo*b.lo, self.lo*b.hi, self.hi*b.lo, self.hi*b.hi)
        return Ball(min(p) // S, -(-max(p) // S))

    def __truediv__(self, b):
        require(b.lo > 0, "denominator not positive")
        left = b.hi if self.lo >= 0 else b.lo
        right = b.lo if self.hi >= 0 else b.hi
        return Ball(self.lo * S // left, -(-self.hi * S // right))

    def scale(self, p, q=1):
        require(p >= 0 and q > 0, "invalid scale")
        return Ball(self.lo*p // q, -(-self.hi*p // q))

    def sqrt(self):
        require(self.lo >= 0, "negative square root")
        return Ball(isqrt(self.lo*S), isqrt(self.hi*S) + 1)

    def decimals(self, places):
        unit = 10**places
        low, high = self.lo*unit // S, -(-self.hi*unit // S)
        require(low >= 0 and high == low + 1, "not a single decimal cell")
        def fmt(v):
            i, f = divmod(v, unit)
            return (str(i) if i else "") + "." + str(f).zfill(places)
        return [fmt(low), fmt(high)]


ZERO, ONE, TWO = Ball(0, 0), Ball(S, S), Ball(2*S, 2*S)


def arctan_inverse(q):
    """Alternating series at 1/q, including its first omitted term as a bound."""
    total = ZERO
    power = q
    k = 0
    while True:
        term = ONE.scale(1, (2*k + 1)*power)
        if term.hi <= 1:
            return total + Ball(-1, 1)
        total = total - term if k % 2 else total + term
        k += 1
        power *= q*q


def weights():
    pi = arctan_inverse(5).scale(16) - arctan_inverse(239).scale(4)
    r = TWO - ONE.scale(3).sqrt()
    q = r*r
    a = (ONE - q).sqrt()
    c = a*r / pi.scale(2)
    require(8*q.hi < S and 16*c.hi < S, "weight majorants")
    for i in range(M):
        yield a, c
        a = (a*q).scale(2*i+1, 2*i+2)
        c = (c*q).scale(2*i+2, 2*i+3)


def propose(w):
    """Untrusted fixed-point Newton iteration. No precision assumption."""
    t = 57*S // 100
    for _ in range(10):
        z = S*S // t
        x, y, dx, dy = 0, S, 0, 0
        for a, c in w:
            p, q = a.lo * z // S, c.lo * z // S
            dx += p * (dy - y*z // S) // S
            x += p*y // S
            dy -= q * (dx - x*z // S) // S
            y -= q*x // S
        t -= (x - 2*y)*S // (dx - 2*dy)
    return t


def transfer(w, t, order):
    """Enclose H(t-s) through s**order, first on the compression, then globally."""
    require(t.lo > S//2, "resolvent too close to its poles")
    z = ONE/t
    x = [ZERO]*(order+1)
    y = [ONE] + [ZERO]*order
    for a, c in w:
        # Multiplication by 1/(t-s) is a short forward substitution.
        zy = zx = ZERO
        for k in range(order+1):
            zy = (y[k]+zy)*z
            x[k] = x[k] + a*zy
            zx = (x[k]+zx)*z
            y[k] = y[k] - c*zx
    h = []
    for k in range(order+1):
        val = x[k]
        for j in range(1, k+1):
            val = val - y[j]*h[k-j]
        h.append(val/y[0])
    # Both vector and operator tails are bounded by 2 * 8**(-M/2).
    error = ONE.scale(2000, 8**(M//2)).hi
    return [v + Ball(-error, error) for v in h]


def solve():
    w = list(weights())
    center = propose(w)
    lam = Ball(center-GUARD, center+GUARD)
    # H decreases. These tests bracket the infinite operator's eigenvalue.
    left = transfer(w, Ball(lam.lo, lam.lo), 0)[0]
    right = transfer(w, Ball(lam.hi, lam.hi), 0)[0]
    require(left.lo > 2*S > right.hi, "root not bracketed")
    h0, h1, h2 = transfer(w, lam, 2)
    require(h0.lo <= 2*S <= h0.hi, "inconsistent H at root")
    a = ONE.scale(4)/h1
    b = h2.scale(4)/(h1*h1) - TWO
    beta = a - lam
    rho = beta/lam
    gamma = a*lam*b/(beta*beta)
    adjacent = ONE + a*(ONE-a)/(beta*beta)
    skip_one = ONE + a*(ONE.scale(1, 2)-lam*a)/(lam*beta*beta)
    require(0 < beta.lo and a.hi < S and b.lo > 0, "projection bounds")
    require((ONE.scale(1, 3)-lam*lam).hi < (lam*lam).scale(153**2, 1000**2).lo,
            "spectral gap")
    require(0 < skip_one.lo <= skip_one.hi < S < adjacent.lo, "gap factors")
    require(gamma.lo > 0, "positive crossover")
    # Conditional short-gap probability on a specific finite ring. For q=0.153
    # and ||B||_HS^2 < 4 the total errors below are each < 8 q^(N-2).
    require(ONE.scale(1, 3).hi < (beta*beta).scale(4).lo, "norm of B")
    n = 100
    eps = ONE.scale(8 * 153**(n-2), 1000**(n-2)).hi
    radius = Ball(-eps, eps)
    mean = ONE + gamma.scale(2, n-1) + radius
    conditional = (adjacent + radius).scale(2, n-1) / mean
    require(ONE.scale(2, n-1).hi < conditional.lo < conditional.hi < S,
            "finite-ring bounds")
    return lam, dict(overlap=a, density_factor=rho, crossover=gamma,
                     gap_1=adjacent, gap_2=skip_one, adjacent_given_two_N100=conditional)


if __name__ == "__main__":
    lam, constants = solve()
    print(json.dumps({k: v.decimals(60) for k, v in constants.items()}))
    print(json.dumps({"interval": lam.decimals(399)}))
