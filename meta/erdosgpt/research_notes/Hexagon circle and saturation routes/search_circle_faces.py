"""One capped three-start continuation of certified circle faces."""
import argparse
import json
from pathlib import Path
import sys
import time

import numpy as np
from scipy.optimize import minimize
from itertools import combinations, permutations


PERMS = np.array(list(permutations(range(4))), dtype=int)
KEEP = np.array([set(p[:2]) == {0, 1} for p in PERMS])
PAIRS = list(combinations(range(4), 2))
N = 10
NORMALIZATION_CUTOFF = 1e-12
STARTS = {
    "crossing": np.array([4, 2, 3, 4, 5, 1, 1.25, 1, .5, .5]),
    "ordered": np.array([1/5, 2/5, 1/10, 7/9, 9/8, 1/2, 12/19, 10, .5, 2/3]),
    # Rotate the exact nested example by conjugate(c_inner,1), fixing it at 1.
    "nested": np.array([-8/21, 12/19, 20/99, 15/49, 40/97,
                         -20/103, -5/51, 2, .5, 2/3]),
}


def unit(t):
    return (1+1j*t)/(1-1j*t)


def unit_derivative(t):
    return 2j/(1-1j*t)**2


def rotation(t):
    d = 1+t*t
    u = np.array([[1-t*t, -2*t], [2*t, 1-t*t]])/d
    derivative = np.array([[-4*t, -2*(1-t*t)], [2*(1-t*t), -4*t]])/(d*d)
    return u, derivative


def adj2(a):
    return np.array([[a[1, 1], -a[0, 1]], [-a[1, 0], a[0, 0]]])


def raw_matrix(a1, b1, a2, b2):
    """Polynomial second coefficient, before taking a support functional."""
    h1, h2 = a1+b1, a2+b2
    c1, c2 = adj2(h1), adj2(h2)
    d1, d2 = np.linalg.det(h1), np.linalg.det(h2)
    eye, k = np.eye(2), np.kron
    return (d2*k(b2.T, c1) - d2*k(eye, (b1@c1+c1@b1)/2)
            + d1*k(c2.T, b1) - d1*k(((b2@c2+c2@b2)/2).T, eye)
            - k((b2@c2@b2).T, c1) + k((b2@c2).T, b1@c1)
            + k((c2@b2).T, c1@b1) - k(c2.T, b1@c1@b1))


def normalization(products, dproducts, orientation):
    """Extend only below bounds excluded by the existing point-gap guards."""
    anchor = products[0]
    magnitude = abs(anchor)
    denominator = max(magnitude, NORMALIZATION_CUTOFF)
    zeta = orientation*np.conj(anchor)/denominator
    dzeta = orientation*np.conj(dproducts[:, 0])/denominator
    if magnitude > NORMALIZATION_CUTOFF:
        dzeta -= (orientation*np.conj(anchor)*
                  np.real(np.conj(anchor)*dproducts[:, 0])/magnitude**3)
    raw_scale = np.sqrt(np.mean(np.abs(products)**2))
    scale = max(raw_scale, NORMALIZATION_CUTOFF)
    dscale = np.zeros(len(dproducts))
    if raw_scale > NORMALIZATION_CUTOFF:
        dscale = np.real(np.sum(np.conj(products)[None, :]*dproducts, axis=1))/(24*raw_scale)
    return zeta, dzeta, scale, dscale


