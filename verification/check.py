"""Reconstruct the experiment and check the two certificates. No network or data."""
from fractions import Fraction as F
from itertools import product
import numpy as np
import sympy as sp

c = 1 / np.sqrt(2.)
r = c
for _ in range(8):
    r -= (r*(1+c*r)**2-c) / ((1+c*r)*(1+3*c*r))
u = np.sqrt(1-r*r)
alpha = r*r + (1-c*r)/(1+c*r)
a = np.array([1., 0.])
b = np.array([c, c])
E = np.outer(a, a)


def close(x, y, tol=1e-11):
    np.testing.assert_allclose(x, y, atol=tol, rtol=0)


def stationary():
    # Rows in output order 00,01,10,11. Inputs in the memory x (a,a_perp) basis.
    U = np.array([[1, 0, 0, 0], [0, r, u*c, u*c],
                  [0, u, -r*c, -r*c], [0, 0, -c, c]])
    close(U.T @ U, np.eye(4))

    def pure_step(pair, flip):
        out, loss = np.zeros_like(pair), np.zeros(2)
        for old in (0, 1):
            new = old ^ flip
            state = (a, b)[new]
            joint = np.kron(pair[old], np.outer(state, state))
            z = U @ joint @ U.T
            for click in (0, 1):
                block = z[click::2, click::2]
                mass = np.trace(block)
                out[new ^ click] += mass*E if click else block
                loss += mass*np.array([old ^ click, new ^ click])
        return np.r_[out.ravel(), loss]

    units = np.eye(8).reshape(8, 2, 2, 2)
    trace = np.array([np.trace(t[0]+t[1]) for t in units])
    ops = [np.array([pure_step(t, f) for t in units]).T for f in (0, 1)]
    base, change = ops[0], ops[1]-ops[0]

    def solve(op, rhs, mass):
        A = np.eye(8)-op[:8]
        return np.linalg.solve(np.vstack((trace, A[1:])), np.r_[mass, rhs[1:]])

    x = solve(base, np.zeros(8), 1)
    close(x, np.r_[1, np.zeros(7)])
    dx = solve(base, change[:8] @ x, 0)
    slope = (base @ dx + change @ x)[8:]
    close(slope, [alpha, 1+(1-c*r)/(1+c*r)])
    print("r = %.12f, one-slot slope = %.12f, immediate slope of same device = %.12f"
          % (r, *slope))
    for p in [.001, 1e-5, 1e-7]:
        op = base + p*change
        y = solve(op, np.zeros(8), 1)
        close((op @ y)[:8], y)
        close(trace @ y, 1)
        if np.linalg.eigvalsh(y.reshape(2, 2, 2)).min() < -1e-13:
            raise ValueError("nonphysical stationary state")
        normalized = (op @ y)[8]/p
        close(normalized, alpha, p)
        print("p = %g, one-slot risk / p = %.10f" % (p, normalized))


def finite_gram(n):
    # Use a physical detector that tests for a_perp until first detection.
    # The no-click amplitude after the last input must stay in the experiment.
    K = np.zeros((n+1, n+1))
    for h in range(2, n+2):
        # Group detections at 1 and 2 together, since both first report 1 at t=1.
        for click in ([1, 2] if h == 2 else [h]):
            v = np.zeros(n+1)
            for j in range(1, min(n, click)+1):
                v[h-j] = c**(click-j)*(1 if click == n+1 else c)
            K += np.outer(v, v)/n
    m = np.array([(1-k/n)*c**k for k in range(n+1)])
    close([np.trace(K, offset=k) for k in range(n+1)], m)
    S = np.eye(n+1, k=-1)
    tails = np.zeros_like(K)
    for i in reversed(range(n)):
        tails[i, :n] = K[i+1, 1:] + tails[i+1, 1:]
    B = tails - np.outer(S.T @ m, S.T @ m)
    H = np.outer(m, m) - np.outer(S.T @ m, S.T @ m)
    close(K, H + S @ B @ S.T - B)
    if np.linalg.eigvalsh(B).min() < -1e-12:
        raise ValueError("nonpositive residual")


def counts():
    for n in range(2, 10):
        for j in range(1, n+1):
            for y in product([0, 1], repeat=n-1):
                if any(y[:max(0, j-2)]):
                    continue  # These prefixes see only unchanged inputs.
                h = n+1-sum(y)
                cost = sum(v != (t >= j) for t, v in enumerate(y, 1))
                if h < j or abs(h-j-1) > cost:
                    raise ValueError((n, j, y))
    for n in range(2, 40):
        finite_gram(n)
    print("Count inequalities through n=9 and detector Gram identities through n=39 passed")


def exact():
    # Work modulo the cubic for z=cr. All denominators are positive at 0<z<3/10.
    z = sp.Symbol("z")
    rho, v = 1+z, 1-2*z*z
    cubic = 2*z*rho**2-1
    gamma = (v-(1-z)/rho)/v**2
    wnorm = 2*(1-1/(rho*v))+(rho**-2+2*z*z/v**3+2*z/(rho**2*v))/(1+2*z)**2
    tests = [gamma-(6*z**2+8*z)/7,
             gamma+wnorm-(2-1/(rho*v))**2-(124*z**2+202*z-74)/49]
    for expr in tests:
        numerator = sp.fraction(sp.cancel(expr))[0]
        if sp.rem(numerator, cubic, z) != 0:
            raise ValueError("incorrect reduction")
    t = F(3, 10)
    if not (2*t*(1+t)**2 > 1 and 124*t*t+202*t-74 < 0):
        raise ValueError("root interval")
    beta = F(1433, 500)
    for k, i, j, den in [(F(1), 359, 287, 650), (F(1, 2), 2191, 2791, 5018)]:
        x, y = F(i, den), F(j, den)
        margin = 1-k+beta*x-beta**2*(1-y)**2/(4*k)-F(47123, 50000)
        if x*x+y*y != F(1, 2) or margin <= 0:
            raise ValueError("classical certificate")
        print("Classical margin", margin)
    print("Exact cubic reductions and sign checks passed")


if __name__ == "__main__":
    stationary()
    counts()
    exact()
