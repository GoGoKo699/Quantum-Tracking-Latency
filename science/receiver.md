# A one-qubit receiver for a one-slot delay

[Project overview](../README.md) · [Model](model.md) · [Converse](converse.md)

The receiver stores a sign $`g`$ and a qubit. It changes the sign on a click. With one extra slot, a click on the first changed input moves the estimated boundary one slot early. The qubit lets the receiver move some of this probability to the second input, where a click places the boundary exactly.

Write $`g_t`$ for the sign **after** processing input $`t`$. At fixed reporting delay $`\ell\ge 0`$ the report for $`X_t\in\{+,-\}`$ is $`g_{t+\ell}`$. Denote the receiver's long-run average error by $`L_r(p,\ell)`$. For the flip probability $`p`$ and overlap $`c=s=1/\sqrt{2}`$ of the [model](model.md), the construction below gives

```math
R_Q(p,1) \le L_{r_*}(p,1)
= \alpha p + O(p^2),\qquad
\alpha \approx 0.7184379748228956 .
```

Here $`R_Q(p,1)`$ takes the infimum over admissible policies of the limsup of the time-averaged error probabilities. We take the long-time limit for each fixed $`p`$ before expanding in $`p`$. The [converse](converse.md) treats the lower bound.

## One step of the receiver

Initialize the qubit to $`|0\rangle`$ and choose either sign. Given the current sign $`g`$, let $`a`$ be its signal state and $`b`$ the other one. Choose phases and the orthogonal ket $`a_\perp`$ so that $`b=ca+sa_\perp`$. Complete $`b`$ to an orthonormal basis with $`b_\perp`$. Put $`0\le r\le 1`$ and $`u=\sqrt{1-r^2}`$.

Apply the following two-qubit unitary, with memory first and the incoming qubit second. The right-hand side uses the computational basis.

```math
\begin{aligned}
 |0,a\rangle       &\longmapsto |0,0\rangle,\\
 |0,a_\perp\rangle &\longmapsto u|1,0\rangle+r|0,1\rangle,\\
 |1,b\rangle       &\longmapsto -r|1,0\rangle+u|0,1\rangle,\\
 |1,b_\perp\rangle &\longmapsto |1,1\rangle .
\end{aligned}
```

Both lists are orthonormal bases. Measure the second output in the computational basis.

- On zero, keep the memory coherent and leave $`g`$ unchanged.
- On one, measure the first output to distinguish the two click outcomes. For either outcome, reset the memory to $`|0\rangle`$ and toggle $`g`$.

Only the incoming qubit and one persistent qubit participate. The measured second output supplies the click flag. There is no additional coherent workspace or stored input. The sign is the only persistent classical bit used by the update. The reporting clock skips the first $`\ell`$ slots.

On the memory, the silent branches for a matched input $`a`$ and a mismatched input $`b`$ are respectively

```math
 B=\begin{pmatrix}1&0\\0&-cr\end{pmatrix},
 \qquad
 A=\begin{pmatrix}c&0\\su&-r\end{pmatrix}.
```

For an unnormalized memory state $`Y`$ and silent operator $`K`$, the silent output is $`KYK^\dagger`$. The two clicks together contribute $`J_K(Y)E`$ to the toggled sign, where

```math
 E=|0\rangle\langle0|,\qquad
 J_K(Y)=\mathrm{tr}[(I-K^\dagger K)Y].
```

In particular, a matched input with memory $`E`$ is silent with certainty and preserves $`E`$.

## The first click after a single change

Start matched in $`E`$ and change the true sign at slot $`\tau`$ permanently. Let $`N`$ count the silent changed inputs before the first click, so that a click at $`\tau`$ has $`N=0`$. The click at $`\tau+N`$ restores the matched state $`E`$. Reports change at $`\tau+N-\ell`$, costing $`|N-\ell|`$ wrong labels away from record boundaries.

Use $`d`$ for a possible value of the click lag $`N`$. The first changed arrival has $`d=0`$.

For $`0\le r\lt 1`$, both eigenvalues $`c,-r`$ of $`A`$ have modulus below one. The probability of at least $`d`$ silent inputs is $`S_d=\|A^d|0\rangle\|^2`$, with $`S_0=1`$ and $`S_d\to0`$. Of the two click outcomes, only $`|0,1\rangle`$ can occur on input $`b`$. Its amplitude after $`d`$ silences is $`h_d=(rs,u)A^d|0\rangle`$. Thus

```math
\begin{aligned}
 \Pr(N=d)&=|h_d|^2=S_d-S_{d+1},\\
 h(z)&=\sum_{d\ge0}h_d z^d\\
 &=(rs,u)(I-zA)^{-1}|0\rangle\\
 &=\frac{s(r+z)}{(1-cz)(1+rz)} .
\end{aligned}
```

On the unit circle, $`|r+z|=|1+rz|`$. Expanding $`|h(z)|^2=s^2/|1-cz|^2`$ gives the autocorrelations used in the [converse](converse.md),

```math
 \sum_{d\ge0} h_d h_{d+k}=c^k,\qquad k\ge0 .
```

In particular the coefficients have squared norm one. At the optimizer $`r_*`$ below, the [certificate](certificate.md) writes this same series as $`X(\xi)=h(\xi)`$. Thus $`x_d=h_d`$ and its equality matrix has entries $`(K_\star)_{de}=h_d h_e`$. For one-slot reporting the displacement $`-1`$ corresponds to $`h_0`$, and displacement zero corresponds to $`h_1`$.

## Why the isolated-change cost gives the long-run slope

We now allow every transition to flip independently with probability $`p`$. Keep $`r\lt1`$ and $`\ell`$ fixed. Immediately after each input let $`R,M`$ be the unnormalized memory density matrices for $`g_t=X_t`$ and $`g_t\ne X_t`$, respectively, summed over the two signs. Their traces sum to one. The symmetry of the update makes this pair sufficient. One step is exactly

