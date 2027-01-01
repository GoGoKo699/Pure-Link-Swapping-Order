# Why every adaptive sweep loses a square-root factor

[Overview](../README.md) · [Model and theorem](result.md) · [Why every adaptive sweep loses a square-root factor](sweep.md) · [Sources](../references/README.md)

## A bound for every adaptive measurement in a sweep

Let P f(x)=[f(x+a)+f(x−a)]/2 for an even function. Suppose f≥0 is twice continuously differentiable, decreasing on x≥0, convex as a function of cosh x, and f''≤f. Whatever rank-one measurement joins A(x) to A(a), with probabilities pᵢ and next imbalances z_i,

```math
\sum_i p_i C(z_i) f(z_i)\le C(x)c\,(P f)(x).
```

A measurement with coarser outcomes can be refined, which can only help. The proof also applies to integrated outcomes. To verify it, reshape one bra into B and denote its squared entry magnitudes in row order by q,u,v,r. Put d=|det B|. Its output amplitude is A(x)BA(a). Then p C(z)=C(x)c d/2 and

```math
\cosh z=\frac{q e^{x+a}+r e^{-x-a}+u e^{x-a}+v e^{-x+a}}{2d}.
```

Zero determinants give no success. Increasing d to √(qr)+√(uv) can only increase d f(z), by monotonicity and nonnegativity. Convexity in cosh z bounds this increased quantity by

```math
\sqrt{qr}\, f\!\left(x+a+\frac{\log(q/r)}{2}\right)+\sqrt{uv}\, f\!\left(x-a+\frac{\log(u/v)}{2}\right).
```

Use continuity at zero. Each term is homogeneous concave in its two weights, since the second derivative of √t f(y+log(t)/2) is (f''−f)/(4 t^(3/2)). Each entry weight sums to one over outcomes by completeness. Summing yields f(x+a)+f(x−a) before multiplying by C(x)c/2. This proves the bound. Merely iterating the last-filter formula would be invalid because it has a corner and its translates need not obey the required convexity.

## A smoothing function that survives every step

Let h=2a, K the density of the sum of three independent uniforms on [−h/2,h/2], and g(x)=exp(−|x|). Define fₘ=exp(3a) g ∗ (Pᵐ K), where ∗ denotes convolution on the real line. Then f₀≥g by the triangle inequality, f_(m+1)=P fₘ and fₘ''=fₘ−2 exp(3a)Pᵐ K ≤ fₘ. The maximum of Pᵐ K is bounded by a constant times 1/√(m+1) for fixed a because it is a sum of translates spaced by h, with at most four overlapping and binomial weights. Convolution with the integrable function g preserves this order as an upper bound for fₘ.

We prove that fₘ is decreasing and convex in cosh x. An even integrable density F decreasing on the positive half-line with −F'(x)/x nonincreasing is the first-coordinate marginal of a radial decreasing density in three dimensions. Indeed use radial density −F'(r)/(2πr) and integrate over the transverse plane. This includes g up to normalization. The radial singularity at the origin is integrable. Such marginals are closed under convolution because the overlap volume of two balls decreases with separation. This follows by slicing parallel to the line of centers and then integrating over ball radii by the layer-cake formula.

For F=Pᵐ K, let pⱼ=binom(m,j)/2^m extended by zero. The differentiated uniform convolution is a difference of triangular functions. Thus −F' interpolates linearly at knots xⱼ=h(j+1/2−m/2), with values (pⱼ−p_(j+1))/h². For positive knots through j=m the slopes from the origin are

```math
\frac{p_j-p_{j+1}}{h^2 x_j}=\frac{2p_j}{(j+1)h^3}.
```

These are nonnegative and nonincreasing. Beyond the support they vanish. From zero to the first positive knot use oddness. On each linear piece the same ratio property holds throughout by interpolation. This proves the required marginal property of F and hence of fₘ. In particular −fₘ'(x)/sinh x is nonincreasing since x/sinh x is positive decreasing. This is exactly convexity in cosh x, extended continuously to x=0.

Backward induction now bounds any sweep with m fresh links and initial pair A(x) by C(x)c^m fₘ(x). The base is the last filter. Each induction step is the measurement inequality and the smoothing recurrence. Taking x=a,m=n−1 proves the upper bound.

[Reproduction and finite checks](../verification/README.md)
