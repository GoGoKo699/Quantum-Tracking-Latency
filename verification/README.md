# Reproducing the tracking checks

[Overview](../README.md) · [Proof map](../science/README.md) · [Program](check.py)

Use Python 3.10 or newer and the two packages in [requirements.txt](requirements.txt). From the repository root run

```bash
python -m pip install -r verification/requirements.txt
python verification/check.py
```

No data, sampling, network calls during the test or specialized hardware are needed. A successful run exits with status zero. Representative values from Python 3.12 with NumPy 2.3.5 and SymPy 1.14.0 follow.

| Quantity | Expected result |
| --- | --- |
| Mixing amplitude | 0.420242764012 |
| Previous-label error slope | 0.718437974823 |
| Current-label slope of the same device | 1.541833994118 |
| Previous-label error divided by flip probability at 0.001 | 0.7179568599 |
| First classical margin | 5557959/422500000000 |
| Second classical margin | 48328799/12590162000000 |

**Stationary experiment.** The program starts from the four rows of the [unitary](../science/receiver.md), applies a change or no change, then measures the flag. It solves the trace-normalized fixed-point equation and its derivative. Comparing both reporting times catches an off-by-one error that unitarity alone cannot detect. The slope tolerance is absolute 1e-11. The three finite probabilities are consistency checks with tolerance equal to the flip probability after normalization.

**Causality.** Exhaust all admissible single-switch output strings up to nine carriers using only the unchanged-prefix constraint. Independently form the [Gram matrix](../science/converse.md) for a detector that tests the old sign until its first click, including the no-click outcome. For lengths 2 through 39 check every diagonal sum, the residual identity and positivity up to numerical precision.

**Certificates.** Polynomial remainders check the [two sign reductions](../science/certificate.md) exactly. Rational arithmetic verifies both [classical tangent margins](../science/classical.md). Finite tests cover selected cases. The proofs establish the limits and the quantifiers over memory and policies.

## Check the first-report boundary

Run `python verification/prefix.py`. For blocks of four and nine, [this independent test](prefix.py) uses complex unitary updates, both with and without false alarms. It constructs the full first-report effects, including the no-report outcome, and separately evolves every silent prefix. The two Gram calculations agree within $`10^{-12}`$ after subtracting the extra endpoint. The check fails if that subtraction is omitted. These finite identities test the indexing in the [prediction proof](../science/prediction.md). The limiting uniqueness argument is analytic.

## Two-bit delayed receiver

Run `python verification/classical_delay.py` from the root. The [script](classical_delay.py) constructs an isometry for each confidence value, applies it to each actual incoming state and solves the eight-state stationary equations. It includes consecutive switches. The three switch probabilities are 0.001, 0.00001 and 0.0000001. Normalized errors approach 0.94670764. Reversing the click decision while preserving the memory update gives about 1.16622 instead. These checks address the [achievable coefficient](../science/classical-delay.md). They cannot establish optimality of the policy.

## Can a dephasing memory still track a switch?

From the project root run `python3 verification/check_dephased_tracker.py` with assertions enabled. Expect `OK` on the final line. The [derivation](../science/dephased-tracker.md) explains the finite example and its limits.
