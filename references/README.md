# What the deadline changes

[Overview](../README.md) · [Proofs](../science/README.md) · [BibTeX](references.bib)

## Same source, different output

[Gerhold and Fiderer](https://arxiv.org/abs/2612.29371), Theorem 2, Corollary 1 and Appendices H and J, analyze the same symmetric hidden Markov bit with pure nonorthogonal outputs. Their classical strategy uses one bit. Deferring an update by one carrier gives a quantum advantage in mean work. The [predictive work hierarchy](https://github.com/GoGoKo699/Quantum-Predictive-Work-Hierarchy/blob/8657208e729a3c46d73066f60d55e36a39032979/science/delay.md) considers further doublings of coherent memory.

For the present score, storing a carrier and applying the old decision rule to it one tick later gives exactly the old sequence of answers with a time shift. The work advantage alone implies no reduction in mistakes. The [new update](../science/receiver.md) mixes two amplitudes before making the next decision. The unrestricted bound shows why one extra qubit suffices to leading order for this score.

[Quantum observer redundancy](https://github.com/GoGoKo699/Quantum-Observer-Redundancy/blob/c526b4eeca1364678f8ccaeacf4c54ea2676955c/science/model.md) compares causal observers of a driven qubit's output against a terminal projective measurement. Its nulling mechanism and the idea of revealing an earlier state motivate the immediate benchmark. Here the entire hidden sign path exists independently of the receiver, and every sign gets a separate deadline.

## Change points and smoothing

- [Sentís et al.](https://arxiv.org/abs/1605.01916) study exact localization of a single change. The overlap matrix decaying geometrically with displacement is inherited. [Online unambiguous identification](https://arxiv.org/abs/1802.00280) permits inconclusive answers. Here even a near miss counts once for each label it moves.
- [Mohan, Sikora and Upadhyay](https://arxiv.org/abs/2312.04023), Section 3.1, use general rewards and Gram matrices. A whole-record optimization of absolute error omits the prefix constraints. [Chen and Ma](https://arxiv.org/abs/2610.38345), supplementary Lemma J1.2, treat covariant risk including clipped displacement for continuous shifts. We use a one-sided index forced by the reporting deadline.
- [Fanizza, Hirche and Calsamiglia](https://arxiv.org/abs/2208.03265) bound detection delay subject to a false-alarm requirement. Here switching recurs and reporting a change too early or too late incurs label errors. [Tsang](https://arxiv.org/abs/0904.1969) develops time-symmetric inference from observations. Our optimization also chooses which quantum information survives between observations.

## Measurement restrictions

[Wallden, Dunjko and Andersson](https://arxiv.org/abs/1312.5205), Theorem 3, use independent priors for their additive-cost local optimality result. Our carriers are independent only **given** the path. The prior labels are correlated, which is precisely where that reduction breaks down.

[Quantum delayed syndrome decoding](https://github.com/GoGoKo699/Quantum-Delayed-Syndrome-Decoder/blob/5d7d21f5b54628a9df9f1ea59066d14395204722/science/model.md) also retains a qubit. It receives an exact parity syndrome before deciding a logical bit. No such side information arrives here.

The specific contribution is the joint comparison of two deadlines under one per-label loss. The [count inequality](../science/converse.md) applies to arbitrary causal reports. A [positive certificate](../science/certificate.md) gives equality for the one-qubit device, while the [classical evidence recursion](../science/classical.md) proves a strict gap. These statements concern rare flips at fixed squared overlap one half.

## Predictive work at the tracking optimum

The [work model](https://github.com/GoGoKo699/Quantum-Predictive-Work-Hierarchy/blob/8657208e729a3c46d73066f60d55e36a39032979/science/model.md) fixes the pre-input convention. Its hierarchy optimizes prediction without a reporting deadline. The [joint bound](../science/prediction.md) uses equality in the tracking certificate to constrain the memory of any instrument that also meets the error target. The textbook ingredients are the channel and conditioning results in the [learning guide](../learning/README.md).

## One-slot classical improvement

The [two-bit measurement policy](../science/classical-delay.md) targets repeated final reports under stationary Hamming loss. It uses both the old confidence and the new outcome. Its block characterization restarts after a conclusive observation and charges every intervening label. Recovering one change point or maximizing mean work would score those decisions differently.
