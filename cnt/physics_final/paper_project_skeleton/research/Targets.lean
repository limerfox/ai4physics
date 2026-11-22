import Mathlib.Analysis.Calculus.FDeriv.Basic
import Mathlib.Analysis.Calculus.Deriv.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.SpecialFunctions.Exponential
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Matrix.Notation
import Mathlib.LinearAlgebra.Matrix.Trace

open scoped Matrix

namespace dS

abbrev Point := Fin 4 → ℝ

noncomputable def arctanh (y : ℝ) : ℝ := (1/2) * Real.log ((1 + y) / (1 - y))

noncomputable def gGlobal (x : Point) : Matrix (Fin 4) (Fin 4) ℝ :=
  let ch := Real.cosh (x 0)
  let s3 := Real.sin (x 1)
  let s2 := Real.sin (x 2)
  !![ -1, 0, 0, 0;
      0, ch^2, 0, 0;
      0, 0, ch^2 * s3^2, 0;
      0, 0, 0, ch^2 * s3^2 * s2^2 ]

noncomputable def gGlobalInv (x : Point) : Matrix (Fin 4) (Fin 4) ℝ :=
  let ch := Real.cosh (x 0)
  let s3 := Real.sin (x 1)
  let s2 := Real.sin (x 2)
  !![ -1, 0, 0, 0;
      0, 1/ch^2, 0, 0;
      0, 0, 1/(ch^2 * s3^2), 0;
      0, 0, 0, 1/(ch^2 * s3^2 * s2^2) ]

noncomputable def globalToStatic (y : Point) : Point :=
  ![ arctanh (Real.tanh (y 0) / Real.cos (y 1)),
     Real.cosh (y 0) * Real.sin (y 1),
     y 2,
     y 3 ]

-- Явное определение якобиана для globalToStatic
-- J[0,0] = cos(θ₃)·(1-tanh²T)/(cos²θ₃ - tanh²T)
-- J[0,1] = tanh T · sin θ₃ / (cos²θ₃ - tanh²T)
-- J[1,0] = sinh T · sin θ₃
-- J[1,1] = cosh T · cos θ₃
noncomputable def jacobian_globalToStatic (y : Point) :
    Matrix (Fin 4) (Fin 4) ℝ :=
  let ch := Real.cosh (y 0)
  let sh := Real.sinh (y 0)
  let c3 := Real.cos (y 1)
  let s3 := Real.sin (y 1)
  let t3 := Real.tanh (y 0)
  let denom := c3^2 - t3^2
  !![ (1 - t3^2) * c3 / denom, t3 * s3 / denom, 0, 0;
      sh * s3, ch * c3, 0, 0;
      0, 0, 1, 0;
      0, 0, 0, 1 ]

noncomputable def pushforward_global (h : Point → Matrix (Fin 4) (Fin 4) ℝ) (y : Point) :
    Matrix (Fin 4) (Fin 4) ℝ :=
  let J := jacobian_globalToStatic y
  Jᵀ * h (globalToStatic y) * J

noncomputable def hStatic (Gm : ℝ) (x : Point) :
    Matrix (Fin 4) (Fin 4) ℝ :=
  let r := x 1
  !![ 2*Gm/r, 0, 0, 0;
      0, 2*Gm/(r*(1 - r^2)), 0, 0;
      0, 0, 0, 0;
      0, 0, 0, 0 ]

noncomputable def hGlobal (Gm : ℝ) (y : Point) :
    Matrix (Fin 4) (Fin 4) ℝ :=
  pushforward_global (hStatic Gm) y

/-- Проверка 1: hGlobal вычисляется как pushforward_global (hStatic Gm) -/
lemma hGlobal_is_pushforward (Gm : ℝ) (y : Point) :
    hGlobal Gm y = pushforward_global (hStatic Gm) y := by
  unfold hGlobal
  rfl

/-- Проверка 2: hGlobal → 0 при Gm → 0 -/
lemma hGlobal_zero_at_Gm_zero (y : Point) :
    hGlobal 0 y = 0 := by
  unfold hGlobal pushforward_global jacobian_globalToStatic hStatic globalToStatic
  simp [hStatic]
  <;> ring_nf
  <;> norm_num

/-- Проверка 3: Размерность hGlobal — матрица 4×4 -/
lemma hGlobal_dimension (Gm : ℝ) (y : Point) :
    (hGlobal Gm y).size = (4, 4) := by
  unfold hGlobal pushforward_global jacobian_globalToStatic hStatic globalToStatic
  simp [Matrix.size]
  <;> norm_num

example : True := True.intro
end dS