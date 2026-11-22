import Mathlib.Analysis.Calculus.FDeriv.Basic
import Mathlib.Analysis.Calculus.Deriv.Basic
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Analysis.SpecialFunctions.Exponential
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Data.Matrix.Notation
import Mathlib.LinearAlgebra.Matrix.Trace

open scoped Matrix

namespace dS

/-! ## 0. Coordinates -/

/-- A point of R^4 used as a coordinate tuple. -/
abbrev Point := Fin 4 → ℝ

/-- arctanh on (-1, 1), defined via log to avoid a missing Mathlib name. -/
noncomputable def arctanh (y : ℝ) : ℝ := (1/2) * Real.log ((1 + y) / (1 - y))

/-! ## 1. Background metrics (components in each chart) -/

/-- Static patch, indices 0=τ, 1=r, 2=θ₂, 3=θ₁. -/
noncomputable def gStatic (x : Point) : Matrix (Fin 4) (Fin 4) ℝ :=
  let r := x 1
  let s := Real.sin (x 2)
  !![ -(1 - r^2), 0, 0, 0;
      0, 1/(1 - r^2), 0, 0;
      0, 0, r^2, 0;
      0, 0, 0, r^2 * s^2 ]

/-- Global, indices 0=T, 1=θ₃, 2=θ₂, 3=θ₁. -/
noncomputable def gGlobal (x : Point) : Matrix (Fin 4) (Fin 4) ℝ :=
  let ch := Real.cosh (x 0)
  let s3 := Real.sin (x 1)
  let s2 := Real.sin (x 2)
  !![ -1, 0, 0, 0;
      0, ch^2, 0, 0;
      0, 0, ch^2 * s3^2, 0;
      0, 0, 0, ch^2 * s3^2 * s2^2 ]

/-- Expanding Poincaré patch, indices 0=η, 1=x, 2=y, 3=z. -/
noncomputable def gEPP (x : Point) : Matrix (Fin 4) (Fin 4) ℝ :=
  let a := 1 / (x 0)^2
  !![ -a, 0, 0, 0;
      0, a, 0, 0;
      0, 0, a, 0;
      0, 0, 0, a ]

/-- Inverse of gStatic. -/
noncomputable def gStaticInv (x : Point) : Matrix (Fin 4) (Fin 4) ℝ :=
  let r := x 1
  let s := Real.sin (x 2)
  !![ -1/(1 - r^2), 0, 0, 0;
      0, 1 - r^2, 0, 0;
      0, 0, 1/r^2, 0;
      0, 0, 0, 1/(r^2 * s^2) ]

/-- Inverse of gGlobal. -/
noncomputable def gGlobalInv (x : Point) : Matrix (Fin 4) (Fin 4) ℝ :=
  let ch := Real.cosh (x 0)
  let s3 := Real.sin (x 1)
  let s2 := Real.sin (x 2)
  !![ -1, 0, 0, 0;
      0, 1/ch^2, 0, 0;
      0, 0, 1/(ch^2 * s3^2), 0;
      0, 0, 0, 1/(ch^2 * s3^2 * s2^2) ]

/-- Inverse of gEPP. -/
noncomputable def gEPPInv (x : Point) : Matrix (Fin 4) (Fin 4) ℝ :=
  let a := (x 0)^2
  !![ -a, 0, 0, 0;
      0, a, 0, 0;
      0, 0, a, 0;
      0, 0, 0, a ]

/-! ## 2. Coordinate transformations -/

/-- Global → static. (T, θ₃, θ₂, θ₁) ↦ (τ, r, θ₂, θ₁) with
    τ = arctanh(tanh T / cos θ₃), r = cosh T · sin θ₃. -/
noncomputable def globalToStatic (y : Point) : Point :=
  ![ arctanh (Real.tanh (y 0) / Real.cos (y 1)),
     Real.cosh (y 0) * Real.sin (y 1),
     y 2,
     y 3 ]

/-- EPP → static. (η, x, y, z) ↦ (τ, r, θ₂, θ₁) with
    τ = -½ ln(η² - ρ²), r = -ρ/η, θ₂ = arccos(x/ρ), θ₁ = arctan(z/y). -/
noncomputable def eppToStatic (p : Point) : Point :=
  let η := p 0
  let x := p 1
  let y := p 2
  let z := p 3
  let ρ := Real.sqrt (x^2 + y^2 + z^2)
  ![ -(1/2) * Real.log (η^2 - ρ^2),
     -ρ / η,
     Real.arccos (x / ρ),
     Real.arctan (z / y) ]

/-! ## 3. Perturbations of the massive star and their images -/

/-- Componentwise Jacobian: J_{ij} = ∂φ^i/∂y^j. -/
noncomputable def jacobian (φ : Point → Point) (y : Point) :
    Matrix (Fin 4) (Fin 4) ℝ :=
  Matrix.of fun i j => ((fderiv ℝ φ y) (Pi.single j 1)) i

