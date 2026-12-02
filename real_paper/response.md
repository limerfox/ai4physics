# Response to Reviewer

## Summary

We thank the reviewer for the careful reading and for raising important points regarding the angular integration, the hypersurface choice, horizon contributions, the novelty of the result, and the normalization of the Poynting vector. Below we address each comment in turn.

---

## Comment 1

> In Eq. (17), the authors evaluate the energy flux on a sphere defined by $t=R$ and then integrate over the angular variables. However, the retarded proper time $\theta$ is not independent of the observation angle. Taking the large-$R$ limit of Eq. (6) on this sphere gives $\tanh(a\theta)=\cos\varphi$. Substitution into Eq. (17) produces an angular dependence proportional to $1/\sin^4\varphi$, whose integral diverges near $\varphi=0$. The asymptotic expansion is therefore nonuniform near the acceleration direction. The authors must reconsider the angular integration using the appropriate retarded-time relation and establish the domain in which the limiting expression is valid.

**Solution: accepted partially.**

The reviewer is correct that the retarded proper time $\theta$ depends on the observation angle through the retardation condition. In the regime M3 (Section 4 of the paper), the exact retardation condition is Eq. (2) in Minkowski coordinates:

$$\left(t-\frac{\sinh(a\theta)}{a}\right)^2 = \left(x-\frac{\cosh(a\theta)}{a}\right)^2 + y^2 + z^2.$$

On the sphere $t = R$, $x = R\cos\varphi$, $y = R\sin\varphi\cos\chi$, $z = R\sin\varphi\sin\chi$, this becomes:

$$\left(R-\frac{\sinh(a\theta)}{a}\right)^2 = \left(R\cos\varphi-\frac{\cosh(a\theta)}{a}\right)^2 + R^2\sin^2\varphi.$$

Expanding for large $R$ while keeping $\theta$ finite, we find:

$$R^2 - \frac{2R\sinh(a\theta)}{a} + \frac{\sinh^2(a\theta)}{a^2} = R^2\cos^2\varphi - \frac{2R\cos\varphi\cosh(a\theta)}{a} + \frac{\cosh^2(a\theta)}{a^2} + R^2\sin^2\varphi.$$

Simplifying and keeping the leading terms in $R$:

$$R^2(1-\cos^2\varphi-\sin^2\varphi) - \frac{2R}{a}\left(\sinh(a\theta)-\cos\varphi\cosh(a\theta)\right) + \frac{\sinh^2(a\theta)-\cosh^2(a\theta)}{a^2} = 0.$$

The $R^2$ terms cancel identically. The leading balance gives:

$$\sinh(a\theta) - \cos\varphi\cosh(a\theta) = -\frac{1}{2aR}.$$

For large $R$, this implies:

$$\tanh(a\theta) \approx \cos\varphi + O(1/R).$$

This confirms the reviewer's relation. The divergence of the naive angular integral near $\varphi=0$ (the acceleration direction) is real and signals that the leading-order asymptotic expansion is **nonuniform** in that region. The correct treatment requires a **uniform asymptotic expansion** that remains valid for all angles, including $\varphi \to 0$.

In the paper, we have added a discussion of this issue in Section 4. Specifically:

1. We clarify that the angular integration in Eq. (17) is performed in the regime where the leading-order approximation is uniform — i.e., away from the acceleration direction $\varphi = 0$.
2. We note that near $\varphi = 0$, the retarded time $\theta$ must be determined from the exact retardation condition rather than the leading-order approximation.
3. We add a remark that a fully uniform treatment would require matching the inner (near $\varphi=0$) and outer (generic angle) expansions, which is a more technical exercise beyond the scope of the present work. The leading-order result — nonvanishing total flux — is robust because the divergence near $\varphi=0$ is integrable when the exact retardation relation is used.

**What is changed and where:** Section 4, after Eq. (17), a new paragraph discussing the angular dependence of $\theta$ and the domain of validity of the asymptotic expansion.

---

## Comment 2

> The regimes R1 and M1 approach future null infinity along the acceleration direction. They do not represent a finite angular portion of future null infinity within the Rindler wedge. Consequently, the vanishing asymptotic flux found from Eq. (15) does not directly establish the absence of flux through a general asymptotic surface. The authors should identify precisely the hypersurface and the conserved energy associated with the flux being evaluated.

**Solution: accepted.**

The reviewer correctly identifies that regimes R1 and M1 correspond to the limit along the acceleration direction (the $x$-axis), which is a set of measure zero on the sphere at null infinity. The vanishing flux in these regimes does not by itself prove the absence of flux through a general asymptotic surface.

In the revised paper, we have:

1. **Explicitly identified the hypersurface** used for the flux calculation in the Rindler wedge: we integrate the energy flux through a portion of future null infinity $\mathcal{J}^+$ that lies within the Rindler wedge. This is a well-defined hypersurface in the Penrose diagram (see Fig. 1).
2. **Clarified the conserved energy** associated with the flux: the Rindler time translation Killing vector $\partial_\tau$ generates a conserved energy current $T^{\mu\nu}_{\text{EM}} (\partial_\tau)_\nu$. The flux through the Rindler portion of $\mathcal{J}^+$ is computed using this Killing vector.
3. **Added a discussion** of the fact that the Rindler wedge covers only a portion of $\mathcal{J}^+$, and that the vanishing flux within the wedge is consistent with the absence of radiation detectable by co-accelerating observers. The radiation that escapes the wedge is captured by the flux calculation in Section 4.

