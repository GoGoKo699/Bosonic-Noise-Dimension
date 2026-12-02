# Correlated displacement blocks

[Science route](README.md) · [Single-mode law](02-capacity-law.md) · [Related work](06-related-work.md#correlation-and-entanglement-reactivation)

A receiver can encounter the same entanglement-breaking channel on every individual oscillator and still communicate quantum information by using the oscillators together. This happens even when the joint covariance is identical to that of independent noise. The capacity penalty is the entropy of the **joint** kick at the available resolution.

## Model and capacity law

A block transfers $`m\ge1`$ oscillators from Alice to Bob and applies the product displacement $`D(Z_1)\otimes\cdots\otimes D(Z_m)`$ for a hidden vector $`Z\sim\mu`$ in $`\mathbb C^m`$. The blocks draw independently from the same known law. Dependence within a block is arbitrary, with average second moment $`m^{-1}\sum_{i=1}^{m}\mathbb E|Z_i|^2\le M`$. Each block is one channel call. In the two-way setting Alice and Bob can use arbitrary local quantum operations, quantum memory and two-way classical messages between complete calls, starting from a separable state. Inputs may adapt to those messages. The unconditional mean total input photon number averaged over blocks is at most $`mE`$. For unassisted communication the encoder may entangle inputs across the entire sequence of blocks. Both capacities below are **per transmitted oscillator**. First take the coding limit in the number of blocks with $`m`$, $`\mu`$ and $`E`$ fixed.

Quantize each of the $`2m`$ real coordinates into half-open intervals of width $`1/t`$ and let $`H_t^{(m)}(\mu)`$ be the Shannon entropy in bits of the resulting joint label. It is finite by the second-moment bound. Writing $`Q^{(m)}_\mu(E)`$ and $`Q^{(m)}_{2,\mu}(E)`$ for the two capacities, define

```math
A_\mu^{(m)}(E)=\log_2(E+1)-\frac{H_{\sqrt{E+1}}^{(m)}(\mu)}{m}.
```

For every $`E\ge1`$,

```math
A_\mu^{(m)}(E)-2g(2)
\le Q^{(m)}_\mu(E)
\le Q^{(m)}_{2,\mu}(E)
\le A_\mu^{(m)}(E)+C_M,
```

where $`g(x)=(x+1)\log_2(x+1)-x\log_2 x`$, with $`g(0)=0`$. The constant $`C_M`$ is the same as in the [single-mode converse](03-converse.md#collecting-the-finite-resolution-upper-bound). In particular, the error **per oscillator** is uniform in the block size. If $`d(\mu)=\lim_{t\to\infty}H_t^{(m)}(\mu)/\log_2t`$ exists for a fixed $`m`$ and law, both capacities have coefficient $`1-d(\mu)/(2m)`$ on $`\log_2 E`$. This expression counts only the dimensions occupied by the joint law. Taking a sum of marginal bin entropies would charge an extra classical mutual information for two modes, or the difference between that sum and the joint entropy for more modes.

### Achievability by product thermal input

The additive channel has total output mean photon number at most twice the sum of its input energy and the noise moment. The sum of the $`m`$ number operators satisfies the Gibbs condition, so the same energy-constrained [coding theorem](../references/README.md#wilde-qi) applies to the block channel. Use $`m`$ identical thermal inputs at energy $`E`$ and independently purify them. Entropy concavity gives output entropy at least $`mg(E)`$.

Put $`\Delta=(E+1)^{-1/2}`$ and condition the joint reference-output state on its joint displacement bin. In each oscillator remove the associated corner displacement and undo the two-mode squeezing as in the [one-mode argument](02-capacity-law.md#resolve-the-displacement-only-to-the-energy-scale). If $`w_i`$ is the residual kick in oscillator $`i`$, then $`|w_i|^2\le2\Delta^2`$. The total photon number in the $`2m`$ transformed modes is at most $`(2E+1)\sum_i|w_i|^2\le4m`$. The entropy conditional on every bin is at most $`2mg(2)`$ by the thermal entropy bound. Adding the entropy of the **one joint label** gives exchange entropy at most $`H_{1/\Delta}^{(m)}(\mu)+2mg(2)`$. This proves the achievable rate per oscillator by dividing coherent information by $`m`$ and using $`g(E)\ge\log_2(E+1)`$.

### Converse for adaptive block calls

Let $`G`$ be a vector of $`m`$ independent standard complex Gaussians, independent of $`Z`$, and let $`f_\sigma`$ be the density of $`Z+\sigma G`$ for $`\sigma=(E+1)^{-1/2}`$. The product Gaussian reference with law $`\gamma^{\otimes m}`$ is entanglement breaking. The reference and smoothed channels are both implemented by the same controlled product displacement, with different laws on the vector of kicks. The [relative-entropy comparison](03-converse.md#compare-the-two-displacement-laws-on-each-use) applies to the entire block, including Alice and Bob's memories. For continuity, the finite-cell approximations in that proof can be taken in $`2m`$ real dimensions. Independence between blocks allows the same comparison to be applied to each actual input state, even when prepared adaptively. Each smoothed call increases relative entropy of entanglement by at most $`D(f_\sigma\Vert\gamma^{\otimes m})`$.

To bound this divergence, write $`Z/\sigma=B+U`$, with $`B`$ the joint integer bin and $`U`$ the vector of fractional coordinates. Given $`B`$, $`B+U+G`$ is a mixture of shifted standard Gaussians, so its conditional differential entropy is at least $`m\log_2(\pi\mathrm e)`$. The entropy of the bin conditioned on that smoothed vector is at most the entropy of $`\lfloor U+G\rfloor`$. Each pair of integer coordinates satisfies the same bounded second-moment estimate as in the [one-mode smoothing lemma](03-converse.md#smoothing-entropy-and-quantization-entropy-differ-by-a-constant). Subadditivity bounds the resulting joint integer entropy by $`mC_{\mathrm{int}}`$. Scaling the differential entropy back to the original coordinates gives

```math
h(f_\sigma)\ge 2m\log_2\sigma+H_{1/\sigma}^{(m)}(\mu)
+m\log_2(\pi\mathrm e)-mC_{\mathrm{int}}.
```

The moment of the smoothed law is at most $`m(M+\sigma^2)`$. Thus

```math
D(f_\sigma\Vert\gamma^{\otimes m})
\le 2m\log_2(1/\sigma)-H_{1/\sigma}^{(m)}(\mu)
+m(C_{\mathrm{int}}+M\log_2\mathrm e).
```

It remains to charge the difference between an actual block and its smoothed output. Bob can apply the [vacuum attenuation and amplification isometry](03-converse.md#the-two-modes-discarded-by-gaussian-smoothing) separately on each output oscillator, retaining both auxiliary outputs locally. This preserves relative entropy of entanglement. Tracing the auxiliaries produces the smoothed block and decreases the relative entropy of entanglement by at most twice the auxiliaries' joint entropy, by the [discarding bound](03-converse.md#discarding-the-modes-costs-at-most-twice-their-entropy).

For a block's $`i`$th mode, write $`e_i`$ and $`x_i`$ for its input and original output mean photon numbers. The displacement energy identity and Cauchy–Schwarz give $`x_i\le2e_i+2\mathbb E|Z_i|^2`$. Over all $`nm`$ transmitted modes of an $`n`$-block protocol, the mean of the $`x_i`$ is at most $`2E+2M`$. At smoothing variance $`v=\sigma^2`$ the two auxiliary mean energies are $`(1-\eta)x_i`$ and $`v(\eta x_i+1)`$, with $`\eta=(1+v)^{-1}`$. Each sequence averages at most $`2+2M`$. Entropy subadditivity and concavity of $`g`$ bound the total correction by $`4nm\,g(2+2M)`$. There is no peak-energy or equal-allocation assumption. Combining the two bounds, summing the increments on the actual adaptive trajectory, and using the [maximally entangled state test](03-converse.md#from-entanglement-accounting-to-a-rate-bound) proves the upper bound with $`C_M=C_{\mathrm{int}}+M\log_2\mathrm e+4g(2+2M)`$.

Treating a block as a single call is consequential. A channel with separate delivery and feedback between the correlated modes has a different causal interface. In that interface earlier observations can change the inputs sent into the remaining correlated noise. The memoryless comparison is between complete blocks.

## Gaussian marginals and identical covariance

Let $`R^2`$ be exponential of mean one, with independent angle $`\Theta`$ uniform over a full turn. Take a two-mode kick

```math
Z_1=R e^{i\Theta},
\qquad
Z_2=R e^{2i\Theta}=f(Z_1),
\qquad
f(z)=\begin{cases}z^2/|z|& z\ne0,\\0&z=0.\end{cases}
```

Each marginal is the standard complex Gaussian, whose additive channel is heterodyne-and-prepare and therefore entanglement breaking. The four real coordinates have covariance $`I_4/2`$: both angles are uniform, and angular harmonics of orders one and two are orthogonal. This is exactly the covariance of two independent standard complex Gaussians. It is full rank, so no passive change of modes produces a noiseless linear combination. The joint law still has dependence. For example, $`\mathbb E[Z_1^2\overline{Z_2}]=\mathbb E[R^3]>0`$, whereas this moment vanishes for the independent comparator.

The graph map $`f`$ is globally $`2`$-Lipschitz. If two points have radii $`r,s`$ and relative angle $`\delta`$, the squared angular contribution to their distance is $`2rs(1-\cos\delta)`$. Doubling the angle multiplies that term by at most four and leaves the radial term unchanged. Given the first complex grid cell, the image under $`f`$ can therefore meet only a constant number of second-mode cells, uniformly in the grid scale. The Gaussian first-mode cell entropy is $`2\log_2t+O(1)`$. Indeed, bounded density gives an upper bound proportional to $`t^{-2}`$ on individual cell probabilities, and the second moment bounds the entropy of the cell index from above by $`2\log_2t+O(1)`$. Hence

```math
H_t^{(2)}(\mu)=H_t^{(1)}(\gamma)+O(1)=2\log_2t+O(1).
```

The block theorem gives $`\tfrac12\log_2 E+O(1)`$ for both capacities per oscillator. The independent comparator is a product of two entanglement-breaking channels and has zero capacity even with two-way classical communication.

## Positive rate at finite energy and nonzero jitter

For a smooth version of the pair, take independent standard complex Gaussian $`G_1,G_2`$, independent of $`Z`$, and use

```math
W_i=\sqrt{1-b}\,Z_i+\sqrt b\,G_i,\qquad 0\le b\le1.
```

The one-mode marginals remain exactly standard Gaussian and the joint covariance remains $`I_4/2`$. Every $`b\gt0`$ gives a smooth joint density. The previously computed third moment is multiplied by $`(1-b)^{3/2}`$, because all mixed terms containing an independent centered Gaussian factor have zero expectation. At fixed positive $`b`$, the density is bounded, has finite second moment and consequently has finite relative entropy to the product Gaussian reference. Its capacity is then bounded over input energies by the unsmoothed relative-entropy comparison. The finite-energy positivity below covers both $`b=0`$ and a fixed small positive $`b`$.

Use the two-mode product thermal input and condition on the square bin of $`Z_1`$ **before** broadening, of side length $`\Delta`$ and center $`c`$. Subtract the pair of displacement representatives $`\sqrt{1-b}\,(c,f(c))`$. The first residual base displacement has squared norm at most $`\Delta^2/2`$ and the second at most $`2\Delta^2`$. The broadening is independent of the first bin and centered, so the conditional sum of squared residual displacements of the transmitted modes is at most

```math
\frac52(1-b)\Delta^2+2b.
```

This is a bound on the conditional mean, which suffices for the entropy estimate after undoing the two squeezers. The four transformed modes have entropy at most $`4g((2E+1)[(5/2)(1-b)\Delta^2+2b]/4)`$ in each bin.

For the grid entropy, add independent centered uniform square jitter of side $`\Delta`$ to the random cell center. The resulting density is constant on each cell and its differential entropy is the grid entropy plus $`2\log_2\Delta`$. The root-mean-square norm of the center is at most $`1+\Delta/\sqrt2`$ by the triangle inequality in $`L^2`$. The independent jitter adds $`\Delta^2/6`$ to its second moment. The complex Gaussian maximum-entropy bound yields an explicit lower bound on coherent information of the two-mode input:

```math
\begin{aligned}
I_{\mathrm c}\ge{}&2g(E)
-\log_2\!\left[
  \pi\mathrm e\,\frac{(1+\Delta/\sqrt2)^2+\Delta^2/6}{\Delta^2}
\right]\\
&-4g\!\left(
  \frac{2E+1}{4}
  \left[\frac52(1-b)\Delta^2+2b\right]
\right).
\end{aligned}
```

At $`E=100`$ photons per oscillator and $`\Delta^2=17/[200(E+1)]`$, the [interval calculation](../verification/README.md#correlated-displacement-pair) certifies more than $`0.80`$ qubits per block for $`b=0`$ and more than $`0.67`$ qubits per block for $`b=10^{-4}`$. These are lower bounds for unassisted capacity, obtained by coding across independently drawn blocks. They correspond to over $`0.40`$ and $`0.335`$ qubits per oscillator respectively. Both use the same mean photon budget as the independent Gaussian comparator.
