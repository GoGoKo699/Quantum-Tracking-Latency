# One slot of delay with classical memory

[Project overview](../README.md) · [Model and block reduction](model.md)

## Result

Suppose $`c=s=1/\sqrt{2}`$. A receiver can choose each carrier's measurement using its entire classical record. It may keep unlimited classical information, but no quantum system can pass from one carrier to the next. The estimate of $`X_t`$ is due after carrier $`t+1`$. Let $`R_C(p,1)`$ be the infimum over these receivers of the limsup of the time-averaged error probabilities. Then

```math
\liminf_{p\downarrow 0}\frac{R_C(p,1)}{p}
\ \ge\ \frac{47123}{50000}
\ =\ 0.94246.
```

The [companion construction](classical-delay.md) proves that the limit exists and is strictly below 0.946708. It uses the same single-flip sum defined below.

The key constraint comes from using the same record for consecutive decisions. The last carrier available to decide $`X_t`$ also contributes to the evidence for $`X_{t+1}`$. We track both roles with one likelihood statistic.

## A finite block and the classical restriction

Use the [known previous sign reduction](model.md) on $`n\ge 2`$ carriers. Condition on the revealed sign $`X_0`$. Call that sign 0 and the other sign 1. Write $`\psi_0,\psi_1`$ for their unit state vectors and choose phases so their inner product is $`1/\sqrt{2}`$. Score the estimates $`\widehat b_t`$ of the relative signs for $`1\le t\le n-1`$. We can store any early decision until its deadline.

Let $`P_0`$ denote the record law with no flip. For $`1\le j\le n`$, let $`P_j`$ denote its law when the only flip occurs just before carrier $`j`$. We will bound the unweighted sum of single-flip losses

```math
A_n=\sum_{t=1}^{n-1}\sum_{j=1}^{n}
P_j\!\left(\widehat b_t\ne \mathbf{1}_{\{j\le t\}}\right)
```

for trees with $`P_0(\widehat b_t=1)=0`$ at every deadline. The sum includes $`j=n`$ because the final carrier can change the decision for $`t=n-1`$.

### Why the limiting receiver is still local

We show that at fixed $`n`$ the possible joint POVMs for the announced bits form a compact set and each has a finite classical tree realization. This includes continuous measurement outcomes and randomized choices. Compress each carrier to the two-dimensional span of the states. At a node all processing of the current carrier can be collected into a single POVM. Its outcome includes any private randomness, the bit due now if there is one, and the information used to choose the continuation.

Proceed backwards from the trivial terminal POVM. Suppose the possible continuation POVMs $`B=(B_d)_d`$ for future bit strings $`d`$ form a compact set. Let $`E(dx)`$ be the current POVM. With $`\mu(dx)=\mathrm{tr}E(dx)/2`$ we have

```math
E(dx)=2F_x\,\mu(dx),\qquad F_x\succeq 0,\qquad \mathrm{tr}F_x=1
```

almost everywhere, by taking entrywise densities with respect to the trace measure. Write $`b(x)`$ for the current announcement, with a single dummy value if none is due. Since only classical information survives, the effective POVM for this node is

```math
M_{b,d}=\int 2\,\mathbf{1}_{\{b(x)=b\}}\, F_x\otimes B_{x,d}\,\mu(dx).
```

Allow every trace-one positive $`F`$, every current announcement and every admissible continuation in the integrand. This gives a compact set of tuples in a finite-dimensional real vector space. Its convex hull is compact by Carathéodory's theorem. The integral belongs to that hull, so it is a finite convex combination with weights $`\lambda_i`$. Conversely, for any such combination satisfying $`\sum_{b,d}M_{b,d}=I`$, summing over the announcements gives $`\sum_i 2\lambda_i F_i=I`$ on the current carrier. Measure those effects, announce the associated bit and use the corresponding continuation. This realizes the combination by a finite tree. Intersecting the hull with the normalization constraint preserves compactness and completes the induction.

The optimal block loss is $`O(p)`$ for fixed $`n`$ by always announcing 0. Choose optimal block POVMs along a sequence attaining the lower limit of this loss divided by $`p`$. Compactness gives a subsequence converging to a POVM realized by a classical tree. Since the probability of no flip tends to one, the limiting tree makes no errors on that input. Each single flip has probability $`p(1-p)^{n-1}`$, and all other loss terms are nonnegative. Continuity of the finite collection of output probabilities and the block reduction give

```math
\liminf_{p\downarrow0}\frac{R_C(p,1)}p
\ \ge\ \frac1n\min_{\text{classical trees with zero no-flip loss}} A_n .
```

The two choices of $`X_0`$ give the same minimum by exchanging the two signal states with a unitary. The denominator is the full block length, even though just $`n-1`$ estimates are scored.

## Evidence on histories possible without a flip

Fix such a finite tree. Write $`H_t`$ for the history through carrier $`t`$ and $`\mathbb E_0`$ for expectation under $`P_0`$. At any history of positive no-flip probability, let $`E_x`$ be the next measurement effects and put

