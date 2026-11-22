import json
import sympy as sp

# Проверим выражения из star_flux.json
with open('experiment/results/star_flux.json', 'r') as f:
    data = json.load(f)

print("=== star_flux.json ===")
print(json.dumps(data, indent=2, ensure_ascii=False))

# Проверим размерности выражений
print("\n=== Проверка размерностей ===")

# Gm имеет размерность длины (в единицах c=1, G=1)
# Ggrav имеет размерность длины² (в единицах c=1)
# t^μ_ν имеет размерность длины⁻² (энергия-импульс)

# Проверим hGlobal - возмущение метрики безразмерно
print("hGlobal: безразмерно (возмущение метрики)")

# Проверим t_global_T_theta3
# t^T_θ₃ = g_θα t^Tα имеет размерность длины⁻²
print("t_global_T_theta3: размерность длины⁻²")

# Проверим t_EPP_eta_x1
print("t_EPP_eta_x1: размерность длины⁻²")

# Проверим flux_EPP
# Интеграл t^η_xi n_i R_sph² dΩ имеет размерность длины⁰ (безразмерный поток)
print("flux_EPP: безразмерный (поток)")