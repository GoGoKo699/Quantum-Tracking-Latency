# One tick helps even with classical storage

[Model](model.md) · [Lower bound](classical.md) · [Direct stationary check](../verification/classical_delay.py)

The classical receiver has to say what the sign was **one tick ago**. A conclusive change of sign today may have started yesterday or today. We give a four-state receiver that distinguishes these possibilities imperfectly but usefully. We then show that finite classical decision trees characterize the optimum to vanishing error.

Write $`a_n`$ for the minimum of the [single-flip sum](classical.md) $`A_n`$ with known starting sign and zero no-flip loss. Then

```math
\begin{aligned}
\gamma_C&=\lim_{p\downarrow0}R_C(p,1)/p
=\sup_{n\ge2}a_n/n,\\
0.94246&\le\gamma_C\le C
=0.9467076402\ldots\lt 1 .
\end{aligned}
```

The immediate optimum has coefficient one. The lower endpoint comes from the existing tangent certificate. The exact expression for the achievable $`C`$ follows below. The four-state policy need not be optimal.

## A sign and a confidence bit

Keep a guessed sign and a number $`y`$ taking just two values, $`a=4/5`$ and $`b=5/4`$. Initialize them arbitrarily. For the respective cases of the guess matching or differing from the incoming sign, use the following outcome probabilities. The receiver performs **one** measurement for its stored state, without knowledge of which case applies.

```math
\begin{aligned}
h(y)&=\sqrt{(1+y^2)/2},\\
A_{yb}&=\frac{h(y)-a}{b-a},\qquad A_{ya}=1-A_{yb},\\
B_{yj}&=A_{yj}\frac{j^2}{1+y^2},\qquad
\alpha_y=B_{ya}+B_{yb}.
\end{aligned}
```

| Outcome | Matching | Different | Memory update | Report for previous tick |
| --- | --- | --- | --- | --- |
| $`j=a,b`$ | $`A_{yj}`$ | $`B_{yj}`$ | Keep guess, set value to $`j`$ | Old guess |
| Click | 0 | $`1-\alpha_y`$ | Flip guess, set value to $`a`$ | New guess only if the **old** value was $`b`$, otherwise old guess |

At the first arrival omit the report. Both rows of $`A`$ are strictly positive because $`a\lt h(y)\lt b`$. Each $`\alpha_y\le b^2/(1+a^2)\lt1`$. The nonnegative square roots of the three outcome probabilities form two unit vectors with inner product

```math
\sum_j\sqrt{A_{yj}B_{yj}}=
\frac{h(y)}{\sqrt{1+y^2}}=\frac1{\sqrt2}.
```

They have the Gram matrix of the two possible carriers, ordered by the guess. Map the carriers isometrically to these vectors and measure the coordinate. Only the two classical bits persist. The choice of $`B`$ is suggested by the likelihood update on a silent history. Multiplication of $`1+y^2`$ by the likelihood ratio for outcome $`j`$ gives $`j^2`$.

## Count the errors in steady operation

Use the relative state **after** each arrival, recording the value and whether the guess mismatches the true current sign. This last indicator is for analysis alone. At zero switch probability the matching class has transition matrix $`A`$ with stationary row

```math
\pi=(A_{ba},A_{ab})/(A_{ba}+A_{ab}).
```

The mismatch class is transient because its silent transition matrix $`B`$ has row sums strictly below one. Thus the stationary eigenvalue one is simple. Solving the normalized finite linear system gives analytic stationary masses near zero. For positive small $`p`$ the chain is irreducible, so time-averaged error has this stationary value from any initialization.

Write the mismatch row as $`p\nu+O(p^2)`$. It comes from an old mismatch with no switch or a new switch from a match, followed by a silent outcome. Hence

```math
\nu=(\pi+\nu)B,\qquad \nu_j=\pi_j j^2 .
```

Substitution proves the second equation by stationarity of $`\pi`$, and the row-sum bound gives uniqueness. An old mismatch without a switch causes a wrong report unless a click at $`b`$ corrects it. A fresh switch from a match causes a wrong report only on that same click, which backdates the change too early. A switch from a mismatch costs at most order $`p^2`$ on average. The error per tick is therefore $`pC+O(p^2)`$, where