```math
a_x=\langle\psi_0|E_x|\psi_0\rangle,\qquad
b_x=\langle\psi_1|E_x|\psi_1\rangle .
```

Completeness, the triangle inequality and Cauchy–Schwarz give

```math
\frac1{\sqrt{2}}
=\left|\sum_x\langle\psi_0|E_x|\psi_1\rangle\right|
\le \sum_x\sqrt{a_x b_x}.
```

Under $`P_0`$ the next outcome has $`a_x\gt 0`$ almost surely. For measurement $`i`$ define $`L_i=b_x/a_x`$ there. Conditional on the preceding history,

```math
\mathbb E_0[\sqrt{L_i}\mid H_{i-1}]\ge \frac1{\sqrt{2}},
\qquad
\frac12\le\alpha_i:=\mathbb E_0[L_i\mid H_{i-1}]
=\sum_{x\,:\,a_x\gt 0} b_x\le 1.
```

The lower bound for $`\alpha_i`$ follows by squaring the first inequality and applying Cauchy–Schwarz. The missing mass $`1-\alpha_i`$ is precisely the probability under state 1 of an outcome impossible under state 0.

For a history $`w`$ with $`P_0(H_t=w)\gt 0`$ set

```math
W_t(w)=\sum_{j=1}^{t}\frac{P_j(H_t=w)}{P_0(H_t=w)},
\qquad W_0=0,\qquad Y_t=\sqrt{W_t}.
```

Every earlier flip contributes a likelihood multiplied by $`L_t`$ at step $`t`$. A flip at $`t`$ starts with the no-flip prefix. Conditional independence of the carriers and the common measurement at each fixed history therefore give

```math
W_t=(1+W_{t-1})L_t .
```

In particular, with $`h(y)=\sqrt{(1+y^2)/2}`$,

```math
\mathbb E_0[Y_{t+1}\mid H_t]\ge h(Y_t),
\qquad
\mathbb E_0 W_t\le t,
\qquad
\mathbb E_0 Y_t\le\sqrt{t}.
```

The second inequality follows by induction using $`\alpha_t\le1`$, and the third follows from the second.

## Loss at a single deadline

Fix a possible no-flip history through $`t`$ and divide its single-flip weights by its no-flip probability. The alternatives $`j\le t`$ have total weight $`W_t`$ and require the answer 1. The alternative $`j=t+1`$ has weight 1 and requires the answer 0. Both groups send state 1 on carrier $`t+1`$, so any measurement chosen from this history gives the same next-outcome law $`b_x`$ for both.

On outcomes with $`a_x\gt 0`$ the tree must answer 0 because it makes no errors on the no-flip path. On outcomes with $`a_x=0`$, even the better of the two answers incurs the smaller group weight times $`b_x`$. The resulting conditional loss is at least

```math
\begin{aligned}
\alpha_{t+1}W_t+(1-\alpha_{t+1})\min(W_t,1)
&\ge \tfrac12 W_t+\tfrac12\min(W_t,1)\\
&= f(Y_t),\\
f(y)&=\min\{y^2,(1+y^2)/2\}.
\end{aligned}
```

All discarded histories and alternatives contribute nonnegative loss. Multiplying back by the no-flip history probabilities and summing gives $`A_n\ge\sum_{t=1}^{n-1}\mathbb E_0 f(Y_t)`$.

## Exact tangent certificate and summation

Set $`B=1433/500`$ and $`q=47123/50000`$. We claim that for every $`y\ge0`$,

```math
f(y)+B\bigl(h(y)-y\bigr)\ge q.
```

For either branch $`a y^2+1-a`$ of $`f`$, choose a pair $`(u,v)`$ with $`u^2+v^2=1/2`$. Cauchy–Schwarz gives the tangent bound $`h(y)\ge u+vy`$, with equality at $`y=v/u`$ for the positive pairs below. Completing the square yields

```math
a y^2+1-a+B(h(y)-y)-q
\ \ge\ 1-a+Bu-\frac{B^2(1-v)^2}{4a}-q .
```

The last column gives the exact value of the right-hand side.

| Branch coefficient $`a`$ | $`u`$ | $`v`$ | Margin above $`q`$ |
| --- | --- | --- | --- |
| $`1`$ | $`359/650`$ | $`287/650`$ | $`5557959/422500000000`$ |
| $`1/2`$ | $`2191/5018`$ | $`2791/5018`$ | $`48328799/12590162000000`$ |

Both margins are positive, proving the claim for the minimum of the two branches. Now use the conditional lower bound on $`\mathbb E_0[Y_{t+1}\mid H_t]`$ and telescope over the scored deadlines.

```math
\begin{aligned}
A_n
&\ge \sum_{t=1}^{n-1}
\left(q+B\mathbb E_0 Y_t-B\mathbb E_0 Y_{t+1}\right)\\
&=(n-1)q+B\mathbb E_0 Y_1-B\mathbb E_0 Y_n\\
&\ge (n-1)q-B\sqrt n .
\end{aligned}
```

Divide by $`n`$ in the block bound and then send $`n`$ to infinity. This proves the stated lower bound without assuming stationarity of the receiver or interchanging the rare-flip and large-block limits.
