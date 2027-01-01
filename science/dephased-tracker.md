# Can a dephasing memory still track a switch?

**A single retained qubit preserving just half its off-diagonal amplitude each tick still beats every classical-record tracker with one tick of delay in the rare-flip limit.**

Use the [switching source](model.md) at squared overlap one half. The fair sign flips with probability p each tick. Report yesterday's sign after today's input. Between ticks dephase the retained qubit in its computational basis, multiplying the off-diagonal entries by λ in [0,1]. No noise flag is available. The sign record and within-tick controls are ideal.

For the [one-qubit receiver](receiver.md) at any fixed rotation parameter 0 ≤ r < 1 the long-run error per tick is α(r,λ)p + O(p²), where c = 1/√2 and

> α(r,λ) = r² + (1−cλr)/(1+cλr).

In particular at λ = 1/2 and r = 1/4 it is below 0.91 errors per rare flip, against the [classical lower bound](classical.md) above 0.942. The classical comparison allows an unlimited adaptive record. The coefficient is exact for the specified receiver. It does not establish the optimal noisy receiver or a universal threshold.

## Sum the silent probabilities

Keep the matched and mismatched silent operators B and A from the [gate description](receiver.md). In particular with u = √(1−r²),

> A maps (x,y) to (cx, cu x−ry).

A click toggles the sign and resets the memory to the ground projector E. Starting with E immediately before the first changed input, let Y₀ = E and set Yⱼ₊₁ = A D(Yⱼ) A*, where D is the dephasing. Its trace Sⱼ is the probability of at least j silences after an isolated change. Denote the sum over j ≥ 0 of the two diagonal entries by U and W respectively and the sum of the real off-diagonal entries by V. These sums converge since the real triangular recursion has diagonal c², −crλ, r² in that order. Multiplying the matrices gives

> U = 1+c²U = 2,  
> V = c²uU−crλV = u/(1+crλ),  
> W = c²u²U−2curλV+r²W = (1−crλ)/(1+crλ).

If N is the number of silences before the click, E N = U+W−1 = 1+W. A first-tick click occurs with probability r²/2. One tick of delay charges |N−1| errors, so E|N−1| = W+r². Complete dephasing sets W = 1 and destroys the saving.

## Why isolated changes give the stationary slope

In the [stationary recursion](receiver.md) for matched and mismatched density matrices insert D before each silent update and in each click probability. At p = 0 the matched excited population and coherence still contract with factors c²r² and −crλ. The mismatched silent block has the three eigenvalues just computed, with the imaginary coherence also multiplying by −crλ. The only remaining eigenvalue is the simple unit eigenvalue for (E,0). Thus the trace-one stationary pair is analytic near zero and attracts all initial states for sufficiently small p.

The mismatched component is O(p). The matched excitation and coherence are O(p²) because their only source is a second switch of this mismatched component and every click resets to E. Hence to first order the mismatched component is p times the sum of Yⱼ for j ≥ 1. With no switch at the next tick a wrong delayed answer requires another silence, giving p times the sum of Sⱼ for j ≥ 2. With a switch, to first order it requires a first-tick click, giving p(1−S₁). These terms sum to the isolated-change coefficient. The order of limits is long observation first and p tending to zero second.

## Set the rotation for a calibrated link

The coefficient has positive second derivative. Its minimum in this family satisfies r(1+cλr)² = cλ, with r = 0 at complete dephasing. The half-retention witness above uses a convenient fixed rational setting. Dephasing keeps the ground state invariant, which is essential for the argument. A noise mechanism that creates excitations during long matched runs would require a separate analysis.

## A reproducible check

Iterate the silent density matrix and sum the first-click displacement probabilities at three memory qualities. In particular half retention gives a coefficient near 0.90. Run `python3 verification/check_dephased_tracker.py` from the repository root with Python 3.10 or later. The last line should be `OK`. The finite calculation illustrates the mechanism. The proof above supplies the general guarantee.

[Project overview](../README.md) · [Check the computation](../verification/check_dephased_tracker.py)
