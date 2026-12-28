"""Test the first-report Gram identity by two finite constructions."""
import numpy as np

c = 2**-0.5
a, b = np.array([1., 0.]), np.array([c, c])


def check(n, false_alarm):
    # Uniformly sample the position by direct sum. The report at arrival
    # one is ineligible and the receiver parks that first input intact.
    rng = np.random.default_rng(838)
    rotations = []
    for _ in range(1, n):
        z = rng.normal(size=(4, 4)) + 1j*rng.normal(size=(4, 4))
        if not false_alarm:
            z[:, 0] = [1, 0, 0, 0]
        rotations.append(np.linalg.qr(z)[0])

    # prefix[i][j] is the pre-i silent vector for a flip at j.
    # A click leaves a qubit behind, so the Gram need not have rank one.
    prefix = {1: {j: np.ones(1) for j in range(1, n+2)}}
    effects = {}
    for i in range(1, n+1):
        prefix[i+1] = {}
        branches = []
        for j in range(1, n+2):
            z = np.kron(prefix[i][j], b if j <= i else a)
            if i > 1:
                z = rotations[i-2] @ z
                branches.append(z[2:])
            prefix[i+1][j] = z[:2]
        if i > 1:
            clicks = np.stack(branches, axis=1)
            suffix = np.arange(1, n+2).clip(min=i+1)
            effects[i] = (clicks.conj().T @ clicks) * c**np.abs(np.subtract.outer(suffix, suffix))
    end = np.stack(list(prefix[n+1].values()), axis=1)
    effects[n+1] = end.conj().T @ end

    def close(x, y):
        np.testing.assert_allclose(x, y, atol=1e-12, rtol=0)

    close(sum(effects.values()), c**np.abs(np.subtract.outer(np.arange(n+1), np.arange(n+1))))
    K = np.zeros((2*n+1, 2*n+1), complex)
    for h, mat in effects.items():
        ids = n+h-np.arange(1, n+1)
        K[np.ix_(ids, ids)] += mat[:-1, :-1]/n
    close(np.trace(K), 1)
    for k in range(n+1):
        close(np.trace(K, offset=k), (1-k/n)*c**k)
    negative = np.trace(K[:n, :n]).real
    assert -1e-12 <= negative <= 1-effects[n+1][-1, -1].real+1e-12
    if false_alarm:
        assert negative > 1e-4
    else:
        close(negative, 0)

    direct = np.zeros((n, n), complex)
    for i in range(1, n+1):
        v = np.stack([prefix[i][i-k] for k in range(i)], axis=1)
        direct[:i, :i] += v.conj().T @ v/n
    tails = np.array([[np.trace(K[n+k:, n+l:]) for l in range(n)] for k in range(n)])
    surplus = np.zeros_like(tails)
    surplus[1:, 1:] = effects[n+1][n-1:0:-1, n-1:0:-1]/n
    close(direct, tails-surplus)
    assert np.linalg.norm(direct-tails) > 1e-12
    print(f"n={n}, negative mass={negative:.6g}, prefix Gram verified")


if __name__ == "__main__":
    for size in (4, 9):
        for noisy in (True, False):
            check(size, noisy)
