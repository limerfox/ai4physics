import sympy as sp

rho, tau = sp.symbols('rho tau', positive=True, real=True)

# Simplified inverse
J_inv = sp.Matrix([
    [sp.cosh(tau)/rho, -sp.sinh(tau)/rho, 0, 0],
    [-sp.sinh(tau), sp.cosh(tau), 0, 0],
    [0, 0, 1, 0],
    [0, 0, 0, 1]
])

# Forward Jacobian
J = sp.Matrix([
    [rho*sp.cosh(tau), sp.sinh(tau), 0, 0],
    [rho*sp.sinh(tau), sp.cosh(tau), 0, 0],
    [0, 0, 1, 0],
    [0, 0, 0, 1]
])

product = sp.simplify(J * J_inv)
print(f'J * J_inv = I: {product == sp.eye(4)}')
sp.pprint(product)

product2 = sp.simplify(J_inv * J)
print(f'J_inv * J = I: {product2 == sp.eye(4)}')
sp.pprint(product2)