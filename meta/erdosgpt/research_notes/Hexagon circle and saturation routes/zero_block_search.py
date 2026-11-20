"""One constrained zero-block curvature menu; no work runs on import."""
import argparse
from fractions import Fraction
from itertools import permutations
import json
from pathlib import Path
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / ".research-tools" / "python"))
import numpy as np
from scipy.optimize import minimize
import sympy as S
from higher_order import rational_three_block


def adjugate(matrix):
    return np.array([[(-1)**(i+j)*np.linalg.det(np.delete(np.delete(matrix, j, axis=0), i, axis=1))
                      for j in range(3)] for i in range(3)])


class Model:
    def __init__(self):
        self.u = np.array(rational_three_block().tolist(), dtype=complex)
        self.perms = np.array([p for p in permutations(range(4)) if p[3] != 3], dtype=int)
        self.inverse = np.argsort(self.perms, axis=1)
        coefficients = []
        for p in self.perms:
            i, j = int(np.flatnonzero(p == 3)[0]), int(p[3])
            sign = (-1)**sum(p[k] > p[l] for k in range(4) for l in range(k+1, 4))
            product = np.prod([self.u[k, p[k]] for k in range(3) if k != i])
            f = np.zeros((3, 3), dtype=complex)
            f[:, i] = -sign*product*self.u[:, j]/np.linalg.det(self.u)
            coefficients.append((f+f.conj().T)/2)
        self.coefficients = np.array(coefficients)
        self.calls = 0

    def unpack(self, coordinates):
        spectra = coordinates[:6]+1j*coordinates[6:12]
        v = coordinates[12:15]+1j*coordinates[15:18]
        return spectra[:3], spectra[3:], v

    def monomials(self, coordinates):
        a, b, v = self.unpack(coordinates)
        aa, bb = np.r_[a, 0], np.r_[b, 0]
        factors = aa[np.arange(4)][None, :]+bb[self.perms]
        values = np.prod(factors, axis=1)
        omitted = np.array([np.prod(np.delete(factors, i, axis=1), axis=1) for i in range(4)]).T
        derivative = np.c_[omitted[:, :3],
                           omitted[np.arange(18)[:, None], self.inverse[:, :3]]]
        return values, derivative, v

    def evaluate(self, coordinates):
        self.calls += 1
        values, derivative, v = self.monomials(coordinates)
        q = np.einsum("s,sij->ij", values, self.coefficients)
        real_q = (q+q.conj().T)/2
        weights = np.real(np.einsum("i,sij,j->s", np.conj(v), self.coefficients, v))
        spectral_gradient = -np.einsum("s,sj->j", weights, derivative)
        gradient = np.r_[np.real(spectral_gradient), -np.imag(spectral_gradient),
                         -2*np.real(real_q@v), -2*np.imag(real_q@v)]
        return -float(np.real(np.vdot(v, q@v))), gradient

    def exposure(self, coordinates, floor):
        values, derivative, _ = self.monomials(coordinates)
        jacobian = np.c_[np.real(derivative), -np.imag(derivative), np.zeros((18, 6))]
        return np.real(values)-floor, jacobian

    def norms(self, coordinates):
        values = np.array([np.dot(coordinates[:12], coordinates[:12])-6,
                           np.dot(coordinates[12:], coordinates[12:])-1])
        jacobian = np.zeros((2, 18))
        jacobian[0, :12], jacobian[1, 12:] = 2*coordinates[:12], 2*coordinates[12:]
        return values, jacobian

    def direct(self, coordinates, floor):
        a, b, v = self.unpack(coordinates)
        A, B = np.diag(a), self.u@np.diag(b)@self.u.conj().T
        q = B@adjugate(A+B)@A
        values, _, _ = self.monomials(coordinates)
        weighted = np.einsum("s,sij->ij", values, self.coefficients)
        error = float(np.max(np.abs(q-weighted)))
        assert error < 1e-9
        assert np.max(np.abs(q-q.T)) < 1e-9
        all_vertices = [np.prod([np.r_[a, 0][i]+np.r_[b, 0][p[i]] for i in range(4)])
                        for p in permutations(range(4))]
        eq = self.norms(coordinates)[0]
        return {
            "direct_Re_vQv": float(np.real(np.vdot(v, q@v))),
            "direct_Q_coefficient_error": error,
            "minimum_all_twentyfour_real_vertices": float(min(np.real(all_vertices))),
            "minimum_nonpreserving_real_vertex": float(min(np.real(values))),
            "maximum_absolute_real_nonpreserving_vertex": float(max(np.abs(np.real(values)))),
            "mean_squared_absolute_nonpreserving_vertex": float(np.mean(np.abs(values)**2)),
            "a_norm_squared": float(np.vdot(a, a).real),
            "b_norm_squared": float(np.vdot(b, b).real),
            "a_centered_variance": float(np.mean(np.abs(a-np.mean(a))**2)),
            "b_centered_variance": float(np.mean(np.abs(b-np.mean(b))**2)),
            "Q_transpose_symmetry_error": float(np.max(np.abs(q-q.T))),
            "search_floor": floor, "exposure_search_guard_min": float(min(np.real(values))-floor),
            "norm_equality_max_error": float(np.max(np.abs(eq))),
            "numerically_feasible": bool(min(np.real(values))-floor >= -1e-8 and
                                         np.max(np.abs(eq)) <= 1e-7),
        }


