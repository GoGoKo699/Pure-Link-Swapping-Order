# Learning guide

## Source bridge

[S. Perseguers, G. J. Lapeyre Jr., D. Cavalcanti, M. Lewenstein and A. Acín, Distribution of entanglement in large-scale quantum networks, arXiv v3 (2013)](https://arxiv.org/pdf/1209.5303v3)

Sections 2.2.4 and 2.3 explain entanglement swapping and repeaters. For this chain use a log amplitude ratio x for the Schmidt pair. It makes concurrence sech x, and the two possible aligned imbalances become the steps of a walk.

The first 12 milestones develop the background needed to answer “Which probability distinguishes the operating orders?” The last 18 connect the mechanism and its limits to the question “What order advantage survives optimization?”

## Background

| Step and dependency | Question | Understanding target and source |
|---|---|---|
| M01 · start | How is a pure qubit pair described? | Choose Schmidt bases and record the two nonnegative Schmidt amplitudes. [Source](https://arxiv.org/pdf/1209.5303v3) |
| M02 · M01 | What fixes the concurrence? | Twice the absolute determinant of a normalized amplitude matrix gives the pair concurrence. [Model](../science/result.md) |
| M03 · M02 | Why parameterize a pair by x? | The amplitude ratio is exponential in x and concurrence is its hyperbolic secant. [Model](../science/result.md) |
| M04 · M03 | How does one concentration filter work? | Attenuate the larger amplitude until the two successful amplitudes match. [Model](../science/result.md) |
| M05 · M04 | What prevents a better endpoint filter? | Use concavity of the smaller eigenvalue on the reduced state of the unmeasured party. [Model](../science/result.md) |
| M06 · M05 | What does a relay hold? | Only the neighboring halves of two independent links are locally available for the swap. [Source](https://arxiv.org/pdf/1209.5303v3) |
| M07 · M06 | How is a rank-one measurement contracted? | Reshape a bra to a matrix inserted between the two link matrices. [Model](../science/result.md) |
| M08 · M07 | Why are outcome probabilities essential? | A highly entangled pair in one rare branch need not give useful total success. [Model](../science/result.md) |
| M09 · M08 | Which basis changes are free? | Use recorded outcomes and local basis choices to align successive Schmidt coordinates. [Model](../science/result.md) |
| M10 · M09 | What is the restriction of one sweep? | Each measured relay retires and the next stage touches just one fresh link. [Model](../science/result.md) |
| M11 · M10 | What changes with two inward sweeps? | A final station can compare two already-extended links with similar strengths. [Model](../science/result.md) |
| M12 · M11 | Which probability distinguishes the operating orders? | Count the probability of delivering an exact Bell pair including every failed attempt. [Model](../science/result.md) |

## Research argument

| Step and dependency | Question | Understanding target and source |
|---|---|---|
| M13 · M12 | What are the two aligned imbalances? | Multiplying diagonal and antidiagonal amplitudes gives the absolute sum or difference of x and a. [Model](../science/result.md) |
| M14 · M13 | Why does a fair walk appear? | Group outcomes by the sign of the increment and weight each branch by concurrence. [Model](../science/result.md) |
| M15 · M14 | What sets the square-root penalty? | The central binomial mass is of inverse-square-root order and distant imbalances are exponentially discounted. [Check](../verification/README.md) |
| M16 · M15 | How can a swap give deterministic concurrence? | Use a Hadamard followed by a Pauli so every entry of the normalized bra has equal magnitude. [Model](../science/result.md) |
| M17 · M16 | How should the chain be split? | Balance the numbers of links and evaluate the final filter on the weaker half. [Model](../science/result.md) |
| M18 · M17 | Why can unrestricted local protocols do no better in order? | Multiply the local determinant bounds and sum trace weights using completeness. [Model](../science/result.md) |
| M19 · M18 | How is an arbitrary measurement refined? | Expose rank-one outcomes and allow the later stations to exploit the extra record. [Proof](../science/sweep.md) |
| M20 · M19 | Which quantity is charged to each outcome? | Express probability times output concurrence through the determinant of the relay bra. [Proof](../science/sweep.md) |
| M21 · M20 | Why can the determinant be enlarged in the bound? | Nonnegative decreasing potentials improve as the normalized imbalance decreases. [Proof](../science/sweep.md) |
| M22 · M21 | How do diagonal and off-diagonal entries separate? | Use convexity in the hyperbolic cosine of the imbalance. [Proof](../science/sweep.md) |
| M23 · M22 | How does the measurement sum collapse? | Apply homogeneous concavity in paired entry weights and use their completeness sums. [Proof](../science/sweep.md) |
| M24 · M23 | What interferes with iterating the raw filter? | A translated cusp can spoil the required convexity even for an elementary Bell step. [Proof](../science/sweep.md) |
| M25 · M24 | How is the filter smoothed? | Convolve its exponential profile with the density of three independent uniform variables. [Proof](../science/sweep.md) |
| M26 · M25 | Why do three dimensions appear? | Represent a one-dimensional function as the marginal of a decreasing radial density. [Proof](../science/sweep.md) |
| M27 · M26 | How are the radial inequalities checked? | Compare adjacent binomial differences divided by the knot positions. [Check](../verification/README.md) |
| M28 · M27 | Why does convolution preserve the needed structure? | Integrate intersections of balls and use monotonicity in their separation. [Proof](../science/sweep.md) |
| M29 · M28 | What closes the induction? | Combine the measurement inequality with the translated smoothing recurrence for each fresh link. [Proof](../science/sweep.md) |
| M30 · M29 | What order advantage survives optimization? | The adaptive sweep upper bound matches the aligned walk, while two inward sweeps attain the larger concurrence scale. [Model](../science/result.md) |

[Overview](../README.md) · [Scientific context](../references/README.md)
