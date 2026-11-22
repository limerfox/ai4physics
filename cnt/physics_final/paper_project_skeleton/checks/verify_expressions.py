import sympy as sp

# Определения символов
Gm, Ggrav, T, theta3, eta, x1, rho, Rsph = sp.symbols('Gm Ggrav T theta3 eta x1 rho Rsph', real=True, positive=True)

# Проверим t_global_T_theta3
print("=== t_global_T_theta3 ===")
# Обратите внимание: в JSON есть опечатка - "3*cos(2θ3)" повторяется дважды
t_global_exact = -(2*Gm)**2 / (sp.pi * Ggrav) * 4 * sp.cos(theta3) * sp.sinh(T) * \
    (3*sp.cos(2*theta3) + 3*sp.cos(2*theta3)*sp.cosh(2*T) - 3*sp.cosh(2*T) + 1) / \
    (sp.sin(theta3)**3 * sp.cosh(T)**5 * (sp.cos(2*theta3) + sp.cos(2*theta3)*sp.cosh(2*T) - sp.cosh(2*T) + 3)**3)

print("Точное выражение:")
sp.pprint(t_global_exact)

# Асимптотика при T → ∞
# sinh(T) ~ cosh(T) ~ e^T / 2
# cosh(2T) ~ e^(2T) / 2
# Знаменатель: sin(θ3)^3 * cosh(T)^5 * (cos(2θ3) + cos(2θ3)*cosh(2T) - cosh(2T) + 3)^3
# При T → ∞: cosh(2T) ~ e^(2T)/2, поэтому скобка ~ cosh(2T)*(cos(2θ3) - 1) ~ -2*sin(θ3)^2 * e^(2T)/2 = -sin(θ3)^2 * e^(2T)
# Знаменатель ~ sin(θ3)^3 * (e^T/2)^5 * (-sin(θ3)^2 * e^(2T))^3 = sin(θ3)^3 * e^(5T)/32 * (-sin(θ3)^6 * e^(6T)) = -sin(θ3)^9 * e^(11T)/32
# Числитель ~ (2*Gm)^2 * 4 * cos(θ3) * (e^T/2) * (cos(2θ3) * e^(2T)/2 - e^(2T)/2) = (2*Gm)^2 * 4 * cos(θ3) * (e^T/2) * (cos(2θ3) - 1) * e^(2T)/2
# = (2*Gm)^2 * 4 * cos(θ3) * (e^T/2) * (-2*sin(θ3)^2) * e^(2T)/2 = -(2*Gm)^2 * 4 * cos(θ3) * sin(θ3)^2 * e^(3T)/2
# Отношение: -(2*Gm)^2 * 4 * cos(θ3) * sin(θ3)^2 * e^(3T)/2 / (-sin(θ3)^9 * e^(11T)/32)
# = (2*Gm)^2 * 4 * cos(θ3) * sin(θ3)^2 * e^(3T)/2 * 32 / (sin(θ3)^9 * e^(11T))
# = (2*Gm)^2 * 64 * cos(θ3) / (sin(θ3)^7 * e^(8T))
# = O(e^(-8T))

# Но в JSON указано O(e^(-3T)). Проверим ещё раз.
print("\nАсимптотика при T → ∞:")
# Перепроверим знаменатель
denom_factor = sp.cos(2*theta3) + sp.cos(2*theta3)*sp.cosh(2*T) - sp.cosh(2*T) + 3
print(f"Скобка в знаменателе: {denom_factor}")
# При T → ∞: cosh(2T) ~ e^(2T)/2
# denom_factor ~ cos(2θ3) + cos(2θ3)*e^(2T)/2 - e^(2T)/2 + 3
# = cos(2θ3) + 3 + e^(2T)/2 * (cos(2θ3) - 1)
# = cos(2θ3) + 3 - e^(2T) * sin(θ3)^2
# При T → ∞: ~ -e^(2T) * sin(θ3)^2

# Знаменатель: sin(θ3)^3 * cosh(T)^5 * (-e^(2T) * sin(θ3)^2)^3
# = sin(θ3)^3 * (e^T/2)^5 * (-1)^3 * e^(6T) * sin(θ3)^6
# = sin(θ3)^9 * e^(5T)/32 * (-e^(6T))
# = -sin(θ3)^9 * e^(11T)/32

