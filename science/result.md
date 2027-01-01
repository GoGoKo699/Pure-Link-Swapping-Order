# Closing a pure-link chain from both ends

One pure nonmaximally entangled pair of concurrence c in (0,1) lies on each of n consecutive links, in known bases. All probabilities include failed attempts. Ask for a heralded exact Bell pair. In a sweep from left to right each relay makes an arbitrary measurement on its two qubits, depending on every earlier outcome, then retires with no quantum output. Local basis changes are free. The endpoints filter by local operations and classical communication after the sweep. The optimal success is

```math
\Theta_c\!\left(\frac{c^n}{\sqrt n}\right).
```

Two inward sweeps followed by a central swap attain Θ_c(cⁿ), optimal in order even against general finite-round local operations and classical communication. Thus permitting a second propagating pair changes the attainable probability by a factor of order √n. The first converse concerns the stated sweep order only. It does not cover relays holding quantum systems for later use.

## Normalization and the two protocols

Use the Schmidt amplitude matrix A(x)=diag(exp(x/2),exp(−x/2))/√(2 cosh x), x≥0. Write C(x)=sech x for its concurrence and a>0 for C(a)=c. An optimal last filter succeeds with probability 2 times the smaller squared Schmidt coefficient, C(x)exp(−x). A diagonal attenuation achieves it. The converse is monotonicity on average of the smaller Schmidt probability by concavity of the minimum eigenvalue of the unmeasured party's reduced state, using the Schmidt support in each pure branch.

In a sweep, a Bell measurement aligned to the Schmidt bases produces imbalances |x±a|. Within each of the two signs, the sum of probability times concurrence is C(x)c/2. Accordingly, writing Sₙ for a sum of n independent fair signs, successive aligned measurements and the final filter give exactly

```math
c^n\,\mathbb E\exp(-a|S_n|).
```

The central binomial mass and summability of exp(−a|j|) give the claimed lower order. These fair signs describe concurrence-weighted paths, not physical equiprobable outcomes.

For the inward protocol, grow each half with the orthonormal Bell basis of matrices PH/√2 where H is the normalized two-dimensional Hadamard matrix and P ranges over the four Pauli matrices. In Schmidt coordinates all entries have modulus 1/2. Every outcome has probability 1/4 and resulting concurrence equal to the product of the two input concurrences by the determinant formula. Reorient the surviving ends by their recorded bases. For n≥2 the two halves therefore have concurrences c^floor(n/2) and c^ceil(n/2). The aligned Bell measurement at the central junction followed by optimal filters succeeds with probability 1−√(1−c^(2 ceil(n/2))), by the two-sign formula. This is at least c^(n+1)/2.

For a converse, fully refine successful branches of any finite-round local protocol by measuring leftover local systems. Purity of the target preserves success. Each branch has two endpoint matrices of size 2 by 2 and one bra reshaped into a 2 by 2 matrix at each of n−1 relays. Contracting the chain multiplies these matrices and the n supplied amplitude matrices up to transposes. If the result is an unnormalized Bell state its probability equals twice the absolute determinant, hence 2(c/2)^n times the product of the n+1 local absolute determinants. Each is bounded by half its squared Frobenius norm. The sum of products of these squared norms is at most the full input dimension 4^n by completeness. This proves the upper bound cⁿ.

## Six identical links

For c=4/5, each link has Schmidt probabilities 4/5 and 1/5. The aligned protocol on six links delivers an exact pair with probability 0.11584. Two deterministic three-link halves followed by an aligned swap give probability 1−√(1−(4/5)⁶), about 0.1410. This compares two concrete protocols. The separation against optimized sweeps requires the full argument.

Continue with [why every adaptive sweep loses a square-root factor](sweep.md).

[Overview](../README.md) · [Model and theorem](result.md) · [Why every adaptive sweep loses a square-root factor](sweep.md) · [Sources](../references/README.md)
