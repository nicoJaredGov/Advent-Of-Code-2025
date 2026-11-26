import os
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds
from utils import timer_wrapper

@timer_wrapper
def sol2(file_name: str) -> int:
    file_path = os.path.abspath(f'{os.path.dirname(__file__)}/{file_name}')
    with open(file_path, mode="r") as file:
        lines = file.read().splitlines()

    ans = 0
    for line in lines:
        a = line.split()
        buttons, joltage = a[1:-1], a[-1]
        j = np.fromstring(joltage[1:-1], sep=",", dtype=int)

        X = np.zeros((len(buttons), len(j)), dtype=int)
        for i, b in enumerate(buttons):
            X[i, np.fromstring(b[1:-1], sep=",", dtype=int)] = 1

        presses, _ = solve_min_sum_nonneg_integers(X.T, j)
        ans += sum(presses)

    return ans

def solve_min_sum_nonneg_integers(A, b):
    """
    Finds non-negative integer vector x such that Ax = b,
    minimizing sum(x). Works for any m x n binary matrix A.
    """
    A = np.asarray(A)
    b = np.asarray(b)
    m, n = A.shape

    # Objective: minimize 1*x_1 + 1*x_2 + ... + 1*x_n
    c = np.ones(n)

    # All variables must be integers (1 = integer)
    integrality = np.ones(n)

    # Non-negative bounds: 0 <= x_i < inf
    bounds = Bounds(lb=np.zeros(n), ub=np.full(n, np.inf))

    # Exact equality constraint: b <= A @ x <= b
    constraints = LinearConstraint(A, lb=b, ub=b)

    res = milp(c=c, integrality=integrality, bounds=bounds, constraints=constraints)

    if res.success:
        x_opt = np.round(res.x).astype(int)
        return x_opt, int(np.sum(x_opt))
    else:
        return None, None  # No exact non-negative integer solution exists

sol2("../inputs/example/day10.txt")
sol2("../inputs/day10")