def initial(index):
    starts = [
        ([1, 2, 4], [1, 3, 5], [.20, -.15, .08], [-.12, .18, -.05], [1, 1j, 1+1j]),
        ([1, 3, 6], [5, 2, 1], [-.18, .07, .15], [.10, -.16, .04], [1+1j, 2-1j, -1+2j]),
        ([4, 1, 2], [3, 5, 1], [.15, .05, -.18], [-.13, .20, .04], [1, -1+1j, 2j]),
        ([2, 5, 1], [1, 4, 3], [-.12, .17, -.07], [.18, -.05, -.14], [2-1j, 1j, 1+1j]),
    ]
    am, bm, ap, bp, direction = starts[index]
    spectra = np.r_[np.array(am)*np.exp(1j*np.array(ap)),
                    np.array(bm)*np.exp(1j*np.array(bp))]
    spectra *= np.sqrt(6/np.vdot(spectra, spectra).real)
    v = np.array(direction, dtype=complex)
    v /= np.linalg.norm(v)
    return np.r_[spectra.real, spectra.imag, v.real, v.imag]


def selfcheck(model):
    checks = []
    for index in (0, 1):
        point = initial(index)
        value, gradient = model.evaluate(point)
        constraints, jacobian = model.exposure(point, 0)
        errors, constraint_errors = [], []
        for k in range(18):
            step = np.zeros(18)
            step[k] = 1e-6
            errors.append(abs(gradient[k]-(model.evaluate(point+step)[0] -
                                          model.evaluate(point-step)[0])/(2e-6)))
            constraint_errors.append(np.max(np.abs(jacobian[:, k] -
                (model.exposure(point+step, 0)[0]-model.exposure(point-step, 0)[0])/(2e-6))))
        assert max(errors) < 1e-6 and max(constraint_errors) < 1e-6
        direct = model.direct(point, 0)
        assert abs(value+direct["direct_Re_vQv"]) < 1e-10
        checks.append({"start": index, "objective_gradient_max_error": float(max(errors)),
                       "all_exposure_jacobian_max_error": float(max(constraint_errors)), **direct})
    # A singular M with nonzero adjugate; no inverse-M formula is used.
    a, b = np.ones(3), np.array([-1, 2, 3])
    singular = model.u@np.diag(b)@model.u.conj().T+np.diag(a)
    q = (singular-np.diag(a))@adjugate(singular)@np.diag(a)
    expected = -12*np.outer(model.u[:, 0], np.conj(model.u[:, 0]))
    assert np.max(np.abs(q-expected)) < 1e-10
    assert np.max(np.abs(q-q.T)) < 1e-10
    record = {"status": "PASS", "checks": checks, "singular_nonzero_adjugate_checked": True,
              "fixed_real_U_Q_complex_symmetric_checked": True}
    Path(__file__).with_name("zero_block_checks.json").write_text(json.dumps(record, indent=2)+"\n")
    print(json.dumps({"selfchecks": "PASS", "gradient_max_error":
                      max(c["objective_gradient_max_error"] for c in checks)}), flush=True)
    return record


