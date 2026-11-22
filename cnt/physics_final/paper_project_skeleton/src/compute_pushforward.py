"""
Compute pushforward of hStatic to global and EPP coordinates.
Focus on the specific components needed for the targets.
"""

import sympy as sp
import json
from pathlib import Path

# ============================================================
# 1. Symbolic variables
# ============================================================
Gm = sp.Symbol('Gm', positive=True)

# Global coordinates
T, th3, th2, th1 = sp.symbols('T th3 th2 th1', real=True)

# EPP coordinates
eta, x1, x2, x3 = sp.symbols('eta x1 x2 x3', real=True)

# ============================================================
# 2. Coordinate transformation: global -> static
# ============================================================
def arctanh_sym(y):
    return sp.Rational(1, 2) * sp.log((1 + y) / (1 - y))

tau_global = arctanh_sym(sp.tanh(T) / sp.cos(th3))
r_global = sp.cosh(T) * sp.sin(th3)

# ============================================================
# 3. Jacobian of globalToStatic
# ============================================================
static_vars = [tau_global, r_global, th2, th1]
global_vars = [T, th3, th2, th1]

J_global = sp.Matrix(4, 4, lambda i, j: sp.diff(static_vars[i], global_vars[j]))

print("=== Jacobian global->static ===")
for i in range(4):
    for j in range(4):
        val = sp.simplify(J_global[i, j])
        if val != 0:
            print(f"  J_global[{i},{j}] = {val}")

# ============================================================
# 4. hStatic in static coordinates (substituted)
# ============================================================
hStatic = sp.Matrix(4, 4, lambda i, j: sp.S(0))
hStatic[0, 0] = 2 * Gm / r_global
hStatic[1, 1] = 2 * Gm / (r_global * (1 - r_global**2))

print("\n=== hStatic components ===")
print(f"  h_ττ = {sp.simplify(hStatic[0, 0])}")
print(f"  h_rr = {sp.simplify(hStatic[1, 1])}")

# ============================================================
# 5. Pushforward: hGlobal = J^T * hStatic * J
# ============================================================
hGlobal = J_global.T * hStatic * J_global

print("\n=== hGlobal components ===")
for i in range(4):
    for j in range(4):
        val = sp.simplify(hGlobal[i, j])
        if val != 0:
            print(f"  hGlobal[{i},{j}] = {val}")

# Check specific components
print("\n=== Checking target components ===")
print(f"  hGlobal[0,0] = {sp.simplify(hGlobal[0, 0])}")
print(f"  hGlobal[1,1] = {sp.simplify(hGlobal[1, 1])}")
print(f"  hGlobal[0,1] = {sp.simplify(hGlobal[0, 1])}")

# ============================================================
# 6. EPP -> static transformation
# ============================================================
rho = sp.sqrt(x1**2 + x2**2 + x3**2)
tau_epp = -sp.Rational(1, 2) * sp.log(eta**2 - rho**2)
r_epp = -rho / eta
th2_epp = sp.acos(x1 / rho)
th1_epp = sp.atan(x3 / x2)

static_epp = [tau_epp, r_epp, th2_epp, th1_epp]
epp_vars = [eta, x1, x2, x3]

J_epp = sp.Matrix(4, 4, lambda i, j: sp.diff(static_epp[i], epp_vars[j]))

print("\n=== Jacobian EPP->static ===")
for i in range(4):
    for j in range(4):
        val = sp.simplify(J_epp[i, j])
        if val != 0:
            print(f"  J_epp[{i},{j}] = {val}")

# ============================================================
# 7. hStatic in EPP static coordinates
# ============================================================
hStatic_epp = sp.Matrix(4, 4, lambda i, j: sp.S(0))
hStatic_epp[0, 0] = 2 * Gm / r_epp
hStatic_epp[1, 1] = 2 * Gm / (r_epp * (1 - r_epp**2))

print("\n=== hStatic in EPP static coords ===")
print(f"  h_ττ = {sp.simplify(hStatic_epp[0, 0])}")
print(f"  h_rr = {sp.simplify(hStatic_epp[1, 1])}")

# ============================================================
# 8. Pushforward: hEPP = J^T * hStatic * J
# ============================================================
hEPP = J_epp.T * hStatic_epp * J_epp

print("\n=== hEPP components ===")
for i in range(4):
    for j in range(4):
        val = sp.simplify(hEPP[i, j])
        if val != 0:
            print(f"  hEPP[{i},{j}] = {val}")

# Check specific components
print("\n=== Checking EPP target components ===")
print(f"  hEPP[0,0] = {sp.simplify(hEPP[0, 0])}")
print(f"  hEPP[0,1] = {sp.simplify(hEPP[0, 1])}")
print(f"  hEPP[1,1] = {sp.simplify(hEPP[1, 1])}")
print(f"  hEPP[1,2] = {sp.simplify(hEPP[1, 2])}")

# ============================================================
# 9. Verify hEPP[0,0] = 0 analytically
# ============================================================
print("\n=== Analytic check: hEPP[0,0] ===")
h00 = hEPP[0, 0]
print(f"  Raw: {h00}")
print(f"  Simplified: {sp.simplify(h00)}")

# ============================================================
# 10. Verify hEPP[1,1] = 0 analytically
# ============================================================
print("\n=== Analytic check: hEPP[1,1] ===")
h11 = hEPP[1, 1]
print(f"  Raw: {h11}")
print(f"  Simplified: {sp.simplify(h11)}")

# ============================================================
# 11. Verify hEPP[0,1] = 0 analytically
# ============================================================
print("\n=== Analytic check: hEPP[0,1] ===")
h01 = hEPP[0, 1]
print(f"  Raw: {h01}")
print(f"  Simplified: {sp.simplify(h01)}")

# ============================================================
# 12. Verify hEPP[1,2] = 0 analytically
# ============================================================
print("\n=== Analytic check: hEPP[1,2] ===")
h12 = hEPP[1, 2]
print(f"  Raw: {h12}")
print(f"  Simplified: {sp.simplify(h12)}")

# ============================================================
# 13. Verify hGlobal[0,0] = 0 analytically
# ============================================================
print("\n=== Analytic check: hGlobal[0,0] ===")
hG00 = hGlobal[0, 0]
print(f"  Raw: {hG00}")
print(f"  Simplified: {sp.simplify(hG00)}")

# ============================================================
# 14. Verify hGlobal[1,1] = 0 analytically
# ============================================================
print("\n=== Analytic check: hGlobal[1,1] ===")
hG11 = hGlobal[1, 1]
print(f"  Raw: {hG11}")
print(f"  Simplified: {sp.simplify(hG11)}")

# ============================================================
# 15. Verify hGlobal[0,1] = 0 analytically
# ============================================================
print("\n=== Analytic check: hGlobal[0,1] ===")
hG01 = hGlobal[0, 1]
print(f"  Raw: {hG01}")
print(f"  Simplified: {sp.simplify(hG01)}")