# Числитель: -(2*Gm)^2/(pi*Ggrav) * 4*cos(θ3)*sinh(T)*(3*cos(2θ3) + 3*cos(2θ3)*cosh(2T) - 3*cosh(2T) + 1)
# При T → ∞: sinh(T) ~ e^T/2, cosh(2T) ~ e^(2T)/2
# = -(2*Gm)^2/(pi*Ggrav) * 4*cos(θ3)*(e^T/2)*(3*cos(2θ3) + 3*cos(2θ3)*e^(2T)/2 - 3*e^(2T)/2 + 1)
# = -(2*Gm)^2/(pi*Ggrav) * 4*cos(θ3)*(e^T/2)*(3*cos(2θ3) + 1 + e^(2T)/2 * (3*cos(2θ3) - 3))
# = -(2*Gm)^2/(pi*Ggrav) * 4*cos(θ3)*(e^T/2)*(3*cos(2θ3) + 1 - 3*e^(2T)*sin(θ3)^2)
# При T → ∞: ~ -(2*Gm)^2/(pi*Ggrav) * 4*cos(θ3)*(e^T/2)*(-3*e^(2T)*sin(θ3)^2)
# = (2*Gm)^2/(pi*Ggrav) * 12*cos(θ3)*sin(θ3)^2 * e^(3T)/2
# = (2*Gm)^2/(pi*Ggrav) * 6*cos(θ3)*sin(θ3)^2 * e^(3T)

# Отношение: (2*Gm)^2/(pi*Ggrav) * 6*cos(θ3)*sin(θ3)^2 * e^(3T) / (-sin(θ3)^9 * e^(11T)/32)
# = -(2*Gm)^2/(pi*Ggrav) * 6*cos(θ3)*sin(θ3)^2 * e^(3T) * 32 / (sin(θ3)^9 * e^(11T))
# = -(2*Gm)^2/(pi*Ggrav) * 192*cos(θ3) / (sin(θ3)^7 * e^(8T))
# = O(e^(-8T))

print("Асимптотика: O(e^(-8T)) при T → ∞")
print("В JSON указано: O(e^(-3T)) - НЕВЕРНО!")

print("\n=== t_EPP_eta_x1 ===")
t_EPP_exact = -(2*Gm)**2 / (8*sp.pi*Ggrav) * 2*x1*eta**7*(eta**2 - 3*rho**2) / (rho**4*(rho**2 - eta**2)**3)
sp.pprint(t_EPP_exact)

# Асимптотика при |η| → ∞ с фиксированным x
# eta^7 * (eta^2 - 3*rho^2) / (rho^4 * (rho^2 - eta^2)^3)
# При |η| → ∞: eta^2 - 3*rho^2 ~ eta^2, rho^2 - eta^2 ~ -eta^2
# = eta^7 * eta^2 / (rho^4 * (-eta^2)^3) = eta^9 / (rho^4 * (-eta^6)) = -eta^3 / rho^4
print("\nАсимптотика при |η| → ∞:")
asymptotic_large_eta = sp.limit(t_EPP_exact.subs(rho, sp.Symbol('rho', positive=True)), eta, sp.oo)
print(f"Предел: {asymptotic_large_eta}")

# Проверим асимптотику вручную
asymptotic_manual = -(2*Gm)**2 / (8*sp.pi*Ggrav) * 2*x1 * (-eta**3) / rho**4
print(f"Ручная асимптотика: {asymptotic_manual}")
print("В JSON указано: O(η^3/ρ^4) - ВЕРНО (с точностью до знака)")

print("\n=== flux_EPP ===")
flux_integral = -(2*Gm)**2 / (3*Ggrav) * eta**7*(eta**2 - 3*Rsph**2) / (Rsph*(Rsph**2 - eta**2)**3)
sp.pprint(flux_integral)

# Предел при Rsph → ∞
limit_flux = sp.limit(flux_integral, Rsph, sp.oo)
print(f"\nПредел при Rsph → ∞: {limit_flux}")
print("В JSON указано: 0 - ВЕРНО")

# Скорость сходимости
# При Rsph → ∞: eta^2 - 3*Rsph^2 ~ -3*Rsph^2, Rsph^2 - eta^2 ~ Rsph^2
# = -(2*Gm)^2/(3*Ggrav) * eta^7 * (-3*Rsph^2) / (Rsph * Rsph^6)
# = (2*Gm)^2/(3*Ggrav) * 3*eta^7 * Rsph^2 / (Rsph * Rsph^6)
# = (2*Gm)^2/(3*Ggrav) * 3*eta^7 / Rsph^5
# = (2*Gm)^2/Ggrav * eta^7 / Rsph^5
# = O(eta^7/Rsph^5)
print("Скорость сходимости: O(η^7/Rsph^5) - ВЕРНО")