def spectral_data(kind, x):
    a, c = np.zeros(4, complex), np.zeros(4, complex)
    da, dc = np.zeros((N, 4), complex), np.zeros((N, 4), complex)
    if kind == "crossing":
        z, dz = unit(x[7]), unit_derivative(x[7])
        a[:] = [1, x[0], z*x[3], z*x[4]]
        c[:] = [x[1], x[2], z*x[5], z*x[6]]
        da[0, 1] = 1
        dc[1, 0] = dc[2, 1] = 1
        da[3, 2] = da[4, 3] = z
        dc[5, 2] = dc[6, 3] = z
        da[7, 2:] = dz*x[[3, 4]]
        dc[7, 2:] = dz*x[[5, 6]]
        points = [np.array([1, x[0], x[1], x[2]], complex),
                  np.array([x[3], x[4], x[5], x[6]], complex)]
        dpoints = [np.zeros((N, 4), complex), np.zeros((N, 4), complex)]
        dpoints[0][0, 1] = dpoints[0][1, 2] = dpoints[0][2, 3] = 1
        for k in range(4):
            dpoints[1][k+3, k] = 1
    else:
        a[:] = [unit(x[0]), unit(x[1]), x[7]*unit(x[3]), x[7]*unit(x[4])]
        c[:] = [1, unit(x[2]), x[7]*unit(x[5]), x[7]*unit(x[6])]
        for k, j in ((0, 0), (1, 1), (3, 2), (4, 3)):
            da[k, j] = unit_derivative(x[k])*(x[7] if j >= 2 else 1)
        for k, j in ((2, 1), (5, 2), (6, 3)):
            dc[k, j] = unit_derivative(x[k])*(x[7] if j >= 2 else 1)
        da[7, 2:] = [unit(x[3]), unit(x[4])]
        dc[7, 2:] = [unit(x[5]), unit(x[6])]
        points = [np.array([a[0], a[1], c[0], c[1]]),
                  np.array([unit(x[3]), unit(x[4]), unit(x[5]), unit(x[6])])]
        dpoints = [np.zeros((N, 4), complex), np.zeros((N, 4), complex)]
        for k, j in ((0, 0), (1, 1), (2, 3)):
            dpoints[0][k, j] = unit_derivative(x[k])
        for k in range(4):
            dpoints[1][k+3, k] = unit_derivative(x[k+3])
    return a, c, da, dc, points, dpoints


class Model:
    def __init__(self, kind):
        self.kind = kind
        self.orientation = 1
        self.cache = None
        first = self.calculate(STARTS[kind], derivatives=False)
        self.orientation = -1 if np.all(first["support"][~KEEP] > 0) else 1
        self.cache = None
        assert np.all(self.calculate(STARTS[kind], derivatives=False)["support"][~KEEP] < 0)
        self.cache = None

    def calculate(self, x, derivatives=True):
        if self.cache is not None and derivatives and np.array_equal(x, self.cache[0]):
            return self.cache[1]
        a, c, da, dc, points, dpoints = spectral_data(self.kind, x)
        factors = a[None, :]-c[PERMS]
        products = np.prod(factors, axis=1)
        dproducts = np.zeros((N, 24), complex)
        for i in range(4):
            omitted = np.prod(np.delete(factors, i, axis=1), axis=1)
            dproducts += (da[:, i, None]-dc[:, PERMS[:, i]])*omitted
        zeta, dzeta, scale, dscale = normalization(products, dproducts, self.orientation)
        support = np.imag(zeta*products)/scale
        dsupport = np.imag(dzeta[:, None]*products+zeta*dproducts)/scale
        dsupport -= dscale[:, None]*support/scale
        blocks, dblocks = [], []
        for j in range(2):
            u, du = rotation(x[8+j])
            aa, cc = a[2*j:2*j+2], c[2*j:2*j+2]
            du_all = np.zeros((N, 2, 2))
            du_all[8+j] = du
            aa_derivative = np.array([np.diag(row[2*j:2*j+2]) for row in da])
            bb = -u@np.diag(cc)@u.T
            bb_derivative = np.array([
                -du_all[k]@np.diag(cc)@u.T-u@np.diag(dc[k, 2*j:2*j+2])@u.T
                -u@np.diag(cc)@du_all[k].T for k in range(N)])
            blocks.extend([np.diag(aa), bb])
            dblocks.extend([aa_derivative, bb_derivative])
        raw = raw_matrix(*blocks)
        supported = zeta*raw
        matrix = (supported-supported.conj().T)/(2j*scale)
        eigenvalues, eigenvectors = np.linalg.eigh(matrix)
        vector = eigenvectors[:, -1]
        gradient = np.zeros(N)
        if derivatives:
            # raw_matrix is a degree-four polynomial in its four block inputs.
            # This four-sample interpolation extracts its directional linear
            # coefficient exactly in algebra; it is not a small-step difference.
            for k in range(N):
                step = 1/8
                values = [raw_matrix(*(block+t*step*derivative[k]
                                      for block, derivative in zip(blocks, dblocks)))
                          for t in (1, -1, 2, -2)]
                draw = (8*(values[0]-values[1])-(values[2]-values[3]))/(12*step)
                dm = dzeta[k]*raw+zeta*draw
                dm = (dm-dm.conj().T)/(2j*scale)-matrix*dscale[k]/scale
                gradient[k] = np.real(vector.conj()@dm@vector)
        gaps, dgaps = [], []
        for point, dp in zip(points, dpoints):
            for i, j in PAIRS:
                difference = point[i]-point[j]
                gaps.append(abs(difference)**2-.015**2)
                dgaps.append(2*np.real(np.conj(difference)*(dp[:, i]-dp[:, j])))
        constraints = np.r_[-support[~KEEP]-1e-6, gaps]
        jacobian = np.vstack([-dsupport[:, ~KEEP].T, dgaps])
        result = {"objective": float(eigenvalues[-1]), "gradient": gradient,
                  "eigenvalues": eigenvalues, "matrix": matrix, "eigenvector": vector,
                  "constraints": constraints, "jacobian": jacobian,
                  "support": support, "zeta": zeta, "scale": scale,
                  "spectra_a": a, "spectra_c": c}
        if derivatives:
            self.cache = (x.copy(), result)
        return result