```math
\begin{aligned}
 F&=(1-p)R+pM, & H&=pR+(1-p)M,\\
 R'&=BFB^\dagger+J_A(H)E, &
 M'&=AHA^\dagger+J_B(F)E .
\end{aligned}
```

This finite-dimensional, trace-preserving linear map depends polynomially on $`p`$. At $`p=0`$ its fixed pair is $`(E,0)`$. In the order $`R_{11},R_{01},R_{10},M,R_{00}`$ the map is block triangular. The first three factors are $`c^2r^2,-cr,-cr`$. The block on $`M`$ has spectral radius $`\max(c,r)^2\lt1`$, and the last factor is one. Thus the eigenvalue one is simple. For all sufficiently small $`p`$ it stays at one by trace preservation and all other eigenvalues remain strictly inside the unit disk by continuity. The normalized fixed pair attracts every initial state. It is analytic at zero because the fixed-point equations on the trace-zero subspace have an invertible linear part there. For a fixed reporting delay the error probability is a linear functional of the post-input pair obtained by evolving another $`\ell`$ slots while keeping the target sign fixed. Hence the time average converges to its stationary value.

At stationarity $`M=O(p)`$. From $`R_{11}=c^2r^2 F_{11}`$ and $`R_{01}=-crF_{01}`$ we get $`R_{11},R_{01}=O(p^2)`$. In particular $`J_B(F)=O(p^2)`$. The first-order mismatch equation is $`M=AMA^\dagger+pAEA^\dagger+O(p^2)`$. Summing the convergent geometric series yields

```math
 M=p\sum_{j\ge1}A^j E(A^\dagger)^j+O(p^2),
 \qquad R=(1-\mathrm{tr} M)E+O(p^2).
```

To score $`X_t`$ at $`t+\ell`$, split the next $`\ell`$ transitions according to the number of flips.

- **No flip.** From the matched component the error is $`O(p^2)`$. From the mismatched component, a click restores the correct sign permanently over this interval. Remaining wrong requires $`\ell`$ further silences, contributing $`p\sum_{j\ge1} S_{j+\ell}+O(p^2)`$ including the no-flip probability.
- **One flip.** Each possible location has probability $`p+O(p^2)`$. To first order the initial pair can be replaced by $`(E,0)`$. If the flip leaves $`k`$ changed inputs through the reporting slot, the report for the old sign is wrong precisely when a click has occurred, with probability $`1-S_k`$.
- **Two or more flips.** Their total probability is $`O(p^2)`$ for fixed $`\ell`$.

Adding the terms proves

```math
 L_r(p,\ell)=p\left(\sum_{n\ge \ell+1}S_n+\sum_{k=1}^{\ell}(1-S_k)\right)+O(p^2)
 =p\,\mathbb E|N-\ell|+O(p^2).
```

The two sums are the expected late and early errors. The expansion makes no uniform claim as $`\ell`$ grows or $`r`$ approaches one.

## Independent check from silent probabilities

Write $`(q_n,y_n)^\mathsf{T}=A^n|0\rangle`$. Starting at $`(1,0)`$, the recurrences $`q_{n+1}=cq_n`$ and $`y_{n+1}=su q_n-r y_n`$ give, with all sums starting at zero,

```math
\begin{aligned}
 U&=\sum q_n^2=\frac1{1-c^2}=2,\\
 V&=\sum q_n y_n=csuU-crV=\frac{u}{1+cr},\\
 W&=\sum y_n^2=s^2u^2U-2surV+r^2W=\frac{1-cr}{1+cr}.
\end{aligned}
```

Consequently $`\mathbb E N=\sum_{n\ge1}S_n=U+W-1=1+W`$. Also $`\Pr(N=0)=s^2r^2`$. With one slot of delay this gives

```math
 \alpha(r)=\sum_{d\ge0}|d-1|\,|h_d|^2
 =\mathbb E N-1+2\Pr(N=0)
 =\frac{1-cr}{1+cr}+r^2 .
```

The derivative is $`2r-2c/(1+cr)^2`$ and the second derivative is $`2+4c^2/(1+cr)^3\gt0`$. The unique interior minimum satisfies

```math
 r_*(1+cr_*)^2=c,\qquad r_*\approx 0.4202427640119451,\qquad
 \alpha=\alpha(r_*)\approx 0.7184379748228956 .
```

A timing check is to score the updated sign against the **current** slot. This gives zero delay and coefficient $`\mathbb E N\approx 1.5418339941184962`$ at $`r_*`$. With zero delay a first-input click is correct. With one slot of delay it makes an early error.

## A first-arrival receiver with zero delay

At $`r=1`$, memory state $`|1\rangle`$ is unreachable from the prescribed initialization. Treat this endpoint separately. The receiver tests each input against the current sign and toggles on the first orthogonal outcome. A matched input never clicks and a mismatched input clicks with probability $`s^2`$. The persistent sign bit alone suffices.

With $`e_t=\Pr(g_t\ne X_t)`$ the recursion and its limit are

```math
 e_{t+1}=c^2[p+(1-2p)e_t],\qquad
 L_1(p,0)=\frac{c^2p}{1-c^2(1-2p)}=\frac{p}{1+2p}.
```

The zero-delay coefficient is one. With one slot of delay the error is $`(1-p)c^2e_t+p[e_t+s^2(1-e_t)]`$ for the report on slot $`t`$, also giving coefficient one in stationarity. Thus the endpoint cannot improve on $`\alpha`$. Substituting $`r=1`$ into the interior expression for $`W`$ would be invalid because its derivation divides by $`1-r^2`$.
