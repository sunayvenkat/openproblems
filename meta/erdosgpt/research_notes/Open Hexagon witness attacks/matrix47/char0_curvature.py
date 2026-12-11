"""Check joint negative curvature at a stalled complex rank-47 ALS point."""
import json
from pathlib import Path

import char0_als as als
import numpy as np
from scipy.sparse.linalg import ArpackNoConvergence, LinearOperator, eigsh


HERE = Path(__file__).resolve().parent


def pack(factors):
    flat = factors.ravel()
    return np.concatenate((flat.real, flat.imag))


def unpack(vector):
    middle = len(vector) // 2
    return (vector[:middle] + 1j * vector[middle:]).reshape(47, 3, 16)


def contract(tensor, a, b, c):
    result = np.empty((47, 3, 16), dtype=np.complex128)
    result[:, 0] = np.einsum("abc,rb,rc->ra", tensor, b.conj(), c.conj(), optimize=True)
    result[:, 1] = np.einsum("abc,rc,ra->rb", tensor, c.conj(), a.conj(), optimize=True)
    result[:, 2] = np.einsum("abc,ra,rb->rc", tensor, a.conj(), b.conj(), optimize=True)
    return result


def gradient(factors):
    return contract(als.expansion(factors) - als.TARGET,
                    *factors.transpose(1, 0, 2))


def hessian_action(factors, residual, direction):
    a, b, c = factors.transpose(1, 0, 2)
    da, db, dc = direction.transpose(1, 0, 2)
    change = (np.einsum("ra,rb,rc->abc", da, b, c, optimize=True)
              + np.einsum("ra,rb,rc->abc", a, db, c, optimize=True)
              + np.einsum("ra,rb,rc->abc", a, b, dc, optimize=True))
    result = contract(change, a, b, c)
    for slot, (x, y) in enumerate(((b, c), (c, a), (a, b))):
        dx, dy = ((db, dc), (dc, da), (da, db))[slot]
        pattern = ("abc,rb,rc->ra", "abc,rc,ra->rb", "abc,ra,rb->rc")[slot]
        result[:, slot] += np.einsum(pattern, residual, dx.conj(), y.conj(), optimize=True)
        result[:, slot] += np.einsum(pattern, residual, x.conj(), dy.conj(), optimize=True)
    return result


if __name__ == "__main__":
    factors = np.load(HERE / "als_drop2_best.npz")["factors"]
    for _ in range(4000):
        factors[:, 0] = als.update(factors[:, 1], factors[:, 2])
        factors[:, 1] = als.update(factors[:, 2], factors[:, 0])
        factors[:, 2] = als.update(factors[:, 0], factors[:, 1])
        als.balance(factors)
    residual = als.expansion(factors) - als.TARGET
    rng = np.random.default_rng(470470)
    directions = [unpack(rng.normal(size=4512)) for _ in range(2)]
    for direction in directions:
        direction /= np.linalg.norm(direction)
    epsilon = 1e-6
    grad = gradient(factors)
    plus = np.linalg.norm(als.expansion(factors + epsilon * directions[0]) - als.TARGET)**2 / 2
    minus = np.linalg.norm(als.expansion(factors - epsilon * directions[0]) - als.TARGET)**2 / 2
    assert abs((plus - minus)/(2*epsilon) - np.vdot(grad, directions[0]).real) < 1e-7
    hv = hessian_action(factors, residual, directions[0])
    finite = (gradient(factors + epsilon*directions[0])
              - gradient(factors - epsilon*directions[0])) / (2*epsilon)
    assert np.linalg.norm(hv - finite) < 1e-6
    hu = hessian_action(factors, residual, directions[1])
    assert abs(np.vdot(directions[1], hv).real - np.vdot(hu, directions[0]).real) < 1e-8
    operator = LinearOperator((4512, 4512), dtype=np.float64,
                              matvec=lambda x: pack(hessian_action(factors, residual, unpack(x))))
    print(json.dumps({"residual_norm": float(np.linalg.norm(residual)),
                      "gradient_norm": float(np.linalg.norm(grad)),
                      "derivative_self_checks": "passed"}), flush=True)
    # Gauge directions give many zero modes; an iteration limit is inconclusive.
    try:
        values, vectors = eigsh(operator, k=1, which="SA", tol=1e-4,
                                maxiter=80, v0=pack(directions[0]))
        convergence = "converged numerically"
    except ArpackNoConvergence as error:
        values, vectors = error.eigenvalues, error.eigenvectors
        convergence = str(error)
    result = {"residual_norm": float(np.linalg.norm(residual)),
              "gradient_norm": float(np.linalg.norm(grad)),
              "smallest_numerical_hessian_eigenvalues": values.tolist(),
              "eigensolver_status": convergence,
              "derivative_self_checks": "passed",
              "prior_attempt": "2001 iterations, 0/3 eigenvectors converged",
              "scope": "One stalled deletion start; numerical only"}
    np.savez(HERE / "curvature_point.npz", factors=factors,
             eigenvalues=values, eigenvectors=vectors)
    (HERE / "curvature_results.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result), flush=True)
