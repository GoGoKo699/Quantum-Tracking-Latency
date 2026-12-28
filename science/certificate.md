# A rank-one certificate for the one-slot bound

[Project overview](../README.md) · [Model](model.md) · [Converse](converse.md) · [Receiver](receiver.md)

The [converse](converse.md) gives a positive matrix $`K`$ with trace one and specified diagonal sums $`m_k=\sum_{d\ge0}K_{d,d+k}`$. We give a lower bound on its loss that uses only $`m`$. At the limiting sums $`m_k=c^k`$, the bound is exact.

Throughout, $`c=s=1/\sqrt2`$, $`S e_j=e_{j+1}`$ on $`\ell^2(\mathbb N_0)`$, and $`\langle u,v\rangle=u^\dagger v`$. Write

```math
\mathcal L(A)=\sum_{d\ge0}|d-1|A_{dd},\qquad
H(m)=mm^\dagger-(S^\dagger m)(S^\dagger m)^\dagger,\qquad
J=I-2e_{0}e_{0}^\dagger .
```

## A positive residual

First take $`K`$ of finite support with real diagonal sums, as in the block proof. Factor $`K_{ij}=\langle u_i,u_j\rangle`$ and form the direct-sum vectors $`U_j=(u_j,u_{j+1},\ldots)`$. Then $`\|U_0\|=1`$ and $`\langle U_0,U_j\rangle=m_j`$. The Gram matrix $`B`$ of the residuals $`U_{j+1}-m_{j+1}U_0`$ satisfies

```math
B_{ij}=\sum_{\ell\ge1} K_{i+\ell,j+\ell}-m_{i+1}m_{j+1},
\qquad B\succeq0,\qquad
K=H(m)+SBS^\dagger-B.
```

The last identity follows by subtracting consecutive tail sums. In row zero use $`K_{0j}+\sum_{\ell\ge1}K_{\ell,j+\ell}=m_j`$ and $`m_0=1`$, and use Hermitian symmetry in column zero.

Shifting the weight $`|d-1|`$ forward by one changes it by $`-1`$ at zero and $`+1`$ elsewhere. Hence $`\mathcal L(K)=\mathcal L(H(m))+\mathrm{tr}(JB)`$. For any bounded $`Y\succeq0`$ with $`M=J+Y-S^\dagger YS\succeq0`$ this gives

```math
\begin{aligned}
\mathcal L(K)
&=\mathcal L(H(m))-\mathrm{tr}(YH(m))
 +\mathrm{tr}(YK)+\mathrm{tr}(MB)\\
&\ge \mathcal L(H(m))-\mathrm{tr}(YH(m)).
\end{aligned}
```

Both discarded traces are nonnegative. The same algebra holds for any decomposition of this form with positive $`K,B`$ and geometrically decaying entries, which will suffice for equality.

## Construct the witness

