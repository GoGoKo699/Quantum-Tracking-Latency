# Tracking a bit with a reporting deadline

[Overview](../README.md) · [Proof map](README.md) · [Receiver](receiver.md)

## Experiment

Start with a fair sign $`X_0`$. Immediately before each slot, flip the sign independently with probability $`p`$, where $`0\lt p\lt 1/2`$. The source emits one qubit per slot. Use $`|0\rangle`$ for the positive sign and $`|+\rangle=(|0\rangle+|1\rangle)/\sqrt 2`$ for the negative sign. Their overlap and the length of the orthogonal component are $`c=s=1/\sqrt2`$. Any pure pair with this overlap is equivalent up to a unitary and phases.

The carriers are independent conditional on the trajectory. The receiver knows the states and $`p`$ and has no access to the actual signs, flip times or source. There is no feedback to the source. This model assigns a classical sign even when nobody measures the carrier.

Each answer $`\widehat X_t`$ is due after processing slot $`t+\ell`$ and before the next arrival. Reports are final and every label counts. Early answers can be stored. A policy can depend on time and the entire classical record. Receiver systems start independent of the source.

- **Q** allows arbitrary joint processing of each new carrier and all retained systems, with unlimited quantum memory.
- **C** permits any measurement on the current carrier with fresh ancillas and private randomness. Only classical data can pass between arrivals. Even a carrier parked intact for one slot would count as quantum memory.

For class $`A\in\{Q,C\}`$ define the risk

```math
R_A(p,\ell)=\inf_{\pi\in A}\limsup_{T\to\infty}
\frac1T\sum_{t=1}^T\Pr_\pi(\widehat X_t\ne X_t).
```

Divide by $`p`$ to obtain mean mistakes per expected flip. The long-time limit comes first. Paths with multiple changes count.

## Theorem

Let $`r`$ solve $`r(1+cr)^2=c`$ on the positive real line. Then

```math
\begin{aligned}
\lim_{p\downarrow0} R_Q(p,0)/p
&=\lim_{p\downarrow0} R_C(p,0)/p=1,\\
\lim_{p\downarrow0} R_Q(p,1)/p
&=\alpha=r^2+\frac{1-cr}{1+cr}
\approx 0.718437975,\\
\lim_{p\downarrow0} R_C(p,1)/p&=\gamma_C\in[0.94246,0.946708].
\end{aligned}
```

The [receiver](receiver.md) attains the quantum coefficient with one retained qubit and a sign bit. The [quantum converse](converse.md) and [classical bound](classical.md) use the reduction below. The [two-bit policy and renewal argument](classical-delay.md) give the classical upper bound and existence of the limit. Its exact value and the finite-rate optima remain open here.

## Known previous sign reduction

Partition the stream into blocks of $`n`$ consecutive carriers. In each block reveal the sign immediately before the block and score only its first $`n-\ell`$ labels. Their deadlines all fall inside the block. Conditional on the revealed sign, all incoming memory and earlier outcomes are independent of the future flips. A fresh block receiver can prepare their conditional state and simulate any pending output obligations internally. Each block's expected scored loss is therefore at least the optimum of the easier isolated experiment. The two starting signs are equivalent by a unitary exchange. Divide by **all** $`n`$ slots and average over complete blocks. This lower bound holds for every policy, including ones varying with $`p`$.

For Q relax the isolated experiment to a positive operator-valued measure (POVM) $`(F_y)_y`$ on the block, with outcomes the scored strings. Summing effects for a fixed prefix of $`k`$ answers must give an effect on the first $`k+\ell`$ carriers tensored with identity on the rest. This follows by tracing out future trace-preserving operations. These constraints, positivity and normalization define a compact set in finite dimension. Every physical receiver induces such effects. We need no converse implementation. For C use the smaller compact set of [classical trees](classical.md).

Fix $`n`$. Always reporting the initial sign costs $`O_n(p)`$. Along a sequence approaching the lower limit of optimal block cost divided by $`p`$, extract a convergent subsequence of optimizing POVMs. Since no flip has probability $`(1-p)^n`$, the limit makes zero errors on that input. Each single-flip path has probability $`p(1-p)^{n-1}`$. Dropping all other nonnegative terms and using continuity gives

```math
\liminf_{p\downarrow0}\frac{R_A(p,\ell)}p
\ \ge\ \frac1n\min_F\sum_{j=1}^n
\mathbb E_j[\text{wrong scored labels}].
```

Here $`F`$ ranges over the corresponding set with zero loss on the unchanged path. The subscript $`j`$ fixes a sole flip before carrier $`j`$. A policy at positive $`p`$ may make false alarms. Only its limiting block measurement faces the zero-loss condition. Increasing $`n`$ afterward avoids any uniform approximation in $`np`$.

## Why immediate decisions need only one bit

At zero delay, the effect for reporting the opposite sign at slot $`t`$ in the limiting block annihilates the unchanged prefix. It is bounded above by the projection onto that prefix's orthogonal complement. If the sole switch was at $`j\le t`$, the probability of a miss is at least the squared overlap $`c^{2(t-j+1)}`$. Summing and dividing by the block length gives the lower bound

```math
\lim_{n\to\infty}\sum_{k=1}^n\frac{n-k+1}{n}c^{2k}
=\frac{c^2}{1-c^2}=1 .
```

Test for the state orthogonal to the present guess and change the guess only on that outcome. The stationary error is $`p/(1+2p)`$ by the [one-bit recurrence](receiver.md). This matches the bound in both classes.

With a later deadline, a click can describe a switch **after** the target label. The [count bound](converse.md) accounts for this cost without requiring reports to follow a single estimated switch.
