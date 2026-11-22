"""
Compute the pushforward of hStatic to global and EPP coordinates,
then compute the gravitational pseudotensor components.
"""

import sympy as sp
import json
from pathlib import Path

# ============================================================
# 1. Symbolic variables
# ============================================================
Gm = sp.Symbol('Gm', positive=True)
Ggrav = sp.Symbol('Ggrav', positive=True)

# Global coordinates
T, th3, th2, th1 = sp.symbols('T th3 th2 th1', real=True)

# EPP coordinates
eta, x1, x2, x3 = sp.symbols('eta x1 x2 x3', real=True)

# Static coordinates
tau, r, th2_s, th1_s = sp.symbols('tau r th2_s th1_s', real=True)

# ============================================================
# 2. Coordinate transformation: global -> static
# ============================================================
# tau = arctanh(tanh(T) / cos(th3))
# r = cosh(T) * sin(th3)

def arctanh_sym(y):
    return sp.Rational(1, 2) * sp.log((1 + y) / (1 - y))

tau_global = arctanh_sym(sp.tanh(T) / sp.cos(th3))
r_global = sp.cosh(T) * sp.sin(th3)

# ============================================================
# 3. Jacobian of globalToStatic: J_{ij} = d(static_i)/d(global_j)
# ============================================================
static_vars = [tau_global, r_global, th2, th1]
global_vars = [T, th3, th2, th1]

J_global = sp.Matrix(4, 4, lambda i, j: sp.diff(static_vars[i], global_vars[j]))

print("Jacobian global->static:")
for i in range(4):
    for j in range(4):
        print(f"  J[{i},{j}] = {sp.simplify(J_global[i, j])}")

# ============================================================
# 4. hStatic in static coordinates
# ============================================================
# h_ττ = 2Gm/r, h_rr = 2Gm/(r*(1-r^2)), others = 0
hStatic = sp.Matrix(4, 4, lambda i, j: sp.S(0))
hStatic[0, 0] = 2 * Gm / r_global  # h_ττ
hStatic[1, 1] = 2 * Gm / (r_global * (1 - r_global**2))  # h_rr

print("\nhStatic components:")
print(f"  h_ττ = {sp.simplify(hStatic[0, 0])}")
print(f"  h_rr = {sp.simplify(hStatic[1, 1])}")

# ============================================================
# 5. Pushforward: hGlobal = J^T * hStatic * J
# ============================================================
hGlobal = J_global.T * hStatic * J_global

print("\nhGlobal components (simplified):")
for i in range(4):
    for j in range(4):
        val = sp.simplify(hGlobal[i, j])
        if val != 0:
            print(f"  hGlobal[{i},{j}] = {val}")

# ============================================================
# 6. Coordinate transformation: EPP -> static
# ============================================================
rho = sp.sqrt(x1**2 + x2**2 + x3**2)
tau_epp = -sp.Rational(1, 2) * sp.log(eta**2 - rho**2)
r_epp = -rho / eta
th2_epp = sp.acos(x1 / rho)
th1_epp = sp.atan(x3 / x2)

static_epp = [tau_epp, r_epp, th2_epp, th1_epp]
epp_vars = [eta, x1, x2, x3]

J_epp = sp.Matrix(4, 4, lambda i, j: sp.diff(static_epp[i], epp_vars[j]))

print("\nJacobian EPP->static (key components):")
for i in range(4):
    for j in range(4):
        val = sp.simplify(J_epp[i, j])
        if val != 0:
            print(f"  J_epp[{i},{j}] = {val}")

# ============================================================
# 7. Pushforward: hEPP = J^T * hStatic * J
# ============================================================
hEPP = J_epp.T * hStatic * J_epp

print("\nhEPP components (simplified):")
for i in range(4):
    for j in range(4):
        val = sp.simplify(hEPP[i, j])
        if val != 0:
            print(f"  hEPP[{i},{j}] = {val}")

# ============================================================
# 8. Background metrics
# ============================================================
# gGlobal
ch = sp.cosh(T)
s3 = sp.sin(th3)
s2 = sp.sin(th2)
gGlobal = sp.Matrix([
    [-1, 0, 0, 0],
    [0, ch**2, 0, 0],
    [0, 0, ch**2 * s3**2, 0],
    [0, 0, 0, ch**2 * s3**2 * s2**2]
])

# gGlobalInv
gGlobalInv = sp.Matrix([
    [-1, 0, 0, 0],
    [0, 1/ch**2, 0, 0],
    [0, 0, 1/(ch**2 * s3**2), 0],
    [0, 0, 0, 1/(ch**2 * s3**2 * s2**2)]
])