```math
\begin{aligned}
C&=\nu_a+\alpha_b\nu_b+(1-\alpha_b)\pi_b\\
 &=\pi_a a^2+\pi_b[1+\alpha_b(b^2-1)].
\end{aligned}
```

For example, bounding $`h(a)`$ between 0.90553851 and 0.90553852 and $`h(b)`$ between 1.13192314 and 1.13192315 by squaring gives $`0.94670\lt C\lt0.94672`$ by substitution. This is a strict improvement over one, with no single-switch assumption in the stationary model.

## Close the finite-block characterization

The [compact tree argument](classical.md) gives $`a_n/n\le\liminf R_C(p,1)/p`$ for every fixed $`n`$. A simple nulling test also gives $`a_n\le n`$. Test each carrier for its component orthogonal to the starting state, change the current guess at the first click and store each immediate guess until due. After a single flip the expected number of misses before detection is at most one.

For an optimal known-start tree write $`\ell_t`$ for its loss at label $`t`$ summed over all single-flip positions. Choose $`r`$ among the last $`\lfloor\sqrt n\rfloor`$ scored labels minimizing this number. Then

```math
n-\lfloor\sqrt n\rfloor\le r\le n-1,\qquad
\ell_r\le n/\lfloor\sqrt n\rfloor .
```

The tree can be reflected for the opposite starting sign by exchanging the two states unitarily. We turn its prefix into a repeated policy with **no** free sign revelations.

1. Obtain a known current sign by measuring fresh arrivals until unambiguous discrimination succeeds. Give arbitrary timely answers during initialization. The mean wait is finite. To see this, map each signal to its own conclusive coordinate with amplitude $`\sqrt{1-c}`$ and a shared inconclusive coordinate with amplitude $`\sqrt c`$, where $`c=1/\sqrt2`$. This preserves the Gram matrix. The conclusive probability is independent of the sign.
2. Starting just after a conclusive carrier at time 0 in relative coordinates, run the tree through arrival $`r+1`$. Announce labels 1 through $`r`$ at their deadlines. Use the saved starting sign to answer label 0 at arrival 1.
3. Resume unambiguous measurements on fresh carriers. If the first success comes at $`s=r+1+G`$, then $`G`$ is geometric with parameter $`1-c`$, independent of the trajectory. At arrivals $`r+2`$ through $`s`$ use the saved answer for label $`r`$ to answer labels $`r+1`$ through $`s-1`$. The sign at $`s`$ is now known and starts the next cycle. Its report will be due at the following arrival.

Each cycle accounts for exactly $`s`$ labels. For fixed $`n`$ one can extend the first prefix hypothetically to $`n`$ arrivals without changing its decisions. Zero flips incur no internal loss, single flips contribute at most $`p a_n`$, and multiple flips contribute $`O_n(p^2)`$. In particular the error probability at label $`r`$ is at most $`p\ell_r+O_n(p^2)`$.

There are $`G`$ boundary labels. Reusing the last answer costs at most its error indicator on each plus an error if a further switch has occurred since label $`r`$. At offset $`j`$ this additional probability is at most $`jp`$ by a union bound, including the transition to $`r+1`$. Independence of the waiting length gives a boundary cost bounded by

```math
\mathbb E[G]\,(p\ell_r+O_n(p^2))
+p\,\mathbb E[G(G+1)]/2 .
```

Both moments are constants independent of $`n`$. After reflection to relative signs, independent future switches and fresh measurement randomness give identical independent cycles. Renewal reward, or the law of large numbers for cycle length and cost followed by bounded convergence for the error fraction, gives the long-time mean. Divide by the mean length $`r+1+\mathbb E G`$ and take $`p`$ to zero **at fixed block size**. Thus

```math
\limsup_{p\downarrow0}R_C(p,1)/p
\le \frac{a_n+O(\sqrt n)}{n-O(\sqrt n)}
\le a_n/n+O(n^{-1/2}).
```

Letting $`n`$ grow proves existence of the limit and convergence of $`a_n/n`$ to its supremum. This describes a finite approximation in principle. The bounded branching from compactness permits enumeration of finite tree shapes and polynomial optimization over real and imaginary parts of their effects. No efficient algorithm or closed form for the optimal coefficient follows.
