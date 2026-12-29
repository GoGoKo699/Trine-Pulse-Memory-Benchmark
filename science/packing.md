# Exact returns as a packing problem

[Source and score](README.md) · [Sharpness at low brightness](attainment.md)

## The optical sectors

Zero average loss forces each reported qubit to have its target ray on almost every outcome. If two possible words disagree at any reported position, the same prepared marginal cannot be correct for both. This reduces the task exactly to reporting a subset of labels unambiguously. Conversely any such message can be converted into the required qubits.

Averaging the common phase separates **total** photon numbers $`N`$. We may read $`N`$ first. Its distribution is Poisson with mean $`n\mu`$, independent of the word. To obtain the sector weights, take independent $`A_i,B_i\sim\mathrm{Pois}(\mu/2)`$ and define

```math
 N=\sum_i(A_i+B_i),\qquad
 Z_i=A_i-B_i\pmod 3,\qquad
 p_z=\Pr(Z=z\mid N).
```

These are the squared Fock coefficients and the exponents of their label-dependent phases. At fixed $`N,z`$ all contributing Fock terms have the same character. Combine them into one normalized vector $`|z\rangle`$, omitting zero weights. The normalized word state becomes

```math
 |\psi_x\rangle=\sum_z\sqrt{p_z}\,\omega^{x\cdot z}|z\rangle .
```

Uniform words give the average state with diagonal $`p_z`$. Resolving the individual mode occupations physically at this stage would destroy useful coherence.

## A necessary and sufficient budget

A cube fixes the charges outside a subset $`S`$ and varies every charge in $`S`$ over all three values. Its dimension is $`k=|S|`$. Assign nonnegative masses $`w_C`$ subject to

```math
 \sum_{C\ni z}w_C\,3^{-\dim C}\le p_z
 \quad\text{for every }z.
```

**The best conditional expected number of returns is the maximum of** $`\sum_C w_C\dim C`$.

For necessity, combine equal classical decisions and refine each positive effect into rank-one effects $`|v\rangle\langle v|`$ on the finite signal span. If the decision is $`x_S=y`$, the function $`\langle v|\psi_x\rangle`$ vanishes unless this equality holds. Its Fourier coefficient at $`z`$ is $`\overline v_z\sqrt{p_z}`$. By summing over $`x_S`$ first, its modulus depends only on $`z_{S^c}`$. This holds also for absent charges, extended by zero. Thus each spectator value contributes a constant mass density on a whole cube. The total mass is the probability of this outcome since the average state is diagonal. Taking the diagonal of POVM completeness gives the constraint.

Conversely, for each positive cube and each $`y\in\mathbb Z_3^S`$ use a vector with entries

```math
 v_{C,y}(z)=\frac{\sqrt{w_C}}{3^k\sqrt{p_z}}
 \,\omega^{y\cdot z_S}\,\mathbf1_{\{z\in C\}},
```

with entries outside the cube set to zero before division. Its amplitude on a word is zero unless $`x_S=y`$ and then has modulus $`\sqrt{w_C}`$. Summing the projectors over $`y`$ removes every off-diagonal term and charges $`w_C/(3^kp_z)`$ on the cube. The remaining positive effect reports nothing. This proves sufficiency even for overlapping cubes.

## The photon budget that exact readings consume

Put $`M=\#\{i:Z_i\ne0\}`$. Always $`M\le N`$. If a positive cube has $`m`$ nonzero spectators its corner with all free charges nonzero requires $`m+k\le N`$. On the uniform cube, $`M=m+\mathrm{Bin}(k,2/3)`$, so

```math
 \mathbb E_C[N-M]=N-m-2k/3\ge k/3.
```

Unused mass has nonnegative slack too. Averaging sectors proves $`R_n\le3d`$ since $`\mathbb E\omega^{A_i-B_i}=e^{-3\mu/2}`$ and therefore $`\Pr(Z_i\ne0)=r`$. Even a corner of probability $`3^{-k}`$ cannot be dropped from an exact decision.

For computation, at each $`N`$ it suffices to pack translated binomials $`m+\mathrm{Bin}(k,2/3)`$ into the law of $`M`$, with $`0\le m\le n-k`$. Indeed coordinate permutations and individual sign reversals act transitively at each weight $`M`$ and preserve the signal weights. Average a cube over this group to lift each feasible binomial to a packing of charges. The constraints automatically exclude missing corners. The [finite check](../verification/README.md) compares this reduction with all individual cubes.
