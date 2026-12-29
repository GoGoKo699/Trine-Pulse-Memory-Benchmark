# How slowly must the phase move?

[Source and score](README.md) · [Constant phase](accuracy.md) · [Converse](hidden-change.md) · [Checks](../verification/README.md)

A single photon carries a trine qubit. By itself it cannot identify which of three rays was sent without error. Interference with the vacuum supplies a third direction, but the receiver must get the relative phase right. How much can the rest of the train tell it?

## The two limits

Use the [same representatives](README.md) $`u_x=(\omega^x,\omega^{-x})/\sqrt2`$, $`\omega=e^{2\pi i/3}`$, with independent uniform labels. Slot $`i`$ contains the coherent amplitude $`\sqrt\mu\,e^{i\phi_i}u_{x_i}`$. Start uniformly on the circle. Independent phase increments are either normal with variance $`\kappa`$ or $`\pi`$ times a Poisson count of mean $`\kappa/4`$. The phase process is independent of the labels. These are slot samples of the [matched laser phase laws](https://github.com/GoGoKo699/Laser-von-Neumann-Entropy/blob/cdb7b5971290ad8192f5c8d962e1ece74fa89807/science/telegraph-phase.md). Both have first phase harmonic $`e^{-\kappa |i-j|/2}`$. Only flips preserve the second harmonic.

One arbitrary joint measurement may select any subset and prepare arbitrary output qubits from its classical record. It has no phase or jump record. An independent oscillator is allowed. Write $`R`$ for expected returns divided by **all** slots and $`L`$ for expected summed polarization infidelity divided by all slots. The error among returns is $`L/R`$.

**Weak-light theorem.** Let $`\mu\to0`$ with $`\kappa=c\mu^2`$ for any fixed $`c\gt0`$. For either process the possible positive yields with $`L/R\to0`$ are **exactly** $`R=o(\mu)`$, allowing sufficiently long trains. The upper bound is uniform in train length. In particular $`\mu/\log(1/\mu)`$ is attainable, while no fixed positive multiple of $`\mu`$ is. No rate of convergence of the infidelity is prescribed.

More generally, a yield bounded below by a fixed positive multiple of brightness is possible for all small brightnesses **if and only if** $`\kappa=o(\mu^2)`$. In that regime the best leading coefficient is $`3/2`$.

**Iterated limit.** If instead the error must vanish as train length grows at each fixed positive brightness and positive noise, the best limiting yield has leading term $`3\mu^2/8`$ as brightness then goes to zero. This includes $`\kappa=c\mu^2`$. The [last step of the converse](hidden-change.md#fixing-brightness-first) proves this distinction.

## How to spend a pilot

In the circular-mode number basis measure the four orthogonal vectors

```math
 (|10\rangle\pm|02\rangle)/\sqrt2,\qquad
 (|01\rangle\pm|20\rangle)/\sqrt2 .
```

Score the indicated sign $`X=\pm1`$ and zero on the complement. The two amplitudes in the first pair carry the same label factor since $`\omega^{-2x}=\omega^x`$. Apart from that factor and $`e^{-\mu/2}`$, they are $`\sqrt{\mu/2}\,e^{i\phi}`$ and $`(\mu/\sqrt8)e^{2i\phi}`$. The other pair gives the same interference. Thus for every label

```math
 \mathbb E[X\mid\phi]=e^{-\mu}\mu^{3/2}\cos\phi,\qquad
 \mathbb E[X^2\mid\phi]=e^{-\mu}(\mu+\mu^2/4).
```

Multiplying each two-photon ket in the measurement by $`i`$ gives the sine. Measuring number first would remove both signals.

For a data slot and chosen phase $`\alpha`$, use the three effects $`|v_j\rangle\langle v_j|`$ with

```math
 |v_j\rangle=\frac{1}{\sqrt3}\left[
 \sqrt{\mu/2}|00\rangle+
 e^{i\alpha}(\omega^j|10\rangle+\omega^{-j}|01\rangle)\right].
```

Their sum has diagonal $`(\mu/2,1,1)`$ on the displayed basis and vanishes elsewhere. Reject the remainder for $`\mu\le2`$. On success prepare $`u_j`$. The three amplitudes are proportional to $`1+2e^{i(\phi-\alpha)}`$ for the correct label and $`1-e^{i(\phi-\alpha)}`$ for either wrong label. A wrong label costs $`3/4`$ in polarization infidelity. Consequently

```math
 p_{\rm ret}=\tfrac32\mu e^{-\mu},\qquad
 \ell_{\rm ret}=\frac{1-\cos(\phi-\alpha)}{3}.
```

In particular the return probability is independent of phase. A sign error costs $`2/3`$ even with perfect knowledge of phase modulo $`\pi`$.

### Slow motion

When $`\kappa=o(\mu^2)`$, take blocks of length $`b`$ with $`p`$ pilots, where $`p\mu^2\to\infty`$, $`p/b\to0`$ and $`\kappa b\to0`$. Split the pilots equally between the two quadratures. Divide their sample means by the signal coefficient and project the resulting complex estimate to the nearest point on the unit circle. For any data slot the mean squared chord error is

```math
 O\left((p\mu^2)^{-1}+\kappa b\right).
```

Indeed conditional measurement variances give the first term. Jensen's inequality and $`\mathbb E|e^{i\phi_j}-e^{i\phi_i}|^2\le\kappa |j-i|`$ give the second. Projection at most doubles the distance to a unit target. Use the estimate for every data slot. The yield is $`(1-p/b)p_{\rm ret}`$ and the accepted error vanishes.

### At the critical scale, select rare blocks

Alternate $`M=\lfloor\mu^{-2}\rfloor`$ cosine pilots with $`M`$ data slots. Use $`\alpha=0`$ and keep data returns only if $`Y=\sqrt\mu\sum X`$ exceeds a threshold $`H`$. No phase estimate or known input label is supplied.

Sample one stationary phase path on $`[0,2]`$ at mesh $`\mu^2`$, using variance rate $`c`$ or flip rate $`c/4`$. Its cosine is almost surely Riemann integrable. The two subgrid means both tend to

```math
 A=\tfrac12\int_0^2 \cos\phi(t)\,dt .
```

Given the path, $`Y`$ has mean tending to $`A`$ and variance tending to one by the pilot moments. Its independent centered summands are bounded by $`2\sqrt\mu`$. The triangular-array central limit theorem gives conditional convergence to $`N(A,1)`$. For **fixed** $`H`$ put $`q_H(a)=\Pr\{N(0,1)\gt H-a\}`$. Conditional independence of data and pilots and bounded convergence give

```math
 \frac R\mu\longrightarrow \tfrac34\mathbb E q_H(A),\qquad
 \frac LR\longrightarrow
 \frac{\mathbb E[(1-A)q_H(A)]}{3\mathbb E q_H(A)} .
```

The factor $`3/4`$ includes the half train spent on pilots. Both laws give $`A`$ essential supremum one. Start near zero and require no flips or require Brownian motion to stay in a small interval for finite time. These events have positive probability. For each $`\epsilon\gt0`$ the selected weight on $`A\le1-\epsilon`$ is at most

```math
 \frac{q_H(1-\epsilon)}
 {\Pr(A\gt1-\epsilon/2)\,q_H(1-\epsilon/2)}\longrightarrow0
 \quad(H\to\infty)
```

by the Gaussian tail ratio. The limiting error therefore tends to zero.

For any prescribed $`0\lt r(\mu)=o(\mu)`$, increase integer $`H`$ one step at a time. For each step choose a smaller brightness cutoff below which the actual coefficient exceeds half its positive fixed-threshold limit, $`r(\mu)/\mu`$ lies below that half, and the error is within $`1/H`$ of its limit. Choose cutoffs tending to zero. Random thinning gives exactly $`r(\mu)`$ without changing accepted fidelity. This argument needs no uniform Gaussian tail approximation. One block suffices for expected scores, and blocks can be repeated by stationarity.

[Why collective measurements cannot retain a linear yield](hidden-change.md)
