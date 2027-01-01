# How the two deadlines separate

[Overview](../README.md) · [Learning guide](../learning/README.md) · [Checks](../verification/README.md)

Consider an isolated switch. The last three inputs are old, new, new. A one-step receiver has to label the old input as the first new one arrives. It should report the new sign for the first time at the **second** new arrival. This is why optimizing the time to notice a switch can give the wrong design.

| Question | Where the argument is made |
| --- | --- |
| Can earlier history beat a fresh block that knows its starting sign? | [Model, deadlines and immediate optimum](model.md) |
| How can one qubit redistribute click times? | [Physical update, stationary error and rare changes](receiver.md) |
| Could arbitrary quantum processing beat this update? | [Count the opposite reports and retain the input overlaps](converse.md) |
| What fixes the exact minimum? | [A positive matrix inequality saturated by the receiver](certificate.md) |
| Can a classical tracker benefit from waiting? | [Four-state measurement and a finite-block characterization](classical-delay.md) |
| Can unlimited classical histories imitate it? | [Likelihood recursion and two rational tangents](classical.md) |
| How much predictive information survives sharp tracking? | [First opposite reports, equality and conditional entropy](prediction.md) |

## The common quantity

A switch at input $`j`$ followed by a click at $`j+d`$ incurs $`|d-1|`$ wrong answers when the receiver stays switched. In the converse, a general output string can alternate many times. Replacing it by its number of opposite reports gives the same absolute difference as a **lower bound**. For instance, among two targets the string 10 has the right count for 01 but makes two mistakes. This relaxation is sharp because the optimizing receiver follows a single boundary on each isolated switch.

The one-qubit update makes two paths to a click interfere. One amplitude comes from the new carrier, the other from the memory after a silent step. Their sum changes the click distribution while preserving the encoded overlaps. The certificate proves that these overlaps and causality alone already enforce the optimal cost. With only classical storage, adjacent estimates must use the same measurement record. The likelihood argument quantifies that additional constraint.

## Meaning of the separation

With immediate decisions, coherent storage cannot improve the leading error. With one extra arrival, the saving against every classical policy is at least 0.224 errors per expected flip in the limiting comparison. The absolute per-slot saving still vanishes with the switch probability. A classical receiver can also improve by using the extra observation to decide whether a detected change began on the preceding tick. Keeping a quantum amplitude yields a further improvement.

A larger delay, an imperfect memory, mixed emissions or a different overlap changes the optimization. In particular, the polynomial sign test in the certificate uses squared overlap one half. See [prior work and limits](../references/README.md) for the distinction from estimating one boundary or extracting work.

## [Can a dephasing memory still track a switch?](dephased-tracker.md)

A single retained qubit preserving just half its off-diagonal amplitude each tick still beats every classical-record tracker with one tick of delay in the rare-flip limit.
