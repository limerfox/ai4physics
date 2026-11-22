import sympy as sp

# Символы
Gm, Ggrav, T, theta3 = sp.symbols('Gm Ggrav T theta3', real=True, positive=True)

# Точное выражение t_global_T_theta3
t_global = -(2*Gm)**2 / (sp.pi * Ggrav) * 4 * sp.cos(theta3) * sp.sinh(T) * \
    (3*sp.cos(2*theta3) + 3*sp.cos(2*theta3)*sp.cosh(2*T) - 3*sp.cosh(2*T) + 1) / \
    (sp.sin(theta3)**3 * sp.cosh(T)**5 * (sp.cos(2*theta3) + sp.cos(2*theta3)*sp.cosh(2*T) - sp.cosh(2*T) + 3)**3)

print("Точное выражение:")
sp.pprint(t_global)

# Асимптотика при T → ∞
# Заменяем sinh(T) и cosh(T) на их асимптотики
# sinh(T) ~ e^T/2, cosh(T) ~ e^T/2, cosh(2T) ~ e^(2T)/2

# Упрощаем выражение, подставляя асимптотики
expr_asympt = t_global.subs({
    sp.sinh(T): sp.exp(T)/2,
    sp.cosh(T): sp.exp(T)/2,
    sp.cosh(2*T): sp.exp(2*T)/2
})

print("\nАсимптотическое выражение:")
sp.pprint(sp.simplify(expr_asympt))

# Выделяем ведущий член
# При T → ∞, exp(2T) доминирует
# Числитель: ~ 4*cos(θ3)*(e^T/2)*(3*cos(2θ3)*e^(2T)/2 - 3*e^(2T)/2)
# = 4*cos(θ3)*(e^T/2)*e^(2T)/2*(3*cos(2θ3) - 3)
# = cos(θ3)*e^(3T)*(3*cos(2θ3) - 3)
# = -6*cos(θ3)*sin²(θ3)*e^(3T)

# Знаменатель: ~ sin(θ3)^3*(e^T/2)^5*(cos(2θ3)*e^(2T)/2 - e^(2T)/2)^3
# = sin(θ3)^3*e^(5T)/32*e^(6T)/8*(cos(2θ3) - 1)^3
# = sin(θ3)^3*e^(11T)/256*(-2*sin²(θ3))^3
# = -sin⁹(θ3)*e^(11T)/32

# Отношение: -6*cos(θ3)*sin²(θ3)*e^(3T) / (-sin⁹(θ3)*e^(11T)/32)
# = 192*cos(θ3) / (sin⁷(θ3)*e^(8T))
# = O(e^(-8T))

print("\nВедущий член числителя при T → ∞:")
num = 4*sp.cos(theta3)*sp.sinh(T)*(3*sp.cos(2*theta3) + 3*sp.cos(2*theta3)*sp.cosh(2*T) - 3*sp.cosh(2*T) + 1)
num_asympt = sp.simplify(num.subs({sp.sinh(T): sp.exp(T)/2, sp.cosh(2*T): sp.exp(2*T)/2}))
sp.pprint(num_asympt)

print("\nВедущий член знаменателя при T → ∞:")
denom = sp.sin(theta3)**3 * sp.cosh(T)**5 * (sp.cos(2*theta3) + sp.cos(2*theta3)*sp.cosh(2*T) - sp.cosh(2*T) + 3)**3
denom_asympt = sp.simplify(denom.subs({sp.cosh(T): sp.exp(T)/2, sp.cosh(2*T): sp.exp(2*T)/2}))
sp.pprint(denom_asympt)

# Проверка асимптотики
print("\n=== Проверка асимптотики ===")
# Вычисляем предел t_global * e^(8T) при T → ∞
limit_check = sp.limit(t_global * sp.exp(8*T), T, sp.oo)
print(f"Предел t_global * e^(8T) при T → ∞: {limit_check}")

# Если предел конечен и не равен нулю, то асимптотика O(e^(-8T))
if limit_check.is_finite and limit_check != 0:
    print("Асимптотика: O(e^(-8T)) - ВЕРНО")
else:
    print("Асимптотика требует перепроверки")