def exact_candidate(coordinates):
    attempts = []
    for denominator in (100, 1000, 10000, 1000000):
        c = [S.Rational(Fraction(float(v)).limit_denominator(denominator)) for v in coordinates]
        spectra = [c[i]+S.I*c[6+i] for i in range(6)]
        a, b = spectra[:3]+[S.Integer(0)], spectra[3:]+[S.Integer(0)]
        v = S.Matrix([c[12+i]+S.I*c[15+i] for i in range(3)])
        u3 = rational_three_block()
        A, B3 = S.diag(*a), u3*S.diag(*b[:3])*u3.H
        M = S.diag(*a[:3])+B3
        q = (B3*M.adjugate()*S.diag(*a[:3])).applyfunc(S.cancel)
        qform = S.cancel(S.re((v.H*q*v)[0]))
        perms = list(permutations(range(4)))
        vertices = [S.cancel(S.prod(a[i]+b[p[i]] for i in range(4))) for p in perms]
        exposure = [S.cancel(S.re(z)) for z in vertices]
        item = {"denominator_limit": denominator, "exact_Re_vQv": str(qform),
                "minimum_real_vertex": str(min(exposure))}
        attempts.append(item)
        item["exact_origin_exposed"] = bool(min(exposure) >= 0)
        if qform >= 0:
            continue
        K = S.zeros(4)
        K[:3, 3], K[3, :3] = v, -v.H
        B0 = S.diag(B3, 0)
        for power in range(1, 41):
            delta = S.Rational(1, 2**power)
            W = ((S.eye(4)+delta*K)*(S.eye(4)-delta*K).inv()).applyfunc(S.cancel)
            assert (W.H*W).applyfunc(S.cancel) == S.eye(4)
            B = (W*B0*W.H).applyfunc(S.cancel)
            actual_det = S.cancel((A+B).det(method="domain-ge"))
            actual_score = S.cancel(-S.re(actual_det))
            scores = [-x for x in exposure]
            margin = actual_score-max(scores)
            if margin > 0:
                assert (A*A.H-A.H*A).applyfunc(S.cancel) == S.zeros(4)
                assert (B*B.H-B.H*B).applyfunc(S.cancel) == S.zeros(4)
                certificate = {
                    "full_counterexample_exactly_verified": True, "delta": str(delta),
                    "spectra_a": list(map(str, a)), "spectra_b": list(map(str, b)),
                    "direction_v": list(map(str, v)), "support_zeta": "-1",
                    "target_determinant": str(actual_det), "exact_margin": str(margin),
                    "all_twentyfour_vertex_scores": list(map(str, scores)),
                    "unitary_W": [[str(z) for z in row] for row in W.tolist()],
                    "attempts": attempts, "exact_normality_verified": True,
                }
                Path(__file__).with_name("zero_block_counterexample.json").write_text(
                    json.dumps(certificate, indent=2)+"\n", encoding="utf-8")
                return certificate
        item["finite_delta"] = "not certified in the fixed forty-value menu"
    return {"full_counterexample_exactly_verified": False, "attempts": attempts}


def run():
    model = Model()
    checks = selfcheck(model)
    began, cases = time.monotonic(), []
    deadline = began+90
    for index, floor in enumerate((1e-4, 1e-4, 0, 0)):
        if time.monotonic() >= deadline:
            break
        start = initial(index)
        assert model.direct(start, floor)["numerically_feasible"]
        best = {"value": model.evaluate(start)[0], "coordinates": start.copy()}

        def objective(point):
            if time.monotonic() >= deadline:
                raise TimeoutError("ninety-second overall cap")
            value, gradient = model.evaluate(point)
            eq = model.norms(point)[0]
            if value > best["value"] and min(model.exposure(point, floor)[0]) >= -1e-8 and \
                    np.max(np.abs(eq)) <= 1e-7:
                best.update(value=value, coordinates=point.copy())
            return -value, -gradient

        before, case_began = model.calls, time.monotonic()
        try:
            result = minimize(objective, start, jac=True, method="SLSQP",
                              bounds=[(-np.sqrt(6), np.sqrt(6))]*12+[(-1, 1)]*6,
                              constraints=[
                                  {"type": "ineq", "fun": lambda p: model.exposure(p, floor)[0],
                                   "jac": lambda p: model.exposure(p, floor)[1]},
                                  {"type": "eq", "fun": lambda p: model.norms(p)[0],
                                   "jac": lambda p: model.norms(p)[1]}],
                              options={"maxiter": 400, "ftol": 1e-12})
            status = {"optimizer_status": int(result.status), "optimizer_success": bool(result.success),
                      "optimizer_message": str(result.message), "iterations": int(result.nit),
                      "final_point": model.direct(result.x, floor)}
        except TimeoutError:
            status = {"optimizer_status": "overall_time_cap", "optimizer_success": False}
        record = {"case": index, "search_floor": floor, **status,
                  "best_feasible_point": model.direct(best["coordinates"], floor),
                  "best_feasible_coordinates": list(map(float, best["coordinates"])),
                  "evaluations": model.calls-before, "elapsed_seconds": time.monotonic()-case_began}
        if record["best_feasible_point"]["direct_Re_vQv"] < -1e-10:
            record["exact_reconstruction"] = exact_candidate(best["coordinates"])
        cases.append(record)
        saved = {"cases": cases, "unvisited_cases": list(range(index+1, 4)), "checks": checks,
                 "cap_seconds": 90, "maxiter_per_case": 400, "elapsed_seconds": time.monotonic()-began,
                 "negative_numerical_reconstruction_trigger": -1e-10,
                 "full_counterexample_exactly_verified": any(
                     c.get("exact_reconstruction", {}).get("full_counterexample_exactly_verified", False)
                     for c in cases)}
        Path(__file__).with_suffix(".json").write_text(json.dumps(saved, indent=2)+"\n")
        print(json.dumps({"case": index, "status": record["optimizer_status"],
                          "best_feasible_Re_vQv": record["best_feasible_point"]["direct_Re_vQv"],
                          "vertex_min": record["best_feasible_point"]["minimum_nonpreserving_real_vertex"],
                          "elapsed_seconds": record["elapsed_seconds"]}), flush=True)
        if saved["full_counterexample_exactly_verified"]:
            break
    return saved


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    parser.add_argument("--search", action="store_true")
    args = parser.parse_args()
    if args.check:
        selfcheck(Model())
    if args.search:
        run()