def selfcheck(kinds=None, output_name="circle_search_checks.json"):
    checks = []
    folder = Path(__file__).parent
    import sympy as sp
    files = {"crossing": "crossing_circle_curvature.json",
             "ordered": "concentric_circle_curvature.json", "nested": "concentric_circle_nested.json"}
    for kind in STARTS if kinds is None else kinds:
        x = STARTS[kind]
        model = Model(kind)
        value = model.calculate(x)
        numeric_gradient, numeric_jacobian = [], []
        vector = value["eigenvector"]
        for k in range(N):
            step = np.zeros(N)
            step[k] = 2e-6
            plus, minus = model.calculate(x+step, False), model.calculate(x-step, False)
            # At a repeated top eigenvalue lambda_max is not differentiable.
            # Check the selected eigenvector's exact Rayleigh derivative;
            # this also equals the top-eigenvalue gradient when simple.
            numeric_gradient.append(np.real(vector.conj() @
                (plus["matrix"]-minus["matrix"]) @ vector)/(4e-6))
            numeric_jacobian.append((plus["constraints"]-minus["constraints"])/(4e-6))
        gradient_error = float(np.max(np.abs(value["gradient"]-numeric_gradient)))
        constraint_error = float(np.max(np.abs(value["jacobian"]-np.array(numeric_jacobian).T)))
        assert gradient_error < 2e-6 and constraint_error < 2e-6
        source = json.loads((folder/files[kind]).read_text())
        key = "curvature_matrix_column_major" if kind == "crossing" else "curvature_matrix"
        exact = np.array([[complex(sp.sympify(v)) for v in row] for row in source[key]])
        magnitude = 1 if kind == "crossing" else abs(complex(sp.sympify(source["support_multiplier"])))
        error = float(np.max(np.abs(value["matrix"]-exact/(magnitude*value["scale"]))))
        assert error < 2e-10
        assert np.max(np.abs(value["support"][KEEP])) < 1e-12
        assert np.min(value["constraints"]) > 0
        checks.append({"kind": kind, "selected_eigenvector_rayleigh_gradient_max_error": gradient_error,
                       "constraint_jacobian_max_error": constraint_error,
                       "exact_saved_matrix_comparison_error": error,
                       "initial_eigenvalues": value["eigenvalues"].tolist(),
                       "top_eigenvalue_gap": float(value["eigenvalues"][-1]-value["eigenvalues"][-2]),
                       "repeated_eigenvalue_uses_selected_rayleigh_subgradient": bool(
                           value["eigenvalues"][-1]-value["eigenvalues"][-2] < 1e-10),
                       "initial_minimum_constraint": float(np.min(value["constraints"]))})
    record = {"status": "PASS", "checks": checks}
    Path(__file__).with_name(output_name).write_text(
        json.dumps(record, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(record, indent=2), flush=True)
    return checks


def recovery_selfcheck():
    checks = selfcheck(["ordered"], "circle_search_ordered_recovery_checks.json")
    folder = Path(__file__).parent
    diagnosed = json.loads((folder/"circle_ordered_abort_diagnosis.json").read_text())
    value = Model("ordered").calculate(np.array(diagnosed["coordinates"]))
    for key in ("matrix", "gradient", "constraints", "jacobian", "support"):
        assert np.all(np.isfinite(value[key]))
    assert np.min(value["constraints"]) < -1e-4
    products = np.zeros(24, complex)
    differential = np.full((1, 24), 1e-14+2e-14j)
    zeta, dzeta, scale, dscale = normalization(products, differential, 1)
    step = 1e-3
    plus = normalization(products+step*differential[0], differential, 1)
    minus = normalization(products-step*differential[0], differential, 1)
    assert abs((plus[0]-minus[0])/(2*step)-dzeta[0]) < 1e-14
    assert scale == NORMALIZATION_CUTOFF and dscale[0] == 0
    assert (plus[2]-minus[2])/(2*step) == 0 and zeta == 0
    lower_anchor = (.015**2-1e-8)**2
    assert NORMALIZATION_CUTOFF < lower_anchor/np.sqrt(24)
    output = folder/"circle_search_ordered_recovery_checks.json"
    record = json.loads(output.read_text())
    record.update(zero_anchor_rejected_trial_finite=True,
                  active_floor_piecewise_derivatives_checked=True,
                  normalization_cutoff=NORMALIZATION_CUTOFF,
                  tolerated_feasible_anchor_lower_bound=lower_anchor,
                  tolerated_feasible_scale_lower_bound=lower_anchor/np.sqrt(24))
    output.write_text(json.dumps(record, indent=2)+"\n", encoding="utf-8")
    return checks


def run(ordered_recovery=False):
    checks = recovery_selfcheck() if ordered_recovery else selfcheck()
    kinds = ["ordered"] if ordered_recovery else list(STARTS)
    cap = 70 if ordered_recovery else 75
    began, cases = time.monotonic(), []
    deadline = began+cap
    output = Path(__file__).with_name("circle_search_ordered_recovery.json" if ordered_recovery
                                    else "circle_search_results.json")
    for kind in kinds:
        start = STARTS[kind]
        if time.monotonic() >= deadline:
            break
        model = Model(kind)
        best = {"objective": -float("inf"), "x": start.copy()}

        def evaluate(x):
            if time.monotonic() >= deadline:
                raise TimeoutError(str(cap)+"-second overall optimization cap")
            value = model.calculate(x)
            if np.min(value["constraints"]) >= -1e-8 and value["objective"] > best["objective"]:
                best.update(objective=value["objective"], x=x.copy())
            return value

        def fun(x):
            value = evaluate(x)
            return -value["objective"], -value["gradient"]

        def constraints(x):
            return evaluate(x)["constraints"]

        def jacobian(x):
            return evaluate(x)["jacobian"]

        bounds = ([(-8, 8)]*7+[(.05, 5)] if kind == "crossing"
                  else [(-4, 4)]*7+[(1.02, 20)])
        bounds += [(.04, .96)]*2
        case_began = time.monotonic()
        try:
            result = minimize(fun, start, jac=True, method="SLSQP", bounds=bounds,
                constraints={"type": "ineq", "fun": constraints, "jac": jacobian},
                options={"maxiter": 250, "ftol": 2e-11, "disp": False})
            endpoint = model.calculate(result.x)
            status = {"optimizer_status": int(result.status), "optimizer_success": bool(result.success),
                      "optimizer_message": str(result.message), "iterations": int(result.nit),
                      "endpoint_objective": endpoint["objective"],
                      "endpoint_minimum_constraint": float(np.min(endpoint["constraints"]))}
        except (TimeoutError, FloatingPointError) as exc:
            status = {"optimizer_status": type(exc).__name__, "optimizer_success": False,
                      "optimizer_message": str(exc)}
        value = model.calculate(best["x"])
        case = {"kind": kind, **status, "best_feasible_objective": best["objective"],
                "best_coordinates": best["x"].tolist(),
                "best_minimum_constraint": float(np.min(value["constraints"])),
                "best_supported_eigenvalues": value["eigenvalues"].tolist(),
                "best_eigenvector": [[float(v.real), float(v.imag)] for v in value["eigenvector"]],
                "all_twentyfour_support_values": value["support"].tolist(),
                "elapsed_seconds": time.monotonic()-case_began}
        cases.append(case)
        record = {"selfchecks": checks, "fixed_starts": kinds, "cases": cases,
                  "overall_optimization_cap_seconds": cap, "iterations_per_case": 250,
                  "elapsed_seconds": time.monotonic()-began,
                  "scope": "Local constrained curvature search only; floating positivity is not a counterexample"}
        if ordered_recovery:
            record["normalization_cutoff"] = NORMALIZATION_CUTOFF
            record["original_abort_record"] = "circle_search_results_initial.json"
        output.write_text(json.dumps(record, indent=2)+"\n", encoding="utf-8")
        print(json.dumps(case), flush=True)
        if best["objective"] > 1e-8:
            print("POSITIVE_FLOATING_CURVATURE_REQUIRES_EXACT_RECONSTRUCTION", flush=True)
            break
    return cases


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--search", action="store_true")
    parser.add_argument("--recover-ordered", action="store_true")
    args = parser.parse_args()
    if args.check:
        selfcheck()
    if args.search:
        run()
    if args.recover_ordered:
        run(ordered_recovery=True)
