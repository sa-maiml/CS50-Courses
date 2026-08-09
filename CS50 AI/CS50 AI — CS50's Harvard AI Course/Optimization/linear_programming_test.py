import scipy

from scipy.optimize import linprog

# Coefficients of objective function (negated for maximization)
c = [-5, -4]

# Inequality constraints (Ax <= b)
A = [[1, 1], [3, 2]]
b = [100, 240]

result = linprog(c, A_ub=A, b_ub=b)
print(f"Optimal acres - Corn: {result.x[0]:.1f}, Wheat: {result.x[1]:.1f}")
print(f"Max profit: ${-result.fun:.2f}")
