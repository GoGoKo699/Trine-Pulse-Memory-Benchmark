# A classical memory for trine light pulses

**What fraction of weak pulses can a classical device return with perfect polarization?** If a whole train shares one unknown optical phase, even a collective measurement can return only a quadratic fraction in the brightness. Allow the mean fidelity of returned qubits to approach one and the attainable fraction becomes linear.

Each pulse carries one of three equally likely polarizations. Their optical amplitudes use the fixed representatives in the [source model](science/README.md). The device measures the train, stores only classical information, chooses the slots to return and prepares their qubits. Every returned slot counts.

| Phase and accuracy | Optimal fraction for small brightness $`\mu`$ | Leading term |
| --- | --- | --- |
| Independent uniform phases, exact | $`1-e^{-\mu}[\cosh(\mu/2)+2\sinh(\mu/2)]`$ | $`3\mu^2/8`$ |
| One unknown uniform phase, exact | $`3\mu-2(1-e^{-3\mu/2})`$ | $`9\mu^2/4`$ |
| One unknown uniform phase, accepted mean fidelity tending to one | $`1-e^{-3\mu/2}`$ | $`3\mu/2`$ |

Take the block limit first. The first and last formulas hold at all positive brightnesses. The middle formula holds at sufficiently small fixed brightness. It improves the independent-phase benchmark by a factor approaching six, yet estimating the common phase cannot give exact returns at the linear rate.

## Where the factor comes from

An exact answer must rule out **every** wrong label. In the Fourier basis this consumes a balanced triple of charges for each reported slot. There are too few photons to support all the required combinations unless some photons are left over after counting nonzero charges. Each such spare photon funds at most three returns on average. The bound is sharp because the receiver can mix decisions with different spectator charges.

1. [Derive the packing rule and upper bound](science/packing.md).
2. [See how the construction fits even the rarest charges](science/attainment.md).
3. [Compare phase estimation with exact discrimination](science/accuracy.md).

For a first pass try the [two-pulse example and study route](learning/README.md). The [literature guide](references/RELATED_WORK.md) separates the ingredients from the optical benchmark.

## Reproduce the small sectors

```sh
python3 verification/check.py
```

See [requirements and expected results](verification/README.md). The benchmark assumes unrestricted joint measurements. It does not prescribe an efficient optical circuit or a finite-error experimental tolerance.

## Purpose and contact

This repository serves as a record of the work and a guide for the author's self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
