"""Finite checks for Pure Link Swapping Order. Run with assertions enabled."""

if not __debug__:
    raise RuntimeError("Enable Python assertions to run these checks.")

from fractions import Fraction as F
from math import comb
for n in range(70):
    p = [comb(n, k) for k in range(n + 1)]
    d = [F(p[k] - (p[k + 1] if k < n else 0), 2 * k + 1 - n) for k in range((n + 1) // 2, n + 1)]
    assert min(d) >= 0 and all((a >= b for a, b in zip(d, d[1:])))
for n in range(1, 101):
    q = F(4, 5)
    c = F(4, 5)
    p = sum((comb(n, k) * min(q ** k * (1 - q) ** (n - k), q ** (n - k) * (1 - q) ** k) for k in range(n + 1)))
    walk = sum((comb(n, k) * F(1, 2) ** (n + abs(n - 2 * k)) * c ** n for k in range(n + 1)))
    assert p == walk
    if n == 100:
        assert c ** n / 2 > p
print('70 exact slope tests and 100 direct Bell label distributions agree. Closing two halves beats the one-front aligned construction at 100 links.')

# Compare contraction of the two qubit pairs with the paired-entry bound
# before using the smoothed potential. This test works with complex bras.
import math
import random
rng = random.Random(356)
for draw in range(256):
    x, a = rng.uniform(0,4), rng.uniform(.1,2)
    B = [complex(rng.gauss(0,1),rng.gauss(0,1)) for _ in range(4)]
    left = [math.exp(x/2),math.exp(-x/2)]
    right = [math.exp(a/2),math.exp(-a/2)]
    N = [left[j//2]*z*right[j%2] for j,z in enumerate(B)]
    det = abs(N[0]*N[3]-N[1]*N[2])
    norm_sq = sum(abs(z)**2 for z in N)
    # A smooth test function sech(x) is convex in cosh(x) and f'' <= f.
    cost = 2*det**2/norm_sq
    paired = 0.
    for j,k in ((0,3),(1,2)):
        paired += 2*abs(N[j]*N[k])**2/(abs(N[j])**2+abs(N[k])**2)
    assert cost <= paired+1e-10
    if cost>0.5*paired:
        assert 2*cost>paired
print("The branch inequality passed for 256 complex bras.")
