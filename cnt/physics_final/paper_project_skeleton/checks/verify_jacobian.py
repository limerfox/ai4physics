import numpy as np

def arctanh(y):
    return 0.5 * np.log((1 + y) / (1 - y))

def globalToStatic(y):
    T, th3, th2, th1 = y
    tau = arctanh(np.tanh(T) / np.cos(th3))
    r = np.cosh(T) * np.sin(th3)
    return np.array([tau, r, th2, th1])

# Test point
T, th3 = 0.5, 0.3
y0 = np.array([T, th3, 0.0, 0.0])

# Numerical Jacobian
J_num = np.zeros((4, 4))
for j in range(4):
    eps = 1e-8
    y_plus = y0.copy()
    y_plus[j] += eps
    y_minus = y0.copy()
    y_minus[j] -= eps
    J_num[:, j] = (globalToStatic(y_plus) - globalToStatic(y_minus)) / (2 * eps)

print('Numerical Jacobian:')
print(J_num[:2, :2])

# Analytical Jacobian (correct)
t3 = np.tanh(T)
c3 = np.cos(th3)
s3 = np.sin(th3)
ch = np.cosh(T)
sh = np.sinh(T)
denom = c3**2 - t3**2

J_correct = np.array([
    [c3 * (1 - t3**2) / denom, t3 * s3 / denom],
    [sh * s3, ch * c3]
])
print('Correct analytical Jacobian:')
print(J_correct)

# Analytical Jacobian (from Targets.lean - FIXED)
denom = c3**2 - t3**2
J_fixed = np.array([
    [(1 - t3**2) * c3 / denom, t3 * s3 / denom],
    [sh * s3, ch * c3]
])
print('Targets.lean Jacobian (FIXED):')
print(J_fixed)

print()
print('Max error (correct):', np.max(np.abs(J_num[:2, :2] - J_correct)))
print('Max error (Targets.lean FIXED):', np.max(np.abs(J_num[:2, :2] - J_fixed)))