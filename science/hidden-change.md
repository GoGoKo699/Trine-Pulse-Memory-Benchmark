# What a hidden phase change costs at a return

[Moving-phase theorem and receiver](moving-phase.md) · [Optical charges](packing.md) · [Checks](../verification/README.md)

A device could return many slots together on rare measurement outcomes. Closeness of two unconditioned optical states alone gives no useful guarantee on those outcomes. We compare two hidden paths on a whole interval and charge each simultaneous return to a different reported slot.

## A finite inequality

For each returned qubit guess the label with largest fidelity to its prepared marginal. If the guess is wrong the true fidelity is at most $`3/4`$, since two distinct target projectors sum to an operator of norm $`3/2`$. Thus the expected wrong guesses per input obey $`D\le4L`$. Group the measurement outcomes into a finite POVM $`E_y`$ by returned set and guesses. No independence of preparations is needed.

For any integer $`m\ge1`$ and $`\kappa\gt0`$, both models satisfy

```math
 \begin{aligned}
 R&\le8D+\sqrt{27C\mu D}+54m\mu^3+36\mu^2,\\
 C_{\rm W}&=\exp(2\pi^2/(\kappa m)),\qquad
 C_{\pi}=(1+4/(\kappa m))^2 .
 \end{aligned}
```

On a subsequence with $`R\ge b\mu`$ and $`\kappa\ge c\mu^2`$ for fixed positive $`b,c`$, choose $`m=\lfloor\delta/\mu^2\rfloor`$. At fixed $`\delta\gt0`$ the likelihood cost $`C`$ stays bounded. Divide by $`R`$ and take $`\mu\to0`$. Vanishing accepted loss would give $`1\le54\delta/b`$, impossible for small $`\delta`$. This proves the upper half of the [threshold](moving-phase.md#the-two-limits).

## Record the labels coherently

At fixed path purify each pulse by attaching a three-dimensional reference. A number term $`|a,b\rangle`$ of the label-zero pulse carries the reference ket $`|z\rangle`$ with $`z=a-b\bmod3`$. Write $`q=a+b`$, $`B=I-|0\rangle\langle0|`$ on that reference and $`b_z=\mathbf1_{\{z\ne0\}}`$. Measuring it in the basis

```math
 |p_x\rangle=3^{-1/2}\sum_z \omega^{-xz}|z\rangle
```

prepares the correct uniform input ensemble. The receiver never sees these registers. On the product purification apply $`\sqrt{E_y}`$ to the optical modes, obtaining the unnormalized vector $`v_y`$. Its squared norm is the outcome probability. For a reported slot $`i`$ write $`P_i`$ for the reference projector of its guess. Then $`\|(I-P_i)v_y\|^2`$ is the joint probability of that outcome and a wrong guess at $`i`$.

The nonzero-charge probability is $`r=2(1-e^{-3\mu/2})/3\le\mu`$ by [the Poisson count calculation](packing.md). Since $`\|B_{i}P_{i} v_y\|=\sqrt{2/3}\|P_i v_y\|`$, the triangle inequality in the direct sum over reported slots, outcomes and paths gives

```math
 \sqrt{2(R-D)/3}\le\sqrt r+\sqrt D .
```

Here completeness bounds the nonzero-charge mass after removing the reporting restriction. This proves the leading ceiling $`3/2`$ whenever $`D=o(R)`$, including for slow motion.

## Change the path on one interval

Take a plateau $`I`$ of $`m`$ consecutive slots. Extend the stationary path past the train boundaries if needed, adding no measured pulses. Shift the phase by $`h_i=\pi`$ throughout $`I`$, returning to the original phase on the circle outside the two flanks. Use the $`m`$ consecutive increment edges ending at the first plateau slot and the $`m`$ starting at the last. At most $`3m`$ slots change.

* For Wiener noise, ramp up and down by increments $`\pm\pi/m`$. The squared norm of the added increment vector is $`2\pi^2/m`$. Dividing shifted and original Gaussian densities and taking the second moment gives $`C_{\rm W}`$ above.
* For flips, add one jump at an independent uniformly chosen edge on each flank. On a flank with resulting total $`N`$, the density ratio is $`N/(m\kappa/4)`$ by the Poisson recurrence averaged over the insertion edge. Independence gives $`C_{\pi}`$ for the second moment of the product.

These comparisons concern the underlying paths. The receiver gets no indication of the change or its location.

Compensate the shifted purification on its references by $`\prod_i e^{-ih_{i}B_{i}}`$. Call its outcome vector $`w_y`$ and set $`d_y=v_y-w_y`$. On the plateau the shifted correctness projector in these coordinates is $`Q_i=(I-2B_i)P_i(I-2B_i)`$. The two correct rays have absolute overlap $`|1-2(2/3)|=1/3`$.

On each number configuration the residual phase is $`\sum_i h_i(q_i-b_{z_i})`$. It vanishes modulo $`2\pi`$ unless some changed slot has at least two photons. Let $`M=\sum_{i\in I} B_i`$. POVM completeness removes the receiver from each of the following bounds, valid for every such pair of paths.

```math
 \begin{aligned}
 \sum_y\|d_y\|^2 &\le6m\mu^2,\\
 \sum_y\langle d_y|M|d_y\rangle &\le 2m\mu^2+6m^2\mu^3 .
 \end{aligned}
```

Indeed the squared phase difference is at most four. Each multiphoton event has probability at most $`\mu^2/2`$. For the weighted bound expand $`M`$ and the union bound together. At most $`m`$ coincident indices cost the full multiphoton probability. Distinct slots factor and contribute the extra factor $`r\le\mu`$.

## Charge simultaneous returns

For a fixed outcome omit $`y`$. Let $`k`$ count its reported plateau slots. Write $`e_i=\|(I-P_i)v\|^2`$, $`e'_i=\|(I-Q_i)w\|^2`$. The ray overlap gives $`2I-P_j-Q_j\ge(2/3)I`$. For any orthogonal projector $`F`$ commuting with both at $`j`$, the triangle inequality gives

```math
 \tfrac23\|Fv\|^2\le e_j+2e'_j+2\|Fd\|^2 .
```

For $`k=1`$ use the identity for $`F`$. For $`k\ge2`$, cyclically order the reported plateau slots. For each $`i`$ take $`j`$ to be its successor and use $`F=B_i`$. Distinctness ensures commutation. Also

```math
 I\le3(B_i+I-P_i)
```

because the operator in parentheses has least eigenvalue $`1-1/\sqrt3`$. Sum over $`i`$. Each error occurs once in the successor sum. Thus for all outcomes, including zero reports,

```math
 k\|v\|^2\le8\sum_i e_i+9\sum_i e'_i
       +9\langle d|M|d\rangle+3\|d\|^2 ,
```

with errors summed only on reported plateau slots. The last term covers singletons. Multiplying an unweighted path distance by the train length would lose the needed factor of brightness.

Let $`s,e,e'`$ be the sums over outcomes of expected plateau returns and the two error counts at the original and shifted paths. The same operator bound alone gives $`s\le3m\mu+3e`$. Combining the two upper bounds clips the shifted error term:

```math
 s\le8e+9\min(e',m\mu/3)+54m^2\mu^3+36m\mu^2 .
```

The shifted error is the original error function evaluated at the changed path. Its clipped expectation is at most $`\sqrt{C(m\mu/3)\mathbb E e}`$ by change of measure and Cauchy–Schwarz. Average over disjoint plateaux, use concavity of the square root and divide by $`m`$ to obtain the stated finite inequality. For any length $`n`$, first run the device separately on $`m`$ successive length-$`n`$ segments of one stationary trajectory. Additive expected rates are unchanged and $`mn`$ is divisible by $`m`$. Segment independence is unnecessary.

## Fixing brightness first

For each fixed $`\kappa\gt0`$ change just the tested slot by $`\pi`$. On the circle the wrapped Gaussian transition density is strictly positive and continuous. For flips the two sign transition probabilities are positive. Only two transitions change, so the shifted path has density ratio bounded by a finite constant depending on $`\kappa`$, uniformly in the slot and train length. This constant can diverge as noise decreases.

For each reported slot take half the sum and half the difference of the original and shifted outcome vectors, **without** reference compensation. These vectors $`v_{\rm e},v_{\rm o}`$ select even and odd photon numbers there. Their wrong-guess components have vanishing mean squared norm if $`D\to0`$ at fixed parameters, by the density bound. Use norms summed in square over outcomes and averaged over paths and a uniformly tested slot, keeping only reports.

For either parity $`a`$ and a chosen charge $`z`$, projection of the correct component onto that charge divides its norm by $`\sqrt3`$. By the triangle inequality and completeness,

```math
 \|P v_a\|\le\sqrt{3\Pr(\text{parity }a,Z=z)}+o_n(1).
```

Take charge one for even and zero for odd. The first probability starts with $`e^{-\mu}\mu^2/8`$ from $`|02\rangle`$, with remainder $`O(\mu^4)`$. The second is $`O(\mu^3)`$. Since $`v=v_{\rm e}+v_{\rm o}`$, the sum of the bounds controls $`\sqrt{R-D}`$. Squaring after the length limit gives $`3\mu^2/8+O(\mu^{5/2})`$ as an upper bound. The [two-photon test](accuracy.md#independently-randomized-pulses) alone gives $`3e^{-\mu}\mu^2/8`$ with no mistakes under either law. This argument does not impose a quadratic ceiling in the joint weak-light limit.
