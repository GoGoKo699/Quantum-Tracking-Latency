# One tick makes quantum memory useful

A source sends a qubit each tick. A slowly switching classical sign selects either $`|0\rangle`$ or $`|+\rangle`$. How many labels will a receiver get wrong if it must give an answer every tick?

**An immediate answer needs only one classical bit of memory to attain the leading optimum. Allow one more arrival and a single retained qubit beats every receiver that stores only classical data.** The same qubit reaches the leading limit even against unrestricted quantum memory.

| Deadline | Retained memory | Mean errors per flip in the rare-switch limit |
| --- | --- | --- |
| Immediate | One bit, optimal even with arbitrary quantum storage | [1](science/model.md) |
| One tick later | Unlimited adaptive classical record | [0.94246](science/classical.md) to [0.946708](science/classical-delay.md) |
| One tick later | One qubit and one sign bit | [≈ 0.718438](science/receiver.md), [optimal](science/converse.md) |

The sign starts fair and flips independently with probability $`p`$ at each tick. Every report is final. The table divides long-run mean error per slot by $`p`$ and then takes $`p`$ down to zero. The delayed classical coefficient exists. Its exact value remains open.

**Even two classical bits benefit from waiting.** A [four-state receiver](science/classical-delay.md) keeps a sign and a confidence bit. On a click it always changes its guess for the future, but it revises yesterday’s answer only in one of the two confidence states. This saves about 5.33% of the leading error compared with immediate reporting.

## Why a later click can help

Imagine that the sign changes on Tuesday. A receiver using one tick of delay reports Monday's sign on Tuesday. A click on Tuesday that immediately changes the reported sign puts the boundary **one day too early**. A click on Wednesday places it exactly. The [receiver](science/receiver.md) mixes the incoming qubit with a retained amplitude so these two possibilities have different weights. Each tick uses one two-qubit unitary and readout, with a reset on a click.

## Can the best tracker also predict as well?

The [predictive work problem](https://github.com/GoGoKo699/Quantum-Predictive-Work-Hierarchy) scores the same stream just before each arrival. The receiver at $`r=0`$ makes one error per flip in the limit. Tuning it to the sharp tracking error costs about $`0.195865p`$ in predictive work per tick. **No causal instrument can reduce this leading cost while keeping the sharp error.** The [proof](science/prediction.md) uses the first opposite report to determine what can remain in memory.

## Can a dephasing memory still track a switch?

A single retained qubit preserving just half its off-diagonal amplitude each tick still beats every classical-record tracker with one tick of delay in the rare-flip limit.

[Derivation](science/dephased-tracker.md) · [Worked connection](learning/README.md) · [Finite check](verification/check_dephased_tracker.py)

## Reading routes

- [Scientific account](science/README.md) · [Experiment and theorem](science/model.md) · [Sharp lower bound](science/certificate.md)
- [Learning guide](learning/README.md) · [30 milestones](learning/milestones.md)
- [Related work](references/README.md) · [Bibliography](references/references.bib) · [Retrieval guide](llms.txt)

## Reproduce the checks

With Python 3.10 or later, run from the repository root

```bash
python -m pip install -r verification/requirements.txt
python verification/check.py
python verification/prefix.py
python verification/classical_delay.py
```

The [verification guide](verification/README.md) explains the stationary calculation, finite-block checks and exact arithmetic. The theorem concerns ideal measurements at squared overlap one half. It gives no finite-switching-rate optimality guarantee.

## Purpose

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