/-- Pushforward of a (0,2) perturbation along φ: h'_{μν}(y) = Jᵀ h(φ y) J. -/
noncomputable def pushforward (φ : Point → Point)
    (h : Point → Matrix (Fin 4) (Fin 4) ℝ) :
    Point → Matrix (Fin 4) (Fin 4) ℝ :=
  fun y =>
    let J := jacobian φ y
    Jᵀ * h (φ y) * J

/-- Static-coordinate Schwarzschild–de Sitter perturbation at first order in Gm.
    Indices 0=τ, 1=r, 2=θ₂, 3=θ₁. -/
noncomputable def hStatic (Gm : ℝ) (x : Point) :
    Matrix (Fin 4) (Fin 4) ℝ :=
  let r := x 1
  !![ 2*Gm/r, 0, 0, 0;
      0, 2*Gm/(r*(1 - r^2)), 0, 0;
      0, 0, 0, 0;
      0, 0, 0, 0 ]

/-- Image of hStatic in global coordinates. -/
noncomputable def hGlobal (Gm : ℝ) (y : Point) :
    Matrix (Fin 4) (Fin 4) ℝ :=
  pushforward globalToStatic (hStatic Gm) y

/-- Image of hStatic in EPP coordinates. -/
noncomputable def hEPP (Gm : ℝ) (y : Point) :
    Matrix (Fin 4) (Fin 4) ℝ :=
  pushforward eppToStatic (hStatic Gm) y

/-! ## 4. Christoffel, covariant derivative, full curvature -/

/-- First derivatives of a metric: dg α β γ = ∂_α g_βγ. -/
noncomputable def dg (g : Point → Matrix (Fin 4) (Fin 4) ℝ)
    (x : Point) (α : Fin 4) : Matrix (Fin 4) (Fin 4) ℝ :=
  Matrix.of fun β γ =>
    (fderiv ℝ (fun y => g y β γ) x) (Pi.single α 1)

/-- Christoffel symbols Γ^λ_μν of a metric. -/
noncomputable def Christoffel
    (ginv : Point → Matrix (Fin 4) (Fin 4) ℝ)
    (g : Point → Matrix (Fin 4) (Fin 4) ℝ)
    (x : Point) (lam μ ν : Fin 4) : ℝ :=
  (1/2) * ∑ ω, ginv x lam ω *
    (dg g x μ ν ω + dg g x ν μ ω - dg g x ω μ ν)

/-- Covariant derivative of a (0,2) tensor. -/
noncomputable def covDeriv
    (ginv : Point → Matrix (Fin 4) (Fin 4) ℝ)
    (g : Point → Matrix (Fin 4) (Fin 4) ℝ)
    (h : Point → Matrix (Fin 4) (Fin 4) ℝ)
    (x : Point) (α μ ν : Fin 4) : ℝ :=
  ((fderiv ℝ (fun y => h y μ ν) x) (Pi.single α 1))
  - ∑ lam, Christoffel ginv g x lam α μ * h x lam ν
  - ∑ lam, Christoffel ginv g x lam α ν * h x μ lam

/-- Full metric g + εh along the perturbation path. -/
noncomputable def gFull (g h : Point → Matrix (Fin 4) (Fin 4) ℝ) (ε : ℝ) :
    Point → Matrix (Fin 4) (Fin 4) ℝ :=
  fun x i j => g x i j + ε * h x i j

/-- Full Christoffel symbols of g + εh. -/
noncomputable def ChristoffelFull
    (g h : Point → Matrix (Fin 4) (Fin 4) ℝ) (ε : ℝ)
    (x : Point) (lam μ ν : Fin 4) : ℝ :=
  let gf := gFull g h ε
  let gfInv := fun y => (gf y)⁻¹
  (1/2) * ∑ ω, gfInv x lam ω *
    (dg gf x μ ν ω + dg gf x ν μ ω - dg gf x ω μ ν)

/-- Full Ricci tensor of g + εh, computed from Christoffel symbols:
    R_μν = ∂_λ Γ^λ_μν − ∂_ν Γ^λ_μλ + Γ^λ_λσ Γ^σ_μν − Γ^λ_νσ Γ^σ_μλ. -/
noncomputable def RicciFull
    (g h : Point → Matrix (Fin 4) (Fin 4) ℝ) (ε : ℝ)
    (x : Point) (μ ν : Fin 4) : ℝ :=
  let Γ := fun lam μ ν => ChristoffelFull g h ε x lam μ ν
  let dΓ := fun α lam μ ν =>
    ((fderiv ℝ (fun y => ChristoffelFull g h ε y lam μ ν) x)
       (Pi.single α 1))
  (∑ lam, dΓ lam lam μ ν)
  - (∑ lam, dΓ ν lam μ lam)
  + (∑ lam, ∑ σ, Γ lam lam σ * Γ σ μ ν)
  - (∑ lam, ∑ σ, Γ lam ν σ * Γ σ μ lam)

/-! ## 5. Pseudotensor -/

/-- Background Ricci tensor R^(0)_μν = 3 g_μν (de Sitter with unit radius). -/
noncomputable def R0 (g : Matrix (Fin 4) (Fin 4) ℝ) :
    Matrix (Fin 4) (Fin 4) ℝ :=
  3 • g