# gEPP
a = 1 / eta**2
gEPP = sp.Matrix([
    [-a, 0, 0, 0],
    [0, a, 0, 0],
    [0, 0, a, 0],
    [0, 0, 0, a]
])

# gEPPInv
gEPPInv = sp.Matrix([
    [-eta**2, 0, 0, 0],
    [0, eta**2, 0, 0],
    [0, 0, eta**2, 0],
    [0, 0, 0, eta**2]
])

# ============================================================
# 9. Compute Christoffel symbols for gGlobal
# ============================================================
def christoffel(g, ginv, coords):
    """Compute Christoffel symbols Γ^λ_μν for a metric g."""
    n = 4
    Gamma = {}
    for lam in range(n):
        for mu in range(n):
            for nu in range(n):
                expr = sp.S(0)
                for omega in range(n):
                    dg_mu_nu = sp.diff(g[mu, nu], coords[omega])
                    dg_nu_mu = sp.diff(g[nu, mu], coords[omega])
                    dg_omega_mu = sp.diff(g[omega, mu], coords[nu])
                    expr += ginv[lam, omega] * (dg_mu_nu + dg_nu_mu - dg_omega_mu)
                Gamma[(lam, mu, nu)] = sp.Rational(1, 2) * sp.simplify(expr)
    return Gamma

print("\nComputing Christoffel symbols for gGlobal...")
Gamma_global = christoffel(gGlobal, gGlobalInv, [T, th3, th2, th1])
print("Done. Non-zero Christoffel symbols:")
for (lam, mu, nu), val in Gamma_global.items():
    if val != 0:
        print(f"  Γ^{lam}_{mu}{nu} = {val}")

# ============================================================
# 10. Compute Christoffel symbols for gEPP
# ============================================================
print("\nComputing Christoffel symbols for gEPP...")
Gamma_epp = christoffel(gEPP, gEPPInv, [eta, x1, x2, x3])
print("Done. Non-zero Christoffel symbols:")
for (lam, mu, nu), val in Gamma_epp.items():
    if val != 0:
        print(f"  Γ^{lam}_{mu}{nu} = {val}")

# ============================================================
# 11. Compute R^(1)_{μν} for global coordinates
# ============================================================
def R1_tensor(g, ginv, Gamma, h, coords):
    """
    Compute R^(1)_{μν} = 1/2 * (∇_α∇_μ h^α_ν + ∇_α∇_ν h^α_μ 
                                 - ∇_μ∇_ν h^α_α - □ h_μν)
    Using the formula from linearized gravity on curved background.
    """
    n = 4
    R1 = sp.zeros(n, n)
    
    # First compute h^μ_ν = g^{μα} h_αν
    h_mix = ginv * h  # h^μ_ν
    
    # Compute h^μν = g^{μα} g^{νβ} h_αβ
    h_up = ginv * h * ginv
    
    # h^λ_λ = trace of h^μ_ν
    h_trace = sum(h_mix[i, i] for i in range(n))
    
    for mu in range(n):
        for nu in range(n):
            # R^(1)_{μν} = 1/2 * (D_α D_μ h^α_ν + D_α D_ν h^α_μ 
            #                     - D_μ D_ν h^α_α - □ h_μν)
            # where D is covariant derivative with respect to background metric
            
            # We need to compute covariant derivatives
            # D_α h_μν = ∂_α h_μν - Γ^λ_αμ h_λν - Γ^λ_αν h_μλ
            # D_α h^μ_ν = ∂_α h^μ_ν + Γ^μ_αλ h^λ_ν - Γ^λ_αν h^μ_λ
            
            # For simplicity, use the explicit formula:
            # R^(1)_{μν} = 1/2 * (∂_α∂_μ h^α_ν + ∂_α∂_ν h^α_μ 
            #                     - ∂_μ∂_ν h^α_α - □ h_μν)
            #             + Γ-terms
            
            # Let's use the formula from Defs.lean:
            # R1 is computed as deriv(RicciFull, 0)
            # RicciFull uses Christoffel symbols
            
            # For now, let's compute using the standard linearized Ricci formula
            # on a curved background:
            # R^(1)_{μν} = -1/2 □ h_μν + 1/2 (D_μ D^α h_αν + D_ν D^α h_αμ - D_μ D_ν h^α_α)
            #             + R^α_μ h_αν + R^α_ν h_μα - 2 R^α_βμν h^β_α
            
            # Actually, let's compute it directly from the definition in Defs.lean
            # R^(1)_{μν} = ∂_λ Γ^(1)^λ_μν - ∂_ν Γ^(1)^λ_μλ 
            #             + Γ^(0)^λ_λσ Γ^(1)^σ_μν + Γ^(1)^λ_λσ Γ^(0)^σ_μν
            #             - Γ^(0)^λ_νσ Γ^(1)^σ_μλ - Γ^(1)^λ_νσ Γ^(0)^σ_μλ
            
            # Γ^(1)^λ_μν = 1/2 g^{λσ}(∂_μ h_νσ + ∂_ν h_μσ - ∂_σ h_μν)
            #             + 1/2 (h^{λσ}(∂_μ g_νσ + ∂_ν g_μσ - ∂_σ g_μν))
            # But since we're on a curved background, the second term involves
            # derivatives of the background metric.
            
            # Actually, the simplest approach: compute Γ^(1) from h and background,
            # then compute R^(1) from Γ^(1) and background Γ^(0).
            
            pass
    
    return R1

