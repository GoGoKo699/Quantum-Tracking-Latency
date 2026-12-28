# A lower bound for every one-slot quantum policy

[Project overview](../README.md) · [Model](model.md) · [Certificate](certificate.md) · [Receiver](receiver.md)

We prove

```math
\liminf_{p\downarrow 0}\frac{R_Q(p,1)}{p}\ge \alpha,
\qquad
\alpha=r^2+\frac{1-cr}{1+cr},
\qquad r(1+cr)^2=c,\qquad c=s=1/\sqrt 2,
```

where $`r=r_*`$ is the positive root from the [receiver](receiver.md). The argument uses only the probabilities of complete output strings and the causal constraints on their prefixes. It allows arbitrary quantum memory and any number of changes of the announced sign.

## A count bounds the loss

Use the [genie block reduction](model.md) with carriers $`1,\ldots,n`$ and scored bits $`1,\ldots,n-1`$. Write $`0`$ for the known initial sign and $`1`$ for its opposite. Let $`a,b`$ denote the corresponding carrier vectors, phased so that $`\langle a,b\rangle=c`$. A single change at $`j`$ gives

```math
\phi_j=a^{\otimes(j-1)}\otimes b^{\otimes(n-j+1)}
\quad (1\le j\le n),\qquad
\phi_{n+1}=a^{\otimes n},\qquad
\langle\phi_i,\phi_j\rangle=c^{|i-j|}.
```

Let $`C_n`$ be the minimum sum of expected Hamming losses over the $`n`$ single-change paths for causal block POVMs with zero loss on $`\phi_{n+1}`$. The model gives $`\liminf_{p\downarrow0}R_Q(p,1)/p\ge C_n/n`$ for each fixed $`n`$. We apply this inequality before sending $`n`$ to infinity.

Write $`F_y`$ for the POVM effect of the string $`y\in\{0,1\}^{n-1}`$ and $`|y|`$ for its number of ones. Group the effects by

```math
h=n+1-|y|,\qquad E_h=\sum_{y\,\mid\,|y|=n+1-h} F_y
\quad (2\le h\le n+1).
```

Here $`h`$ indexes only the count in the complete record. The proof never assumes that $`E_h`$ can be measured at time $`h`$. Path $`j`$ has $`n-j`$ true ones on the scored bits, so its Hamming loss is at least the absolute difference of the counts,

```math
\big|\,|y|-(n-j)\,\big|=|h-j-1|.
```

**Causality gives the support constraint** $`E_h\phi_j=0`$ whenever $`j>h`$. Indeed, a record with index $`h\le n`$ contains a $`1`$ among bits $`1,\ldots,h-1`$, since only $`n-h`$ positions remain afterwards. This prefix event is decided using at most the first $`h`$ carriers. It has probability zero on the unchanged path, hence also on every path with $`j>h`$. Each $`E_h`$ is positive and dominated by the prefix event's effect, which proves the constraint.

## Average over positions

Take a minimizing POVM. To average only the single-change paths, set $`\psi_j=\phi_j`$ for $`1\le j\le n`$ and $`\psi_j=0`$ otherwise, including $`\psi_{n+1}=0`$. For indices $`d,e\ge0`$ define

```math
K^{(n)}_{de}=\frac1n\sum_{h=2}^{n+1}
\langle\psi_{h-d},E_h\psi_{h-e}\rangle .
```

This is a positive semidefinite matrix supported on $`0,\ldots,n`$, since it is a sum of Gram matrices. For a genuine click at the change, the lag convention is $`d=0`$. In the lower bound $`d=h-j`$ plays the same algebraic role and is nonnegative by the support constraint. Thus the count bound gives

```math
\frac{C_n}{n}\ge \mathcal L(K^{(n)}),
\qquad \mathcal L(K)=\sum_{d\ge0}|d-1|K_{dd}.
```

The complete set of diagonal sums is exact. For $`k\ge0`$ we have

```math
\begin{aligned}
\sum_{d\ge0} K^{(n)}_{d,d+k}
&=\frac1n\sum_{j=k+1}^{n}\ \sum_{h=\max(2,j)}^{n+1}
  \langle\phi_j,E_h\phi_{j-k}\rangle\\
&=\frac1n\sum_{j=k+1}^{n}\langle\phi_j,\phi_{j-k}\rangle
= (1-k/n)_+\,c^k .
\end{aligned}
```

The omitted terms with $`h`$ below $`j`$ vanish by the support constraint. The remaining sum uses $`\sum_h E_h=I`$, including the all-zero output at $`h=n+1`$. In particular $`\mathrm{tr}K^{(n)}=1`$.

## Pass to the rare-change coefficient

Let $`m^{(n)}_k=(1-k/n)_+c^k`$ and let $`S`$ be the forward shift $`S e_d=e_{d+1}`$ on $`\ell^2(\mathbb N_0)`$. For any real sequence $`m`$ here, put

```math
H(m)=mm^\dagger-(S^\dagger m)(S^\dagger m)^\dagger .
```

The [certificate](certificate.md) constructs a fixed positive rank-one operator $`Y`$ satisfying

```math
\mathcal L(K^{(n)})\ge
\mathcal L(H(m^{(n)}))-\mathrm{tr}(YH(m^{(n)})).
```

Only the explicit right side needs a limit. The vectors $`m^{(n)}`$ converge in $`\ell^2`$ to $`k_c=(1,c,c^2,\ldots)^{\mathsf T}`$ by geometric domination. This gives convergence of the rank-one trace pairings. The weighted diagonal sums converge by the summable bound $`|d-1|(1+c^2)c^{2d}`$. Since $`S^\dagger k_c=c k_c`$, we have $`H(k_c)=ff^\dagger`$ for $`f=s k_c`$. The same certificate evaluates the limit exactly,

```math
\liminf_{p\downarrow0}\frac{R_Q(p,1)}p
\ \ge\ \liminf_{n\to\infty}\frac{C_n}n
\ \ge\ \mathcal L(ff^\dagger)-\langle f,Yf\rangle
\ =\ \alpha .
```

The [receiver](receiver.md) attains this coefficient. No stationarity of the competing policies or uniform expansion in the block length is required.
