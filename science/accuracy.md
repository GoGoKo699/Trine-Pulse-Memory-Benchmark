# Phase knowledge and the price of a small error

[Model](README.md) · [Exact packing](packing.md) · [Related work](../references/RELATED_WORK.md)

## A single pulse with known phase

At fixed phase the three coherent state vectors have pairwise overlap $`b=e^{-3\mu/2}`$, because their polarization inner products are $`-1/2`$. The Gram matrix has eigenvalues $`1+2b,1-b,1-b`$. In the cyclic character basis the three label weights are these eigenvalues divided by three. An unambiguous answer requires equal expenditures on the three weights, by the one-coordinate [Fourier argument](packing.md). The best fraction is therefore $`1-b`$, attained by reciprocal-state effects. This is the symmetric-state discrimination formula of [Chefles and Barnett](https://arxiv.org/abs/quant-ph/9807023).

Even a collective receiver cannot improve this limiting rate when accepted infidelity vanishes. Reveal the phase. To simulate a uniformly chosen output slot, insert the known-phase input in that slot and supply all others independently from their known average ensemble. Undo or apply the common phase rotation as needed to work with a single fixed three-state alphabet. Trace out other outputs. Averaging the slot and the phase gives a single trace-nonincreasing measure-and-prepare success map with the original $`R_n,L_n`$. These maps form a compact set on the three-dimensional signal span and two-dimensional output. Indeed their Choi matrices are bounded by the trace constraint and lie in the closed separable cone. Along a subsequence attaining the upper limit the maps have a limit with zero loss. Its positive-probability outcomes must then be unambiguous, giving the same upper bound. The compactness is in a fixed input dimension.

## Recovering the phase without knowing pilot labels

Use $`m=\lfloor\sqrt n\rfloor`$ pulses as pilots, returning nothing for them. Heterodyne both circular modes using a common independent oscillator. In units where complex noise has unit mean squared modulus, conditional outcomes $`Y_+,Y_-`$ equal the complex amplitudes plus independent circular Gaussian noise. Thus for every label

```math
 \mathbb E[Y_+Y_-\mid \phi]=(\mu/2)e^{2i\phi},
 \qquad
 \mathbb E[Y_+^3\mid\phi]=(\mu/2)^{3/2}e^{3i\phi}.
```

Both quantities have finite second moments at fixed brightness. Take the difference of the arguments of their sample means, in the order third minus second. The two harmonics remove each other's ambiguity. The estimated phase converges in probability on the circle. Apply the preceding three-state measurement at that estimated phase to each remaining pulse, returning the polarization of its decision.

For residual phase error $`\delta`$ the squared signal overlap with the ideal letter is $`\exp[-2\mu(1-\cos\delta)]`$. The trace distance tends to zero in mean by boundedness and consistency. Thus the acceptance probability tends to $`1-b`$ and the mean loss tends to zero. A single pilot error can affect many decisions. Nothing here asserts that every mark in a long block is right.

## Independently randomized pulses

If each phase is independent and uniform, the receiver can read **each** photon number without disturbing the ensemble. Conditional on $`q`$ photons the polarization is the symmetric tensor $`u_j^{\otimes q}`$. The off-diagonal Gram entries are $`(-1/2)^q`$. The same three-weight rule gives exact success

```math
 f_q=\min\{1+2(-1/2)^q,\,1-(-1/2)^q\}.
```

The rule includes $`q=0,1`$ by rank deficiency. For independent pulses the slot reduction is exact with no revealed phase, so this yields the optimum after Poisson averaging. The first term comes from $`q=2`$ with $`f_2=3/4`$. The full independent-phase rate is $`1-e^{-\mu}[\cosh(\mu/2)+2\sinh(\mu/2)]`$. Its weak-light coefficient is $`3/8`$.

A memory may deliberately randomize a common-phase train before measuring it. This supplies the exact quadratic lower bound in the [main theorem](README.md) even without the sharper collective construction. It also shows why an independent photon-number test misses a factor of six in the exact weak-light limit.
