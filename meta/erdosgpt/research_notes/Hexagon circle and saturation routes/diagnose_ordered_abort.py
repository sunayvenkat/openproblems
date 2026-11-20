"""Replay only the previously aborted ordered start and save its failing trial."""
import json
from pathlib import Path
import time

import numpy as np
from scipy.optimize import minimize
import search_circle_faces as search
from search_circle_faces import Model, PAIRS, PERMS, STARTS, spectral_data


def original_normalization(products, dproducts, orientation):
    """Retain the pre-recovery semantics for this historical abort replay."""
    anchor = products[0]
    if abs(anchor) < 1e-14:
        raise FloatingPointError("zero support anchor on a rejected trial")
    zeta = orientation*np.conj(anchor)/abs(anchor)
    dzeta = orientation*(np.conj(dproducts[:, 0])/abs(anchor) -
             np.conj(anchor)*np.real(np.conj(anchor)*dproducts[:, 0])/abs(anchor)**3)
    scale = np.sqrt(np.mean(np.abs(products)**2))
    dscale = np.real(np.sum(np.conj(products)[None, :]*dproducts, axis=1))/(24*scale)
    return zeta, dzeta, scale, dscale


def main():
    began = time.monotonic()
    current_normalization = search.normalization
    search.normalization = original_normalization
    model = Model("ordered")
    failure = {}

    def evaluate(x):
        try:
            return model.calculate(x)
        except FloatingPointError as exc:
            a, c, _, _, points, _ = spectral_data("ordered", x)
            factors = a[None, :]-c[PERMS]
            products = np.prod(factors, axis=1)
            gaps = [abs(point[i]-point[j])**2 for point in points for i, j in PAIRS]
            failure.update(message=str(exc), coordinates=x.tolist(),
                           anchor_real=float(products[0].real), anchor_imag=float(products[0].imag),
                           anchor_magnitude=float(abs(products[0])),
                           rms_product_scale=float(np.sqrt(np.mean(abs(products)**2))),
                           minimum_squared_point_gap=float(min(gaps)),
                           diagonal_factor_magnitudes=abs(factors[0]).tolist())
            raise

    def objective(x):
        value = evaluate(x)
        return -value["objective"], -value["gradient"]

    try:
        result = minimize(objective, STARTS["ordered"], jac=True, method="SLSQP",
            bounds=[(-4, 4)]*7+[(1.02, 20)]+[(.04, .96)]*2,
            constraints={"type": "ineq",
                         "fun": lambda x: evaluate(x)["constraints"],
                         "jac": lambda x: evaluate(x)["jacobian"]},
            options={"maxiter": 250, "ftol": 2e-11, "disp": False})
        raise AssertionError("Expected the saved abort, got "+str(result.message))
    except FloatingPointError:
        assert failure and failure["anchor_magnitude"] < 1e-14
        assert failure["minimum_squared_point_gap"] < .015**2
    finally:
        search.normalization = current_normalization
    failure.update(status="REPRODUCED", elapsed_seconds=time.monotonic()-began,
                   scope="One diagnostic replay of the original ordered start; no new start")
    Path(__file__).with_name("circle_ordered_abort_diagnosis.json").write_text(
        json.dumps(failure, indent=2)+"\n", encoding="utf-8")
    print(json.dumps(failure, indent=2), flush=True)


if __name__ == "__main__":
    main()
