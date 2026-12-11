"""One-linear-factor Rayleigh minimization on the actual Marcus domain."""
import argparse
import importlib.util
import json
from pathlib import Path
import time

spec = importlib.util.spec_from_file_location(
    "interpolation", Path(__file__).with_name("marcus-gaussian-interpolation.py"))
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
np, la, permanent = old.np, old.la, old.base.permanent


def block_forms(pol, vectors, m, k):
    return np.stack([pol.product(vectors[i*k:(i+1)*k]) for i in range(m)])


def value(pol, vectors, m, k):
    forms = block_forms(pol, vectors, m, k)
    f = pol.product(vectors)
    return np.vdot(f, f).real / permanent(forms.conj() @ forms.T).real


def pencil(pol, vectors, m, k, index):
    block = index // k
    group = [j for j in range(block*k, (block+1)*k) if j != index]
    full = pol.product(np.delete(vectors, index, axis=0))
    mf = old.multiplier(pol, full, m*k - 1)
    numerator = mf.conj().T @ mf
    mh = old.multiplier(pol, pol.product(vectors[group]), k - 1)
    other = np.delete(block_forms(pol, vectors, m, k), block, axis=0)
    gram = other.conj() @ other.T
    denominator = permanent(gram).real * (mh.conj().T @ mh)
    restricted = other @ mh.conj()
    for i in range(m-1):
        for j in range(m-1):
            minor = np.delete(np.delete(gram, i, axis=0), j, axis=1)
            denominator += permanent(minor) * np.outer(restricted[j], restricted[i].conj())
    for matrix in (numerator, denominator):
        assert la.norm(matrix - matrix.conj().T) < 1e-8 * max(1, la.norm(matrix))
    return ((numerator + numerator.conj().T) / 2,
            (denominator + denominator.conj().T) / 2)


def run(m, k, r, restarts, cycles, seed, orthogonal):
    start = time.time()
    rng = np.random.default_rng(seed)
    pol = old.base.Polynomials(r, 1, m*k)

    def random_vectors():
        vectors = rng.normal(size=(m*k, r)) + 1j*rng.normal(size=(m*k, r))
        if orthogonal:
            for block in range(m):
                q, _ = la.qr(vectors[block*k:(block+1)*k].T, mode="economic")
                vectors[block*k:(block+1)*k] = q.T
        return vectors / la.norm(vectors, axis=1)[:, None]

    check = random_vectors()
    p, d = pencil(pol, check, m, k, 0)
    quotient = (np.vdot(check[0], p @ check[0]) /
                np.vdot(check[0], d @ check[0])).real
    direct = value(pol, check, m, k)
    gram = check.conj() @ check.T
    forms = block_forms(pol, check, m, k)
    independent = permanent(gram).real / permanent(forms.conj() @ forms.T).real
    assert abs(quotient - direct) < 1e-9 * direct
    assert abs(independent - direct) < 1e-9 * direct
    print(json.dumps({"self_check": "pencil, Fock product and original Gram permanent agree",
                      "m": m, "k": k, "rank": r, "orthogonal": orthogonal}), flush=True)
    best, witness, minima = float("inf"), None, []
    for trial in range(restarts):
        vectors = random_vectors()
        previous = value(pol, vectors, m, k)
        for cycle in range(cycles):
            for index in rng.permutation(m*k):
                p, d = pencil(pol, vectors, m, k, index)
                space = np.eye(r, dtype=complex)
                if orthogonal:
                    group = [j for j in range(index//k*k, (index//k+1)*k) if j != index]
                    space = la.null_space(vectors[group].conj())
                ps, ds = space.conj().T @ p @ space, space.conj().T @ d @ space
                _, eigenvectors = la.eigh(ps, ds, subset_by_index=(0, 0), driver="gvx")
                v = space @ eigenvectors[:, 0]
                vectors[index] = v / la.norm(v)
            result = value(pol, vectors, m, k)
            assert result <= previous + 1e-8 * max(1, previous)
            if abs(result - previous) < 1e-11:
                break
            previous = result
        minima.append(result)
        if result < best:
            best = result
            witness = np.stack((vectors.real, vectors.imag), axis=-1).tolist()
            print(json.dumps({"trial": trial, "ratio": best, "cycle": cycle}), flush=True)
        if best < 1 - 1e-7:
            break
    if orthogonal:
        assert all(la.norm(vectors[i*k:(i+1)*k].conj() @ vectors[i*k:(i+1)*k].T - np.eye(k))
                   < 1e-8 for i in range(m))
    output = {"m": m, "k": k, "rank": r, "seed": seed,
              "orthogonal": orthogonal, "best": best, "vectors": witness,
              "minima": minima, "seconds": time.time() - start,
              "scope": "Numerical finite search in split forms; only a strict exact violation would settle Marcus."}
    path = Path(f"marcus-split-spectral-{m}-{k}-{r}-{int(orthogonal)}-{seed}.json")
    path.write_text(json.dumps(output, indent=2))
    print(json.dumps({"file": str(path), "best": best, "seconds": output["seconds"]}), flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    for name in ("m", "k", "r"):
        parser.add_argument(name, type=int)
    parser.add_argument("--restarts", type=int, default=100)
    parser.add_argument("--cycles", type=int, default=40)
    parser.add_argument("--seed", type=int, default=131126)
    parser.add_argument("--orthogonal", action="store_true")
    args = parser.parse_args()
    assert min(args.m, args.k, args.r) >= 2
    assert not args.orthogonal or args.r >= args.k
    run(args.m, args.k, args.r, args.restarts, args.cycles, args.seed, args.orthogonal)
