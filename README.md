# Closing a pure-link chain from both ends

A chain has one pure pair per link. Closing the chain from both ends beats every left-to-right sequence of adaptive relay measurements by a factor of order √n.

For n links with fixed concurrence c strictly between zero and one, the optimal probability of an exact Bell pair in a single sweep has order

```math
\Theta_c\!\left(\frac{c^n}{\sqrt n}\right).
```

Two inward sweeps followed by a central swap reach order cⁿ. Even general finite-round local operations and classical communication cannot exceed cⁿ. Every trial counts. In the restricted sweep each relay retires after its measurement, and the endpoint filter comes last.

## How it works

The two inward protocols build pairs of comparable strength before filtering. A single propagating pair must instead face fresh links one at a time. Smoothing the eventual filtering probability yields a bound stable under every such measurement.

## Read and reproduce

- [Model and main result](science/result.md)
- [Why every adaptive sweep loses a square-root factor](science/sweep.md)
- [Learning guide and 30 milestones](learning/README.md) · [Scientific context](references/README.md)
- [Verification guide](verification/README.md) · [Reader map](llms.txt)

Run `python3 verification/check.py` from the repository root with Python 3.10 or later.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
