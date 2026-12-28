# The predictive cost of sharp tracking

[Overview](../README.md) · [Receiver](receiver.md) · [Equality certificate](certificate.md) · [Checks](../verification/README.md)

A receiver can make fewer mistakes by combining two arrivals before committing to a change. Does it still know as much about the next input? At the optimal error slope the answer is **no**, even if the receiver keeps other measurement outcomes.

## The two scores

Use the [fair switching source](model.md), with $`c=s=1/\sqrt2`$ and flip probability $`p`$. At tick $`i`$ score the incoming carrier $`A_i`$ against the **pre-input** memory $`M_i`$, including all retained classical registers. After processing it, issue a final classical report of $`X_{i-1}`$. There is no feedback. Let $`L`$ be the long-run mean probability of a wrong report. In nats define

```math
\begin{aligned}
 W&=\ln 2-\mathrm{mean}_i\, S(A_i\mid M_i),\\
 C_p&=(W-\ln 2)/p+\ln(1/p)+1 .
\end{aligned}
```

This is the [predictive score](https://github.com/GoGoKo699/Quantum-Predictive-Work-Hierarchy/blob/8657208e729a3c46d73066f60d55e36a39032979/science/model.md) with that source's $`q=p`$. It assigns no separate thermodynamic cost to a public report. Use the entropy of the mixed state, with no conditioning on the true path. Take time averages first. The bound allows the limsup error and even the limsup work, individually at each fixed $`p`$.

**Theorem.** For any family of causal instruments, if $`L=\alpha p+o(p)`$, then

```math
\limsup_{p\downarrow0} C_p\le C(r_*)=0.357438417880\ldots .
```

A qubit and a sign bit attain equality. The proof allows arbitrary finite memory sizes and classical alphabets, including choices depending on $`p`$ and time-varying updates. The same receiver at $`r=0`$ has error slope one and $`C(0)=0.553303299720\ldots`$. Thus sharp tracking costs at least $`(0.195864881840\ldots-o(1))p`$ relative to this feasible benchmark. The full tradeoff and the unconstrained work optimum remain open here.

## The two-dimensional calculation

Write $`u=\sqrt{1-r^2}`$ for fixed $`0\le r\lt1`$. In the [silent recursion](receiver.md), let $`A^k|0\rangle=(c^k,y_k)^{\mathsf T}`$. In particular $`y_0=0`$. Use the sums

```math
 V=\sum_{k\ge0}c^k y_k=\frac{u}{1+cr},\qquad
 w=\sum_{k\ge0}y_k^2=\frac{1-cr}{1+cr}.
```

Initialize the sign bit fairly and independently, so the two sign sectors are equivalent. Conditional on the stored sign, rotate its carrier to $`a`$ and the other to $`b=ca+sa_\perp`$. The pre-input state is $`F\otimes aa^\dagger+H\otimes bb^\dagger`$ in the receiver notation. In stationarity

```math
 H=p\begin{pmatrix}2&V\\V&w\end{pmatrix}+O(p^2),
 \qquad F=(1-\mathrm{tr}\,H)|0\rangle\langle0|+O(p^2).
```

The first entry 2 includes the flip just before this input. Project off $`|0,a\rangle`$. In directions $`|0,a_\perp\rangle,|1,b\rangle`$, the small joint eigenvalues to first order are $`p`$ times the eigenvalues of $`D`$ below, plus one zero at this order. The memory alone has one small eigenvalue $`pw+O(p^2)`$. The large eigenvalues follow from trace one. Expanding their entropies gives

```math
 D=\begin{pmatrix}1&sV\\sV&w\end{pmatrix},\qquad
 C(r)=\mathrm{tr}(D\ln D)-w\ln w .
```

Indeed $`\mathrm{tr}\,D-w=1`$, giving the same $`-p\ln(1/p)-p`$ in both work values. At zero, $`D`$ has eigenvalues $`1\pm s`$. For the error slope use $`w+r^2`$. These evaluations give the numbers above. It remains to exclude **every other instrument**.

## First opposite report in a growing block

Put $`n=\lceil\ln^2(1/p)\rceil`$. For each $`p`$ take a sufficiently long finite horizon of complete blocks of $`n`$ inputs, approaching the upper work mean to within $`p^2`$ and with error at most its upper mean plus $`p^2`$. Bounded end effects can be made smaller still. Average uniformly over those blocks and the actual law of the sign just before each block. Condition on this sign for analysis, calling it old. The entering memory, conditional on this sign, is independent of the upcoming flips. The physical receiver is unchanged.

Score targets $`1,\ldots,n-1`$ inside a block. Let $`h`$ be the **arrival index** of the first opposite report on these targets, or $`n+1`$ if none. The first eligible arrival is 2. Let $`F_h`$ be the corresponding effects on the block, in signal coordinates aligned to the old sign and averaged over the starting contexts. Define

```math
 \phi_j=a^{\otimes(j-1)}\otimes b^{\otimes(n-j+1)}
 \quad(1\le j\le n),\qquad \phi_{n+1}=a^{\otimes n}.
```

On the unchanged path the chance $`\epsilon`$ of any opposite report is $`O(np)`$, by the total error and the unchanged probability $`(1-p)^n`$. If the sole flip is at $`j`$, causality bounds $`\Pr_j(h\lt j)\le\epsilon`$. For $`h\ge j`$ the loss is at least $`|h-j-1|`$. At $`h=j`$ one report is early. At $`h\ge j+1`$ targets $`j,\ldots,h-2`$ have been missed. Later reversals cannot repair these mistakes.

Use $`\psi_j=\phi_j`$ for $`1\le j\le n`$ and zero elsewhere. Form the positive matrix on integer lags

```math
 K^{(p)}_{de}=\frac1n\sum_{h=2}^{n+1}
 \langle\psi_{h-d},F_h\psi_{h-e}\rangle .
```

It has trace one and diagonal sums $`(1-k/n)_+ c^k`$ at offset $`k\ge0`$ by completeness. Its negative-lag mass is at most $`\epsilon`$. Every sole flip has probability $`p(1-p)^{n-1}`$, so

```math
 \sum_{d\ge0}|d-1|K^{(p)}_{dd}
 \le\frac{L+p^2}{p(1-p)^{n-1}}=\alpha+o(1).
```

The diagonal tails are tight. Positivity bounds the trace norm of the off-diagonal corner across a cutoff by the square root of the discarded mass, by factoring through the positive square root. Thus every sequence has a trace-norm convergent subsequence. Its limit $`K`$ is supported on nonnegative lags, has diagonal sums $`c^k`$ and has loss at most $`\alpha`$ by lower semicontinuity.

## Why equality fixes all the overlaps

Use the [certificate](certificate.md) with $`m=k_c`$. Its residual $`B`$ is positive with trace bounded by $`\sum_d dK_{dd}`$. The decomposition there therefore holds in trace class. For the weighted loss, telescope first with the bounded weights $`\min(|d-1|,N)`$, then take $`N`$ to infinity. The forward differences have absolute value at most one. Consequently

```math
 \mathcal L(K)=\alpha+\mathrm{tr}(YK)+\mathrm{tr}(MB).
```

Both traces vanish. The certificate factors $`M`$ as an invertible congruence of a projection of corank one, with kernel of $`M`$ spanned by $`t`$. Hence $`B=\lambda tt^\dagger`$. Substitute in $`K=ff^\dagger+SBS^\dagger-B`$. The coefficient of $`\lambda`$ in $`\mathrm{tr}(YK)`$ is $`(r_*^2-1)\gamma\ne0`$. The known equality example is the only one. Thus for the whole sequence

```math
 K^{(p)}\longrightarrow xx^\dagger,\qquad x_d=h_d(r_*).
```

Here $`h_d`$ is the receiver's first-click amplitude. The nonnegative-lag weighted losses also converge to $`\alpha`$ by the two bounds. In particular their tails vanish uniformly in the limit. No rate of convergence of the instruments is required.

## What can remain before the next carrier?

For prediction at position $`i`$ keep the event that all eligible reports **before** this arrival are old, namely $`h\ge i`$. Include the full entering purification and every environment of the prefix instrument on this event. A report is classical, so its past values can be copied without disturbance. This enlargement can only decrease conditional entropy. More explicitly, first supply the block, position and old sign as classical flags, and rotate the input separately for each sign. Then split off the silent event with either no flips or exactly one flip at $`j\le i`$ in the entire block. All discarded branches are mixtures of products of memory and input, so their conditional entropies are nonnegative. The flags are proof devices.

Let $`v`$ be the purified silent prefix for no flip, and $`v_k`$ that for a sole flip at $`j=i-k`$, zero if $`j\lt1`$. Here $`k`$ counts the changed carriers **already processed**. Take direct sums over all contexts, including $`i`$, with square roots of their averaging weights. Within each context use the same isometric dilation for every path. The subnormalized mixture

```math
 \sigma=q_0 vv^\dagger\otimes aa^\dagger
       +q_1\sum_{k=0}^{n-1}v_kv_k^\dagger\otimes bb^\dagger,
 \qquad q_0=(1-p)^n,\quad q_1=p(1-p)^{n-1}
```

has conditional entropy at most the original mean. Indeed dephasing the context register on memory and tracing out the extra environments recovers the flagged average on the retained branch. Use $`S(\sigma)-S(\mathrm{tr}_{A}\sigma)`$ with $`S(Z)=-\mathrm{tr}(Z\ln Z)`$, so the normalization terms cancel. This coherent direct sum gives side information only to the bound.

Put $`G_{kl}=\langle v_k,v_l\rangle`$, $`e=v/\|v\|`$ and $`z_k=\langle v_k,e\rangle`$. The no-flip failure bound and isometry give

```math
 \|v\|^2=1-O(np),\qquad
 z_k=(1-k/n)c^k+O(\sqrt{np}).
```

Before the silent projection each present prefix overlaps the unchanged one by $`c^k`$. The omitted overlap is bounded by Cauchy–Schwarz against the failed no-flip component. Therefore $`z\to k_c`$ in norm and

```math
 s^2\|z\|^2=1+O(1/n+n\sqrt p)=1+o(1/\ln(1/p)).
```

This stronger precision is needed only for the logarithmic term.

Both switched paths have the same continuation from $`i`$ onwards. Append those identical carriers and sum the complete effects over $`h\ge i`$. Writing $`d=h-i`$ gives

```math
 G_{kl}=\sum_{d\ge0}K^{(p)}_{k+d,l+d}-E_{kl}.
```

The only surplus term is $`i=h=n+1`$, so $`E`$ is positive with entries bounded by $`1/n`$ on the displayed age range. For fixed entries the sum converges by trace-norm convergence. For the trace beyond age $`J`$ the upper bound is $`\sum_{d\ge J}(d+1)K^{(p)}_{dd}`$, which vanishes as $`J`$ grows by weighted tightness. With zero padding this proves trace-norm convergence to

```math
 G^\infty_{kl}=\sum_{d\ge0}x_{k+d}x_{l+d}
             = c^{k+l}+y_k y_l .
```

Here the sums use zero padding outside the age range. The last identity follows by continuing the two silent receiver states until a click. Their inner product is preserved by the unitary, and the never-click remainder tends to zero. Equivalently telescope $`I-A^\dagger A=(rs,u)^\dagger(rs,u)`$ at $`r=r_*`$.

## The entropy bound

Set $`R=G-zz^\dagger`$, $`T=R+s^2zz^\dagger`$. After projecting off the no-flip vector, the joint and memory small spectra are those of $`q_1T`$ and $`q_1R`$ to first order. Indeed the respective overlaps with the unit baseline are $`cz`$ and $`z`$. The large diagonal entry in either case starts at $`q_0\|v\|^2`$ and gains $`q_1 c^2\|z\|^2`$ or $`q_1\|z\|^2`$.

For precision, the perturbation has norm at most $`nq_1`$. The Schur complement across the order-one gap raises each large diagonal entry by at most $`O(n^2p^2)`$ in the largest eigenvalue. Interlacing makes every other ordered eigenvalue at most its compressed counterpart, so their total discrepancy has the same bound. There are at most $`n+1`$ nonzero eigenvalues. The scalar entropy modulus and concavity bound the entropy error by $`O(n^2p^2\ln(n/p))=o(p)`$.

For $`f(x)=x\ln x`$, $`f(0)=0`$, the resulting entropy difference is

```math
 S(A\mid M)_\sigma
 =q_1 s^2\|z\|^2\big(\ln(1/q_1)+1\big)
 -q_1\,\mathrm{tr}\big(f(T)-f(R)\big)+o(p).
```

Although the matrices grow, $`R\to yy^\dagger`$ and $`T\to yy^\dagger+s^2 k_c k_c^\dagger`$ in trace norm. Their decreasing eigenvalues interlace, $`t_j\ge r_j\ge t_{j+1}`$, starting at one. Since $`t_3\to0`$, eventual monotonicity of $`-f`$ near zero bounds the absolute tail of the trace difference from index three by $`-f(t_3)\to0`$. The limiting nonzero spectra are those of the scalar $`w`$ for $`R`$ and the matrix $`D`$ for $`T`$. Thus the trace difference tends to $`C(r_*)`$.

Substituting the overlap estimate gives a lower bound on mean conditional entropy of $`p\ln(1/p)+p-pC(r_*)+o(p)`$. This proves the theorem. The restriction comes from making classical reports on time, even when every unreported degree of freedom is retained for the bound.
