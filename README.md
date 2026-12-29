# A classical memory for trine light pulses

**What fraction of weak pulses can a classical device return with perfect polarization?** If a whole train shares one unknown optical phase, even a collective measurement can return only a quadratic fraction in the brightness. Allow the mean fidelity of returned qubits to approach one and the attainable fraction becomes linear.

Each pulse carries one of three equally likely polarizations. Their optical amplitudes use the fixed representatives in the [source model](science/README.md). The device measures the train, stores only classical information, chooses the slots to return and prepares their qubits. Every returned slot counts.

| Phase and accuracy | Optimal fraction for small brightness $`\mu`$ | Leading term |
| --- | --- | --- |
| Independent uniform phases, exact | $`1-e^{-\mu}[\cosh(\mu/2)+2\sinh(\mu/2)]`$ | $`3\mu^2/8`$ |
| One unknown uniform phase, exact | $`3\mu-2(1-e^{-3\mu/2})`$ | $`9\mu^2/4`$ |
| One unknown uniform phase, accepted mean fidelity tending to one | $`1-e^{-3\mu/2}`$ | $`3\mu/2`$ |

Take the block limit first. The first and last formulas hold at all positive brightnesses. The middle formula holds at sufficiently small fixed brightness. It improves the independent-phase benchmark by a factor approaching six, yet estimating the common phase cannot give exact returns at the linear rate.

## When the phase moves

How stable must a laser be to keep the linear yield? The [laser phase comparison](https://github.com/GoGoKo699/Laser-von-Neumann-Entropy) supplies two carriers with the same first-order coherence and different entropy laws. Sample a Wiener phase with variance $`\kappa`$ per slot or a phase with Poisson half turns at rate $`\kappa/4`$. All labels remain unknown, including those used as pilots.

* A positive linear yield with vanishing accepted infidelity as brightness goes to zero is possible exactly when $`\kappa=o(\mu^2)`$, given long enough trains.
* At $`\kappa=c\mu^2`$ for fixed $`c\gt0`$, both models allow every $`o(\mu)`$ yield. Neither allows a fixed positive multiple of $`\mu`$. Interference between one and two photons selects rare reliable blocks.
* Requiring the error to vanish at each fixed positive brightness and noise first gives a different leading yield, $`3\mu^2/8`$.

[Build the receiver](science/moving-phase.md) · [Bound a hidden change at an accepted slot](science/hidden-change.md)

## Where the factor comes from

An exact answer must rule out **every** wrong label. In the Fourier basis this consumes a balanced triple of charges for each reported slot. There are too few photons to support all the required combinations unless some photons are left over after counting nonzero charges. Each such spare photon funds at most three returns on average. The bound is sharp because the receiver can mix decisions with different spectator charges.

1. [Derive the packing rule and upper bound](science/packing.md).
2. [See how the construction fits even the rarest charges](science/attainment.md).
3. [Compare phase estimation with exact discrimination](science/accuracy.md).

For a first pass try the [two-pulse example and study route](learning/README.md). The [literature guide](references/RELATED_WORK.md) separates the ingredients from the optical benchmark.

## Reproduce the small sectors

```sh
python3 verification/check.py
python3 verification/check_moving_phase.py
```

See [requirements and expected results](verification/README.md). The benchmark assumes unrestricted joint measurements. It does not prescribe an efficient optical circuit or a finite-error experimental tolerance.

## Purpose and contact

This repository serves as a record of the work and a guide for the author's self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
