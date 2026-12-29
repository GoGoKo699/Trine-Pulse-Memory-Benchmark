# Fitting every corner

[Model and limits](README.md) · [Exact packing theorem](packing.md)

We prove that $`3d`$ is attainable in the block limit at every sufficiently small fixed brightness. One cannot discard rare corners of an unambiguous effect. Instead we thin the whole proposal, leaving each cube intact.

## Two distributions for unused photons

For one site let the charge be $`Z=(A-B)\bmod 3`$ and write $`Q=A+B`$ and $`D=Q-\mathbf1_{\{Z\ne0\}}`$. Denote the sums by $`N,H`$, so $`H=N-M`$. Put $`p=\Pr(D\gt0)`$, $`c=\mathrm{Cov}(Q,D)/\mu`$ and $`v=\mathrm{Var}(D)-\mu c^2`$. At two photons the two signs agree with probability one half, giving $`D=1`$, and disagree otherwise, giving $`D=2`$. Higher counts contribute $`O(\mu^3)`$ even to the second moments. Hence

```math
 p=\mu^2/2+O(\mu^3),\quad d=\mathbb ED=3\mu^2/4+O(\mu^3),
 \quad v=5\mu^2/4+O(\mu^3).
```

Choose small brightness with $`v\gt 2d/3`$ and $`4d\lt\mu\lt1`$, subject also to the strict cost gap below. Fix $`0\lt s\lt3d`$, $`k=\lfloor ns\rfloor`$. A cube returning $`k`$ labels consumes the following law of slack at fixed total $`N`$,

```math
 H=J+\mathrm{Bin}(k,1/3),\qquad J=N-m-k,
```

where $`m`$ counts nonzero spectator charges. Fix positive cutoffs $`A_0,B_0`$. Only use sectors $`|N-n\mu|\le A_0\sqrt n`$. Give each integer $`J`$ mass equal to the normal density of mean $`j_0=nd+c(N-n\mu)-k/3`$ and variance $`nv-2k/9`$ evaluated at $`J`$, for $`|J-j_0|\le B_0\sqrt n`$. Set other masses to zero without renormalizing. For large $`n`$ all these integers satisfy $`J\ge0`$ and $`0\le N-J-k\le n-k`$ since $`d-s/3\gt0`$ and $`d+2s/3\lt\mu`$. Call the proposed slack masses $`T_N(h)`$.

## The center

Let $`P_N(h)=\Pr(H=h\mid N)`$. For fixed $`C`$ and $`|h-nd|\le C\sqrt n`$ the lattice local central limit theorem gives uniformly

```math
 P_N(h)=g_{nv}\big(h-nd-c(N-n\mu)\big)+o(n^{-1/2}),
```

where $`g_b`$ is a centered normal density of variance $`b`$. Divide the joint approximation by the approximation for $`N`$, bounded below by a positive constant times $`n^{-1/2}`$ in these sectors. The lattice has full span by the atoms $`(0,0),(1,0),(2,1)`$. The binomial local approximation and a Riemann sum give an upper bound for $`T_N`$ with the same main term and uniform remainder. Indeed extending the truncated normal convolution to the full line adds only nonnegative mass. The main term stays above a positive multiple of $`n^{-1/2}`$ on this fixed window. Thus multiplying every proposal by $`1-\epsilon`$ suffices there for any fixed $`0\lt\epsilon\lt1`$ and sufficiently large $`n`$.

## Why the tails fit

Write $`x=N/n`$, $`y=h/(nd)`$, $`f(y)=y\log y-y+1`$, with natural logarithms. On the proposal support $`y`$ lies in a compact subinterval of $`(0,4)`$ for fixed $`s`$. Let $`I(x,z)`$ be the Legendre transform of the log moment generating function of $`(Q,D)`$.

**Actual distribution.** Uniformly for $`0\le y\le4`$,

```math
 I(\mu,dy)\le p f(y)+O(\mu^3(y-1)^2).
```

Multiply the probabilities with $`D\gt0`$ by $`y`$. Correct atom $`(1,0)`$ by $`-(y-1)\mathbb E[Q\mathbf1_{\{D\gt0\}}]`$ and correct $`(0,0)`$ to restore normalization. Both adjustments are $`O(\mu^2|y-1|)`$ so positivity holds for small brightness. The new law has the required means. Its relative entropy upper bounds the transform by the exponential change-of-measure inequality. Summing original masses times $`f`$ of the probability ratios gives the display, since the corrected atoms originally have order $`\mu`$ and one.

On the compact support interval all three spanning atoms retain positive mass. The means are interior, including a neighborhood in $`x`$. The transform is smooth there. Indeed a finite set of support points enclosing the means bounds the maximizing tilts, and the tilted covariance is positive definite. Exponential tilting to the required means and the local theorem give

```math
 P_N(h)\ge c_1 n^{-1/2}\exp[-n I(x,dy)] .
```

The tilted joint mass at its mean is at least a constant divided by $`n`$ and the untilted total-count probability at most a constant divided by $`\sqrt n`$. Uniform local estimates follow by Fourier inversion. On compact sets of tilts the third moments are bounded, covariance eigenvalues bounded away from zero, and the characteristic function has modulus uniformly below one outside any neighborhood of zero in a fundamental torus. Rescale by $`\sqrt n`$ near zero, use the quadratic expansion and Gaussian domination, and bound the complementary integral geometrically. This also proves the untilted estimates above. Since the gradient vanishes at the true mean, replacing $`\mu`$ by $`x`$ in the transform costs at most $`O(|y-1|/\sqrt n+1/n)`$.

**Proposal.** Test its exponential moment at $`t=\log y`$, of either sign. For every retained $`J`$,

```math
 tJ+k\log(1+(e^t-1)/3)
 \le nd(e^t-1)+O(\sqrt n\,|t|).
```

This uses $`nd-k/3\ge0`$ and $`t\le e^t-1`$. After this tilt the binomial parameter is $`y/(2+y)`$, bounded away from zero and one. Its largest atom is $`O(n^{-1/2})`$ by Stirling's formula. Summing over bounded total mass gives

```math
 T_N(h)\le C_1 n^{-1/2}
 \exp[-nd f(y)+O(\sqrt n\,|y-1|)].
```

**Comparison.** On $`[0,4]`$ the function $`f(y)`$ dominates a positive constant times $`(y-1)^2`$. Since $`d-p=\mu^2/4+O(\mu^3)`$, the cost gap $`d f(y)-I(\mu,dy)`$ is at least $`b(y-1)^2`$ for some $`b\gt0`$ for sufficiently small fixed brightness. Thus the ratio is at most

```math
 C_2\exp[-bn(y-1)^2+C_3\sqrt n\,|y-1|].
```

Choose $`C`$ large enough after $`A_0,B_0,\mu,s`$. This ratio is below one outside the center. The order matters since the constants can deteriorate as $`s`$ approaches $`3d`$.

## From mass to a measurement

The thinned proposals fit pointwise, even on their last atoms. [Symmetrization and reciprocal vectors](packing.md) implement them exactly. Their limiting returned fraction is $`s(1-\epsilon)`$ times the two retained normal probabilities for the total and the offset. Let both cutoffs tend to infinity, then $`\epsilon`$ tend to zero and $`s`$ increase to $`3d`$. The matching upper bound proves the claim. No uniform finite-size rate in brightness follows from this construction.
