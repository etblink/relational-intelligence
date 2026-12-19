"""Post-plan precision control. Keep the effective squared norm cap at 1."""
import json
from fractions import Fraction as F
from itertools import product

from check import fixtures, fit, verify, error
from reference import smallest_error

data = fixtures()
tol = F(1, 50)
for name in 'AD':
    data[name] = (*data[name][:2], F(1, 100))

out = {}
for key in ['P', 'PA', 'PD', 'PAD']:
    rows, costs, radii = zip(*(data[i] for i in key))
    minimum = smallest_error(rows, radii)
    w = fit(rows, radii, tol)
    verify(rows, radii, tol, w)
    out[key] = dict(cost=int(sum(costs)), minimum_error=str(minimum) if minimum is not None else None,
                    weights=None if w is None else list(map(str, w)))
    if (w is not None) != (key == 'PAD'):
        raise AssertionError(key)
    if w is not None:
        if w != (0, 1, 1) or error(w, radii) != tol:
            raise AssertionError(w)
        # Unit Y response forces w_P+w_D=1, zero X response forces w_A=1-2w_P.
        # Check adverse simultaneous readings as well as nominal change.
        if max(abs(sum(a*b for a,b in zip(w,corner)))
               for corner in product(*[(-r,r) for r in radii])) != tol:
            raise AssertionError('corner')
print(json.dumps(out, sort_keys=True, indent=2))
