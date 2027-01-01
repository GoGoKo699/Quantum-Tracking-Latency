# From a single measurement to a stream

[Project](../README.md) · [30 milestones](milestones.md) · [Proof map](../science/README.md)

Read John Watrous, [*The Theory of Quantum Information*](https://cs.uwaterloo.ca/~watrous/TQI/), Cambridge University Press, 2018. The linked author manuscript supplies the measurement theory used here. The deadline and rare-switch arguments are developed in the project.

## Translate the textbook

| Read | Use here |
| --- | --- |
| [Chapter 2, §2.1](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) on registers and states | Separate the classical sign register from its emitted qubit. Conditioning on the path gives a tensor product. Averaging over paths correlates the carriers. |
| Chapter 2, §§2.2–2.3 on channels and measurements | A measurement effect gives a probability. An instrument also says which memory state survives. Follow the silent branch of [one update](../science/receiver.md) before summing over outcomes. |
| [Chapter 3, §3.1.1 and §3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) on binary discrimination and fidelity | Use overlap amplitude $`c`$ for the state vectors and squared overlap $`c^2`$ for a projection probability. Check which appears in each [classical likelihood inequality](../science/classical.md). |
| [Chapter 1, §§1.1–1.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) on linear algebra, convexity and probability | A Gram matrix records inner products. A positive residual comes from removing an orthogonal projection. This is the starting point of the [certificate](../science/certificate.md). |

## Work one boundary by hand

Suppose the known sign is positive. The next three signs are positive, negative, negative. A test for the state orthogonal to $`|0\rangle`$ cannot click on the first carrier. Its probability of clicking on the second is one half.

With an immediate deadline a click on carrier two correctly labels the first negative sign. With one tick of delay the same click, if used to toggle the reported sign immediately, mislabels the **first** carrier. A click on carrier three would put the boundary exactly where it belongs. This is the origin of the absolute difference in the [count argument](../science/converse.md).

Now keep a coherent amplitude after silence. On the first changed input the receiver clicks with probability $`r^2/2`$. The amplitude for the first click on the second changed input, conditional only on the initial matched state and including the amplitude for first-step silence, is $`s(rc+1-r^2)`$. Squaring the sum retains an interference term. Recording which contribution occurred would remove it.

## What remains to prove

A single switch is a useful example. The [model](../science/model.md) justifies its use in a lower bound by first fixing a block length. The [receiver](../science/receiver.md) separately shows why recurrent changes have the predicted leading cost. Finally the proof must allow arbitrary, even nonmonotone, reports. Follow [M19–M30](milestones.md) to see why a count and a matrix inequality suffice.

## From a report to a prediction

For M30 read [Watrous, Chapter 5](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf), Theorems 5.35–5.36, on data processing and strong subadditivity. Condition on an extra classical register in a proof. Discarding that register cannot reduce conditional entropy. Use this direction to check why [giving away the starting sign](../science/prediction.md) bounds what a real tracker can predict.

For a flip at arrival two in a four-input block, no opposite report gives $`h=5`$ and misses targets two and three. An opposite report on arrival two is early by one. Before arrival three the surviving changed branch has age one. Find it in the prefix Gram matrix, then explain why the age-zero branch must be included even though its flip has yet to affect the memory.

## Decide when to backdate a change

For M28–M30, use Chapter 2 again. Verify that the two amplitude vectors in the [classical policy](../science/classical-delay.md) have the same Gram matrix as the carriers. Replace the confidence bit by a constant and explain which choice the receiver loses. Then calculate the report probabilities from the eight-state chain in the [script](../verification/classical_delay.py). Only four states belong to the receiver. The hidden sign doubles the state count for analysis.

For the block argument use the same isometry idea to construct an unambiguous measurement. Check why solving only a finite block with a known starting sign would give a bound in just one direction. The saved answer covers the uncertain interval until the next conclusive observation.

## Can a dephasing memory still track a switch?

Follow the off-diagonal entry through one silent update and one storage step. The diagonal survives but the coherence is halved. Compare the rare-flip error coefficient with the lower bound for classical records.

[Follow the argument](../science/dephased-tracker.md) · [Check the example](../verification/check_dephased_tracker.py)