We want the two nonnegative traces to vanish on the [receiver's](receiver.md) first-click amplitudes. Write $`r=r_*`$ for the unique positive root of $`r(1+cr)^2=c`$. The left side increases from zero and exceeds $`c`$ at one. Set

```math
z=cr,\qquad \rho=1+z,\qquad v=1-r^2=1-2z^2,\qquad
k_a=(1,a,a^2,\ldots)^{\mathsf T}\quad (|a|\lt 1).
```

Introduce the real vectors

```math
\begin{aligned}
f &=s k_c,\qquad
t=(I+rS)^{-1}f=\frac{s}{c+r}(c k_c+r k_{-r}),\qquad
x=(S+rI)t,\\
w &=(I+rS^\dagger)^{-1}(2s e_0-t)
=2s e_0-\frac{s}{c+r}\left(\frac{c}{\rho}k_c+\frac{r}{v}k_{-r}\right).
\end{aligned}
```

Both inverses exist by the norm-convergent geometric series. The expressions follow by partial fractions and $`S^\dagger k_a=a k_a`$. For the generating function of $`x`$ we obtain

```math
X(\xi)=\sum_{d\ge0}x_d\xi^d
=\frac{s(\xi+r)}{(1-c\xi)(1+r\xi)}.
```

Thus $`X(-r)=0`$, $`X(c)=(c+r)/(s\rho)`$ and $`x_0=rs`$. Using $`\langle k_a,x\rangle=X(a)`$ for real $`a`$ in the unit disk gives

```math
\langle w,x\rangle=2s^2r-\frac{c}{\rho^2}=0 .
```

Define $`\gamma=\langle w,t\rangle`$. The exact signs proved below are $`\gamma>0`$ and $`2|w_0|^2>\gamma+\|w\|^2`$. Take

```math
Y=\frac{ww^\dagger}{\gamma},\qquad
P=J+Y,\qquad M=P-S^\dagger YS.
```

**Positivity.** The second sign implies $`P\succ0`$. Indeed $`P=(I+Y)-2e_{0}e_{0}^\dagger`$, and

```math
2\langle e_0,(I+Y)^{-1}e_0\rangle
=2\left(1-\frac{|w_0|^2}{\gamma+\|w\|^2}\right)\lt 1 .
```

Conjugating by $`(I+Y)^{-1/2}`$ therefore gives the identity minus an operator of norm strictly below one. Also $`Yt=w`$ and $`YSt=-rw`$ by $`\langle w,x\rangle=0`$. Since $`t_0=s`$,

```math
Mt=t-2s e_0+(I+rS^\dagger)w=0 .
```

Consequently $`P^{-1/2}MP^{-1/2}=I-gg^\dagger`$ for $`g=P^{-1/2}S^\dagger w/\sqrt\gamma`$, and this operator kills the nonzero vector $`P^{1/2}t`$. It follows that $`\|g\|=1`$, proving $`M\succeq0`$.

## Exact sign checks

The geometric sum $`\langle k_a,k_b\rangle=1/(1-ab)`$ for real arguments gives $`\|t\|^2=(1-z)/(\rho v)`$. Taking the inner product of $`(I+rS^\dagger)w=2s e_0-t`$ with $`t`$ gives $`v\gamma=1-\|t\|^2`$, since $`\langle w,St\rangle=-r\gamma`$. Combining this with the expression for $`w`$ gives

```math
\begin{aligned}
\gamma&=\frac{v-(1-z)/\rho}{v^2},\qquad
2|w_0|^2=\left(2-\frac1{\rho v}\right)^2,\\
\|w\|^2&=2\left(1-\frac1{\rho v}\right)
+\frac{\rho^{-2}+2z^2v^{-3}+2z/(\rho^2v)}{(1+2z)^2}.
\end{aligned}
```

The root equation is $`2z(1+z)^2=1`$. To check the next two identities, subtract the right side from the left, clear denominators and replace $`z^3`$ by $`1/2-2z^2-z`$ repeatedly. Both remainders vanish.

```math
\gamma=\frac{6z^2+8z}{7},\qquad
\gamma+\|w\|^2-2|w_0|^2=\frac{124z^2+202z-74}{49}.
```

The increasing function $`2z(1+z)^2`$ takes the value $`507/500`$ at $`3/10`$. Thus $`0\lt z\lt 3/10`$, making $`\gamma`$ positive. The second numerator increases on this interval and equals $`-56/25`$ at its upper endpoint. This proves both signs using rational arithmetic.

## Equality and value

For $`m=k_c`$ we have $`H(m)=ff^\dagger`$. Set $`K_\star=xx^\dagger`$ and $`B_\star=vtt^\dagger`$. Expanding $`x=(S+rI)t`$ and $`f=(I+rS)t`$ gives

```math
K_\star=ff^\dagger+SB_\star S^\dagger-B_\star .
```

The shift terms cancel in each diagonal sum, leaving $`\sum_{d\ge0} f_d f_{d+k}=c^k`$. Both extra traces in the lower bound vanish because $`Yx=0`$ and $`Mt=0`$. Finally $`\mathcal L(ff^\dagger)=1`$, by summing the geometric weights $`f_d^2=2^{-d-1}`$. Therefore

```math
\begin{aligned}
\mathcal L(ff^\dagger)-\langle f,Yf\rangle
&=\mathcal L(K_\star)
=1+v\langle t,Jt\rangle\\
&=1+v\big(\|t\|^2-1\big)
=r^2+\frac{1-cr}{1+cr}
=\alpha .
\end{aligned}
```

The [causal receiver](receiver.md) realizes these amplitudes. Its first click at lag $`d`$ after a single change has amplitude $`h_d=x_d`$ at $`r=r_*`$.