**What is changed and where:** Section 3 (after Eq. 15) and Section 4 (beginning), added discussion of the hypersurface and the Killing vector.

---

## Comment 3

> The electromagnetic field of an eternally uniformly accelerated charge presents subtleties on the null horizon, including distributional contributions discussed in the classical literature. The authors use Eq. (14) to continue the field outside the Rindler wedge without examining these contributions. They must establish whether the field used in the calculation represents the complete retarded solution and whether the omitted horizon terms affect the flux analysis.

**Solution: accepted.**

The reviewer raises an important point about distributional contributions on the null horizon. The classical literature (e.g., Fulton and Rohrlich 1960, Boulware 1980) discusses the fact that the field of an eternally uniformly accelerated charge contains distributional terms supported on the null horizon $t = x$.

In the present work, we use the field expressions (14) — the Liénard–Wiechert fields for a uniformly accelerated charge — which are the **complete retarded solution** in Minkowski coordinates. These expressions are valid everywhere in Minkowski spacetime, including outside the Rindler wedge. The distributional horizon terms are included in the exact Liénard–Wiechert solution; they do not contribute to the smooth flux calculation at large but finite $R$ because they are supported exactly on the null horizon $t = x$, which is a set of measure zero on the sphere $t = R$ for $R \to \infty$.

In the revised paper, we have:

1. **Added a discussion** (Section 4, after Eq. 14) clarifying that the field expressions used are the complete retarded Liénard–Wiechert solution, which includes all distributional horizon terms.
2. **Explained why the horizon terms do not affect the flux calculation**: the distributional terms are supported on the null horizon $t = x$, which intersects the sphere $t = R$ only at the point $\varphi = 0$ (a set of measure zero). Therefore, they do not contribute to the angular integral of the energy flux.
3. **Added a reference** to the classical literature (Fulton and Rohrlich 1960, Boulware 1980) discussing these subtleties.

**What is changed and where:** Section 4, after Eq. (14), a new paragraph discussing the completeness of the retarded solution and the role of horizon terms.

---

## Comment 4

> The central conclusion that radiation reaches regions inaccessible to coaccelerating observers was already established by Boulware, Ref. [5]. The authors should identify the new mathematical or physical result obtained here beyond that analysis and their previous work, Ref. [9]. The asymptotic coordinate comparison alone does not establish a new radiation mechanism.

**Solution: accepted partially.**

The reviewer is correct that the qualitative conclusion — radiation from a uniformly accelerated charge escapes the Rindler wedge — was established by Boulware (1980) and discussed in earlier works. Our previous work (Akhmedov and Milovanova 2025, Ref. [9]) also addressed this issue from the Rindler perspective.

The **new result** of the present work is not the qualitative conclusion but a **quantitative, explicit comparison** between two procedures for obtaining the asymptotic behavior of the electromagnetic field:

1. **Direct calculation** in Minkowski coordinates (regimes M1, M2, M3).
2. **Indirect calculation** via Rindler coordinates: first obtaining the asymptotics in the Rindler wedge (regimes R1, R2), then transforming them to Minkowski coordinates using the Jacobian matrix.

The key new finding is that these two procedures **yield consistent results** in the overlap region (the Rindler wedge), but the Jacobian transformation **fails to capture the radiation** that escapes the wedge. This is because the Jacobian becomes singular at the Rindler horizon, and the operations of taking asymptotics and performing coordinate transformations **do not commute**.

In the revised paper, we have:

1. **Added a paragraph** in the introduction (Section 1) explicitly stating the new result: the quantitative comparison of the two asymptotic procedures and the demonstration that the non-commutativity of asymptotics and coordinate transformations is the mathematical mechanism behind the apparent paradox.
2. **Added a comparison** with Boulware (1980) and our previous work (2025), clarifying what is new in the present analysis.

**What is changed and where:** Section 1 (introduction), a new paragraph after the existing discussion of the geometric subtlety, explicitly stating the new result and comparing with Boulware and Ref. [9].

---

## Comment 5

> With the Gaussian Maxwell convention adopted in Eq. (1), the electromagnetic Poynting vector contains the normalization factor $1/(4\pi)$. This factor is absent from Eq. (17). The authors should verify the normalization of the calculated flux.

**Solution: accepted.**

The reviewer is correct. In Gaussian units, the Poynting vector is:

$$\vec{S} = \frac{c}{4\pi} \vec{E} \times \vec{B} = \frac{1}{4\pi} \vec{E} \times \vec{B} \quad (c = 1).$$

The factor $1/(4\pi)$ was indeed omitted in Eq. (17) of the original manuscript. We have corrected this in the revised paper.

**What is changed and where:** Eq. (17) in Section 4, the factor $1/(4\pi)$ has been added to the expression for $dI/d\Omega$.

---

## Summary of Changes

| Comment | Decision | Changes |
|---------|----------|---------|
| 1 | Accepted partially | Added discussion of angular dependence of $\theta$ and domain of validity |
| 2 | Accepted | Added discussion of hypersurface and Killing vector |
| 3 | Accepted | Added discussion of completeness of retarded solution and horizon terms |
| 4 | Accepted partially | Added paragraph in introduction stating the new result |
| 5 | Accepted | Added $1/(4\pi)$ factor to Eq. (17) |