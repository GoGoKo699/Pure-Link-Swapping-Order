# Finite checks

Use Python 3.10 or later. From the repository root run

```bash
python3 verification/check.py
```

The expected result is

```text
70 exact slope tests and 100 direct Bell label distributions agree. Closing two halves beats the one-front aligned construction at 100 links.
The branch inequality passed for 256 complex bras.
```

The script checks exact rational slope inequalities for 70 binomial distributions. It also computes direct Bell-record probabilities for 100 chain sizes, compares them to the fair-sign expression and checks that two inward sweeps beat aligned swaps at 100 links. The [mathematical argument](../science/result.md) supplies the general guarantee. These examples test finite identities and implementation assumptions.

[Overview](../README.md) · [Source code](check.py) · [Second part of the proof](../science/sweep.md)
