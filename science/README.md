# Which classical returns count?

[Main result](../README.md) · [Exact packing](packing.md) · [Attainment](attainment.md) · [Near-perfect returns](accuracy.md)

## A common optical phase

Put $`\omega=e^{2\pi i/3}`$ and $`u_j=(\omega^j,\omega^{-j})/\sqrt2`$ in a fixed circular polarization basis. In each of $`n`$ slots draw an independent uniform label $`x_i`$ from $`\{0,1,2\}`$. Conditional on one uniform phase $`\phi`$ the signal is

```math
 \bigotimes_{i=1}^n
 \left|\sqrt\mu\, e^{i\phi}u_{x_i}\right\rangle_{\rm coh}.
```

Here $`\mu\gt0`$ is mean photon number per pulse. The coherent vector is the product of the two single-mode coherent states. A local oscillator independent of $`\phi`$ is allowed. The device receives no correlated phase standard, input labels or feedback on its guesses. The displayed representatives are part of the specification. Multiplying each polarization vector by a different phase changes the optical source even though it leaves the target projectors unchanged.

A classical memory may perform **any** single joint measurement on all optical modes, retain a classical outcome and later prepare any state of output qubits on any subset $`S`$ of slots. Even correlations among the output qubits are allowed. The optical input cannot bypass the measurement. The verification target at a reported site is the pure polarization $`u_{x_i}`$. We score

```math
 R_n=\frac{\mathbb E|S|}{n},\qquad
 L_n=\frac{1}{n}\mathbb E\sum_{i\in S}
 (1-\langle u_{x_i}|\rho_i|u_{x_i}\rangle).
```

For nonzero yield, accepted mean fidelity is $`1-L_n/R_n`$. Exact means $`L_n=0`$ at every block size. Near-perfect means $`L_n/R_n\to0`$. A success-averaged score avoids rewarding a device that is accurate only on its smallest batches.

## The rates

Let $`R_0`$ be the limit of the optimal exact rates. It exists because measurements on disjoint groups, run independently, add expected returns and have zero loss on the common-phase ensemble. This gives superadditivity of the optimum expected count. Let $`R_{\rm near}`$ be the supremal limiting rate for mean fidelity tending to one. Write

```math
 a=1-e^{-3\mu/2},\quad r=2a/3,\quad d=\mu-r.
```

Then

```math
 \frac{3e^{-\mu}\mu^2}{8}\le R_0\le\min(a,3d),\qquad
 R_{\rm near}=a.
```

Moreover $`R_0=3d`$ for all sufficiently small fixed $`\mu`$. First send the number of pulses to infinity at fixed brightness. Only then expand at small brightness. The exact weak-light coefficient is $`9/4`$ and the near-perfect coefficient is $`3/2`$, on different powers of $`\mu`$.

The order separation already follows from [the packing converse](packing.md) and [two simple receivers](accuracy.md). The sharper coefficient requires a separate [packing construction](attainment.md). It allows arbitrary collective optical processing and gives no bound on its gate count. In particular, a finite experiment with small residual error cannot apply the exact ceiling by continuity uniformly in block length.

## Beyond a constant phase

The [moving-phase model](moving-phase.md) changes only the phase law and makes the accuracy limit explicit. The [converse](hidden-change.md) treats arbitrary postselection under correlated phase noise.