/-- Background Ricci scalar R^(0)λ_λ = 12. -/
noncomputable def R0Scalar : ℝ := 12

/-- R^(1)_μν = ∂/∂ε RicciFull|_{ε=0}. -/
noncomputable def R1
    (g h : Point → Matrix (Fin 4) (Fin 4) ℝ)
    (x : Point) (μ ν : Fin 4) : ℝ :=
  deriv (fun ε => RicciFull g h ε x μ ν) 0

/-- R^(2)_μν = ½ ∂²/∂ε² RicciFull|_{ε=0}. -/
noncomputable def R2
    (g h : Point → Matrix (Fin 4) (Fin 4) ℝ)
    (x : Point) (μ ν : Fin 4) : ℝ :=
  (1/2) * deriv
    (fun ε => deriv (fun ε' => RicciFull g h ε' x μ ν) ε) 0

/-- Contravariant h^{μν} = g^{μα} g^{νβ} h_αβ. -/
noncomputable def hUp (ginv : Matrix (Fin 4) (Fin 4) ℝ)
    (h : Matrix (Fin 4) (Fin 4) ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  ginv * h * ginv

/-- Contravariant Ricci perturbation R^(1)μν = g^{μα} g^{νβ} R^(1)_{αβ}. -/
noncomputable def R1Up
    (g ginv h : Point → Matrix (Fin 4) (Fin 4) ℝ)
    (x : Point) (μ ν : Fin 4) : ℝ :=
  ∑ α, ∑ β, ginv x μ α * ginv x ν β * R1 g h x α β

/-- Contravariant second-order Ricci perturbation
    R^(2)μν = g^{μα} g^{νβ} R^(2)_{αβ}. -/
noncomputable def R2Up
    (g ginv h : Point → Matrix (Fin 4) (Fin 4) ℝ)
    (x : Point) (μ ν : Fin 4) : ℝ :=
  ∑ α, ∑ β, ginv x μ α * ginv x ν β * R2 g h x α β

/-- Contravariant background Ricci tensor
    R^(0)μν = g^{μα} g^{νβ} R^(0)_{αβ}. -/
noncomputable def R0Up
    (g ginv : Point → Matrix (Fin 4) (Fin 4) ℝ)
    (x : Point) (μ ν : Fin 4) : ℝ :=
  ∑ α, ∑ β, ginv x μ α * ginv x ν β * R0 (g x) α β

/-- Scalar R^(1)λ_λ = g_λω R^(1)λω + h_λω R^(0)λω. -/
noncomputable def R1LambdaLambda
    (g ginv h : Point → Matrix (Fin 4) (Fin 4) ℝ)
    (x : Point) : ℝ :=
  (∑ lam, ∑ ω, g x lam ω * R1Up g ginv h x lam ω)
    + (∑ lam, ∑ ω, h x lam ω * R0Up g ginv x lam ω)

/-- Scalar R^(2)λ_λ = g_λω R^(2)λω + h_λω R^(1)λω. -/
noncomputable def R2LambdaLambda
    (g ginv h : Point → Matrix (Fin 4) (Fin 4) ℝ)
    (x : Point) : ℝ :=
  (∑ lam, ∑ ω, g x lam ω * R2Up g ginv h x lam ω)
    + (∑ lam, ∑ ω, h x lam ω * R1Up g ginv h x lam ω)

/-- Background-subtracted gravitational pseudotensor t^{μν}:

    t^{μν} = (1/8π Ggrav) [ R^(2)μν − ½ g^{μν} R^(2)λ_λ
                     + ½ h^{μν} R^(1)λ_λ
                     − ½ h^{μα} h^ν_α R^(0)λ_λ ],

    where
      R^(1)λ_λ = g_λω R^(1)λω + h_λω R^(0)λω,
      R^(2)λ_λ = g_λω R^(2)λω + h_λω R^(1)λω. -/
noncomputable def tPseudo
    (Ggrav : ℝ)
    (g ginv h : Point → Matrix (Fin 4) (Fin 4) ℝ)
    (x : Point) (μ ν : Fin 4) : ℝ :=
  let hUp_x := hUp (ginv x) (h x)
  let hMix := ginv x * h x
  (1 / (8 * Real.pi * Ggrav)) *
    ( R2Up g ginv h x μ ν
      - (1/2) * ginv x μ ν * R2LambdaLambda g ginv h x
      + (1/2) * hUp_x μ ν * R1LambdaLambda g ginv h x
      - (1/2) * (∑ α, hUp_x μ α * hMix ν α) * R0Scalar )

/-- Mixed gravitational pseudotensor t^μ_ν = g_{να} t^{μα}. -/
noncomputable def tPseudoMixed
    (Ggrav : ℝ)
    (g ginv h : Point → Matrix (Fin 4) (Fin 4) ℝ)
    (x : Point) (μ ν : Fin 4) : ℝ :=
  ∑ α, g x ν α * tPseudo Ggrav g ginv h x μ α