# Let me take a different approach: compute directly from the definition
# R^(1)_{μν} = 1/2 (D_α D_μ h^α_ν + D_α D_ν h^α_μ - D_μ D_ν h^α_α - □ h_μν)

def covariant_derivative_tensor(g, ginv, Gamma, T_tensor, coords, alpha_idx):
    """Compute D_α T_μν for a (0,2) tensor T."""
    n = 4
    result = sp.zeros(n, n)
    for mu in range(n):
        for nu in range(n):
            # D_α T_μν = ∂_α T_μν - Γ^λ_αμ T_λν - Γ^λ_αν T_μλ
            expr = sp.diff(T_tensor[mu, nu], coords[alpha_idx])
            for lam in range(n):
                expr -= Gamma[(lam, alpha_idx, mu)] * T_tensor[lam, nu]
                expr -= Gamma[(lam, alpha_idx, nu)] * T_tensor[mu, lam]
            result[mu, nu] = sp.simplify(expr)
    return result

def covariant_derivative_mixed(g, ginv, Gamma, T_tensor, coords, alpha_idx):
    """Compute D_α T^μ_ν for a (1,1) tensor T."""
    n = 4
    result = sp.zeros(n, n)
    for mu in range(n):
        for nu in range(n):
            # D_α T^μ_ν = ∂_α T^μ_ν + Γ^μ_αλ T^λ_ν - Γ^λ_αν T^μ_λ
            expr = sp.diff(T_tensor[mu, nu], coords[alpha_idx])
            for lam in range(n):
                expr += Gamma[(mu, alpha_idx, lam)] * T_tensor[lam, nu]
                expr -= Gamma[(lam, alpha_idx, nu)] * T_tensor[mu, lam]
            result[mu, nu] = sp.simplify(expr)
    return result

def laplacian_scalar(g, ginv, f, coords):
    """Compute □ f = g^{μν} D_μ D_ν f for a scalar f."""
    n = 4
    result = sp.S(0)
    for mu in range(n):
        for nu in range(n):
            result += ginv[mu, nu] * sp.diff(f, coords[mu], coords[nu])
    return sp.simplify(result)

def laplacian_tensor(g, ginv, Gamma, T, coords):
    """Compute □ T_μν = g^{αβ} D_α D_β T_μν for a (0,2) tensor T."""
    n = 4
    result = sp.zeros(n, n)
    for mu in range(n):
        for nu in range(n):
            expr = sp.S(0)
            for alpha in range(n):
                for beta in range(n):
                    expr += ginv[alpha, beta] * covariant_derivative_tensor(
                        g, ginv, Gamma, T, coords, beta)[mu, nu]
                    # Actually need D_β of D_α T_μν
                    # Let me fix this
            result[mu, nu] = sp.S(0)  # placeholder
    return result

# Actually, let me compute R^(1) more carefully using the formula from Defs.lean
# R^(1)_{μν} = ∂_λ Γ^(1)^λ_μν - ∂_ν Γ^(1)^λ_μλ + Γ^(0)^λ_λσ Γ^(1)^σ_μν + Γ^(1)^λ_λσ Γ^(0)^σ_μν
#             - Γ^(0)^λ_νσ Γ^(1)^σ_μλ - Γ^(1)^λ_νσ Γ^(0)^σ_μλ

