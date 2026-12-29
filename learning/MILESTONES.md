# When can a classical memory return a pulse?

The first twelve questions connect a polarization test to a measurement on a train of pulses. The next eighteen explain how exact decisions spend photon number, why the bound is attainable in weak light and what changes when small errors are allowed. Section numbers refer to John Watrous, [*The Theory of Quantum Information* (2018)](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf), the [measurement background](README.md#measurement-background). For moving phases also use the [coherent-state expansion](README.md#interference-across-photon-numbers). The optical and asymptotic arguments are in the linked proofs.

## Background and preliminaries

### M01 · What do the three labels specify?

Start with one pulse. Distinguish its two complex amplitudes from the polarization ray tested on return. Explain why changing an individual representative can change interference in the [optical source](../science/README.md#a-common-optical-phase) while preserving the target projector.

### M02 · What is shared across the train?

Use M01 to distinguish independent labels from the common random phase. Compare averaging one phase for the [whole train](../science/README.md#a-common-optical-phase) with averaging a [separate phase per pulse](../science/accuracy.md#independently-randomized-pulses). Identify which relative phases can survive.

### M03 · What can the memory retain?

Using M01–M02 and Sections 2.2.2 and 2.3.1–2, describe the [measurement and preparation](../science/README.md#a-common-optical-phase) as a joint measurement followed by a classical record. Explain how one outcome can specify both a subset of slots and a correlated output state.

### M04 · How is a partial answer scored?

Apply Section 2.1.3 to M03 to obtain a marginal for each returned slot. Relate its overlap with the target to squared fidelity in Section 3.2. Explain why the [accepted mean](../science/README.md#a-common-optical-phase) weights a batch of ten returns ten times as heavily as a single return.

### M05 · What does a perfect score certify?

Use M04 and positivity to explain why zero total loss makes each accepted marginal equal the target projector. Connect this to [unambiguous decisions](../science/packing.md#the-optical-sectors) about the reported coordinates. Unreported labels may still be unknown.

### M06 · Which photon count can be read first?

Use M02 to average the phase factor between two occupation patterns. Identify [total photon number](../science/packing.md#the-optical-sectors) as the sector label and explain which useful superpositions a separate photon count at each slot would remove.

### M07 · Where do the charges come from?

Combine M01 and M06. Track how a photon in each circular mode contributes one of two opposite exponents of a cube root of unity. Recover the [charge modulo three](../science/packing.md#the-optical-sectors) from the difference of occupations.

### M08 · Why is one vector per charge sufficient?

Using M07, group terms with the same dependence on the input word. Show why their squared coefficients add and why uniform labels remove off-diagonal terms in the [ensemble average](../science/packing.md#the-optical-sectors). This supplies a probability budget for a measurement.

### M09 · What can one effect rule out?

Apply the measurement description of M03 to the finite span in M08. Explain why a positive effect with zero probability on a word can be split into rank-one effects that all exclude that word. Compare Section 3.1.2 with the [zero-error requirement](../science/packing.md#a-necessary-and-sufficient-budget).

### M10 · Why does a rare charge matter?

Combine M05 and M09 for one three-letter alphabet. An amplitude supported on a single label has three Fourier coefficients of equal modulus. Explain why the smallest weight limits an [unambiguous measurement](../science/accuracy.md#a-single-pulse-with-known-phase), even when the other weights are large.

### M11 · What does a two-photon train look like?

Use M06–M08 to count ordered pairs of signed slots in the [two-pulse example](README.md#two-slots-and-two-photons). Distinguish the mass at one axis point from the total axis mass. These are different constraints on a collective answer.

### M12 · Which large-block questions remain?

Combine M02, M04–M05 and M10–M11. Explain why exact strategies on disjoint blocks add expected returns even with a common phase. Contrast zero loss at each length with vanishing loss per accepted slot in the [two limiting rates](../science/README.md#the-rates).

## Narrative and innovation

### M13 · Why must a partial answer spend a whole cube?

Use M08–M10 to Fourier transform an amplitude that fixes only the reported labels. Hold the remaining charges fixed. Explain why every combination of the reported charges needs the same mass, giving the [cube constraints](../science/packing.md#a-necessary-and-sufficient-budget).

### M14 · Can every feasible packing be measured?

Reverse M13 using the [reciprocal vectors](../science/packing.md#a-necessary-and-sufficient-budget). Track the phases when summing over answers. Show why off-diagonal entries cancel and why the remaining effect can safely return nothing, even when cubes overlap.

### M15 · Why is the two-slot optimum 9/16?

Apply M13–M14 to M11. Compare the axis mass spent per label by a line and by a square. Match the resulting ceiling to a [single square of uniform mass](README.md#two-slots-and-two-photons), keeping expected count distinct from returned fraction.

### M16 · How many returns can one spare photon fund?

Use M07 and M13 to compare the most demanding corner with the average point of a cube. If the total is $`N`$ and $`M`$ charges are nonzero, a cube returning $`k`$ labels consumes at least $`k/3`$ of [mean slack](../science/packing.md#the-photon-budget-that-exact-readings-consume).

### M17 · Why can the optimization forget the individual charges?

Combine M08, M14 and M16. Explain how permutations and sign reversals distribute a cube uniformly at each weight. Recover the [translated binomial law](../science/packing.md#the-photon-budget-that-exact-readings-consume) and compare the two [finite optimizations](../verification/check.py).

### M18 · Why does weak light give a quadratic ceiling?

Average M16 over the optical source. Compute the chance of a nonzero charge from the cubic character and identify $`d`$ as mean slack per slot. Use the [two-photon contributions](../science/attainment.md#two-distributions-for-unused-photons) to explain why the linear terms cancel in the [bound](../science/README.md#the-rates).

### M19 · What should a packing near the ceiling look like?

Use M17–M18 to fix a returned fraction just below $`3d`$. Write the slack used by a cube as a [spectator offset plus binomial noise](../science/attainment.md#two-distributions-for-unused-photons). Explain why varying the number of nonzero spectators gives control of the mean and variance.

### M20 · How does fixing the total count change the proposal?

Combine M06 and M19. Read the regression correction and conditional variance in the [offset distribution](../science/attainment.md#two-distributions-for-unused-photons). Explain why the variance left after paying for binomial noise is positive and the typical offsets are feasible.

### M21 · How can two different distributions fit at the center?

Use M19–M20 to compare the actual conditional law and the proposed convolution. Check the lattice span and explain why a [local normal estimate](../science/attainment.md#the-center) controls individual masses on a fixed central window after a small common reduction.

### M22 · Why does the central estimate leave a gap?

Return to M13 and M21. A single overdrawn corner can invalidate an entire effect. Explain why the [tail comparison](../science/attainment.md#why-the-tails-fit) needs a lower bound on actual mass and an upper bound on proposed mass, even far from the mean.

### M23 · How much does a rare amount of slack cost?

Use M18 and M22 to reweight sites carrying positive slack and repair the photon mean with the vacuum and one-photon atoms. Connect the relative entropy of this trial law to an upper bound on the [actual distribution’s exponential cost](../science/attainment.md#why-the-tails-fit).

### M24 · Why do the proposed tails decay faster?

Combine M19, M21 and M23. Compare the tilted binomial mass with the tilted lattice lower estimate. Identify why mean slack exceeds the probability of any slack and how that difference pays for the [quadratic gap in the exponents](../science/attainment.md#why-the-tails-fit).

### M25 · How does a pointwise fit attain the exact bound?

Join M14, M20–M21 and M24. Reduce the mass of whole cubes uniformly, then [remove the cutoffs in order](../science/attainment.md#from-mass-to-a-measurement). Explain why this recovers the ceiling at sufficiently small fixed brightness without a uniform finite-length guarantee.

### M26 · What would a perfect phase reference buy?

Use M10 and M12 to diagonalize the [known-phase Gram matrix](../science/accuracy.md#a-single-pulse-with-known-phase). Explain how revealing the phase and simulating the other slots turns a collective device into a one-slot success map with the same averaged scores.

### M27 · Why does the one-slot bound survive small errors?

Combine M03–M05 and M26 with Sections 2.2.2 and 6.1.1. Explain why the [separable Choi matrices](../science/accuracy.md#a-single-pulse-with-known-phase) stay in a compact set on a fixed signal span. A limiting zero-loss map obeys the unambiguous bound even if finite measurements make errors.

### M28 · Can the device learn the phase from unknown labels?

Use M02 and M26–M27 to relate the second and third [pilot moments](../science/accuracy.md#recovering-the-phase-without-knowing-pilot-labels) to a consistent phase estimate. Apply Section 3.2 to explain why sacrificing a vanishing fraction of pulses achieves the near-perfect bound while leaving a risk of wrong decisions.

Use the optical expansion to predict the sign of the [one–two photon score](../science/moving-phase.md#how-to-spend-a-pilot) at phase zero and after a half turn. Count the pilots in both the averaging and rare-block receivers.

### M29 · What is lost when each phase is independent?

Apply M06 and M10 to a [fixed photon count per pulse](../science/accuracy.md#independently-randomized-pulses). Average the even and odd contributions separately. Reconcile the two-slot value of $`3/16`$ with M15 and the [finite checks](../verification/README.md).

### M30 · Which benchmark applies to a memory experiment?

Integrate M12, M25 and M27–M29. Explain both the sixfold change in the exact quadratic coefficient and the linear rate allowed by vanishing accepted error. State the [order of limits](../science/README.md#the-rates) and why the [three benchmarks](../README.md) depend on the stated alphabet, phase law and score.

Now compare the [two error limits](../science/moving-phase.md#the-two-limits) at positive noise. Trace the cost of a hidden sign change through [simultaneous returns](../science/hidden-change.md#charge-simultaneous-returns). Why must the nonzero charge and the tested label belong to different slots?
