# Two pulses before the limit

Start with [the 30 questions](MILESTONES.md) or work this example first.

## Measurement background

John Watrous, [The Theory of Quantum Information](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf) (2018), supplies the finite-dimensional language. Use Sections 2.1.3 and 2.2.2 for reduced states and channel representations, then Sections 2.3.1–2.3.2 for measurements. In our device each outcome specifies a subset and prepared marginals. At perfect fidelity any two compatible inputs have to agree on the reported rays. Use Sections 3.1.2 and 3.2 to connect the overlap test to continuity of measurement probabilities. Section 6.1.1 supplies the geometry of separability used in the limiting single-slot argument.

The book's finite-dimensional tools apply after fixing photon number, or after reducing to a known-phase three-letter span. The optical phase average, partial-label packing and large-block estimates are developed separately in [the science route](../science/README.md). In particular a low average error alone never authorizes an exact decision.

## Two slots and two photons

Each photon picks one of four signed slots uniformly in the coefficient calculation. Of 16 ordered pairs, four cancel in a single slot. Four more land twice on the same signed slot. Eight hit different slots. Thus the total masses for zero, one and two nonzero charges are $`1/4,1/4,1/2`$ respectively.

The nine individual charges have masses $`1/4`$ at the origin, $`1/16`$ on each of the four axes away from the origin and $`1/8`$ at each corner. A uniform nine-point cube of mass $`9/16`$ spends $`1/16`$ at every point. It returns both labels when it fires. The remainder has no axis points and supports no complete line. For optimality, a line uses at least one third of its mass on the axes and a whole square uses four ninths to buy two labels. Thus a returned label costs at least $`2/9`$ of axis mass. The budget $`1/4`$ pays for at most $`9/8`$ labels in total, or $`9/16`$ per slot.

Randomizing the two phases separately leaves both photons in one slot half the time. That slot yields a label with probability $`3/4`$. Splitting the photons gives no answer. The average per slot is only $`3/16`$. Measuring photon number in every slot of the original train would erase the advantage.

[Check the numbers](../verification/README.md) · [Recover the measurement vectors](../science/packing.md) · [See what changes with error](../science/accuracy.md)

## Interference across photon numbers

For the moving laser, use Weedbrook et al., [*Gaussian Quantum Information*, arXiv:1110.3234v1, Sec. II.B.1–2, Eqs. (29)–(30)](https://arxiv.org/pdf/1110.3234#page=7). Expand the two coherent modes independently. In $`|10\rangle`$ the label factor is $`\omega^x`$. In $`|02\rangle`$ it is $`\omega^{-2x}`$, the same number. The optical phases differ by one power of $`e^{i\phi}`$. An interference measurement can therefore see the phase even if nobody supplies the label.

Why does the [pilot](../science/moving-phase.md#how-to-spend-a-pilot) need so much light? A single score has variance of order $`\mu`$ and squared signal of order $`\mu^3`$. A block of $`p`$ independent scores at fixed phase has squared signal to noise of order $`p\mu^2`$ away from a zero of the chosen quadrature. Moving the phase over that block matters at exactly this scale. Compare an unusually large score with a reliable estimate on a typical block. Use the [reference proof](../science/hidden-change.md) to see why one rare outcome cannot pay for an arbitrary number of accurate returns.