def compute_R1_from_Gamma(g, ginv, Gamma0, h, coords):
    """
    Compute R^(1)_{μν} from the perturbation h using the formula:
    R^(1)_{μν} = ∂_λ Γ^(1)^λ_μν - ∂_ν Γ^(1)^λ_μλ 
                 + Γ^(0)^λ_λσ Γ^(1)^σ_μν + Γ^(1)^λ_λσ Γ^(0)^σ_μν
                 - Γ^(0)^λ_νσ Γ^(1)^σ_μλ - Γ^(1)^λ_νσ Γ^(0)^σ_μλ
    
    where Γ^(1)^λ_μν = 1/2 g^{λσ}(D_μ h_νσ + D_ν h_μσ - D_σ h_μν)
    and D is the covariant derivative with respect to the background metric.
    """
    n = 4
    R1 = sp.zeros(n, n)
    
    # Compute Γ^(1)^λ_μν
    Gamma1 = {}
    for lam in range(n):
        for mu in range(n):
            for nu in range(n):
                # Γ^(1)^λ_μν = 1/2 g^{λσ}(D_μ h_νσ + D_ν h_μσ - D_σ h_μν)
                expr = sp.S(0)
                for sigma in range(n):
                    # D_μ h_νσ = ∂_μ h_νσ - Γ^λ_μν h_λσ - Γ^λ_μσ h_νλ
                    D_mu_h_nu_sigma = sp.diff(h[nu, sigma], coords[mu])
                    for ll in range(n):
                        D_mu_h_nu_sigma -= Gamma0[(ll, mu, nu)] * h[ll, sigma]
                        D_mu_h_nu_sigma -= Gamma0[(ll, mu, sigma)] * h[nu, ll]
                    
                    D_nu_h_mu_sigma = sp.diff(h[mu, sigma], coords[nu])
                    for ll in range(n):
                        D_nu_h_mu_sigma -= Gamma0[(ll, nu, mu)] * h[ll, sigma]
                        D_nu_h_mu_sigma -= Gamma0[(ll, nu, sigma)] * h[mu, ll]
                    
                    D_sigma_h_mu_nu = sp.diff(h[mu, nu], coords[sigma])
                    for ll in range(n):
                        D_sigma_h_mu_nu -= Gamma0[(ll, sigma, mu)] * h[ll, nu]
                        D_sigma_h_mu_nu -= Gamma0[(ll, sigma, nu)] * h[mu, ll]
                    
                    expr += ginv[lam, sigma] * (D_mu_h_nu_sigma + D_nu_h_mu_sigma - D_sigma_h_mu_nu)
                Gamma1[(lam, mu, nu)] = sp.Rational(1, 2) * sp.simplify(expr)
    
    # Now compute R^(1)_{μν}
    for mu in range(n):
        for nu in range(n):
            # ∂_λ Γ^(1)^λ_μν
            term1 = sp.S(0)
            for lam in range(n):
                term1 += sp.diff(Gamma1[(lam, mu, nu)], coords[lam])
            
            # ∂_ν Γ^(1)^λ_μλ
            term2 = sp.S(0)
            for lam in range(n):
                term2 += sp.diff(Gamma1[(lam, mu, lam)], coords[nu])
            
            # Γ^(0)^λ_λσ Γ^(1)^σ_μν
            term3 = sp.S(0)
            for lam in range(n):
                for sigma in range(n):
                    term3 += Gamma0[(lam, lam, sigma)] * Gamma1[(sigma, mu, nu)]
            
            # Γ^(1)^λ_λσ Γ^(0)^σ_μν
            term4 = sp.S(0)
            for lam in range(n):
                for sigma in range(n):
                    term4 += Gamma1[(lam, lam, sigma)] * Gamma0[(sigma, mu, nu)]
            
            # Γ^(0)^λ_νσ Γ^(1)^σ_μλ
            term5 = sp.S(0)
            for lam in range(n):
                for sigma in range(n):
                    term5 += Gamma0[(lam, nu, sigma)] * Gamma1[(sigma, mu, lam)]
            
            # Γ^(1)^λ_νσ Γ^(0)^σ_μλ
            term6 = sp.S(0)
            for lam in range(n):
                for sigma in range(n):
                    term6 += Gamma1[(lam, nu, sigma)] * Gamma0[(sigma, mu, lam)]
            
            R1[mu, nu] = sp.simplify(term1 - term2 + term3 + term4 - term5 - term6)
    
    return R1, Gamma1

print("\nComputing R^(1) for global coordinates...")
R1_global, Gamma1_global = compute_R1_from_Gamma(gGlobal, gGlobalInv, Gamma_global, hGlobal, [T, th3, th2, th1])
print("R^(1) components (non-zero):")
for mu in range(4):
    for nu in range(4):
        if R1_global[mu, nu] != 0:
            print(f"  R1[{mu},{nu}] = {sp.simplify(R1_global[mu, nu])}")

print("\nComputing R^(1) for EPP coordinates...")
R1_epp, Gamma1_epp = compute_R1_from_Gamma(gEPP, gEPPInv, Gamma_epp, hEPP, [eta, x1, x2, x3])
print("R^(1) components (non-zero):")
for mu in range(4):
    for nu in range(4):
        if R1_epp[mu, nu] != 0:
            print(f"  R1[{mu},{nu}] = {sp.simplify(R1_epp[mu, nu])}")

print("\nDone with R^(1) computation.")